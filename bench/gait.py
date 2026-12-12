"""Measure JSONL wire bytes and wall latency. Pass the previous Cinematics binary."""
import json, statistics, subprocess, sys, tempfile, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
old=Path(sys.argv[1]).resolve()
new=ROOT/'target/release/celforge'
source=ROOT/'tests/fixtures/courier.cel'
palette=json.loads(source.read_text())['state']['palette']
create=dict(create=dict(id='test',w=32,h=32,palette=palette))
bake=dict(doc='test',base=0,compact=True,ops=[['biped','walk',{}],['bake_motion']])
def wire(q):
    return (json.dumps(q,separators=(',',':'))+'\n').encode()
def measure(exe,path):
    cold=[]; warm=[]; views=[]; timings=[]
    for i in range(21):
        t=time.perf_counter_ns()
        subprocess.run([exe],input=wire(dict(tool='inspect',help='animation')),stdout=subprocess.PIPE,check=True)
        cold.append(time.perf_counter_ns()-t)
    with subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE) as p:
        def call(q):
            a=wire(q)
            t=time.perf_counter_ns()
            p.stdin.write(a);p.stdin.flush()
            b=p.stdout.readline()
            dt=time.perf_counter_ns()-t
            assert 'error' not in json.loads(b),b
            return dt,[len(a),len(b)]
        call(dict(open=str(source)))
        for i in range(101):
            dt,size=call(dict(tool='inspect',summary=True))
            warm.append(dt)
            views.append(call(dict(tool='view',mode='sampled',count=9,path=str(path)))[0])
        if exe==new:
            for i in range(51):
                call(create)
                dt,bsize=call(bake)
                timings.append(dt)
        p.stdin.close()
    med=lambda a:round(statistics.median(a)/1000,1)
    result=dict(binary=exe.stat().st_size,cold_us=med(cold),summary_us=med(warm),sampled_us=med(views),summary_bytes=size)
    if timings:result.update(bake_us=med(timings),bake_bytes=bsize)
    return result
with tempfile.TemporaryDirectory() as d:
    print(json.dumps({tag:measure(exe,Path(d)/'strip.png') for tag,exe in [('baseline',old),('upgrade',new)]},indent=2))
