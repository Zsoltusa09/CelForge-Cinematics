"""One continuous mesh, two strides under the station lights. Run in a fresh directory."""
from gait import Client,Path,sys,strip,frames,json
def boardwalk(out):
    out.mkdir(exist_ok=True,parents=True)
    verts=[]; tris=[]; paint=[]
    def pair(name,y,width,dx=0):
        i=len(verts)
        verts.extend([[name,[dx-width,y]],[name,[dx+width,y]]])
        return i
    def band(i,j,col,shade):
        # All strips share full vertex edges. Atlas columns carry shadows and rim light.
        x=len(tris)*4
        paint.extend([['rect',col,[x,0,8,12]],['rect',shade,[x,0,3,12]],['rect',shade,[x,11,8,1]]])
        tris.extend([[[i,i+1,j],[[x,0],[x+8,0],[x,12]]],[[j,i+1,j+1],[[x,12],[x+8,0],[x+8,12]]]])
        return x
    top=pair('chest',0,1.35); hips=pair('pelvis',0,1.85)
    def arm(far):
        prefix='far_' if far else ''
        e=pair(prefix+'elbow',0,.76)
        wrist=pair(prefix+'hand',-.35,.55)
        band(top,e,'386661' if far else '569782','203947')
        band(e,wrist,'325661' if far else '468878','243247')
        band(wrist,pair(prefix+'hand',.65,.53),'f6b780','a25947')
    arm(True)
    for side in ['far_','']:
        k=pair(side+'knee',0,.84)
        a=pair(side+'sole',-1,.68)
        band(hips,k,'353953' if side else '51556b','222438')
        band(k,a,'303347' if side else '43485f','1e2235')
        x=band(a,pair(side+'sole',0,1.48,.65),'804439','251f32')
        paint.append(['rect','e69a5e',[x+5,5,3,3]])
    x=band(top,hips,'388077','214155')
    paint.extend([['line','ffbd61',[x+7,0,x+1,11]],['line','9ae2b6',[x+6,0,x+7,6]]])
    chin=pair('head',1.45,1.27,.4)
    band(top,chin,'bf694f','291f35')
    crown=pair('head',-2,1.8,.4)
    x=band(crown,chin,'e69267','683642')
    paint.extend([['rect','382539',[x,0,8,5]],['rect','312235',[x+5,6,1,2]],['rect','ffd68c',[x+6,8,2,1]]])
    brim=pair('head',-1.15,2.4,.65)
    band(crown,brim,'519684','25565b')
    band(brim,pair('head',-.85,2.6,.85),'203343','193144')
    bag=pair('bag',-1,1.75)
    band(top,bag,'83432c','502538')
    paint[-3:]=[['rect','d08649',[(len(tris)-2)*4+3,0,2,12]]]
    x=band(bag,pair('bag',1.45,1.75),'ffaf39','ae5837')
    paint.extend([['rect','ffda63',[x+1,1,7,5]],['rect','fff5ad',[x+4,5,2,3]]])
    arm(False)
    mesh=dict(size=[256,16],triangles=tris,poses=[[0,[[0,0]]*len(verts),False]])
    stage=[['rect','202c49',[0,0,208,128]],['rect','485879',[0,27,208,56]],['rect','171c32',[0,84,208,44]]]
    for x in range(0,208,32):
        stage.extend([['rect','2e3e5a',[x,28,30,51]],['rect','19273e',[x,44,28,33]],['rect','667284',[x,29,30,2]],['rect','e09a65',[x+4,48,8,14]],['rect','814659',[x+14,48,9,14]],['rect','414e65',[x,94,30,4]]])
    for y,c in [(14,'080e1f'),(17,'5d5969'),(77,'687586'),(85,'fe9d65'),(98,'788698'),(108,'765358'),(111,'323449')]:
        stage.append(['rect',c,[0,y,208,2]])
    for x in (13,174):
        stage.extend([['rect','131b31',[x,0,15,101]],['rect','544256',[x+10,1,3,99]],['rect','f8b872',[x-4,17,23,5]],['rect','fff7be',[x,18,16,2]]])
    shot=dict(version=3,w=208,h=128,frames=80,fps=50,ambient=[.58,.65,.82],layers=[dict(name='station',z=.2,paint=stage),dict(name='walker',z=.8,mesh=mesh,paint=paint)],
        lights=[dict(kind='point',keys=[[0,159,36]],height=66,radius=153,rgb=[1.55,.88,.36])])
    gait=dict(layer='walker',action='walk',origin=[40,108],travel=True,orient=dict(hand="elbow",far_hand="far_elbow",elbow="chest",far_elbow="chest"),scale=4,vertices=verts,options=dict(chest=[0,-7],head=[0,-2.15],bag=[-2.12,-.15],lean=.6,bounce=.55))
    c=Client(True,out)
    def call(tool,**q):return c.call(tool,dict(cinema=True,**q))
    call('edit',create=shot)
    call('edit',base=0,patch=dict(gait=gait))
    call('edit',base=1,history='undo')
    assert call('inspect')[0]['meshes'][0]['poses']==1
    call('edit',base=2,history='redo')
    call('edit',save='boardwalk.cine')
    call('edit',open='boardwalk.cine')
    assert call('inspect')[0]['meshes'][0]['poses']==80
    call('view',frame=22,**{'pass':'mesh'})[1].save(out/'wire.png')
    call('export',path='boardwalk.apng')
    c.close()
    seq=frames(out/'boardwalk.apng')
    assert len(seq)==80 and all(t==20 for _,t in seq)
    strip(seq[::16],out/'stage.png',1)
if __name__=='__main__':boardwalk(Path(sys.argv[1]).resolve())
