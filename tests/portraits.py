"""Shot boundaries, expression keys, and invalid insert safety. Run from repo root."""
import json, tempfile
from pathlib import Path
from PIL import Image
from protocol import Client, ROOT
def view(c,f):
    return c.call('view',dict(cinema=True,frame=f))[1]
def open_project(c,name):
    c.call('edit',dict(cinema=True,open=str(ROOT/'examples'/(name+'.cine'))))
with tempfile.TemporaryDirectory() as d:
    c=Client(False,Path(d))
    b=Client(False,Path(d))
    open_project(c,'departure')
    info=c.call('inspect',dict(cinema=True))[0]
    assert info['inserts']==[['traveller',154,90],['lantern',244,96],['master',438,78]]
    for name,start,n in info['inserts']:
        open_project(b,name)
        for f in (0,n//2,n-1):
            ref=view(b,f).resize((960,540),Image.Resampling.NEAREST)
            assert ref.tobytes()==view(c,start+f).tobytes()
    open_project(b,'last-train')
    for f in [0,153,340,437,516,719]:
        assert view(b,f).tobytes()==view(c,f).tobytes()
    c.close()
    b.close()
    c=Client(False,Path(d))
    mesh=dict(size=[4,4],triangles=[[[0,1,2],[[0,0],[4,0],[0,4]]]],
              poses=[[0,[[0,0],[4,0],[0,4]],False],[2,[[0,0],[4,0],[0,4]],False]],
              accents=[[],[['rect','ffffff',[0,0,1,1]]]])
    sub=dict(version=3,w=4,h=4,fps=24,frames=3,ambient=[1,1,1],
        layers=[dict(name='eye',mesh=mesh,paint=[['rect','000000',[0,0,4,4]]])])
    cut=dict(name='a',start=1,shot=sub)
    base=dict(version=3,w=8,h=8,fps=24,frames=5,inserts=[cut])
    c.call('edit',dict(cinema=True,create=base))
    assert view(c,2).getpixel((0,0))[0]==0 and view(c,3).getpixel((0,0))[0]==255
    for bad in [[cut,cut],[dict(cut,start=4)],[dict(cut,shot=dict(sub,w=3))],
                [dict(cut,shot=dict(sub,inserts=[cut]))]]:
        assert 'error' in c.wire(dict(cinema=True,base=0,patch=dict(inserts=bad)))
    mesh['accents'].pop()
    assert 'error' in c.wire(dict(cinema=True,base=0,patch=dict(inserts=[cut])))
    c.close()
print('Cut boundaries, held expression paint, scale, duration and validation passed')
