"""Offline estimate of JSONL text only. Never count this as model usage."""
from pathlib import Path
import json,subprocess,tempfile,sys
import tiktoken
from replay import commands

enc=tiktoken.get_encoding('o200k_base')
p=Path('.agents/skills/celforge-cinematics')
d={f.name:len(enc.encode(f.read_text())) for f in p.rglob('*.md')}
for name,exe in [('original',Path(sys.argv[1])),('fused',Path('target/release/celforge')),('compact',Path('target/release/celforge'))]:
    wire=''.join(json.dumps(q,separators=(',',':'))+'\n' for q in commands(name!='original',name=='compact'))
    with tempfile.TemporaryDirectory() as out:
        reply=subprocess.check_output([exe.resolve()],cwd=out,input=wire,text=True)
    assert '"error"' not in reply
    d[name+'_request']=len(enc.encode(wire))
    d[name+'_response']=len(enc.encode(reply))
Path('results/instructions.json').write_text(json.dumps(d,indent=2)+'\n')
print(d)
