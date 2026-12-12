"""Schedule, run and score paired external agent trials. No network access by default."""
import argparse,hashlib,json,random,subprocess,time,statistics,shutil
from pathlib import Path
from check import verify

ROOT=Path(__file__).resolve().parents[1]
spec=ROOT/'bench/production.json'
assert hashlib.sha256(spec.read_bytes()).hexdigest()==(ROOT/'results/frozen.txt').read_text().split()[0]
contract=json.loads(spec.read_text())
def schedule():
    for seed in contract['seeds']:
        rng=random.Random(seed)
        for i,brief in enumerate(contract['briefs'],1):
            order=['baseline','revised','candidate']
            rng.shuffle(order)
            for variant in order:
                yield dict(id=f'{seed}-{i:02}-{variant}',seed=seed,task=i,variant=variant,brief=brief)

def run(args):
    out=args.out.resolve()
    out.mkdir(parents=True,exist_ok=True)
    records=out/'runs.jsonl'
    for job in schedule():
        d=out/job['id']
        d.mkdir()
        root=({'baseline':args.old,'revised':args.revised,'candidate':args.new}[job['variant']]).resolve()
        request=dict(job,tool_root=str(root),output=str(d),model=args.model,contract=contract)
        skill='celforge-cinematics' if job['variant']=='candidate' else 'draw-pixel-art'
        request['skill']=str(root/'.agents/skills'/skill/'SKILL.md')
        row=dict(job,model=args.model,valid=False,usage=None,start=time.time())
        start=time.monotonic()
        try:
            proc=subprocess.run([args.driver.resolve()],cwd=d,text=True,input=json.dumps(request),capture_output=True,timeout=contract['seconds'])
            row['seconds']=time.monotonic()-start
            if proc.returncode:raise RuntimeError('driver error')
            report=json.loads(proc.stdout)
            usage={key:report[key] for key in ('input','output','cached','reasoning','repairs','turns','tools','views')}
            if not all(type(v)==int and v>=0 for v in usage.values()):raise ValueError('bad usage')
            row['usage']=usage
            assert usage['input']+usage['output']<=contract['tokens'] and usage['turns']<=contract['turns']
            projects=sorted(d.glob('*.cel'))+sorted(d.glob('*.cine'))
            assert projects
            for p in projects:
                prefix=p.with_suffix('')
                from PIL import Image
                if p.suffix=='.cine':
                    shot=json.loads(p.read_text())
                    assert shot['version']==3
                    with Image.open(prefix.with_suffix('.apng')) as im:
                        assert im.n_frames==shot['frames'] and im.size==(shot['w'],shot['h'])
                        assert Image.open(prefix.with_suffix('.png')).size==im.size
                        for f in range(im.n_frames):
                            im.seek(f)
                            im.load()
                            if im.n_frames>1:assert abs(im.info['duration']-1000/shot['fps'])<.1
                else:
                    doc=json.loads(p.read_text())['state']
                    with Image.open(prefix.with_suffix('.apng')) as im:
                        assert im.n_frames==len(doc['frames']) and im.size==(doc['w'],doc['h'])
                        assert Image.open(prefix.with_suffix('.png')).size==im.size
                        for f,frame in enumerate(doc['frames']):
                            im.seek(f)
                            im.load()
                            if im.n_frames>1:assert abs(im.info['duration']-frame['ms'])<.1
                assert prefix.with_suffix('.png').is_file()
            row['valid']=True
        except Exception as exc:
            row['failure']=type(exc).__name__
        row.setdefault('seconds',time.monotonic()-start)
        with records.open('a') as f:f.write(json.dumps(row)+'\n')

def blind(out):
    rows=[json.loads(line) for line in (out/'runs.jsonl').read_text().splitlines()]
    random.SystemRandom().shuffle(rows)
    table={}
    target=out/'blind'
    target.mkdir()
    for i,r in enumerate(rows):
        if not r['valid']:continue
        code=f'case{i:03}'
        case=target/code
        case.mkdir()
        table[code]=r['id']
        (case/'brief.txt').write_text(r['brief'])
        for j,p in enumerate(sorted((out/r['id']).glob('*.apng'))):
            shutil.copyfile(p,case/f'{j:03}.apng')
    (out/'private-map.json').write_text(json.dumps(table))

def grade(out):
    mapping=json.loads((out/'private-map.json').read_text())
    scores=json.loads((out/'reviews.json').read_text())
    def evaluate(review):
        dims=contract['score']
        used={k:review[k] for k in dims if review[k] is not None}
        assert used and all(type(v)==int and 0<=v<=dims[k] for k,v in used.items())
        return review['critical']==False and sum(used.values())>=.9*sum(dims[k] for k in used)
    passes=set()
    for code,identity in mapping.items():
        sheets=scores[code]
        a,b=map(evaluate,sheets[:2])
        if (a if a==b else evaluate(sheets[2])):passes.add(identity)
    rows=[json.loads(line) for line in (out/'runs.jsonl').read_text().splitlines()]
    assert len(rows)==135 and {r['id'] for r in rows}=={j['id'] for j in schedule()}
    assert len({r['model'] for r in rows})==1
    result={}
    for name in ['baseline','revised','candidate']:
        group=[r for r in rows if r['variant']==name]
        def ok(r):return r['valid'] and r['id'] in passes
        result[name]=dict(success=sum(map(ok,group)),attempts=len(group),
            seconds=sum(r['seconds'] if ok(r) else contract['seconds'] for r in group),
            actual_seconds=sum(r['seconds'] for r in group),
            tokens=sum(r['usage']['input']+r['usage']['output'] for r in group) if all(r['usage'] for r in group) else None)
    a,_,b=result.values()
    result['speedup']=a['seconds']/b['seconds'] if b['seconds'] else None
    result['token_ratio']=b['tokens']/a['tokens'] if a['tokens'] and b['tokens'] is not None else None
    print(json.dumps(result,indent=2))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices=['schedule','run','blind','grade'])
    parser.add_argument('--out',type=Path,default=Path('trials'))
    for key in ('driver','old','revised','new'):parser.add_argument('--'+key,type=Path)
    parser.add_argument('--model')
    args=parser.parse_args()
    if args.action=='schedule':
        for job in schedule():print(json.dumps(job))
    elif args.action=='run':
        if not all([args.old,args.revised,args.new,args.driver,args.model]):parser.error('run needs --old --revised --new --driver --model')
        run(args)
    elif args.action=='blind':blind(args.out)
    else:grade(args.out)
