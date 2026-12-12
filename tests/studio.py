"""Public CLI and stdio tests. Invoke from the repository root."""
from protocol import Client, ROOT
from pathlib import Path
import tempfile,json,os,sys,hashlib
from PIL import Image
sys.path.insert(0,str(ROOT/'bench'))
from check import verify

def exercise(mcp,tmp):
    c=Client(mcp,tmp)
    c.call('edit',dict(create=dict(id='stage',w=48,h=48,palette=[[0]*4,[210,70,30,255],[240,185,63,255],[22,44,55,255]])))
    ops=[['layer','physics'],['layer','fx'],['rect',2,2,14,9,1],['rimlight',-1,-1,2],['shadow',1,2,3],
         ['define','leaf',['12','1.']],['variant','right','leaf','x'],['scatter','right',0,33,48,15,500,83],
         ['cluster',4,34,4,0,1],['texture',1,20,11,3],['shade',0,1,1],['curve',5,4,15,16,24,7,2],
         ['taper',30,20,20,30,3,2],['light',7,8,7,3,1],['timeline',24,24],
         ['anchor','foot',12,44],['contact','foot',44,0],['anchor','root',14,12],
         ['anchor','joint',19,12],['bone','root','joint',5],['at','f2','base'],
         ['anchor','foot',16,43],['anchor','joint',24,12],['at','f24','base'],
         ['anchor','joint',19,12],['anchor','sun',20,8],['at','f1','base'],['anchor','sun',2,2],
         ['glow','sun',4,1,2],['at','f1','physics'],['wind',3],['gust',50,650,620],
         ['obstacle',40,32,3,8],['clip','mane',[['chain','root',15,3,65,16,2]]],['use','mane'],
         ['limb','root','joint',2,1],['at','f1','fx'],['particles','burst',24,24,32,12,700,1,2],
         ['note','active','effects']]
    q=dict(doc='stage',base=0,key='build',ops=ops,compact=True,observe=dict(mode='review',count=6))
    result,preview=c.call('edit',q)
    assert result['frame_count']==24 and result['rev']==1 and preview.size==(192,96)
    assert preview.tobytes()==c.call('edit',q)[1].tobytes()
    warnings=c.call('inspect',dict(diagnostics=True))[0]['diagnostics']['warnings']
    assert {'slide','length','ground'}<={w[1] for w in warnings}
    for mode in ('motion','difference','lighting','review'):
        r,im=c.call('view',dict(mode=mode,count=6))
        assert im.getbbox()
        assert c.call('view',dict(mode=mode,count=6,handle=r['handle']))[0]['seen']
        assert c.call('view',dict(mode=mode,count=6,handle=r['handle'],client='new'))[1]
    assert c.call('inspect',dict(metrics=True))[0]['hits']==4
    c.call('edit',dict(history='undo',base=1))
    assert c.call('inspect',dict(summary=True))[0]['frames']==1
    c.call('edit',dict(history='redo',base=2))
    c.call('edit',dict(save='out.cel'))
    c.call('export',dict(prefix='out',floor='proof.png',speed=37))
    c.close()
    doc=json.loads((tmp/'out.cel').read_text())
    assert doc['version']==2 and sum(f['ms'] for f in doc['state']['frames'])==1000
    verify(tmp/'out')
    proof=Image.open(tmp/'proof.png')
    t=0
    for i,frame in enumerate(doc['state']['frames']):
        proof.seek(i)
        assert proof.convert('RGB').getpixel((0,50))[0]==(92 if round(t*37/1000)%9<2 else 121)
        t+=frame['ms']
    c=Client(False,tmp)
    c.call('edit',dict(open='out.cel'))
    assert c.call('inspect',dict(summary=True))[0]['clips']==['mane']
    for op in [['at','absent','base'],['clip','x',[['use','x']]],['timeline',2,60],['use','missing'],['chain','root',40,99,3,4,2]]:
        assert 'error' in c.wire(dict(doc='stage',base=3,ops=[['pixel',1,1,3],op]))
        assert c.call('inspect',dict(summary=True))[0]['rev']==3
    c.close()
    return (tmp/'out.apng').read_bytes()

if __name__=='__main__':
    os.environ['CELFORGE_REFS']=str(ROOT/'refs')
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
        assert exercise(True,Path(a))==exercise(False,Path(b))
        c=Client(True,Path(a))
        entries=json.loads((ROOT/'refs/manifest.json').read_text())
        assert len(entries)==len(set(e['id'] for e in entries))>=39
        for e in entries:
            _,im=c.call('view',dict(ref=e['id']))
            assert e['note'] and im.tobytes()==Image.open(ROOT/'refs'/e['path']).tobytes()
        c.close()
    print('Studio CLI/MCP, catalog images, seeded output, timed floor, versioning, history and diagnostics passed')
