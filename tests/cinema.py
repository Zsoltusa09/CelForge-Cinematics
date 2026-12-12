from protocol import Client,ROOT
from pathlib import Path
import tempfile,json,hashlib
from PIL import Image
with tempfile.TemporaryDirectory() as d:
 d=Path(d)
 for mcp in [False,True]:
  c=Client(mcp,d)
  def call(name,**q):return c.call(name,dict(cinema=True,**q))
  call('edit',open=str(ROOT/'examples/last-train.cine'))
  info,_=call('inspect')
  assert len(info['meshes'])==8
  assert info['frames']==720 and not info['warnings'],info['warnings']
  _,a=call('view',frame=472)
  assert a.tobytes()==Image.open(ROOT/'examples/platform.png').tobytes()
  for mode in ['mesh','albedo','normal','light','physics','depth','beauty']:
   _,crop=call('view',frame=472,rect=[250,225,222,155],**{'pass':mode})
   assert crop.size==(222,155)
   if mode=='beauty':assert crop.tobytes()==a.crop((250,225,472,380)).tobytes()
  call('edit',base=0,patch=dict(lights=[]))
  assert call('view',frame=472)[1].tobytes()!=a.tobytes()
  call('edit',base=1,history='undo')
  assert call('view',frame=472)[1].tobytes()==a.tobytes()
  call('edit',base=2,history='redo')
  call('edit',save=str(d/f'{mcp}.cine'))
  c.close()
 c=Client(False,d)
 call('edit',open=str(d/'True.cine'))
 for req in [dict(base=0,patch=dict(fps=2)),dict(base=3,patch=dict(w=4097)),dict(base=3,patch=dict(layer=dict(name='x',paint=[['line','abc',[]]])))]:
  assert 'error' in c.wire(dict(cinema=True,**req))
 assert call('inspect')[0]['rev']==3
 call('edit',create=dict(version=3,w=4096,h=1,fps=24,frames=2,ambient=[1,1,1],palette=['ff0000'],layers=[dict(name='test',paint=[['rect','@0',[4095,0,1,1]]])]))
 assert call('view')[1].getpixel((4095,0))==(255,0,0,255)
 c.close()
 for e in json.loads((ROOT/'refs/manifest.json').read_text()):
  assert hashlib.sha256((ROOT/'refs'/e['path']).read_bytes()).hexdigest()==e['thumbnail']
print('Cinematic CLI and MCP pixels, passes, deterministic physics, history, bounds and catalog verified')
