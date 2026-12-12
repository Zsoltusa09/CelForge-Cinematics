"""Profile model sheets and performance keys. All marks are CelForge strokes."""
import json, math, random
from pathlib import Path
from math import sin,cos,pi

def ease(a,b,x):
 q=max(0,min(1,(x-a)/(b-a)))
 return q*q*(3-2*q)

def tint(a,b,f):
 return ''.join(f'{round(int(a[i:i+2],16)*(1-f)+int(b[i:i+2],16)*f):02x}' for i in [0,2,4])

class Inks(list):
 def stroke(self,kind,c,pts):
  self.append([kind,c,[round(n) for n in pts],0])
 def p(self,c,*v):self.stroke('poly',c,v)
 def l(self,c,*v):
  for i in range(0,len(v)-2,2):self.stroke('line',c,v[i:i+4])
 def b(self,c,x,y,w=1,h=1):self.stroke('rect',c,[x,y,w,h])
 def o(self,c,x,y,w,h):self.stroke('oval',c,[x,y,w,h])
 def arc(self,c,x,y,a,b,u,v,width=1):
  # Tapered quadratic ink stroke, broadest just beyond the root.
  n=max(4,round(math.hypot(u-x,v-y)/4))
  path=[]
  for j in range(n+1):
   t=j/n;z=1-t
   path.extend([x*z*z+2*a*t*z+u*t*t,y*z*z+2*b*t*z+v*t*t])
  if width==1:self.l(c,*path);return
  for j in range(n,0,-1):
   t=j/n;dx=path[2*j]-path[2*j-2];dy=path[2*j+1]-path[2*j-1]
   f=width*(1-t)**.62/max(1,math.hypot(dx,dy))
   path.extend([path[2*j]-dy*f,path[2*j+1]+dx*f])
  self.p(c,*path)

