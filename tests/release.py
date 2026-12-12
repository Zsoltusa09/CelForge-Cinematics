"""Packaged skill and executable smoke test."""
from pathlib import Path
import tempfile,subprocess,json,tarfile,zipfile,sys
out=Path(sys.argv[1])
with tempfile.TemporaryDirectory() as d:
 d=Path(d)
 with zipfile.ZipFile(out/'celforge-cinematics.zip') as archive:
  assert archive.testzip() is None
  assert all('draw-pixel-art' not in p for p in archive.namelist())
  archive.extractall(d)
 ref=d/'celforge-cinematics/references'
 assert len(json.loads((ref/'refs/manifest.json').read_text()))==39
 for kind in ['Headless','Studio']:
  work=d/kind
  with tarfile.open(out/f'Cinematics-{kind}-linux-x86_64.tar.gz') as archive:archive.extractall(work,filter='data')
  root=work/'Cel.Forge'
  script=(ref/'light.jsonl').read_text()+'{"cinema":true,"save":"test.cinez"}\n{"cinema":true,"open":"test.cinez"}\n{"tool":"view","cinema":true,"frame":10,"path":"copy.png"}\n'
  result=subprocess.check_output([root/'bin/celforge'],input=script,cwd=root,text=True)
  assert 'error' not in result,result
  assert (root/'copy.png').read_bytes()==(root/'portrait-light.png').read_bytes()
print('Both Linux archives and skill example passed, including compressed save/reopen')
