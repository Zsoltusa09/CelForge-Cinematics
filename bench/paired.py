"""Interleaved local CLI trials, including PNG encode, cold process and export."""
import tempfile,hashlib,time,random,subprocess,sys,os,json,statistics,platform
from pathlib import Path
from PIL import Image
from replay import commands

def trial(exe,mode):
    payload=''.join(json.dumps(q,separators=(',',':'))+'\n' for q in commands(mode in ('fused','compact'),mode=='compact')).encode()
    env=os.environ
    with tempfile.TemporaryDirectory() as d:
        start=time.perf_counter_ns()
        out=subprocess.check_output([exe],input=payload,cwd=d,env=env)
        ms=(time.perf_counter_ns()-start)/1e6
        assert b'"error"' not in out
        digest=hashlib.sha256()
        total=0
        for name in ['preview.png','stage.png','stage.sheet.png','stage.apng','stage.json']:
            path=Path(d)/name
            total+=path.stat().st_size
            if name.endswith('.json'):
                digest.update(path.read_bytes())
                continue
            with Image.open(path) as im:
                digest.update(str((im.size,im.n_frames,im.info.get('loop'))).encode())
                for i in range(im.n_frames):
                    im.seek(i)
                    digest.update(str((im.info.get('duration'),im.info.get('blend'),im.info.get('disposal'))).encode())
                    digest.update(im.convert('RGBA').tobytes())
        return dict(mode=mode,ms=ms,requests=payload.count(b'\n'),sent=len(payload),received=len(out),files=total,decoded=digest.hexdigest())

if __name__=='__main__':
    old=Path(sys.argv[1]).resolve()
    new=Path('target/release/celforge').resolve()
    modes=['original','candidate','fused','compact']
    rng=random.Random(71)
    rows=[]
    for j in range(30):
        rng.shuffle(modes)
        for m in modes:
            rows.append(trial(old if m=='original' else new,m)|dict(pair=j))
    assert len({r['decoded'] for r in rows})==1
    Path('results/paired.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in rows))
    summary={}
    for m in modes:
        sample=[r for r in rows if r['mode']==m]
        ms=sorted(r['ms'] for r in sample)
        summary[m]={k:sample[0][k] for k in ('requests','sent','received','files')}
        summary[m].update(median_ms=statistics.median(ms),p95_ms=ms[28])
    summary['system']=platform.system()+' '+platform.machine()
    summary['binaries']=[hashlib.sha256(p.read_bytes()).hexdigest() for p in (old,new)]
    Path('results/paired.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(summary)
