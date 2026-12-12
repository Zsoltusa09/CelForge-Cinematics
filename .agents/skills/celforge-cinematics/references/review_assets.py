"""Generate named review crops using CelForge. Check human/agent review records against rendered evidence."""
import argparse, json, hashlib, subprocess, re
from pathlib import Path
from tempfile import TemporaryDirectory

def review(args):
    plan=json.loads(args.plan.read_text())
    out=args.out.resolve()
    out.mkdir(parents=True,exist_ok=True)
    records=out/'ledger.json'
    previous=json.loads(records.read_text()) if records.exists() else {}
    ledger={}
    pending=[]
    with subprocess.Popen([args.cli],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as cli:
        def send(**q):
            print(json.dumps(dict(cinema=True,**q)),file=cli.stdin,flush=True)
            data=json.loads(cli.stdout.readline())
            if 'error' in data: raise ValueError(data['error'])
            return data
        send(open=str(args.shot.resolve()))
        meta=send(tool='inspect')
        if not plan:raise ValueError('empty inventory')
        for asset,spec in plan.items():
            if not re.fullmatch('[a-z0-9][a-z0-9_-]*',asset):raise ValueError('invalid asset ID')
            frames=spec['frames']
            if not isinstance(frames,list) or not frames or any(type(f)!=int or not 0<=f<meta['frames'] for f in frames):raise ValueError('bad frames for '+asset)
            if len(set(frames))!=len(frames):raise ValueError('duplicate frames for '+asset)
            rect=spec.get('rect')
            if not isinstance(rect,list) or len(rect)!=4 or any(type(n)!=int for n in rect) or min(rect[:2])<0 or min(rect[2:])<1:
                raise ValueError('bad rectangle for '+asset)
            if spec.get('actor') and meta['frames']>1 and len(set(frames))<min(3,meta['frames']):
                raise ValueError('actor needs rest, action and settle views')
            if not spec.get('focus','').strip():raise ValueError('missing review question')
            for frame in frames:
                path=out/f'{asset}-{frame:05}.png'
                with TemporaryDirectory(dir=out) as tmp:
                    image=Path(tmp)/'frame.png'
                    send(tool='view',frame=frame,rect=spec['rect'],path=str(image))
                    digest=hashlib.sha256(image.read_bytes()).hexdigest()
                    image.replace(path)
                row=previous.get(path.name,{})
                if row.get('sha256')!=digest or row.get('focus')!=spec['focus']:
                    row=dict(sha256=digest,focus=spec['focus'],observation='',decision='',verified=False)
                ledger[path.name]=row
                if row.get('verified') is not True or not all(row.get(k,'').strip() for k in ('observation','decision')):
                    pending.append(path.name)
        cli.stdin.close()
    if cli.returncode:raise RuntimeError('CelForge exited unsuccessfully')
    tmp=records.with_suffix('.writing')
    tmp.write_text(json.dumps(ledger,indent=2,ensure_ascii=False)+'\n')
    tmp.replace(records)
    print(json.dumps(dict(pending=pending,warnings=meta['warnings'])))
    if args.check and pending:raise SystemExit(1)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('shot',type=Path)
    p.add_argument('plan',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('--cli',default='celforge')
    p.add_argument('--check',action='store_true')
    review(p.parse_args())
