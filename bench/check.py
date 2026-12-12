"""Decode and compare Cel.Forge exports with an independent integer compositor."""
import json,sys
from pathlib import Path
from PIL import Image

def render(doc,frame):
    w,h=doc['w'],doc['h']
    out=bytearray(w*h*4)
    for layer in doc['layers']:
        if not layer['visible']:continue
        cel=doc['cels'].get(frame['id']+'/'+layer['id'])
        if not cel:continue
        ox,oy=cel['offset']
        for k,index in enumerate(doc['data'][str(cel['data'])]):
            if not index:continue
            y,x=divmod(k,w)
            x+=ox
            y+=oy
            if not (0<=x<w and 0<=y<h):continue
            start=4*(y*w+x)
            pixel=doc['palette'][index]
            a=(pixel[3]*layer['opacity']+127)//255
            if not a:continue
            b=out[start+3]*(255-a)
            total=a*255+b
            for channel in range(3):
                j=start+channel
                out[j]=(pixel[channel]*a*255+out[j]*b+total//2)//total
            out[start+3]=(total+127)//255
    return bytes(out)

def verify(prefix):
    p=Path(prefix)
    doc=json.loads(p.with_suffix(".cel").read_text())["state"]
    atlas=Image.open(p.with_suffix(".sheet.png")).convert("RGBA")
    meta=json.loads(p.with_suffix(".json").read_text())
    anim=Image.open(p.with_suffix(".apng"))
    still=Image.open(p.with_suffix(".png")).convert("RGBA")
    size=doc['w'],doc['h']
    assert still.size==anim.size==size
    frames=doc['frames']
    seq=list(range(len(frames)))
    if doc['play']=='pingpong':seq+=seq[-2:0:-1]
    assert len(frames)==len(meta['frames']) and anim.n_frames==len(seq)
    assert meta['direction']==doc['play'] and meta['tags']==doc['tags']
    assert anim.info["loop"]==(1 if doc["play"]=="once" else 0)
    for i,index in enumerate(seq):
        f=frames[index]
        expected=render(doc,f)
        if i==0:assert still.tobytes()==expected
        anim.seek(i)
        assert anim.convert("RGBA").tobytes()==expected
        assert anim.info["duration"]==f["ms"] and anim.info['blend']==anim.info['disposal']==0
        m=meta['frames'][index]
        x,y,w,h=m['rect']
        assert min(x,y)>=0 and min(w,h)>0 and x+w<=atlas.width and y+h<=atlas.height
        assert tuple(m['source'])==size
        restored=Image.new("RGBA",size)
        restored.paste(atlas.crop((x,y,x+w,y+h)),tuple(m['offset']))
        assert restored.tobytes()==expected
        assert m['pivot']==f['pivot'] and m['duration']==f['ms'] and m['id']==f['id']
if __name__=="__main__":
    for prefix in sys.argv[1:]:verify(prefix)
