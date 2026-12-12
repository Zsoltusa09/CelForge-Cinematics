"""Measure local open + warm render to PNG, excluding model and review time."""
import json,subprocess,tempfile,time,statistics
from pathlib import Path
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as d:
 p=subprocess.Popen([root/'target/release/celforge'],cwd=d,text=True,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
 def send(q):
  t=time.perf_counter()
  print(json.dumps(dict(cinema=True,**q)),file=p.stdin,flush=True)
  r=json.loads(p.stdout.readline())
  assert 'error' not in r,r
  return round((time.perf_counter()-t)*1000,3)
 a=send(dict(open=str(root/'examples/last-train.cine')))
 frames=list(range(0,288,12));ms=[send(dict(tool='view',frame=f)) for f in frames]
 p.stdin.close();assert p.wait()==0
 print(json.dumps(dict(open_after_spawn_ms=a,frames=frames,warm_view_ms=ms,median_ms=statistics.median(ms),peak_ms=max(ms))))
