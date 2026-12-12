"""After Hours. A standalone CelForge Cinematics shot generator."""
from pathlib import Path
import math,random,subprocess,json,sys
from math import sin,cos,pi,hypot
rng=random.Random(479)
R=rng.randint
W,H,F,N=768,432,30,216
s=dict(version=3,w=W,h=H,frames=N,fps=F,ambient=[.46,.56,.81],fog=[.005,.014,.028],rain=2350,water=362,
 surfaces=[[0,0,.8,0,1.9],[-.64,-.25,.42,.04,0],[.65,-.3,.5,.04,0],[0,-.7,.3,.11,0],[0,0,1,0,.55]],
 layers=[],lights=[],camera=[[0,-5,0],[90,0,0],[170,1,0],[215,3,0]])
def layer(name,z,keys=None,show=None):
 global a
 a=[];s['layers'].append(dict(name=name,z=z,paint=a,keys=keys or [],range=show))
def put(kind,c,p,m=0):a.append([kind,c,[round(i) for i in p],m])
def b(c,x,y,w,h,m=0):put('rect',c,[x,y,w,h],m)
def o(c,x,y,w,h,m=0):put('oval',c,[x,y,w,h],m)
def l(c,x,y,u,v,m=0):put('line',c,[x,y,u,v],m)
def p(c,*ps,m=0):put('poly',c,ps,m)
def glow(x,y,r,rgb,keys=None):
 s['lights'].append(dict(kind='area',keys=keys or [[0,x,y]],height=r*.4,radius=r,rgb=rgb))
def mix(c,d,f):return ''.join('%02x'%round(int(c[i:i+2],16)*(1-f)+int(d[i:i+2],16)*f) for i in (0,2,4))
def grad(c,d,x,y,w,h,n=2):
 for j in range(0,h,n):b(mix(c,d,j/h),x,y+j,w,n)
layer('Midnight • river district',.04)
grad('101227','4d8495',-10,0,790,285)
for i in range(42):
 x=R(68,670);y=R(-40,188);w=R(16,54)
 b('1b3148',x,y,w,278-y);b('15283a',x,y,4,270-y)
 for v in range(y+5,248,9):
  for u in range(x+4,x+w-3,6):
   if R(0,3)==0:b(rng.choice(['799898','567581','c99663','284c5b']),u,v,3,4)
for x,y,w in [(206,21,65),(509,53,60),(407,100,29),(331,64,39)]:
 layer('Tower '+str(x),.15)
 b('101e31',x,y,w,260);b('0a1422',x,y,8,260)
 b('152134',x+6,y-8,w-13,8);b('111c2c',x+12,y-32,2,32);b('fc5445',x+12,y-32,2,2,1)
 for v in range(y+4,254,12):
  b('304058',x+9,v,w-10,1)
  for u in range(x+10,x+w-4,7):
   b(rng.choice(['132235','152034','233558','57777d','d49863']),u,v+2,4,6)
layer('Distant cross street',.24)
for x in range(120,694,55):
 y=R(153,195)
 b('162137',x,y,54,129)
 for j in range(3):
  b('586075',x-1,y+j*26,56,1)
  for u in range(x+3,x+51,12):
   b('0c1827',u,y+j*26+4,9,16)
   if R(0,2):b(rng.choice(['977859','524347','264357']),u+1,y+j*26+5,6,9)
 b('071622',x,235,54,34)
 for k in range(4):b('a87145',x+13*k,244,10,19,5)
 b('4b4d60',x,232,54,3)
for j in range(2):
 for x in range(-10,783,3):
  y=18+j*16+40*(1-((x-350)/430)**2)
  l('0a1423',x,y,x+3,y-(x-350)*.0015)
  if j==0 and x%42==11:b('111729',x,y,2,6);o('ffbb68',x-1,y+5,4,5,1)
layer('Wet asphalt',.31)
grad('192336','0d1323',-12,263,800,171)
for i in range(1000):
 x=R(-12,780);y=R(266,430)
 l(rng.choice(['24374d','44506a','0e1725','1f3146']),x,y,x+R(1,19),y)
