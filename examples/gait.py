"""Generate and independently verify editable motion studies. Use a fresh directory."""
import json, shutil, sys
from pathlib import Path
from PIL import Image, ImageSequence
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'tests'),str(ROOT/'bench')]
from protocol import Client
from check import verify

def frames(path):
    with Image.open(path) as a:
        return [(f.convert('RGB'),round(f.info['duration'])) for f in ImageSequence.Iterator(a)]

def strip(seq,path,scale):
    w,h=seq[0][0].size
    out=Image.new('RGB',(w*len(seq),h))
    for i,(im,_) in enumerate(seq):
        out.paste(im,(i*w,0))
    out.resize((out.width*scale,h*scale),0).save(path)

def compare(out):
    # Union of actual exposure boundaries. No frame interpolation or extra animation.
    loops=[frames(out/(n+'-floor.apng')) for n in ('original','matched')]
    starts=[0]; pairs=[]
    for loop in loops:
        t=0; poses={}
        for im,ms in loop:
            poses[t]=im
            t+=ms
            starts.append(t)
        assert t==580
        pairs.append(poses)
    ts=sorted(set(starts))
    seq=[]
    for t in ts[:-1]:
        im=Image.new('RGB',(64,35))
        for j,p in enumerate(pairs):
            im.paste(p[max(k for k in p if k<=t)],(j*32,0))
        seq.append(im.resize((512,280),0))
    for speed in [1,3]:
        seq[0].save(out/f'compare-{speed}.apng',format='PNG',save_all=True,append_images=seq[1:],
                    duration=[(b-a)*speed for a,b in zip(ts,ts[1:])],loop=0,blend=0,disposal=0)

def generate(out):
    out.mkdir(exist_ok=True,parents=True)
    before=ROOT/'tests/fixtures/courier.cel'
    palette=json.loads(before.read_text())['state']['palette']
    speed=18000/580
    shorter=dict(lengths=[4.5,4.5],pole=1,reach=[1,9])
    summary={}
    for name in ['original','walk','matched','run','idle','jump','scout']:
        c=Client(name in ('walk','scout'),out)
        action='walk' if name in ('scout','matched') else name
        def call(tool,**q):
            return c.call(tool,q)[0]
        if name=='original':
            shutil.copyfile(before,out/'original.cel')
            call('edit',open='original.cel')
        else:
            study=call('inspect',motion_ref=action)['study']
            assert study['tag']==action
            pal=palette.copy()
            options={}
            if name=='scout':
                options=dict(legs=[shorter]*2,pelvis=[0,-7],lean=1,bag=[-5,0])
                pal[2:6]=[[54,48,85,255],[102,53,98,255],[178,69,101,255],[254,144,122,255]]
            if name=='matched':
                options=dict(cadence=100/73,speed=speed,stride=1.125)
            call('edit',create=dict(id=name,w=32,h=32,palette=pal))
            ops=[['biped',action,options]]
            if name=='matched':
                call('edit',base=0,doc=name,ops=ops)
                keys=call('inspect',motion='rig')['motion']['keys']
                for k,ms in zip(keys,[75,70,75,70]*2): k['ms']=ms
                options.update(cadence=1,keys=keys)
            call('edit',base=int(name=='matched'),doc=name,ops=ops+[['bake_motion']])
            summary[name]=call('inspect',motion='check')['motion']
            if name=='walk':
                slide=call('inspect',motion='check',speed=40)['motion']
                assert slide['raster']>1 and 'slide' in str(slide)
                summary['negative_control']=slide
                c.call('view',dict(mode='onion',frame='f3',scale=4))[1].save(out/'onion.png')
                c.call('view',dict(mode='crop',frame='f3',rect=[8,18,18,13],scale=6))[1].save(out/'passing.png')
            call('edit',save=name+'.cel')
        for mode in ('sampled','silhouette'):
            path=name+'-'+mode+'.png'
            _,im=c.call('view',dict(mode=mode,count=17,path=path))
            assert im.height==32
            im.save(out/path)
        c.close()
        c=Client(False,out)
        call('edit',open=name+'.cel')
        call('export',prefix=name,floor=name+'-floor.apng',period=9 if name in ('original','matched') else 8,
             trajectory=name=='jump',**({'speed':speed} if name=='original' else {}))
        c.close()
        verify(out/name)
        seq=frames(out/(name+'-floor.apng'))
        for scale in [1,4]:
            strip(seq,out/f'{name}-{scale}x.png',scale)
        if name=='original':
            assert frames(out/'original.apng')==frames(before.with_suffix('.apng'))
    compare(out)
    (out/'results.json').write_text(json.dumps(summary,indent=2))
    for k,v in summary.items():print(k,v['raster'],v['warnings'])
if __name__=='__main__':generate(Path(sys.argv[1]).resolve())
