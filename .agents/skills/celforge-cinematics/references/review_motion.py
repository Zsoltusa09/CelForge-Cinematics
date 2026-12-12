"""World-space landmarks and consecutive CelForge renders. No image synthesis."""
import argparse, json, math, subprocess, hashlib
from pathlib import Path

def diagnose(rows):
    if not rows:
        raise ValueError('empty track')
    issues=[]
    def warn(i,reason):
        issues.append([i,reason])
    def lengths(p):
        return [math.hypot(math.dist(p['shoulder'],p['elbow']),p.get('upper_depth',0)),
                math.hypot(math.dist(p['elbow'],p['wrist']),p.get('depth',0))]
    base=lengths(rows[0])
    for i,p in enumerate(rows):
        if any(abs(x-y)>max(1,y*.08) for x,y in zip(lengths(p),base)):
            warn(i,'apparent limb length')
        if 'contact' in p and math.dist(p['tip'],p['contact'])>2:
            warn(i,'grip separated')
        if p.get('planted',True) and 'foot' in p:
            if not i or not rows[i-1].get('planted',True) or 'foot' not in rows[i-1]:
                anchor=p['foot']
            if math.dist(p['foot'],anchor)>1:warn(i,'foot drift')
        if p.get('profile')!=rows[0].get('profile'):
            warn(i,'profile changed')
        if 'head' in p and 'head' in rows[0]:
            def offset(r):return [a-b for a,b in zip(r['head'],r['torso'])]
            if math.dist(offset(p),offset(rows[0]))>1:warn(i,'profile slipped')
        if not i:continue
        prev=rows[i-1]
        if i>=2:
            # Remove overall translation before checking for an elbow-side switch.
            def vector(r):
                return [a-b for a,b in zip(r['elbow'],r['shoulder'])]+[r.get('upper_depth',0)]
            a,b,c=map(vector,rows[i-2:i+1])
            reversal=math.sqrt(sum((x-2*y+z)**2 for x,y,z in zip(a,b,c)))
            if reversal>max(3,base[0]*.1):warn(i-1,'check elbow reversal')
        if math.dist(p['tip'],p['wrist'])>base[1]*.15:
            def direction(a,b):
                return math.atan2(b[1]-a[1],b[0]-a[0])
            flex=direction(p['wrist'],p['tip'])-direction(p['elbow'],p['wrist'])
            if math.cos(flex)<.5:warn(i,'check projected wrist angle')
        if abs(p['opening']-prev['opening'])>.22:warn(i,'hand shape jump')
        if math.dist(p['wrist'],prev['wrist'])>base[1]*.2:warn(i,'wrist jump')
        if i>=12:
            q=rows[i-12]
            if math.dist(p['wrist'],q['wrist'])>.55*base[1] and all(
                    math.dist(p[key],q[key])<.25 for key in ('shoulder','torso')):
                warn(i,'check isolated arm movement')
    return issues

def run(args):
    from PIL import Image,ImageChops
    out=args.out
    out.mkdir(parents=True,exist_ok=True)
    data=json.loads(args.tracks.read_text())
    files=sorted(args.sequence.glob('*.png'))
    report={}
    for name,rows in data.items():
        if len(rows)!=len(files):raise ValueError('render and track counts differ')
        report[name]=diagnose(rows)
        if not name.replace(' ','').isalnum():raise ValueError('invalid name')
        paths=[]
        keys=[key for key in ('shoulder','elbow','wrist','tip','pelvis','foot') if all(key in r for r in rows)]
        rows=[rows[r.get('drawing',i)] for i,r in enumerate(rows)]
        for key in keys:
            color=dict(shoulder='yellow',elbow='cyan',wrist='orange',tip='white',pelvis='magenta',foot='lime')[key]
            points=' '.join(f'{r[key][0]:.2f},{r[key][1]:.2f}' for r in rows)
            paths.append(f'<polyline points="{points}" stroke="{color}" fill="none"/>')
        coords=[r[k] for r in rows for k in keys]
        x,y=map(min,zip(*coords))
        w,h=map(max,zip(*coords))
        (out/(name+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x-5} {y-5} {w-x+10} {h-y+10}" style="background:#182538">'+''.join(paths)+'</svg>')
    source=hashlib.sha256(args.tracks.read_bytes()).digest()
    if args.fps<=0:raise ValueError('positive fps required')
    if any(f.name!=f'{i:05}.png' for i,f in enumerate(files)):raise ValueError('missing or misnamed frame')
    ledger=out/'motion.json'
    previous=json.loads(ledger.read_text()) if ledger.exists() else {}
    records={}
    for entry in args.window:
        label,start,end,x,y,w,h=entry.split(',')
        start,end,x,y,w,h=map(int,(start,end,x,y,w,h))
        if not label.isalnum() or not 0<=start<=end<len(files) or min(x,y)<0 or min(w,h)<1:
            raise ValueError('check window bounds')
        if label in records or label in data:raise ValueError('duplicate label')
        digest=hashlib.sha256(source+str((entry,args.fps)).encode())
        # A held drawing may change abruptly and then stay. A single-frame
        # flash changes twice and returns to a similar surrounding image.
        report[label]=[]
        def changed(a,b):
            return sum(ImageChops.difference(a,b).convert('L').histogram()[10:])
        for j in range(start,end+1):
            with Image.open(files[j]) as im:
                if x+w>im.width or y+h>im.height:raise ValueError('crop outside shot')
                crop=im.crop((x,y,x+w,y+h)).convert('RGB')
            digest.update(crop.tobytes())
            if j>start:
                amount=changed(crop,last)
                if j>start+1 and min(amount,before)>.04*w*h and changed(crop,older)*2<min(amount,before):
                    report[label].append([j-1,'possible one-frame flash'])
                before,older=amount,last
            last=crop
            pos=(j-start)%12
            if pos==0:sheet=Image.new('RGB',(4*w,3*h))
            sheet.paste(crop,(pos%4*w,pos//4*h))
            if pos==11 or j==end:sheet.save(out/f'{label}-{j-pos:05}.png')
        for speed in [1,2,4]:
            subprocess.run(['ffmpeg','-loglevel','error','-y','-framerate',str(args.fps/speed),
                '-start_number',str(start),'-i',str(args.sequence/'%05d.png'),'-frames:v',str(end-start+1),
                '-vf',f'crop={w}:{h}:{x}:{y}:exact=1,pad=ceil(iw/2)*2:ceil(ih/2)*2',
                '-threads','4','-preset','veryfast','-pix_fmt','yuv420p','-crf','12',str(out/f'{label}-{speed}.mp4')],check=True)
        record=previous.get(label,{})
        if record.get('hash')!=digest.hexdigest():
            record=dict(hash=digest.hexdigest(),anatomy='',performance='',physics='',finish='',verified=False)
        records[label]=record
    ledger.write_text(json.dumps(records,indent=2)+'\n')
    (out/'warnings.json').write_text(json.dumps(report,indent=2)+'\n')
    print({k:len(v) for k,v in report.items()})
    if args.check and any(r['verified'] is not True or not all(r[k].strip() for k in
            ('anatomy','performance','physics','finish')) for r in records.values()):raise SystemExit(1)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('tracks',type=Path)
    p.add_argument('sequence',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('--window',action='append',required=True)
    p.add_argument('--fps',type=int,default=60)
    p.add_argument('--check',action='store_true')
    run(p.parse_args())
