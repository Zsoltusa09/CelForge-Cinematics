"""Regression cases for production features, including long timelines and sparse edits."""
from protocol import Client,ROOT
from pathlib import Path
import tempfile,sys,json
from PIL import Image,ImageChops
sys.path.insert(0,str(ROOT/'bench'))
from check import verify

def new(c,size=48):
    c.call('edit',dict(create=dict(id='stage',w=size,h=size,palette=[[0]*4,[30,60,90,255],[240,185,63,255]])))

with tempfile.TemporaryDirectory() as d:
    c=Client(False,Path(d))
    for action in 'breath walk run jump turn sit stand reach hug wave blink talk react'.split():
        new(c)
        r,im=c.call('edit',dict(doc='stage',base=0,ops=[['rect',20,20,5,8,2],['timeline',24,24],
                            ['preset','root',action,22,22,7,9],['follow','root']],observe=dict(mode='sheet')))
        assert im.size==(48*24,48)
        assert len({im.crop((i*48,0,(i+1)*48,48)).tobytes() for i in range(24)})>1
    for kind in 'rain snow leaves burst dust smoke fire water magic'.split():
        new(c)
        _,im=c.call('edit',dict(doc='stage',base=0,ops=[['timeline',12,12],['particles',kind,12,24,20,16,700,17,1]],observe=dict(mode='sheet')))
        assert im.getbbox()
        if kind=='burst': assert not im.crop((10*48,0,12*48,48)).getbbox()
    new(c)
    c.call('edit',dict(doc='stage',base=0,ops=[['rect',1,1,7,7,1],['timeline',3,10],['at','f2','base'],['pixel',4,4,2],['at','f3','base'],['offset',-2,0]]))
    assert 'clipped' in str(c.call('inspect',dict(diagnostics=True))[0])
    new(c)
    c.call('edit',dict(doc='stage',base=0,ops=[['timeline',3,10],['at','f2','base'],['pixel',4,4,2]]))
    assert 'flash' in str(c.call('inspect',dict(diagnostics=True))[0])
    new(c,192)
    c.call('edit',dict(doc='stage',base=0,ops=[['layer','top'],['rect',10,10,80,40,1],['at','f1','top'],['rect',15,15,8,8,2],['timeline',48,24]]))
    prev=c.call('view',dict(frame='f1'))[1]
    for i in range(12):
        r,im=c.call('edit',dict(doc='stage',base=i+1,ops=[['pixel',16+i,16,2]],observe=dict(mode='full')))
        box=ImageChops.difference(prev.convert('RGB'),im.convert('RGB')).getbbox()
        assert r['dirty']==([box[0],box[1],1,1] if box else None)
        prev=im
    c.call('edit',dict(save='large.cel'))
    c.call('export',dict(prefix='large'))
    verify(Path(d)/'large')
    new(c)
    c.call('edit',dict(doc='stage',base=0,ops=[['layer','locks'],['lock',True]]))
    for op in [['curve',0,1,2,3,4,5,2],['particles','snow',1,1,2,6,40,0,2]]:
        assert 'locked' in c.wire(dict(doc='stage',base=1,ops=[op]))['error']
    c.close()
print('13 motion presets, 9 particle modes, sparse edits, locks, flicker, clipping and parallel 192px export passed')
