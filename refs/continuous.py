"""Rebuild one-second acting studies from the verified Sherlock Jr. transcode."""
from pathlib import Path
import hashlib,json,subprocess,sys
root=Path(__file__).parent
manifest=root/'manifest.json'
entries=[r for r in json.loads(manifest.read_text()) if not r['id'].startswith('study-')]
original=next(r for r in entries if r['id']=='gesture-01')
movie=Path(sys.argv[1])
if hashlib.sha256(movie.read_bytes()).hexdigest()!=original['sha256']:
    raise ValueError('Expected the same Wikimedia transcode as human.py')
for line in (root/'continuous.txt').read_text().splitlines():
    sec,action,view,note=line.split('|')
    key='study-'+sec
    dest=root/(key+'.png')
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',sec,'-i',str(movie),
        '-vf','scale=160:120,tile=6x4','-frames:v','1',str(dest)],check=True)
    entries.append(dict(original,id=key,path=dest.name,start_seconds=float(sec),
        title=f'Sherlock Jr. • {action} at {sec}s',order=list(range(24)),
        durations_ms=[1001/24]*24,duration_source='Consecutive decoded frames at 24000/1001 fps. Transfer cadence only.',
        thumbnail=hashlib.sha256(dest.read_bytes()).hexdigest(),action=action,view=view,
        tags=['human','continuous',action,view,'motion'],note=note))
manifest.write_text(json.dumps(entries,indent=2,ensure_ascii=False)+'\n')
