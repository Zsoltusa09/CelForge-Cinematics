"""Offline cross-format and rendered floor regression. Requires the release build and Pillow."""
from pathlib import Path
import tempfile,sys,json,hashlib
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'examples'))
from boardwalk import boardwalk
from gait import generate,frames,Client
from subprocess import check_output
skill=ROOT/'.agents/skills/celforge-cinematics/references/motion'
for e in json.loads((skill/'index.json').read_text())['entries']:
    file=skill/e['path']
    assert hashlib.sha256(file.read_bytes()).hexdigest()==e['sha256']
    assert Image.open(file).size==(32*len(e['order']),32)
with tempfile.TemporaryDirectory() as d:
    out=Path(d)
    generate(out)
    boardwalk(out)
    rows=check_output([ROOT/'target/release/celforge'],input=(skill/'walk.jsonl').read_bytes(),cwd=d).splitlines()
    assert len(rows)==6 and not any('error' in json.loads(r) for r in rows)
    checks=json.loads((out/'results.json').read_text())
    for name in ['walk','scout','matched','idle','jump','run']:
        assert checks[name]['raster']<=1 and not checks[name]['warnings']
    assert checks['negative_control']['raster']==6
    # Compare the first ink at the floor in actual composited frames, independent of guide data.
    for name in ['walk','scout','matched']:
        im=Image.open(out/(name+'.apng'))
        for start in (0,4):
            t=0
            for i in range(start,start+4):
                im.seek(i)
                xs=[x for x in range(32) if im.getpixel((x,29))[3]]
                x=max(xs)+checks[name]['speed']*t/1000
                if i==start:anchor=x
                assert abs(x-anchor)<=1,(name,i,x,anchor)
                t+=im.info['duration']
    assert sum(t for _,t in frames(out/'compare-1.apng'))==580
    assert sum(t for _,t in frames(out/'compare-3.apng'))==1740
    run=Image.open(out/'run.apng')
    for i in (3,7):
        run.seek(i)
        assert run.getbbox()[3]<30
    jump=Image.open(out/'jump.apng')
    assert jump.info['loop']==1 and jump.height==32
    assert Image.open(out/'jump-floor.apng').height==32+3+12
    c=Client(False,out)
    c.call('edit',dict(cinema=True,open='boardwalk.cine'))
    r=c.wire(dict(cinema=True,base=3,patch=dict(gait=dict(layer='walker',action='walk',origin=[0,0],options={},vertices=[],scale=1))))
    assert 'protect existing' in r['error']
    seq=frames(out/'boardwalk.apng')
    for i in (0,7,15,20,39,40,79):
        _,im=c.call('view',dict(cinema=True,frame=i,path='test.png'))
        assert im.convert('RGB').tobytes()==seq[i][0].tobytes(),i
    c.close()
print('Mesh, reference assets, agent script, APNG, sheet, control and contact checks passed')
