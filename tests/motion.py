"""Regression cases for authored tracks and time-based weather. Run from repository root."""
import json,sys,math
from pathlib import Path
from protocol import Client,ROOT
from tempfile import TemporaryDirectory
sys.path.insert(0,str(ROOT/'.agents/skills/celforge-cinematics/references'))
from review_motion import diagnose

p=dict(torso=[0,0],foot=[0,100],shoulder=[0,0],elbow=[0,44],wrist=[0,88],tip=[0,92],opening=0)
q=dict(p,wrist=[0,50],foot=[2,100],contact=[7,93],opening=1)
assert {item[1] for item in diagnose([p,q])}=={'apparent limb length','hand shape jump','foot drift','grip separated','wrist jump'}
assert not diagnose([p,dict(p,foot=[2,100],planted=False)])
# A rigid arm can still flip the elbow while every bone keeps its length.
flip=dict(p,elbow=[-12,42],wrist=[0,84])
assert 'check elbow reversal' in {x[1] for x in diagnose([flip,dict(flip,elbow=[12,42]),flip])}
assert 'check projected wrist angle' in {x[1] for x in diagnose([p,dict(p,tip=[12,88])])}
assert not diagnose([p,dict(p,elbow=[0,40],wrist=[0,84],upper_depth=math.sqrt(336))])
fixed=dict(p,profile='right',head=[0,-40])
assert [1,'profile changed'] in diagnose([fixed,dict(fixed,profile='front')])
assert [1,'profile slipped'] in diagnose([fixed,dict(fixed,head=[2,-40])])
assert [12,'check isolated arm movement'] in diagnose([p]*12+[dict(p,wrist=[42,88])])
tracks=json.loads((ROOT/'examples/last-train.motion.json').read_text())
scene=json.loads((ROOT/'examples/last-train.cine').read_text())
meshes={l['name']:l for l in scene['layers'] if 'mesh' in l}
assert len(meshes)==8 and not scene['chains'] and not scene.get('limbs')
assert len(tracks)==3
for name in tracks:
    layer=meshes[name]
    assert not layer['keys'] and not layer['range']
    assert [l['name'] for l in scene['layers'] if l['name'].startswith(name)]==[name]
    m=layer['mesh']
    # Across all poses, neck and crown share the same displacement.
    first=m['poses'][0][1]
    for f,vertices,blink in m['poses']:
        for k in range(14):
            assert math.dist([v-a for v,a in zip(vertices[k],first[k])],
                             [v-a for v,a in zip(vertices[0],first[0])])<.02
    assert any(p[2] for p in m['poses'])
assert tracks['traveller'][180]['torso'][0]-tracks['traveller'][0]['torso'][0]>200
assert tracks['lantern bearer'][0]['wrist'][1]-tracks['lantern bearer'][400]['wrist'][1]>50
assert tracks['station master'][590]['tip'][0]<-110
assert all(abs(row['torso'][0])<=5 and row['tip'][1]>-178 for row in tracks['station master'])
for actor,rows in tracks.items():
    assert all(r["profile"]==("left" if actor=="station master" else "right") for r in rows)
    assert len(rows)==720 and not diagnose(rows),actor
with TemporaryDirectory() as d:
    c=Client(False,Path(d))
    def shot(fps):
        c.call('edit',dict(cinema=True,create=dict(version=3,w=96,h=64,frames=121,fps=fps,rain=40,water=34,
            ambient=[1,1,1],layers=[dict(name='stripe',paint=[['rect','55ff33',[30,0,9,33]]])])))
        return [c.call('view',dict(cinema=True,frame=f))[1].tobytes() for f in [0,fps//2,fps]]
    a,b=shot(24),shot(60)
    assert a==b and a[0]!=a[-1]
    c.close()
print('Motion defects, three single-mesh performances and equal-time weather verified')

# Each exposure costs less than the raster limit. Overlapping the same
# heavy layers must still fail validation at the inclusive boundary.
with TemporaryDirectory() as d:
    c=Client(False,Path(d))
    heavy=[['rect','55ff33',[0,0,4096,4096]]]*48
    layers=[dict(name=str(i),paint=heavy,range=[i,i]) for i in [0,1]]
    c.call('edit',dict(cinema=True,create=dict(version=3,w=8,h=8,frames=2,fps=24,layers=layers)))
    layers[0]['range']=[0,1]
    result=c.wire(dict(cinema=True,base=0,patch=dict(layers=layers)))
    assert 'paint budget' in str(result),result
    c.close()
print('Inclusive paint limits verified')

# One body timeline. The shared diagonal must not leave unpainted cracks.
with TemporaryDirectory() as d:
    c=Client(False,Path(d))
    points=[[2,2],[10,2],[2,10],[10,10]]
    faces=[[[0,1,2],[[0,0],[8,0],[0,8]]],[[2,1,3],[[0,8],[8,0],[8,8]]]]
    mesh=dict(size=[8,8],triangles=faces,poses=[[0,points,False],[2,[[x+4,y] for x,y in points],True]],
              eyelids=[['rect','000000',[0,0,8,1]]])
    person=dict(name='actor',paint=[['rect','ff0000',[0,0,8,8]]],mesh=mesh)
    c.call('edit',dict(cinema=True,create=dict(version=3,w=16,h=16,frames=3,fps=24,layers=[person])))
    for frame in range(3):
        pixels=c.call('view',dict(cinema=True,frame=frame,**{'pass':'albedo'}))[1]
        assert pixels.getbbox()==(2+2*frame,2,10+2*frame,10)
        assert pixels.getchannel('A').histogram()[255]==64
        assert pixels.getpixel((2+2*frame,2))[0]==(0 if frame==2 else 255)
    disconnected=dict(mesh,triangles=faces+[[[4,5,6],faces[0][1]]],poses=[[0,points+points[:3],False]])
    for bad in [dict(person,mesh=disconnected),dict(person,keys=[[0,0,0]]),
                dict(person,mesh=dict(mesh,poses=[[1,points,False]])),
                dict(person,mesh=dict(mesh,poses=[[0,points[:-1],False]]))]:
        assert 'error' in c.wire(dict(cinema=True,base=0,patch=dict(layer=bad)))
    c.close()
print('Mesh connectivity, interpolation, blink timing and shared edges verified')
