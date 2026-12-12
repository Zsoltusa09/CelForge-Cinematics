"""Decode every APNG exposure against a fresh sequence. Run with path to last-train.apng."""
from PIL import Image
from pathlib import Path
import sys,json,hashlib
p=Path(sys.argv[1]);im=Image.open(p)
assert im.n_frames==288 and im.size==(960,540) and im.info['loop']==1
digests=set()
for k in range(im.n_frames):
 im.seek(k)
 assert abs(im.info['duration']-1000/24)<.01 and im.info['blend']==0 and im.info['disposal']==0
 raw=im.convert('RGBA').tobytes()
 assert raw==Image.open(p.with_suffix('.frames')/f'{k:05}.png').convert('RGBA').tobytes()
 digests.add(hashlib.sha256(raw).digest())
assert len(digests)==288
print(json.dumps(dict(width=960,height=540,frames=288,distinct=len(digests),fps=24,seconds=12,plays=1,matched_png=288)))
