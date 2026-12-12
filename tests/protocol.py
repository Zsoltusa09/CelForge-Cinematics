"""Public-process regression, including the exact revision-7 repair over MCP stdio."""
import base64,io,json,subprocess,tempfile,sys
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
class Client:
    def __init__(self,mcp,d):
        self.mcp=mcp;self.d=d;self.n=0;self.p=subprocess.Popen([ROOT/'target/release/celforge']+(['mcp'] if mcp else []),stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,cwd=d)
    def wire(self,v):
        print(json.dumps(v),file=self.p.stdin,flush=True);return json.loads(self.p.stdout.readline())
    def rpc(self,method,params):
        self.n+=1;return self.wire(dict(id=self.n,jsonrpc='2.0',method=method,params=params))['result']
    def call(self,name,q):
        if not self.mcp:
            r=self.wire(dict(tool=name)|q);assert 'error' not in r,r
            return r,Image.open(self.d/r['path']).copy() if 'path'in r else None
        r=self.rpc('tools/call',dict(name=name,arguments=q));assert not r.get('isError'),r;blocks=r['content']
        assert blocks[0]['type']=='text';im=None
        if len(blocks)>1:
            assert blocks[1]['type']=='image' and blocks[1]['mimeType']=='image/png';im=Image.open(io.BytesIO(base64.b64decode(blocks[1]['data']))).copy()
        return json.loads(blocks[0]['text']),im
    def close(self):self.p.stdin.close();assert self.p.wait()==0
def exercise(mcp,tmp):
    c=Client(mcp,tmp)
    if mcp:
        assert c.rpc('initialize',{})['capabilities']['tools']=={}
        assert [t['name'] for t in c.rpc('tools/list',{})['tools']]==['edit','inspect','view','export']
    c.call('edit',dict(create=dict(id='d1',w=20,h=20,palette=[[0]*4,[246,187,69,255],[54,78,79,255]],colors=dict(brass=1))))
    for rev,ops in enumerate([[['layer','satchel']],[['frame','f3',120]],[['rect',2,3,5,7,2]],[['rect',3,4,3,4,0]],[['line',6,7,15,7,2]],[['rect',13,8,2,2,2]],[['pixel',15,8,2]]]):
        c.call('edit',dict(doc='d1',base=rev,ops=ops))
    q={"doc":"d1","base":7,"key":"satchel-3","target":{"layer":"satchel","frame":"f3"},"ops":[["line",12,14,15,14,"brass"],["pixel",15,15,"brass"]],"observe":{"mode":"crop","rect":[10,12,8,6]}}
    r,im=c.call('edit',q);assert (r['rev'],r['dirty'],r['frames'])==(8,[12,14,4,2],['f3']);assert im.size==(8,6) and im.getpixel((5,3))==(246,187,69,255)
    r2,im2=c.call('edit',q);assert r2['rev']==8 and im2.tobytes()==im.tobytes()
    r,_=c.call('edit',q|dict(base=8,key='noop'));assert r['rev']==8 and not r['changed'] and r['dirty'] is None
    r,im=c.call('view',dict(mode='full',frame='f1'));assert im.getbbox() and im.getpixel((4,5))[3]==0
    assert c.call('view',dict(mode='full',frame='f1',handle=r['handle']))[0]['seen']
    c.call('edit',dict(save='icon.cel'));c.call('export',dict(prefix='icon'));c.close()
    c=Client(mcp,tmp);c.call('edit',dict(open='icon.cel'));assert c.call('edit',q)[0]['rev']==8
    c.close()
    sys.path.insert(0,str(ROOT/'bench'));from check import verify
    verify(tmp/'icon')
if __name__=='__main__':
    for m in [True,False]:
        with tempfile.TemporaryDirectory() as d:exercise(m,Path(d))
    print("CLI and MCP: exact repair, PNG pixels, retry, no-op, suppression, restart, atlas, APNG passed")