def face(role):
 z=Inks();p,l,o,b,arc=z.p,z.l,z.o,z.b,z.arc
 r=random.Random(848+role)
 girl=role==1; guard=role==2
 deep='21182b';shade='633041';warm='af5947';tan='d3815f';sun='f4ae75';edge='ffdc99'
 if girl:shade,warm,tan,sun='783348','ba6055','e28c6a','fcb782'
 if guard:shade,warm,tan,sun='582c41','a65546','cb7556','e89b69'
 # Neck, reflected blue in the shadow, and the sternomastoid.
 p(deep,124,111,200,101,220,180,238,238,212,267,79,212,121,185)
 p('50283c',126,123,206,132,215,193,232,240,126,207,112,197,135,174)
 p(shade,143,128,165,148,210,194,225,230,182,214,133,176)
 p(warm,150,158,174,183,212,211,219,229,182,212)
 p('88423f',137,166,178,209,155,201)
 l('cd6b4d',168,194,180,205,208,221)
 p('351e32',149,131,223,174,216,213,183,191,159,165)
 # The bridge and chin silhouette differ with age.
 nose=[298,288,302][role];chin=[214,202,210][role];fore=[277,271,282][role]
 shape=[126,112,134,48,180,15,238,18,fore-6,43,fore,72,fore,84,fore-4,94,fore+1,107,
        nose-1,132,nose,136,nose-4,140,278,144,277,151,282,158,279,162,276,164,279,169,276,174,
        272,178,274,188,272,chin-8,266,chin-2,252,chin,225,chin-4,184,179,161,154]
 p(deep,*shape)
 p(shade,*[v+(-2 if i%2==0 and v>260 else -2 if i%2 else 0) for i,v in enumerate(shape)])
 p(warm,148,111,175,48,239,24,fore-8,48,fore-2,82,fore-6,94,fore-1,108,nose-3,133,nose-5,138,274,141,275,154,272,164,269,178,271,190,265,chin-6,246,chin-4,207,173,179,157)
 p(tan,178,71,225,35,fore-9,48,fore-3,80,fore-8,95,fore-3,108,nose-4,134,273,138,267,151,275,154,270,173,262,175,271,190,265,chin-8,250,chin-8,231,173,220,154,192,143,176,112)
 # Key planes: temple, high cheek, muzzle, forehead.
 p(sun,203,65,248,44,fore-11,49,fore-4,78,260,86,241,74,222,72)
 p('ea996b',189,111,203,99,215,107,246,113,258,123,252,139,220,138,194,127)
 p(sun,207,112,225,112,248,117,252,123,237,131,219,127,226,124)
 p('ffcd8b',226,117,243,118,249,122,235,123)
 p('d4755a',198,133,215,128,247,136,237,143,215,144)
 p('bc6053',174,128,189,136,208,142,191,143,186,149)
 p(warm,177,142,197,148,222,162,235,186,223,181,207,167)
 p('984942',182,153,224,182,210,177,190,164)
 p('fcbb7d',256,140,268,140,273,150,263,151,255,158,248,158)
 p(sun,253,179,267,177,271,189,266,195,254,191,247,184)
 l(edge,268,179,272,187,269,193)
 # Socket and under-lid. The iris is drawn only within the aperture.
 p(warm,188,82,221,69,253,76,267,88,260,110,239,112,221,100,202,98)
 p('8c4140',205,91,224,78,245,80,261,90,248,102,226,95)
 p('ad5547',204,94,218,87,245,87,254,93,227,98)
 p('e99461',218,102,237,106,254,101,252,110,230,111)
 arc('9c4742',220,105,234,116,249,107,2)
 l('ffc484',234,112,248,110,254,107)
 # Bridge to tip with a dark short nostril wing.
 p('b95840',258,90,269,98,267,118,274,126,262,126,253,136,249,130)
 p(sun,265,91,fore-6,88,fore-3,107,nose-3,134,278,131,269,115)
 p(edge,fore-5,97,fore-2,108,nose-3,132,nose-11,129)
 p('88363a',249,135,259,127,273,131,nose-6,135,278,141,266,140,259,143)
 p('512335',255,137,261,134,270,137,266,139,258,138)
 l('ffcc8b',251,133,255,129,261,129)
 l('fff2b1',nose-8,131,nose-4,133,nose-4,135)
 l('fdaf71',274,142,277,151)
 p('b35648',253,140,264,143,260,148)
 p('914140',260,174,272,174,269,177,256,178)
 if girl:
  for _ in range(29):
   x=r.randint(206,248);y=r.randint(124,135)
   b(r.choice(['b46555','c16d58','f0a370']),x,y,r.choice([1,1,2]))
 else:
  arc('8a3934',247,137,237,149,237,160,2)
  l('efa66f',246,142,242,150,241,156)
  for i in range(3):arc('96443d',222,100+i*2,216,103+i*3,207,105+i*4)
  arc('b25d47',229,115,242,120,255,112)
 if guard:
  arc('8f443a',201,118,225,137,230,151,2)
  arc('85373b',234,160,233,174,245,184,2)
  p('583344',158,115,185,131,179,147,168,143)
 # Loose waves in the rim, larger dark masses toward the ear.
 hair=['291c29','201a30','303043'][role]
 mid=['60313a','503047','625164'][role]
 glint=['be6446','ad5350','ac8490'][role]
 p('15162b',99,128,90,92,98,47,114,19,166,-14,225,-12,259,10,277,33,248,41,207,55,188,80,186,101,174,124,157,144,145,179,116,171)
 p(hair,100,108,97,70,121,19,178,0,234,6,265,31,211,46,183,65,179,109,153,148,138,173,111,158)
 if girl:
  for x,y,w in [(57,37,93),(49,66,79),(69,94,61)]:
   o('13152d',x,y,w,w-14);o('362342',x+3,y+1,w-11,w-22)
   for i in range(8):
    arc('614059',x+6+i*2,y+26,x+3+i*5,y+5,x+43,y+7,3)
  p('1b1528',100,166,78,123,97,76,117,44,131,17,190,-12,233,-9,277,14,286,34,276,51,255,54,232,46,203,75,179,99,151,118,137,151)
  for i in range(14):
   arc([mid,'322339','64344a','251d30'][i%4],241-i*2,19+i,199-i*4,55+i*3,138-i*2,117+i*2,8)
  for i in range(7):
   arc('8c4855',243+i*2,26,228,48+i,192-i*2,64+i*4,3)
  arc(mid,225,13,257,72,290,38,10)
  arc(glint,237,28,264,64,288,40,3)
  arc('2a1c30',217,48,166,67,182,111,5)
  arc('8f4649',214,52,171,69,182,106)
  arc('271a2b',222,49,179,95,193,125,2)
  for j in range(20):
   arc(['39253e','542c40','291f35','442339'][j%4],124+j,55+j*2,154+j,11+j,220+j,1+j,5)
  for j in range(8):
   arc(['70344b','9e4850','5c3046','e77957'][j%4],194-j*4,24+j*2,213-j*4,12+j,226-j*2,12+j,2)
  arc('ee9957',231,27,263,60,280,45,2)
  arc('2c1b33',219,51,189,86,190,115,3)
  arc('824057',222,52,192,87,193,113)
  arc('ba7a4c',118,25,114,79,81,106,5)
  arc('ffd889',123,26,119,76,84,108,2)
  for x,y in [(96,81),(105,67),(111,52)]:
   o('422337',x-6,y-6,13,13);o('db9153',x-5,y-5,11,11);o('13505a',x-3,y-3,7,7);b('ffe3a3',x-2,y-2,3,2)
 elif not guard:
  for x,y,w in [(106,122,32),(89,92,45),(93,55,44),(101,21,51),(132,4,50),(151,-11,52),(198,-8,57),(235,-4,45),(251,12,43),(218,20,43),(170,31,54),(139,60,45)]:
   o(hair,x,y,w,w-4)
   for j in range(4):
    arc([mid,'8e443a','472637','3a2635',mid,'271d2d'][j],x+j*2,y+w*.65,x+4+j*2,y-7+j*3,x+w-2,y+8+j*3,4)
  for x,y in [(91,78),(105,55),(133,30),(167,11),(216,4),(109,104),(169,53),(200,27),(142,60),(253,15)]:
   for j in range(7):
    arc(['3e2431','743339','442433','321f2a','964338','281d2e','5c2e38'][j],x+j*2,y+26,x-5+j*3,y-11,x+33+j,y+3,4)
  arc('492333',186,23,176,77,227,49,10)
  arc('261828',198,19,193,65,228,48,9)
  arc('a84d36',187,29,181,54,211,55,2)
  arc('ee9458',277,11,301,19,286,33,2)
  arc(hair,256,23,274,41,253,65,11)
  arc(glint,267,31,271,49,253,62,2)
  arc(hair,242,25,233,52,210,65,9)
  arc(mid,200,29,229,48,244,24,4)
 else:
  for j in range(19):
   arc([mid,glint,hair,'807386'][j%4],177+j*2,51,174+j,90,146+j,118,4)
  p('19192a',168,77,185,70,182,141,170,134)
  for i in range(6):l('a28a88',171+i*2,88,170+i*2,120+i)
 # Ear helix and concha.
 p('462134',168,116,153,99,140,97,132,101,131,119,142,139,150,150,160,151,171,143)
 p('a35148',164,119,153,103,141,100,134,106,135,119,145,139,155,147,164,144)
 arc('ef9762',137,116,133,94,154,108,3)
 p('672b39',143,109,153,111,162,127,153,136,149,129,153,122,147,117)
 l('d87751',144,114,149,118,145,125,148,133)
 l('ee9868',151,138,157,142,161,138)
 if girl:
  o('4b2531',149,141,10,10);o('ffbd65',150,142,7,7);b('fff8c4',151,142,3,2)
  l('df8e3f',154,148,154,161)
  p('462237',154,155,164,172,161,181,154,186,146,180,144,171)
  p('f5b04e',154,157,162,172,159,180,153,183,146,177,146,171)
  p('127780',154,161,160,173,156,180,151,180,148,173)
  p('62d9c2',154,162,153,175,149,173)
  b('ecfff1',151,169,3,4)
 if role==0:
  p('301c2c',167,93,181,102,186,135,208,155,236,163,247,176,273,177,276,198,266,220,247,229,212,213,184,187,169,160)
  for i in range(49):
   x=171+i*2;y=110+62*math.sqrt(i/49)
   arc(r.choice(['532939','743635','512632','904534','452338']),x,y+r.randint(0,8),x-2,y+21,x+13,y+40+r.randint(-5,5),r.randint(3,8))
  for i in range(63):
   x=r.randint(195,264);y=157+(x-195)*.42+r.randint(-6,13)
   arc(r.choice(['904538','512132','c46440','361d2a']),x,y,x+1,y+8,x+6,y+14,2)
 if guard:
  p('11182d',69,6,242,-19,296,7,289,38,271,59,157,70,99,78)
  p('324466',74,7,255,-9,290,10,264,29,121,53)
  p('46597a',77,6,226,2,278,10,161,23,119,42)
  p('151929',121,51,266,25,342,59,336,65,290,72,249,60,116,79)
  p('413044',220,54,267,42,339,60,287,68)
  l('cf8846',117,60,263,33,336,57);l('ffe09a',145,56,262,35,317,52)
  l('c48653',250,58,286,69,333,63)
  for x,y,d,c in [(240,26,31,'56293a'),(240,26,27,'dc9456'),(240,26,22,'91512d'),(240,26,16,'ffd576')]:
   o(c,x-d/2,y-d/2,d,d)
  p('774135',240,17,247,24,242,32,237,30,235,25)
  b('fff3b1',233,17,4,3)
  for i in range(7):
   arc('db9251',255,30+i,269,28+i,276,19+i,2)
   arc('dfab60',230,31+i,214,35+i,203,26+i,2)
 return z