for x,c in [(88,'ff7b32'),(195,'ff4734'),(319,'00b7c8'),(385,'ffbe76'),(514,'537cea'),(600,'06bbcf'),(705,'ff8c43')]:
 for i in range(195):
  u=x+round(rng.gauss(0,14));y=R(269,432)
  b(mix('111a31',c,rng.uniform(.09,.87)),u,y,R(1,21),1,5)
for side in [-1,1]:
 layer('Arcade '+str(side),.42)
 def rect(c,x,y,w,h,m=0):b(c,x if side==1 else W-x-w,y,w,h,m)
 rect('080e1a',-12,-2,159,273);rect('272131',1,0,128,255)
 for y in range(0,174,7):
  for x in range(0,130,19):rect(rng.choice(['171425','271d29','201927']),x+(y%2)*8,y,17,6)
 for x in [9,74]:
  for y in [-26,68]:
   rect('080e1b',x,y,42,76)
   rect('af6937',x+5,y+4,32,63,5)
   for u in range(6,38,5):rect('54302c',x+u,y+R(7,26),4,44)
   for u in [4,20,36]:rect('0c1123',x+u,y,3,71)
   for v in [22,44,66]:rect('121423',x,y+v,41,3)
   rect('453342',x-3,y+72,48,3)
 rect('080f1c',-12,151,181,125)
 for x in range(0,151,32):
  rect('ba7147',x,177,28,72,5);rect('f7b258',x,178,28,17,1)
  for k in range(17):rect('593434',x+R(0,25),R(207,239),3,10)
 for v in [196,221,245,251]:rect('2b1721',0,v,156,3)
 rect('0d1220',-9,140,183,32);rect('c57544',-9,142,183,2,1)
 for x in range(0,171,13):
  rect('332029',x,145,7,23);rect('ffbd65',x,166,4,3,1)
 rect('4d3540',-9,173,172,3)
 for u in [10,123,155]:
  for dx,c,w in [(0,'0b1019',14),(1,'443035',2),(11,'886042',2)]:rect(c,u+dx,166,w,108)
  rect('131420',u-4,254,22,21)
