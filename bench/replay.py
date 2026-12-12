"""Fresh CLI per run, same operations and final export, with or without target switching."""
import json,subprocess,sys,tempfile,statistics,time
from pathlib import Path
from hashlib import sha256
from random import Random

def commands(fused,compact=False):
    yield dict(create=dict(id='stage',w=96,h=96,palette=[[0]*4,[30,60,90,255],[240,120,40,255]]))
    init=[['rect',0,0,96,96,1],['layer','spark']]+[['duplicate',f'f{i}','f1'] for i in range(2,25)]
    poses=[[['ellipse',i*3,40+(i-10)**2//6,6,6,2]] for i in range(1,25)]
    if fused:
        for i,ops in enumerate(poses,1):
            init.extend([['at',f'f{i}','spark'],*ops])
    yield dict(doc='stage',base=0,ops=init) | ({'compact':True} if compact else {})
    if not fused:
        for i,ops in enumerate(poses,1):
            yield dict(doc='stage',base=i,target=dict(frame=f'f{i}',layer='spark'),ops=ops)
    yield dict(tool='view',mode='sheet')
    yield dict(tool='export',prefix='stage')

if __name__=='__main__':
    exe=Path(sys.argv[1]).resolve()
    mode=sys.argv[2]
    payload=''.join(json.dumps(q,separators=(',',':'))+'\n' for q in commands(mode in ('fused','compact'),mode=='compact')).encode()
    logs=[]
    with tempfile.TemporaryDirectory() as d:
        for i in range(30):
            start=time.perf_counter_ns()
            reply=subprocess.check_output([exe],cwd=d,input=payload)
            ms=(time.perf_counter_ns()-start)/1e6
            assert b'"error"' not in reply,reply[-400:]
            digest=sha256(b''.join((Path(d)/p).read_bytes() for p in ['preview.png','stage.apng','stage.sheet.png','stage.json'])).hexdigest()
            logs.append(dict(ms=ms,requests=payload.count(b'\n'),sent=len(payload),received=len(reply),sha256=digest))
    print(mode,statistics.median(r['ms'] for r in logs),logs[0])
    Path('results/'+mode+'.jsonl').write_text(''.join(json.dumps(l)+'\n' for l in logs))