def expression(role,f):
 z=Inks();p,l,o,b,arc=z.p,z.l,z.o,z.b,z.arc
 girl=role==1;guard=role==2
 start=[46,19,58][role]
 close=ease(start,start+4,f)-ease(start+5,start+13,f)
 shift=ease([14,24,16][role],[18,29,20][role],f)
 tension=ease(27,61,f)
 rise=round((-2 if girl else 2)*tension)
 # Paint from the lid margins into the opening. The lash masks the iris.
 base=108+round((1-shift)*2) if girl else 107
 cx=round(238+shift*6) if not guard else round(246-shift*6)
 cy=base-6+round((1-shift)*3)
 lash=[]
 for x in range(220,262):
  t=(x-220)/41
  low=round(base-6+6*sin(pi*t)-2*t-tension)
  high=round(low-(1-close)*sin(pi*t)**.86*(13 if girl else (9 if guard else 11)))
  lash.extend([x,high])
  for y in range(high,low):
   d=math.hypot(x-cx,y-cy)
   c='ddba97' if y>high+3 else '9b6860'
   if d<8.5:c='3b1b2b'
   if d<6.7:c='276466' if girl else '784237'
   if d<4.2 or y<high+2:c='191728'
   if d<7 and y>=cy+4:c='5bb3a0' if girl else 'bb7245'
   if 1<=x-cx<=3 and -2<=y-cy<=0:c='fff9da'
   b(c,x,y)
  b('31192c',x,high-1,1,2 if x>228 else 3)
  b('612a3a',x,high-3,1,2)
  if close>.15:b('dd845d',x,high-5,1,2)
 arc('3b1b2b',233,lash[27],222,101,214,96,3)
 if girl:
  for i in [3,7,10]:l('25192b',220+i,lash[2*i+1],212+i,98)
 arc('813535',218,94,241,78+close*8,259,92,2)
 arc('e0875d',220,91,238,78+close*7,252,87)
 if girl:rise-=3
 p('3a2031',196,88+rise,216,74+rise,231,74+rise,256,80+rise,263,85+rise,258,88+rise,229,82+rise,216,81+rise)
 arc('6c3839',204,82+rise,221,69+rise,251,81+rise,3)
 for i in range(4):l('4a2434',252+i*2,84+rise,254+i*2,78+rise)
 # Small lip compression and cheek response.
 y=162+round([-1,-3,1][role]*tension)
 p('833139',241,y,255,158,267,154,277,155,281,159,271,162,260,163)
 p('cf5650' if girl else 'a9574c',244,y,270,161,277,164,275,170,265,172,255,169)
 l('451c30',240,y,254,162,266,160,277,161)
 l('f3916a',259,167,267,168,274,166)
 b('ffc087',266,166,4)
 if guard:
  p('49303b',276,146,265,141,245,145,228,154,215,173,236,163,255,158,277,154)
  for j in range(8):
   arc('be8a73',263,144+j,232,146+j,221+j,170-j,2)
  for j in range(5):arc('974639',212,94+j,204,94+j*3,198-j,96+j*3)
 if not girl:
  p('53303a' if guard else '492333',273,146,265,143,249,146,233,154,223,165,240,161,246,163,258,155,272,155)
  for i in range(7):
   arc(['975044','ba7654','73413d'][i%3],271-i*2,145,250-i,147+i,246-i*3,159+i*.5,2)
 return z

