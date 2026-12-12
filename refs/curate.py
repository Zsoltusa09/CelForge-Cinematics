"""Rebuild thumbnails from the original public-domain downloads. Pass the cache directory."""
import json,sys,hashlib
from pathlib import Path
from PIL import Image,ImageSequence
from urllib.request import urlretrieve
root=Path(__file__).parent
cache=Path(sys.argv[1]);cache.mkdir(parents=True,exist_ok=True)
def get(url,name):
 p=cache/name
 if not p.exists():urlretrieve(url,p)
 return p
entries=[]
def record(id,title,author,page,url,raw,im,tags,note,timing):
 path=id+'.png';im.save(root/path)
 with Image.open(raw) as source:w,h=source.size
 subject,action,view,lighting,material=tags.split()
 entries.append(dict(id=id,path=path,title=title,author=author,source=page,url=url,license='Public domain',evidence=page if timing else 'https://www.metmuseum.org/about-the-met/policies-and-documents/open-access',retrieved='2026-12-12',sha256=hashlib.sha256(raw.read_bytes()).hexdigest(),thumbnail=hashlib.sha256((root/path).read_bytes()).hexdigest(),crop=[0,0,w,h],order=list(range(len(timing) or 1)),durations_ms=timing,duration_source='GIF playback metadata, not camera capture timing' if timing else 'still',subject=subject,action=action,view=view,lighting=lighting,material=material,tags=tags.split(),scale=im.width,note=note))
for line in (root/'studies.txt').read_text().splitlines():
 n,tags,note=line.split('|')
 data=json.loads(get('https://collectionapi.metmuseum.org/public/collection/v1/objects/'+n,n+'.json').read_text())
 assert data['isPublicDomain'] and str(data['objectID'])==n
 url=data['primaryImageSmall'];raw=get(url,n+'.jpg')
 im=Image.open(raw).convert('RGB');im.thumbnail((384,384),Image.Resampling.LANCZOS)
 record('met-'+n,data['title'],data['artistDisplayName'],data['objectURL'],url,raw,im,tags,note,[])
for i,(member,action,note) in enumerate([
('2/24/Muybridge_Buffalo_galloping.gif','gallop','The shoulder hump stays high as legs gather beneath it. Track the heavy shoulder first. Avoid giving the head the same bounce as the feet.'),
('6/62/Muybridge_horse_jumping_animated.gif','jump','The front legs tuck before the hind legs leave the ground. Stage the rider leaning into the rise, then extend the forelegs before contact. Avoid a rigid rider.'),
('d/dd/Muybridge_race_horse_animated.gif','sprint','The low rider holds the line of the neck as the legs alternate between a knot and a stretched diagonal. Separate the hands from the mane to prevent flicker.'),
('0/07/The_Horse_in_Motion-anim.gif','stride','The upright torso remains readable above the dark horse while the knees fold. Compare gathered and extended silhouettes before adding tack. Avoid sliding planted hooves.')]):
 url='https://upload.wikimedia.org/wikipedia/commons/'+member
 name=member.split('/')[-1];raw=get(url,name);gif=Image.open(raw);timing=[]
 thumb=Image.new('RGB',(8*128,100*((gif.n_frames+7)//8)))
 for j,im in enumerate(ImageSequence.Iterator(gif)):
  timing.append(im.info.get('duration'));a=im.convert('RGB');a.thumbnail((128,100));thumb.paste(a,(j%8*128,j//8*100))
 record('motion-'+str(i+1),name,'Eadweard Muybridge','https://commons.wikimedia.org/wiki/File:'+name,url,raw,thumb,'animal '+action+' side daylight anatomy',note,timing)
(root/'manifest.json').write_text(json.dumps(entries+[e for e in json.loads((root/'manifest.json').read_text()) if e['id'].startswith(('gesture-','study-'))],indent=2,ensure_ascii=False)+'\n')
