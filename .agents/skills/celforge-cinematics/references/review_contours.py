"""Audit timed CelForge drawing layers without camera, weather or light changes."""
import argparse,json,subprocess,tempfile
from pathlib import Path
from PIL import Image,ImageChops

def inspect(scene,cli,out):
    shot=json.loads(scene.read_text())
    out.mkdir(exist_ok=True,parents=True)
    actors={}
    for layer in shot['layers']:
        if layer.get('mesh'):
            actors[layer['name']]=[layer]
            continue
        name,sep,index=layer['name'].rpartition(' • drawing ')
        if sep and index.isdigit(): actors.setdefault(name,[]).append(layer)
    if not actors:raise ValueError('expected actor • drawing N layers')
    report={}
    for ordinal,(actor,layers) in enumerate(actors.items()):
        masks=[]
        flagged=[]
        with tempfile.TemporaryDirectory() as tmp:
            src=Path(tmp)/'actor.cine'
            isolated=dict(shot,layers=layers,lights=[],chains=[],rain=0,water=0,camera=[[0,0,0]])
            src.write_text(json.dumps(isolated,separators=(',',':')))
            with subprocess.Popen([cli],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as engine:
                def send(**args):
                    print(json.dumps(dict(cinema=True,**args)),file=engine.stdin,flush=True)
                    r=json.loads(engine.stdout.readline())
                    if 'error' in r:raise ValueError(r['error'])
                send(open=str(src))
                times=([key[0] for key in layers[0]['mesh']['poses']] if 'mesh' in layers[0]
                       else [l['range'][0] for l in layers])
                for frame in times:
                    file=Path(tmp)/f'{frame}.png'
                    send(tool='view',frame=frame,path=str(file),**{'pass':'albedo'})
                    with Image.open(file) as im:
                        mask=im.getchannel('A').point(lambda p:255 if p>180 else 0)
                    file.unlink()
                    box=mask.getbbox()
                    if not box: raise ValueError(f'empty silhouette {actor} {frame}')
                    if masks:
                        difference=ImageChops.difference(mask,previous).histogram()[255]
                        if difference>previous.histogram()[255]*.24:
                            flagged.append([frame,'large silhouette change'])
                    previous=mask
                    masks.append((frame,mask.crop(box),box))
                engine.stdin.close()
        w=max(m.width for _,m,_ in masks)+6
        h=max(m.height for _,m,_ in masks)+6
        for start in range(0,len(masks),24):
            group=masks[start:start+24]
            sheet=Image.new('L',(6*w,4*h))
            for i,(_,m,_) in enumerate(group):
                sheet.paste(m,(i%6*w+(w-m.width)//2,i//6*h+h-m.height))
            sheet.save(out/f'actor-{ordinal}-{start:03}.png')
        report[actor]=dict(warnings=flagged,drawings=[(f,b) for f,_,b in masks])
    (out/'contours.json').write_text(json.dumps(report,indent=2))
    print({name:len(r['warnings']) for name,r in report.items()})

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('scene',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('--cli',default='celforge')
    a=p.parse_args()
    inspect(a.scene,a.cli,a.out)