def costume(role):
 z=Inks();p,l,b,o,arc=z.p,z.l,z.b,z.o,z.arc
 base=['442639','113442','1e2844'][role]
 mid=['814945','225765','354968'][role]
 trim=['b56d4c','448684','57698c'][role]
 p('151728',0,270,34,234,79,213,104,181,144,177,212,214,224,198,239,214,249,239,301,269)
 p(base,0,269,51,230,106,210,111,186,211,217,232,212,245,237,290,270)
 p(mid,16,268,53,233,115,209,170,231,110,229,126,244,71,249)
 p(trim,27,257,49,236,92,223,75,231,104,229,67,240,57,250)
 p('131729',82,216,119,189,207,230,230,270,176,248,142,250,156,244)
 p(mid,89,214,115,182,214,225,230,268,163,233)
 l('a37865',91,212,115,183,178,209)
 p('131422',182,202,215,217,226,207,239,226,225,269,211,246)
 p('ebbc8b',194,209,217,224,210,233)
 p('aa775b',218,225,227,209,230,223,224,236)
 if role==1:
  p('501835',89,188,119,171,182,199,223,206,227,195,244,207,230,237,255,255,209,251,167,241,139,220,87,212)
  p('a32d3e',95,189,118,175,182,202,223,210,230,199,234,218,217,228,191,225,158,206)
  p('e6553b',118,176,167,199,208,210,226,210,211,215,161,204)
  p('bf373c',129,211,185,225,224,232,208,241,175,235)
  arc('ff9946',131,185,194,214,223,210,3)
  for d,c in [(30,'1d162b'),(26,'df934d'),(22,'965031'),(16,'125061'),(11,'1d9696')]:o(c,211-d/2,237-d/2,d,d)
  b('fff39a',208,230,4,4)
 elif role==0:
  p('241622',45,234,72,225,133,270,88,270)
  p('995439',49,235,69,229,127,269,91,269)
  l('efac70',54,235,99,269)
  for i in range(9):b('a86648',123+7*i,196+i*3,3,2)
 else:
  p('c48849',25,240,117,214,147,225,48,252)
  p('704037',42,245,119,218,134,224,57,247)
  for i in range(17):
   x=46+i*5;y=248-i*1.35
   l('ffca64',x,y,x+2,y+10);l('965330',x+3,y,x+5,y+11)
 return z

