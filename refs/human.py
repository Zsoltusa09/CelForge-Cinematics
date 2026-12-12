"""Reproduce the silent film studies from a cached Wikimedia video with ffmpeg."""
import hashlib, json, subprocess, sys
from pathlib import Path
src=Path(sys.argv[1])
root=Path(__file__).parent
url='https://upload.wikimedia.org/wikipedia/commons/transcoded/9/95/Sherlock_Jr._%281924%29.webm/Sherlock_Jr._%281924%29.webm.240p.vp9.webm'
digest=hashlib.sha256(src.read_bytes()).hexdigest()
starts=[94,104,123,155,175,195,213,233,251,277,284,302,314,324,335,355,374,406,426,445,465,475,504,523,574,633,645,675,733,755,795,845,869,895,935,965]
assert digest=="27fe4a9b23561b81a5e7351656000f4c9af73f8230a9989f565f14e260da8362"
manifest=root/'manifest.json'
entries=[e for e in json.loads(manifest.read_text()) if not e['id'].startswith('gesture-')]
source='https://commons.wikimedia.org/wiki/File:Sherlock_Jr._(1924).webm'
for line in (root/'gestures.txt').read_text().splitlines():
    number,action,view,note=line.split('|')
    i=int(number)-1
    t=starts[i]
    dest=root/f'gesture-{i+1:02}.png'
    subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',str(t),'-i',str(src),'-vf',
                    r'select=not(mod(n\,8)),scale=160:120,tile=6x1','-frames:v','1',str(dest)],check=True)
    entries.append(dict(id=dest.stem,path=dest.name,title=f'Sherlock Jr. (1924), {t}s',
        author='Buster Keaton (director)',source=source,url=url,license='Public domain',evidence=source,
        retrieved='2026-12-12',sha256=digest,thumbnail=hashlib.sha256(dest.read_bytes()).hexdigest(),
        crop=[0,0,320,240],start_seconds=t,order=list(range(0,48,8)),durations_ms=[1001/3]*6,
        duration_source='Every eighth decoded frame at 24000/1001 fps. Playback, not original camera cadence.',
        subject='human',action=action,view=view,lighting='monochrome',material='cloth',
        tags=['human',action,view,'acting','motion'],scale=960,note=note))
manifest.write_text(json.dumps(entries,indent=2,ensure_ascii=False)+'\n')