# Glowing enamel blades, individually drawn letters
letters={'H':'101101111101101','O':'111101101101111','T':'111010010010010','E':'111100110100111','L':'100100100100111','B':'110101110101110','A':'010101111101101','R':'110101110101101'}
for x,y,word,col in [(167,10,'HOTEL','ff6538'),(591,43,'BAR','30d5e0')]:
 layer(word,.5)
 for v in [y+8,y+len(word)*24-5]:b('131224',x-30,v,69,4)
 b('0a0c1a',x-7,y,34,24*len(word)+9);b(col,x-4,y+2,27,len(word)*24+4,5);b('221727',x-3,y+3,25,len(word)*24+2)
 for j,char in enumerate(word):
  for i,q in enumerate(letters[char]):
   if q=='1':b(col,x+4*(i%3)+4,y+7+24*j+4*(i//3),4,4,1)
 glow(x+7,y+50,152,[2.2,.26,.08] if word=='HOTEL' else [.06,1.5,2])
layer('Vanishing lamps',.53)
for x,y in [(217,132),(559,132)]:
 b('111522',x-2,y,4,96);b('805130',x+1,y,1,93)
 b('101323',x-6,y+84,12,16)
 for dx in [-14,14]:
  l('0c1522',x,y+24,x+dx,y+9)
  b('1b1523',x+dx-7,y-12,14,24)
  b('ffcd83',x+dx-5,y-10,10,18,1);b('fff9cd',x+dx-3,y-9,6,15,1)
  b('2a1b22',x+dx-9,y-14,18,3);b('32202c',x+dx-2,y-18,4,5)
 glow(x,y,108,[1.78,.87,.27])
def haze(x,y,r,c):
 for j in range(22,0,-1):
  d=round(r*j/22)
  o(c+('03' if j>10 else '08'),x-d,y-d,2*d,2*d)
layer('Arc light in the drizzle',.55)
for x,y,c in [(181,65,'f45a24'),(603,80,'1dcad5'),(81,189,'ffa033'),(689,188,'ff973d'),(218,132,'efae54'),(558,132,'ffe97d')]:
 haze(x,y,89,c)
for x in [220,254,518,550,577]:
 o('ffbd67',x,226,5,5,1);haze(x,228,26,'ff9444')
for i in range(4):o('1b375310',140,170,506,64)

# Passing traffic with specular lines
for j,(start,end,y,col) in enumerate([(850,-1450,286,'c27b32'),(-2020,1030,294,'13465d')]):
 layer('Night cab '+str(j),.59,[[0,start,0],[215,end,0]])
 for x in [24,119]:o('0a0d18',x-12,y-22,24,24);o('514853',x-7,y-17,14,14)
 p(col,0,y-16,3,y-36,32,y-40,56,y-59,107,y-60,130,y-42,150,y-36,150,y-13,0,y-13)
 p('101b2c',39,y-40,59,y-56,105,y-57,124,y-40)
 l('957d69',81,y-56,81,y-40);b('150e15',-2,y-15,154,6)
 b('f5b366',4,y-37,144,1,1);b('ff3313',140 if j==0 else 0,y-30,10,7,1)
 b('fff2c4',0 if j==0 else 141,y-30,10,8,1)
 for x in [24,119]:o('090d16',x-12,y-23,24,24);o('464452',x-6,y-17,12,12)
layer('Quay paving',.68)
b('0b1020',-10,296,800,11);b('797486',-10,296,800,2,4)
for v in [307,329,358,403]:
 l('080f1e',-10,v,780,v);l('405063',-10,v+1,780,v+1)
for x in range(-520,1180,118):l('0a1422',x,307,x+(x-384)*.7,431)
for i in range(170):
 x=R(-8,780);v=R(309,429);f=R(0,N-7)
 layer('Rain impact '+str(i),.72,show=[f,f+4])
 l('657e8a',x-2,v,x+2,v);b('92a4ae',x+1,v-2,1,1)
glow(385,104,289,[1.27,.79,.53])
glow(251,77,160,[.25,1.15,1.86])
glow(521,72,151,[2.2,.66,.29])
def tailor(old):
 # Body UV is in portrait coordinates, centre 60. The near sleeve and opposite
 # trouser leg have separate material studies on the same continuous surface.
 dk,sh,mid,hi,rim=('241e29','553734','966143','c98c5e','ffd495') if old else ('070e1c','102132','1b4051','316073','77bdd0')
 warm='bf6048' if old else '9b4d38'
 skin='e09a72' if old else 'bf7656'
 pale='ffce92' if old else 'edab76'
 hair='423846' if old else '100f1b'
 # far flaps, waist shaping, storm yoke and piping
 p(dk,36,81,68,72,86,87,91,121,87,154,96,209,46,213,19,205,32,144,26,99)
 p(sh,35,86,60,74,83,90,87,119,82,151,92,205,26,206,35,149,28,106)
 p(mid,51,87,70,78,82,91,88,119,81,147,90,202,58,204,49,188,55,147,44,114)
 p(hi,75,92,83,95,87,122,81,137,79,109,69,100)
 p(hi,78,141,83,167,89,201,83,199,77,164)
 p(dk,42,128,55,145,38,195,32,201,40,153)
 p(sh,67,156,62,199,53,203,58,179)
 for j in range(10):
  x=R(35,81);v=R(140,184)
  l(rng.choice([mid,sh,hi]),x,v,x+R(-4,2),v+R(3,14))
 p(dk,56,72,78,75,81,108,76,134,54,93)
 p('d2c4ac',58,74,76,74,79,108,70,94)
 p('843121',70,84,78,80,78,89,75,91,80,110,76,106)
 p(hi,37,77,54,65,68,85,80,130,54,98,57,92,42,95)
 p(mid,40,77,53,69,67,88,78,126,56,98,60,91,45,91)
 l(rim,41,77,53,66);l(hi,78,131,77,192)
 l(dk,78,131,76,199)
 p(sh,43,153,67,144,69,151,46,160)
 l(hi,43,152,67,143)
 for y in range(128,194,16):
  o(dk,70,y,5,5);b('ddb67c',71,y,2,1)
  o(sh,82,y-2,3,4);b(hi,82,y-2,1,1)
 # neck, shadow behind ear
 p('5c2d2a',42,45,69,43,70,77,62,80,44,65)
 p(warm,56,52,68,55,69,73,64,78,58,68)
 p(sh,30,78,37,61,58,75,63,86,48,80)
 l(rim,31,76,36,61);l(mid,38,63,56,75)
 # skull, nose, jaw, cheek, brow
 p('462430',35,37,43,17,68,15,80,27,79,37,86,47,81,49,82,57,79,66,74,68,56,62,43,53)
 p(skin,44,26,65,17,78,25,79,34,77,38,85,46,79,48,80,51,78,55,81,59,76,65,64,62,52,52)
 p(warm,45,28,57,27,53,42,61,54,73,63,58,59,48,51)
 p(pale,64,22,77,25,78,33,70,31,62,33)
 p(pale,78,39,85,46,81,46);l('ffe1b3',79,38,85,46)
 l('653530',77,47,81,47);b('54232a',77,46,2,1)
 p(pale,59,43,68,40,75,43,66,47)
 p('824234',62,34,74,32,78,35,73,41,65,39)
 p(hair,62,34,72,32,78,34,75,35,68,35)
 l('431c26',67,37,77,36);b('ffe0bb',70,37,6,2)
 b('251a26',73,36,3,4);b('fff8d0',74,37,1,1,5)
 l('71332f',70,40,75,40)
 l('6b302d',73,52,80,52);l('3c1b27',74,53,80,53);l(pale,76,55,79,55)
 p(hair,35,51,28,38,30,22,35,14,54,9,71,12,79,19,68,26,57,25,51,41,50,53,44,51,41,59,34,58)
 if old:
  p('7e7680',29,32,30,19,43,10,64,8,79,14,81,20,73,24,61,20,51,24,47,34,45,47,39,51)
  for j in range(34):
   x=R(32,74);v=R(12,21)+max(0,44-x)
   l(rng.choice(['b6a8a0','e6cfaf','4f4e62','877879']),x,v,x-6,v+R(1,5))
  p('493948',49,41,60,53,73,58,81,57,80,69,71,73,54,64,48,56)
  p('92807a',49,41,55,50,66,57,80,59,80,66,75,68,60,60)
  p('564145',68,49,76,48,82,51,80,53,74,51,67,54)
  for j in range(27):
   x=R(53,78);y=round(54+(x-53)*.34)+R(-2,3)
   l(rng.choice(['d6b895','72626a','3a2a3d']),x,y,x-1,y+3)
  l('ad6349',60,47,64,51);l('b96141',62,28,72,27)
 else:
  for j in range(29):
   x=R(32,73);v=R(10,19)
   o(hair,x-4,v-3,10,11);l('3b3544',x-4,v-2,x+1,v-4)
  for x in [57,64,70]:l(hair,x,19,x+4,29)
  p('442430',50,44,58,54,73,62,80,59,78,66,73,68,57,61,51,54)
  for i in range(19):
   x=R(55,75);y=round(56+(x-55)*.34)
   b('69332c',x,y+R(-1,2),1,2)
 o(warm,43,37,10,14);l(pale,45,38,50,39);l('62272a',49,40,47,46)
 l('a75f4e',47,46,50,46)
 for side in range(2):
  u=148+40*side
  # wet sleeve creases and cuff
  p(dk,u-13,1,u+10,1,u+14,11,u+11,46,u+12,57,u+8,95,u-9,95,u-13,59,u-11,23)
  p(sh,u-12,3,u+10,1,u+9,48,u+11,55,u+7,93,u-8,93,u-11,57)
  p(mid,u-7,1,u+9,1,u+9,41,u+4,52,u+9,55,u+5,85,u-3,86,u-2,53,u-6,32)
  p(hi,u-9,4,u+4,1,u+10,5,u-2,5,u-9,18)
  l(rim,u-9,4,u+5,1)
  for j in range(13):
   v=R(33,74);x=R(-8,2)
   l(rng.choice([hi,sh,dk]),u+x,v,u+7,v-R(2,7))
  b(dk,u-9,83,17,4);b(mid,u-8,83,15,2);b('fec589',u,84,2,2)
  b('cabc9e',u-7,93,14,3)
  l(rim,u-10,15,u-10,39)
  for x,y in [(-8,26),(-8,30),(-6,13),(6,11),(-5,48),(4,65),(-7,76)]:b(hi,u+x,y,1,2)
  for x,y in [(-8,23),(-7,18),(0,10),(6,25),(-3,77),(-8,50),(-8,33),(5,18),(6,44),(3,7)]:
   b(sh,u+x,y,1,3);b(rim,u+x,y,1,1)
  # palm, thumb and digits
  p(warm,u-6,96,u+6,96,u+8,108,u+5,117,u-5,116,u-7,110)
  p(skin,u-5,96,u+4,96,u+6,108,u+3,115,u-3,114)
  for k in range(4):
   x=u-5+3*k;l('77342c',x,109,x+1,115);b(pale,x,108,2,2)
  l(pale,u-5,97,u-5,107);l(warm,u+5,101,u,107)
  # trousers, hems, leather shoe
  u=151+60*side
  p('101321',u-15,141,u+16,141,u+12,218,u+10,278,u-12,278,u-13,220)
  p('252535' if old else '1c2433',u-9,141,u+13,141,u+10,209,u+7,217,u+9,269,u-6,268,u-10,203)
  l('534953',u+12,167,u+9,208)
  for v in [204,209,215,253,261,265]:
   l('131726',u-9,v,u+8,v-5);l('414153',u-4,v+1,u+7,v-3)
  p('0b0b16',u-10,270,u+7,270,u+13,278,u+25,281,u+27,288,u-11,288)
  p('442834',u-8,271,u+6,271,u+12,280,u+24,282,u+25,284,u-8,282)
  l('ac7757',u+11,280,u+22,282);l('6d4a3f',u-10,286,u+25,286)
 # plane breaks, wet hairline and bright collar stitching
 l(rim,29,101,32,122);l(hi,32,126,33,133)
 l(hi,33,154,26,192);l(rim,81,91,85,110)
 l('fff2da',74,37,74,37);l('ac654a',66,42,70,42)
 l('714035',63,34,65,35)
 for xx,v in [(35,79),(32,83),(34,80),(42,76),(52,82),(61,85),(39,89),(80,99),(80,96),(76,125),(78,116),(32,117),(42,127),(44,183),(71,178)]:
  b(hi,xx,v,1,1)
 l('5c2c2d',61,47,63,49);l(warm,62,47,64,49)
 l('56262b',69,53,73,53)
 if not old:
  for x,v in [(32,18),(39,12),(50,10),(60,9),(69,11),(36,23),(42,17),(56,21)]:
   l('546076',x,v,x+4,v-2);l('313348',x+2,v+1,x+6,v-2)
  l('82b8cd',30,21,28,30);l('50879a',30,33,32,44)
  l('241726',32,19,34,24)
 else:
  l('ffdb9a',33,21,29,30);l('d39669',31,31,34,41)
 return [['rect',warm,[68,36,10,4]],['line','421d24',[68,38,76,38]]]
def ease(x):
 x=min(1,max(0,x));return x*x*(3-2*x)
def ramp(t,a,z):return ease((t-a)/(z-a))
def lerp(a,b,f):return a+(b-a)*f
def interp(t,keys):
 for (a,x),(z,y) in zip(keys,keys[1:]):
  if t<=z:return lerp(x,y,ramp(t,a,z))
 return keys[-1][1]
def blend(x,y,f):return tuple(lerp(a,b,f) for a,b in zip(x,y))
def quad(out,q,r,x,y,w,h):
 i,j=q;k,v=r
 out.extend([([i,j,k],[[x,y],[w,y],[x,h]]),([k,j,v],[[x,h],[w,y],[w,h]])])
def pace(f,old):
 t=max(0,(f-(7 if old else 0))/(18 if old else 17))
 # mirrored performing sides, transfer from heel to standing pose
 steps=min(4,t)
 fade=1-ramp(t,3.05,4.14)
 travel=57*min(t,3)+49*(1-(1-min(1,max(0,t-3)))**1.3)
 return travel,steps,fade
def actor(old):
 name='Silas' if old else 'Jules'
 sign=-1 if old else 1
 scale=.965 if old else 1
 def world(f):return 384-sign*(86+(220-pace(f,old)[0])*scale)
 base=361
 layer(name+' • contact',.7,[[f,world(f),0] for f in range(N)])
 for w,h,c in [(160,10,'0d1426'),(126,6,'080d19'),(97,4,'050913')]:o(c,-w/2,360-h/2,w,h)
 layer(name,.95)
 lids=tailor(old)
 poses=[];accents=[]
 for f in range(N):
  travel,t,fade=pace(f,old)
  x=world(f)
  phase=pi*t
  lift=ramp(f,84 if old else 77,111)*(1-ramp(f,158,186 if old else 179))
  bend=ramp(f,80,113)*(1-ramp(f,158,193))
  nod=interp(f,[(0,0),(83,0),(98,2),(110,0),(157,0),(176,3.5),(193,0)])
  # synced hand, anticipation, firm grip, damped return
  grip=interp(f,[(0,192),(109,192),(118,186),(130,199),(141,190),(151,195),(160,193)])
  bob=fade*2.35*cos(2*phase-.79)+.52*sin(f*.092+old)
  lean=3.7*fade+8*bend+(.8 if old else 0)
  V=[];coat=[];legs=[[],[]];arms=[[],[]]
  def add(u,v):
   V.append([round(x+sign*u*scale,2),round(base+v*scale,2)])
   return len(V)-1
  def edge(pt,r,angle=0):
   return [add(pt[0]+d*cos(angle),pt[1]-d*sin(angle)) for d in (-r,r)]
  rows={};cols=[4,30,46,74,90,116]
  for y in [0,60,78,102,144,177,218]:
   row=[]
   for u in cols:
    load=1-ramp(y,142,213)
    row.append(add((u-60)*(1.07-.25*(1-ramp(y,54,78)))+lean*load+nod*.48*(1-ramp(y,45,75))-3*fade*sin(phase)*ramp(y,155,202),y-286+10*(1-ramp(y,0,63))+bob*load+nod*(1-ramp(y,50,86))))
   if rows:
    last=list(rows)[-1]
    for j in range(len(cols)-1):quad(coat,rows[last][j:j+2],row[j:j+2],cols[j],last,cols[j+1],y)
   rows[y]=row
  for j in range(2):
   foot=28 if j==0 else -28;rise=0;roll=0
   for k,target in ([(1,142),(3,242)] if j==0 else [(0,85),(2,199)]):
    z=min(1,max(0,t-k))
    foot=lerp(foot,target,ease(z))
    if 0<z<1:
     rise=16*sin(pi*z)**1.35*(1.15-.45*z);roll=-.34*sin(2*pi*z)
   ankle=foot-travel
   knee=ankle*.51+rise*1.25+8+2*bob
   u=151+60*j;prev=141;top=rows[144][2:4]
   for v,cx,cy in [(207,knee,-77-rise*.47),(241,(knee+ankle)*.5,-45-rise*.76),(270,ankle,-18-rise),(288,ankle,-rise)]:
    bottom=[add(cx+d,cy+(d*roll if v>=270 else 0)) for d in (-17,28)]
    quad(legs[j],top,bottom,u-17,prev,u+28,v)
    top=bottom;prev=v
  for j in range(2):
   active=(j==int(old))
   top=rows[78][2:4]
   root=(lean,-208+bob)
   swing=(-1 if j==0 else 1)*fade*cos(phase-.22)
   reach=lift if active else 0
   dx=lerp((3 if j==0 else -13)+30*swing,(86-13)/scale-lean,reach)
   dy=lerp(89-5*abs(swing), (grip-base)/scale-root[1],reach)
   d=hypot(dx,dy)
   proj=(48**2-45**2+d*d)/(2*d);r=math.sqrt(max(0,48**2-proj**2))
   el=(root[0]+(dx*proj-dy*r)/d,root[1]+(dy*proj+dx*r)/d)
   wrist=(root[0]+dx,root[1]+dy)
   ang=lambda a,b:math.atan2(b[0]-a[0],b[1]-a[1])
   first=ang(root,el);last=ang(el,wrist)
   u=148+40*j;prev=0
   for v,w in [(10,16),(33,16),(43,15),(49,15),(56,15),(78,14),(96,12)]:
    t0=v/96
    pt=blend(root,el,v/49) if v<=49 else blend(el,wrist,(v-49)/47)
    if 33<=v<=56:
     h=(v-33)/23
     pt=blend(blend(blend(root,el,33/49),el,h),blend(el,blend(el,wrist,7/47),h),h)
    angle=lerp(first,last,ramp(v,31,64))
    bottom=edge(pt,w,angle)
    quad(arms[j],top,bottom,u-14,prev,u+14,v)
    top=bottom;prev=v
   angle=lerp(last*.51,pi*.5,reach)
   for v,w in [(102,10),(108,12),(118,8)]:
    opening=(ramp(f,87,98)*(1-ramp(f,104,108))+ramp(f,160,165)*(1-ramp(f,168,177))) if active else 0
    w+=reach*(2 if v==108 else 1)+opening*(4 if v==102 else -1)
    length=(v-96)*(.84+.16*reach+.12*opening)/scale
    pt=(wrist[0]+length*sin(angle),wrist[1]+length*cos(angle)-reach*(1.7 if v==108 else 0))
    bottom=edge(pt,w,angle)
    quad(arms[j],top,bottom,u-10,prev,u+10,v)
    top=bottom;prev=v
  if not f:tris=arms[1]+legs[1]+legs[0]+coat+arms[0]
  # Redraw the compressed palm on the front hand while the fingers wrap.
  change=[]
  if old and 106<=f<=162:
   change=[['poly','9e4735',[180,105,182,101,187,101,190,106,191,114,188,119,181,114]],
    ['poly','d98256',[180,98,188,102,189,111,186,116,181,114]],
    ['poly','eeab71',[186,100,193,106,195,112,192,114,188,110,184,109]],
    ['line','753832',[192,114,186,110]],['line','ffcca2',[193,107,194,111]],
    ['line','fbb27a',[190,100,193,106]],['line','a9563e',[181,104,181,110]]]
   for j in range(4):
    change += [['line','692d2a',[180+j*2,110,179+j*2,117-j//2]],['line','f29963',[181+j*2,111,180+j*2,117-j//2]]]
  if (90<=f<106 or 163<=f<175):
   # Seen side-on, thumb swings clear above the web while fingers straighten.
   u=188 if old else 148
   change=[['poly','9f533d',[u-7,97,u+6,97,u+9,104,u+6,110,u-7,111]],
           ['poly','d78a60',[u-5,97,u+4,97,u+6,105,u+4,110,u-6,109]],
           ['poly','edac72',[u+2,101,u+9,99,u+10,102,u+6,107,u+3,108]],
           ['line','864235',[u+3,108,u+7,105]]]
   for k in range(4):
    v=u+4-3*k
    change.extend([['line','662730',[v-2,108,v-2,117-k]],
                   ['line','e6976a',[v-1,108,v-1,117-k]],['line','f4b47b',[v,108,v,117-k]]])
  accents.append(change)
  poses.append([f,V,any(i<=f<i+3 for i in ([54,149,201] if old else [26,93,175]))])
 s['layers'][-1]['mesh']=dict(size=[256,300],triangles=tris,poses=poses,eyelids=lids,accents=accents)
actor(False);actor(True)
# Cast iron foreground and a real second scale of falling water
for x in (19,748):
 layer('Canopy column '+str(x),1)
 b('080c16',x-11,0,22,409);b('1b202e',x-8,0,5,399);b('302a34',x+8,0,2,388)
 for v,w,h in [(0,33,23),(24,24,7),(39,18,8),(267,16,5),(279,20,5),(286,22,117),(397,32,28),(422,40,12)]:
  b('060a14',x-w,v,w*2,h);b('292332',x-w,v,w*2,2);b('181926',x-w+5,v+2,7,h-2)
 for v in range(300,387,19):
  o('392634',x+10,v,6,6);b('814d3d',x+11,v,2,1)
for i in range(32):
 f=R(0,N-19);x=R(0,840)
 layer('Windblown drops '+str(i),1,[[0,x,-20],[f+1,x,-20],[f+18,x-77,451]],[f,f+18])
 for j in range(10):
  dx=R(-85,85);y=R(-90,90)
  l('afd5f13e',dx,y,dx-2,y+R(9,18))

def close():
 # A longer lens cuts on the rising arms. Reproject the same indexed meshes
 # and hand shapes, keeping exposure numbers locked across the cut.
 import copy
 global s
 master=s
 start,end=99,170
 scale=2.24
 s=dict(version=3,w=W,h=H,frames=end-start,fps=F,ambient=[.52,.62,.84],fog=[.005,.014,.028],rain=870,surfaces=master['surfaces'],layers=[],lights=[])
 layer('Windows across the water',.11)
 grad('142139','35566a',0,0,W,H,3)
 for i in range(13):
  x=R(-50,760);y=R(-430,175);w=R(65,166)
  c=rng.choice(['122037','142237','233249','273950'])
  b(c,x,y,w,840)
  for v in range(y,432,38):
   for j in range(x+6,x+w-23,24):
    b(mix(c,'769797',rng.uniform(0,.27)),j,v,15,21)
 layer('Defocused light',.26)
 for x in [0,63,131,272,348,432,518,680,747]:
  for j in range(R(3,8)):
   y=R(-35,460)
   if 195<y<348 and 287<x<478:continue
   u=x+R(-15,15);d=R(6,23)
   c=rng.choice(['ff9f3f','e2c29f','69cad1','e08556','3a7895'])
   o(c+'48',u-d,y-d,d*2,d*2);o(c+'29',u-d+2,y-d+2,2*d-4,2*d-4)
   haze(u,y,d*2,c)
 for x,y,c in [(18,57,'fa6924'),(679,6,'6aaeff'),(401,475,'ff9c40')]:haze(x,y,176,c)
 for layer0 in master['layers']:
  if not layer0.get('mesh'):continue
  actor=copy.deepcopy(layer0)
  mesh=actor['mesh']
  mesh['poses']=[[t-start,[[round((x-384)*scale+384,2),round((y-66)*scale,2)] for x,y in vs],blink] for t,vs,blink in mesh['poses'][start:end]]
  mesh['accents']=mesh['accents'][start:end]
  s['layers'].append(actor)
 glow(392,95,398,[1.44,.91,.53]);glow(84,58,224,[.07,1.05,1.85]);glow(674,82,209,[2.1,.68,.34])
 glow(370,399,145,[.7,.28,.1])
 master['inserts']=[dict(name='Terms',start=start,shot=s)]
 s=master
close()

def main():
 out=Path(sys.argv[1]).resolve();out.mkdir(exist_ok=True,parents=True)
 exe=Path(__file__).resolve().parents[1]/'target/release/celforge'
 proc=subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,cwd=out)
 def call(**kw):
  print(json.dumps(dict(cinema=True,**kw),separators=(',',':')),file=proc.stdin,flush=True)
  res=json.loads(proc.stdout.readline())
  if 'error'in res:raise Exception(res)
  return res
 call(create=s)
 info=call(tool='inspect');print(info['meshes'],info['warnings'][:3],flush=True)
 for f in [0,26,47,78,96,109,123,130,157,166,200]:
  call(tool='view',frame=f,path=f'{f}.png')
 call(tool='view',frame=123,path='wire.png',**{'pass':'mesh'})
 if 'export' in sys.argv:
  call(save='After-Hours.cinez')
  call(open='After-Hours.cinez')
  call(tool='export',path='After-Hours.apng',sequence=True)
 proc.stdin.close();assert proc.wait()==0
if __name__=='__main__':main()