def make(role,frames):
 r=random.Random(231+role)
 background=Inks()
 for y in range(0,270,3):background.b(tint('151932','94535d',y/300),0,y,480,3)
 for i in range(14):
  x=38*i;h=r.randrange(30,150)
  background.b('21203a',x,270-h,39,h)
  for j in range(6):
   y=276-h+24*j
   background.b('683e47',x+6,y,14,16)
   background.b('ce784a60',x+9,y+2,9,10)
 for x in [25,336,412]:
  background.b('191729',x,0,15,270)
  background.b('593446',x+2,0,2,270)
 for i in range(24):
  x=r.randrange(480);y=r.randrange(40,255);d=r.randrange(4,24)
  for k,c in enumerate(['ed764411','fc924d25','ffc67045','fff4b767']):
   q=d*(1.3-k*.22)
   background.o(c,x-q,y-q,2*q,2*q)
 for i in range(48):
  x=r.randrange(480);y=r.randrange(270)
  background.l('a596b944',x,y,x+1,y+10)
 art=face(role)+costume(role)
 triangles=[];poses=[];accents=[]
 xs=[0,80,164,214,237,265,295,352]
 ys=[0,60,93,115,140,165,185,217,272]
 for j in range(len(ys)-1):
  for i in range(len(xs)-1):
   a=j*len(xs)+i;c=a+len(xs)
   for ids in ((a,a+1,c),(c,a+1,c+1)):
    triangles.append([ids,[[xs[n%len(xs)],ys[n//len(xs)]] for n in ids]])
 for f in range(frames):
  t=f/(frames-1)
  breath=2.6*sin(pi*t); settled=ease(.16,.76,t)
  points=[]
  for y in ys:
   for x in xs:
    d=ease(145,244,y)
    y1=y+[-2,-3,3][role]*settled*(1-d)-breath*d
    x1=x+[8,-2,4][role]+(1-d)*settled*2
    points.append([round(480-x1 if role==2 else x1,2),round(y1,2)])
  poses.append([f,points,False]);accents.append(expression(role,f))
 mesh=dict(size=[352,272],poses=poses,triangles=triangles,accents=accents)
 left=role==2
 return dict(version=3,w=480,h=270,frames=frames,fps=60,ambient=[.69,.67,.91],rain=80,
  camera=[[0,0,0],[frames-1,-5 if left else 5,-2]],
  layers=[dict(name='distant platform',z=.2,paint=background),dict(name='portrait',z=1,paint=art,mesh=mesh)],
  lights=[dict(kind='area',radius=315,height=120,rgb=[1.65,.88,.36],keys=[[0,120 if left else 373,240],[frames-1,147 if left else 346,137]]),
   dict(kind='area',radius=235,height=130,rgb=[.26,.52,1.3],keys=[[0,412 if left else 65,57]])])

CUTS=[('traveller',154,244),('lantern',244,340),('master',438,516)]
if __name__=='__main__':
 for role,(name,start,end) in enumerate(CUTS):
  Path(name+'.cine').write_text(json.dumps(make(role,end-start),separators=(',',':')))
