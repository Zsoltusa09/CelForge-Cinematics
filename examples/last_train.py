"""The Last Train. Emit editable CelForge Cinematics commands. No rasterization."""
import random,json,math
from pathlib import Path
random.seed(13)
R=random.randint
s=dict(version=3,w=960,h=540,frames=288,fps=24,ambient=[.52,.62,.92],fog=[.019,.032,.066],water=386,rain=1180,
       surfaces=[[0,0,.7,0,1.9],[-.57,-.3,.3,.11,0],[.68,.1,.7,.01,0],[0,-.7,.22,.45,0],[0,0,.9,0,.64]],
       camera=[[0,-9,0],[220,6,-3],[287,7,-3]],wind=[[0,-80,0],[65,-70,0],[106,-400,-30],[140,-200,0],[222,-520,-60],[287,-320,0]],chains=[],layers=[],lights=[])
def layer(name,z,keys=None,show=None):
 global a
 a=[];s['layers'].append(dict(name=name,z=z,paint=a,keys=keys or [],range=show))
def put(kind,c,p,m=0):a.append([kind,c,[round(i) for i in p],m])
def b(c,x,y,w,h,m=0):put('rect',c,[x,y,w,h],m)
def o(c,x,y,w,h,m=0):put('oval',c,[x,y,w,h],m)
def l(c,x,y,u,v,m=0):put('line',c,[x,y,u,v],m)
def p(c,*ps,m=0):put('poly',c,ps,m)
def glow(x,y,r,rgb,keys=None,kind='area'):
 s['lights'].append(dict(kind=kind,keys=keys or [[0,x,y]],height=r*.38,radius=r,rgb=rgb))
def mix(c,d,f):return ''.join('%02x'%round(int(c[i:i+2],16)*(1-f)+int(d[i:i+2],16)*f) for i in (0,2,4))
ink='0d1222';iron='1b2435';brass='af7249';gold='ffd485';white='fff2b0'
layer('indigo to apricot',.03)
for i in range(120):
 b(mix('202555','ee9174',(i/119)**1.7),-20,3*i,1000,3,5)
for i in range(110):
 x,y=R(0,970),R(55,245);b('66497652',x,y,R(11,170),R(1,4))
o('ffefb9',719,118,46,46,1)
for x,y in [(680,151),(746,137),(703,154)]:b('bfa0ac',x,y,59,2)
layer('slate rooftops',.13)
for x in range(-10,990,22):
 y=R(214,270);b('403952',x,y,22,125);p('393451',x-3,y,x+10,y-15,x+25,y)
 b('37344f',x+2,y-19,4,14)
 for j in range(3):
  for i in range(2):b(random.choice(['8e6e71','ffc26b','45405c']),x+i*8+5,y+5+j*13,4,7)
for x,h in [(530,85),(602,52),(849,96)]:
 b('343350',x,245-h,24,h+32);p('332d47',x-5,245-h,x+12,190-h,x+29,245-h)
 b('30334d',x+11,178-h,2,24)
 for j in range(3):b('ffbf78',x+5+6*j,251-h,3,9)
# Spires and stained glass around each belfry
 for u in [-1,1]:
  l('966476',x+12,190-h,x+12+u*16,245-h)
  b('24273f',x+12+u*10,244-h,2,h+30)
  b('1e2740',x+12+u*13,236-h,2,12)
 b('80607a',x-2,245-h,29,2);b('201f35',x-1,264-h,27,3)
 o('27233f',x+5,269-h,14,14);o('d88054',x+7,271-h,10,10)
 l(ink,x+12,276-h,x+12,272-h);l(ink,x+12,276-h,x+15,277-h)
 for j in range(3):b('e5ab78',x+4+j*7,291-h,2,13)
for x in range(5,965,19):
 b('322540',x,281,1,16);l('322540',x,282,x+9,288);l('322540',x+9,288,x+19,282)
layer('opposite platform',.27)
b('283148',-15,295,995,100)
for x in range(10,980,60):
 b(iron,x,268,3,43);b('937063',x,268,1,44);o('ffcb7c',x-2,263,7,9,1)
for y in [308,318,336,355]:b('8692a9',-10,y,980,2,4);b(ink,-10,y+2,980,4)
# Monotone cubic approach. The drive pins use the same distance as the train.
def engine(t):
 keys=[(0,1030,-.55),(84,925,-2.1),(160,656,-3.1),(233,490,-1.62),(288,437,-.18)]
 for (a,x,v),(b,y,w) in zip(keys,keys[1:]):
  if t<=b:
   u=(t-a)/(b-a)
   return x+(y-x)*u*u*(3-2*u)+(b-a)*u*(1-u)*((1-u)*v-u*w)
rail=[[i*.4,engine(i*.4),0] for i in range(720)]
layer('night express',.36,rail)
b('18243a',87,220,570,108);b('b17744',80,290,590,4)
for x in range(100,670,34):
 b(ink,x,232,30,47);b('ffad51',x+3,235,24,39,5);b('784238',x+6,258,8,16);b('633d3a',x+14,235,2,40)
for x in range(26,660,54):
 o(ink,x,303,46,46);o('61505a',x+4,307,38,38);o(iron,x+7,310,32,32);o(brass,x+18,321,10,10)
b(ink,0,280,610,37);b('81382e',2,310,600,7)
b('202739',16,225,96,72);b('526078',15,229,100,4,4);b(ink,24,192,21,42);b(iron,19,189,32,9)
b('111322',70,187,74,112);b('344155',64,184,85,6);b('feac57',80,199,24,30,1);b('ef9356',109,199,24,30,1)
for i,c in enumerate([ink,'82604a','293447','141d30','393f50']):
 o(c,i*3,223+i*3,78-6*i,79-6*i)
o(brass,20,245,34,34);o(white,24,249,26,26,1);b('f2b059',6,303,66,2)
# Brass bands, safety valves, cab windows, boiler rivets and wheels
for xx in range(148,665,34):
 b('493041',xx-13,223,33,3);b('825345',xx-13,227,35,2)
 b('b3734c',xx-12,237,1,40);b('783732',xx-10,248,27,2)
 b('ed9040',xx-9,239,24,3);b('72433a',xx-10,273,27,5)
 b('945439',xx-12,283,31,2);b('955940',xx-10,298,23,1)
 if xx%5:
  offset=xx%9-5
  seat=xx%7
  o('543039',xx+offset,251+seat,8,10)
  if seat%2:b('402039',xx+offset-3,252+seat,14,2)
  p('452338',xx+offset-3,274,xx+offset-2,263+seat,xx+offset+4,259+seat,xx+offset+10,265,xx+offset+11,274)
 for d in range(4):b(brass,xx-12+8*d,312,2,2)
for u in [24,42]:
 b('6d4b42',u,198,2,25);b('c28050',u,201,2,4)
b('b57047',18,190,35,2);b('533c3e',24,217,21,3)
for xx in [77,106,133]:
 b(brass,xx,195,2,38);b('352138',xx,204,29,2)
b('754436',71,190,73,4);b('e59f59',69,189,74,1)
o('593136',81,249,49,26);o('bf7843',83,251,45,22);o('4c2631',85,253,41,18)
digits=['111101101101111','010110010010111','111001111100111','111001111001111']
for i,digit in enumerate([1,0,2,3]):
 for j,q in enumerate(digits[digit]):
  if q=='1':b('efbf6d',91+i*8+j%3*2,257+j//3*2,2,2)
for j in range(24):
 u=2*j*math.pi/24;xx=38+30*math.cos(u);yy=262+30*math.sin(u)
 o('a9734d',xx,yy,3,3);b('edb778',xx,yy,1,1)
for xx in range(10,146,11):
 b('864237',xx,292,5,17);b('cc7d47',xx,292,2,16)
for frame in range(192,720,2):
 t=frame*.4
 pos=engine(t)
 layer('crank '+str(frame),.36,[[0,pos,0],[t+.4,engine(t+.4),0]],[t,t+.4])
 phase=(pos-1030)/23
 for xx in range(49,675,54):
  if pos+xx>1000:break
  for j in range(8):
   r=j*math.pi/4+phase
   l('684649',xx,326,xx+16*math.cos(r),326+16*math.sin(r))
  o(brass,xx-5,321,10,10);o(iron,xx-2,324,4,4)
 u=49+10*math.cos(phase);v=326+10*math.sin(phase)
 b('71535a',u,v,217,4);b('be8462',u,v-1,217,1)
 for w in range(5):o(brass,u+w*54-2,v-2,5,5)
for j in range(24):
 x=R(0,450);y=R(115,183);r=R(30,108)
 layer('steam '+str(j),.35,[[t,engine(t)+34+x+12*math.sin(j+t*.037),42-t*.27+7*math.sin(j+t*.043)] for t in [*range(0,288,5),288]])
 for k in range(14):
  o('ccc5cb12',R(-30,60),y+R(-15,20),r*.67,R(7,22))
for j in range(17):
 layer('haze '+str(j),.42,[[0,990+j*21,0],[150,700+j*21,0],[287,310+j*24,0]])
 for k in range(14):
  o('c3c4ce10',R(0,40),R(322,354),R(26,112),R(6,23))
layer('rain glazed paving',.59)
for j in range(182):
 b(mix('64607a','182039',j/181),-25,360+j,1020,1,4 if j%11==0 else 0)
for y in (364,372,386,405,434,472,521):
 b('171f37',-20,y,1000,2);b('8985a4',-20,y+2,1000,1)
for x in range(-900,2000,110):l('24263a',480+(x-480)*.18,360,x,549)
for j in range(1400):
 x,y=R(-9,970),R(365,542);b(random.choice(['fbb97965','eaa17142','6cb7e352','070d285d']),x,y,R(2,30),1)
for x in [128,397,792]:
 for j in range(95):
  y=R(366,542);b('ffc7758a',x+R(-32,26),y,R(1,23),1,5)
# Glazed steel canopy. Receding mullions cast shadows down the glass.
layer('blue hour • canopy glass',.61)
p('10152a',-20,-20,990,-20,990,20,400,137,-20,239)
s['surfaces'].extend([[.11,.48,.52,.06,0],[-.27,.23,.49,.09,0],[0,.65,.7,.04,0]])
for i in range(-5,21):
 x=i*52-20
 # converge at a vanishing point beyond the upper right
 def pane(u,v):
  a=x+52*u
  d=1-.00086*a
  return a+v*126*d,v*(184-.178*a)-3
 def glass(col,u,v,w,h,m=0):
  p(col,*pane(u,v),*pane(w,v),*pane(w,h),*pane(u,h),m=m)
 def rib(col,u,v,w,h):
  l(col,*pane(u,v),*pane(w,h))
 shade=['303755','384466','333d58','28314d'][i%4]
 glass(shade,0,-.05,1,1,6)
 for j in range(13):
  f=j/13
  warm=max(0,1-abs(x+101-415)/215)+.7*max(0,1-abs(x+80-124)/175)
  c=mix(shade,'a16c68' if warm>.45 else '748aaa',(.2+.46*warm)*f*f)
  glass(c,.04,f,.96,(j+1)/13,6)
 glass('151b31',0,0,.07,1)
 glass('1e233980',.07,0,.18,1)
 glass('b8cff332',.23,.03,.29,.94)
 rib('637496',.1,0,.1,1)
 rib('a5b4cf69',.36,.06,.36,.91)
 for v in [.32,.69,.97]:
  glass('131b30',0,v-.027,1,v+.018)
  rib('8294ae',.06,v+.02,.91,v+.02)
  rib('a97b6c',.06,v-.033,.93,v-.033)
  rib('ffe0ad',.07,v-.033,.15,v-.033)
# Shaded ironwork below the glazing. Gold catches just the lower bevel.
layer('blue hour • lattice and ribs',.65)
for z in [0,30,44]:
 def beam(x,offset):return 230-x*.22-z+offset
 p('0d1226',-20,beam(-20,-6),990,beam(990,-6),990,beam(990,2),-20,beam(-20,2))
 for k,c in [(-5,'424662'),(-2,'232941'),(0,'875c4a'),(1,'d49a66')]:
  l(c,-20,beam(-20,k),990,beam(990,k))
for i in range(35):
 x=i*32-20;y=229-x*.22
 for h,c in [(0,'101326'),(1,'191d31'),(2,'9c7158')]:
  l(c,x+h,y,x+16+h,y-32);l(c,x+16+h,y-32,x+32+h,y-7)
 o('121629',x-4,y-5,9,8);o('a57754',x-2,y-4,5,4);b('ffdb9a',x-1,y-4,2,1)
for x,y,r,c in [(103,140,159,[3.2,1.42,.45]),(394,111,181,[2.8,1.25,.44]),(796,54,151,[2.4,1.1,.55]),(565,-12,217,[.44,.81,1.75]),(205,-8,152,[.32,.56,1.28])]:
 glow(x,y,r,c)
for x in [30,211,456,902]:
 y=221-x*.22
 for d,w,c in [(-14,28,ink),(-10,6,'495168'),(-4,3,'95654d'),(8,3,'454357')]:
  b(c,x+d,y,w,382-y)
 for j in range(5):b([ink,brass,iron,ink,'584455'][j],x-24+j*2,y+5*j,48-j*4,5)
 b(ink,x-23,345,46,39);b('7f5650',x-24,345,48,3)
 for side in (-1,1):
  for k in range(4):l(iron,x+side*12,y+90+k,x+side*85,y-17*side+k)
  for k in range(11):o(brass,x+side*(21+5*k),y+68-5*k-side*2*k,3,3)
 for zz in [y+39,y+44,317,323,348,354,369,375]:
  b('191525',x-18,zz,36,5);b('875744',x-17,zz+1,34,1);b('d99259',x-14,zz+1,6,1)
 for uu in (-1,1):
  for j in range(3):
   u=x+uu*(25+16*j);v=y+14-uu*j*4
   o(iron,u-8,v-8,16,16);o('926150',u-6,v-6,12,12);o('292838',u-5,v-5,10,10);o(brass,u-2,v-2,4,4)
  for v in range(round(y+57),311,28):
   b('42333c',x+uu*7,v,2,13);b('bc7450',x+uu*7,v,1,2)
def lamp(x,y):
 b(ink,x-2,-10,5,y+12);p(ink,x-21,y+12,x,y-6,x+22,y+12)
 b(brass,x-20,y+11,41,3);p(ink,x-16,y+14,x+17,y+14,x+11,y+49,x-10,y+49)
 p('ffb24c',x-13,y+15,x+14,y+15,x+8,y+45,x-7,y+45,m=1)
 b(white,x-7,y+16,13,26,1);b('603431',x-5,y+13,2,33);b('603431',x+5,y+13,2,33)
 b(brass,x-12,y+46,25,3);o(ink,x-4,y+49,9,8);glow(x,y+30,183,[3.2,1.18,.27])
 for i in [1,-1]:
  l('ffb558',x+i*16,y+11,x,y-5)
  l('ca6436',x+i*14,y+16,x+i*7,y+44)
  l('914027',x+i*11,y+16,x-i*8,y+44)
  b('b76b3d',x+i*4,y-8,2,10)
 b(ink,x-7,y-9,15,3);b(gold,x-10,y+47,19,1);o(brass,x-2,y+50,4,5)
for x,y in [(127,222),(402,149),(791,93)]:lamp(x,y)
# enamel dial and roman ticks
for r,c in [(59,ink),(54,brass),(51,iron),(47,'edbe80'),(42,'ffdc99')]:o(c,265-r,111-r,2*r,2*r)
for j in range(60):
 t=j*math.pi/30;u=34 if j%5==0 else 40
 l(iron,265+u*math.sin(t),111+u*math.cos(t),265+44*math.sin(t),111+44*math.cos(t))
for d in (-1,0,1):l(ink,265,111+d,247,90+d);l(ink,265,111+d,294,95+d)
o(brass,260,106,10,10);b(ink,261,8,8,48)
# Turned brass clock case and numerals
for j in range(96):
 u=j*math.pi/48;xx=265+56*math.sin(u);yy=111+56*math.cos(u)
 b('efb468' if j%2==0 else '673939',xx,yy,2,2)
for j,v in enumerate(['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI']):
 angle=j*math.pi/6;xx=265+27*math.sin(angle)-2*len(v);yy=108-27*math.cos(angle)
 for i,c in enumerate(v):
  z=xx+4*i
  if c=='I':b('532b2a',z+1,yy,1,7)
  else:
   l('532b2a',z,yy,z+(3 if c=='X' else 2),yy+6)
   l('532b2a',z+3,yy,z+(0 if c=='X' else 2),yy+6)
for x in [252,275]:
 b(iron,x,2,4,56);b(brass,x,2,1,54)
 for y in range(4,52,9):b('9e6543',x-1,y,6,2)
# Hanging enamel with a hooded picture light and raised letters.
for u in [59,145]:
 b(ink,u-2,49,6,78);b('93674e',u-1,49,1,74);b('d6a467',u-1,100,2,21)
 for v in [65,90,111]:b(ink,u-4,v,10,5);b('b98156',u-3,v,7,1)
b('0a1125',32,117,158,54);b('774532',34,118,154,50)
b('d09358',35,119,152,47);b(ink,37,120,148,45)
for v in range(41):
 b(mix('485064','111d33',math.sqrt(v/41)),39,122+v,144,1,6)
b('f7bf76',37,119,147,1);b('966342',39,164,144,1)
b(ink,59,107,105,10);b('915742',61,108,101,5)
b('e09f5b',65,108,93,1);b('352335',55,112,113,5)
b('ffc16b',60,115,103,3,1);b('fff2bd',67,116,88,2,1)
glow(111,118,102,[3.15,1.28,.32])
for xx in [43,176]:
 for yy in [125,157]:
  o(ink,xx-1,yy-1,5,5);o('c98e4c',xx,yy,3,3);b('ffe3a2',xx,yy,2,1)
letters={'P':'111101111100100','L':'100100100100111','A':'010101111101101','T':'111010010010010','F':'111100110100100','O':'111101101101111','R':'110101110101101','M':'1000111011101011000110001','2':'111001111100111'}
u=48
for c in 'PLATFORM 2':
 if c==' ':u+=6;continue
 pix=letters[c];w=len(pix)//5
 for j,k in enumerate(pix):
  if k=='1':
   b('ffda95',u+j%w*3,135+j//w*3,3,3)
   if j<w or pix[j-w]=='0':b('fff2cd',u+j%w*3,135+j//w*3,3,1)
 u+=3*w+3
for yy in [128,155]:b('b67947',53,yy,118,1)
# hand laid planks and luggage
for x in [45,760]:
 for j in range(5):
  b('412734',x,319+10*j,115,9);b('ae6943',x,319+10*j,115,2)
 for u in (x+10,x+99):b(ink,u,328,5,71)
for i,(x,y) in enumerate([(99,359),(136,379),(781,366),(830,388),(47,402)]):
 b(ink,x+17,y-5,16,6);b(ink,x,y,55,33);b('713d31',x+2,y+2,51,28);b('d88248',x+2,y+3,50,2)
 for u in (x+10,x+43):b('352235',u,y,5,32);b(gold,u,y+8,5,4)
 for d in (-1,1):
  u=x+26+22*d
  b('482730',u,y+1,3,29);b('d4955d',u,y+2,1,12)
  b('ca874d',u-2,y+23,7,5)
 for j in range(5):b('bb7347',x+16+j*4,y+25,2,1)
 b('301b28',x+25,y+8,8,6);b(brass,x+26,y+9,6,4)
 if i%2:p('e3b377',x+17,y+8,x+22,y+10,x+19,y+20,x+13,y+17)
# Riveted trunks with curved metal lids at the ends of the benches
for x,y in [(7,354),(170,358),(575,346),(874,350)]:
 o('15172baa',x-11,y+34,64,7);b('171b2c',x,y,44,37);p('563435',x,y+4,x+4,y-4,x+40,y-4,x+44,y+4)
 b('7c4939',x+2,y+5,40,28);b('af6441',x+2,y+6,39,2)
 for j in [5,33]:
  b('2a1c2a',x+j,y-4,5,39);b(brass,x+j,y+6,5,6)
  for yy in (0,10,27):b('d69658',x+j+1,y+yy,1,1)
 b(gold,x+20,y+7,5,5)
# Trailing leaves frame the ironwork and catch the edge of the gaslight.
vines=random.Random(44)
for root,top in [(24,184),(182,65),(856,16),(917,54),(953,-3)]:
 for j in range(5):
  phase=j+root%6
  layer('trailing ivy '+str(root)+'-'+str(j),.65,[[0,0,0],[79,0,0],[102+phase,-2,-1],[132+phase,0,0],[191,0,0],[217+phase,-3,-1],[249+phase,0,0]])
  x=root+vines.randint(-18,20);y=top-8
  for k in range(vines.randint(5,14)):
   u=x+vines.randint(-4,4);v=y+vines.randint(4,8)
   l('141629',x,y,u,v);side=(-1)**k
   p('132232',u,v,u+side*7,v-2,u+side*11,v+6,u+side*5,v+6)
   l('547463' if k%3 else '9a8757',u+side*2,v,u+side*8,v+3)
   x,y=u,v

# A painted UV atlas per person. Every face corner refers to a vertex in
# the same indexed body. The atlas never receives spatial animation keys.
def offset(paint,x,y):
 for kind,col,pts,m in paint:
  for i in range(0,2 if kind in ('rect','oval') else len(pts),2):
   pts[i]+=x;pts[i+1]+=y

def quad(out,top,bottom,u,v,w,h):
 a,b=top;c,d=bottom
 out.extend([([a,b,c],[[u,v],[w,v],[u,h]]),([c,b,d],[[u,h],[w,v],[w,h]])])

def surface(size,triangles,poses,eyelids=None):
 s['layers'][-1]['mesh']=dict(size=size,triangles=triangles,poses=poses,eyelids=eyelids or [])

for i,(x,y) in enumerate([(57,382),(183,380),(502,377),(546,374),(856,379)]):
 layer('commuter '+str(i),.74)
 o('0e1326aa',x-24,y-5,49,7)
 for u in (-8,4):b(ink,x+u,y-34,6,34);b(ink,x+u,y-4,10,4)
 start=[89,151,108,187,209][i]

 col=['793939','232339','88624c','415363','493042'][i]
 p(col,x-9,y-74,x+7,y-73,x+13,y-48,x+16,y-20,x-15,y-20,x-12,y-62)
 p('151a31',x-9,y-72,x-4,y-56,x-8,y-22,x-15,y-21)
 l('c5855a',x+8,y-71,x+12,y-45);l(ink,x+3,y-66,x+6,y-23)
 o('c7805b',x-8,y-93,17,22);o(ink,x-10,y-96,16,19);b(ink,x-10,y-94,17,6)
 if i%2:b(ink,x-13,y-91,27,3)
 if i==2 or i==0:
  b(brass,x+15,y-111,2,70);o(ink,x-35,y-118,88,26);b('885564',x-24,y-115,61,3)

 # Individual passenger profiles, cuff, coat back and hat
 p('cf8862',x+3,y-89,x+7,y-88,x+10,y-83,x+7,y-82,x+6,y-75,x+2,y-78)
 b(ink,x+5,y-85,3,1);l('67383a',x+6,y-80,x+8,y-80)
 l('87564b',x-8,y-89,x-2,y-92)
 p('292332',x-8,y-73,x+5,y-76,x+10,y-68,x-5,y-62)
 l(['d79263','8890a0','e3b16c','cb7345','a4796a'][i],x-8,y-70,x+7,y-66)
 p('202138',x-10,y-64,x-3,y-69,x+1,y-53,x+12,y-49,x+11,y-43,x-4,y-47)
 l('85625a',x-8,y-62,x-5,y-51);b('b87450',x+11,y-49,5,4)
 for j in range(3):b('aa7653',x+3,y-59+j*7,2,2)
 b('302130',x-12,y-41,25,4);b('916042',x+4,y-41,5,3)
 l('b37252',x-9,y-23,x+11,y-22)
 if i in (0,2):
  p('302339',x-35,y-106,x-23,y-118,x+6,y-127,x+32,y-123,x+53,y-106)
  for k in range(5):l('a65f58' if i==0 else '726183',x+7,y-126,x-33+k*21,y-106)
  b(ink,x+6,y-131,2,8)
 if i in (1,4):
  b(ink,x-9,y-103,17,12);b('8b5248',x-9,y-95,17,3);b(ink,x-14,y-92,29,3)
 if i==3:
  b('422738',x+9,y-40,16,14);b('ae6943',x+10,y-39,14,3);l(ink,x+15,y-46,x+15,y-38)


 # Different cuts, hat silhouettes and stance widths at platform depth.
 if i in (0,2):
  p('39283f',x-11,y-47,x+8,y-48,x+22,y-8,x-22,y-8)
  for j in range(5):l(col,x-9+j*4,y-42,x-16+j*8,y-11)
  l('b4744d',x-18,y-10,x+18,y-10)
  o('3a2031',x-15,y-91,12,14)
  l('b3463d',x-9,y-75,x+7,y-68)
 elif i==3:
  p('542634',x-11,y-92,x-3,y-101,x+6,y-100,x+11,y-91)
  l('c57143',x-10,y-92,x+8,y-92)
  l('b98162',x-12,y-39,x+2,y-69)
 else:
  p('372635',x-10,y-39,x+13,y-44,x+16,y-21,x-13,y-19)
  l('c48759',x-8,y-40,x+10,y-42)
  p('744146',x-10,y-73,x+7,y-68,x-5,y-63,x-17,y-47)
  l('ecbe7c',x+5,y-69,x-8,y-71)
 offset(a,50-x,140-y)
 triangles=[];poses=[]
 for j,(lo,hi) in enumerate([(0,71),(71,108),(108,148)]):
  quad(triangles,[2*j,2*j+1],[2*j+2,2*j+3],0,lo,112,hi)
 for f in [0,start,start+12+i,start+31+i,start+60,287.6]:
  shift=[-2,3,1,-3,2][i] if start<f<start+58 else 0
  points=[[x+u+round(shift*q),y+v] for v,q in [(-140,1),(-69,1),(-32,.4),(8,0)] for u in (-50,62)]
  poses.append([round(f*2.5),points,False])
 surface([112,148],triangles,poses)
BLINKS=[[34,129,198,274],[46,83,159,257],[26,113,215,267]]
from portraits import face

def portrait(role):
 # Re-ink the same model at game scale. Collapse repeated samples where the
 # close-up drawing has more control points than the wide shot has pixels.
 sign=-1 if role==2 else 1
 def xy(u,v):
  return (round((u-182)*.209)*sign,round((v-106)*.209)-213)
 for kind,col,pts,m in face(role):
  if kind in ('oval','rect'):
   u,v,w,h=pts
   if w+h<13:continue
   x,y=xy(u if sign>0 else u+w,v)
   put(kind,col,(x,y,max(1,w*.209),max(1,h*.209)))
  else:
   out=[]
   for pt in zip(pts[::2],pts[1::2]):
    q=xy(*pt)
    if not out or q!=out[-1]:out.append(q)
   if len(out)>=(3 if kind=='poly' else 2):
    put(kind,col,[k for q in out for k in q])
 p('402335',sign*4,-216,sign*10,-219,sign*16,-218,sign*17,-216,sign*10,-217)
 l('e2bf9a',sign*9,-214,sign*15,-214)
 b('251726',sign*13-(1 if sign<0 else 0),-215,2,2)
 b('ffe29d',sign*14,-215,1,1)
 l('59283b',sign*12,-201,sign*19,-202)
 return ['a7644b','d88360','b1654d'][role]

def ease(t,start,end):
 u=max(0,min(1,(t-start)/(end-start)))
 return u*u*(3-2*u)

def beat(t,a,b,c,d):
 return ease(t,a,b)-ease(t,c,d)

# World distances, in pavement pixels. A short last step takes out momentum.
LAND=[0,11,22.6,34,46.3,59,73]
CONTACTS=[-234,-198,-154,-111,-70,-32,-18,18]
def arrival(t):
 return pose(list(zip(LAND,[-216,-176,-134,-91,-51,-18,0]))+[(77,1.2),(85,0)],t)[0]

def gait(t):
 i=sum(t>=k for k in LAND[1:-1])
 return i,min(1,(t-LAND[i])/(LAND[i+1]-LAND[i]))

def footfall(t,near):
 step,phase=gait(t)
 if (step%2==0)!=near:return CONTACTS[step+1],0
 # Both soles share the load at each end of the swing.
 q=max(0,min(1,(phase-.1)/.8))
 return (CONTACTS[step]+(CONTACTS[step+2]-CONTACTS[step])*ease(q,0,1),
         (14 if step<4 else 8)*math.sin(math.pi*q)**2*(1.3-.6*q))

def polar(origin,degrees,length):
 angle=math.radians(degrees)
 return origin[0]+math.cos(angle)*length,origin[1]+math.sin(angle)*length

def pose(keys,t):
 # Shape-preserving Hermite tangents. Hold a component through a reversal.
 for i,(left,right) in enumerate(zip(keys,keys[1:])):
  if t>right[0]:continue
  span=right[0]-left[0];u=(t-left[0])/span
  def tangent(k,j):
   if k==0 or k==len(keys)-1:return 0
   a,b,c=keys[k-1:k+2]
   before=(b[j]-a[j])/(b[0]-a[0]);after=(c[j]-b[j])/(c[0]-b[0])
   return 2*before*after/(before+after) if before*after>0 else 0
  return [left[j]+(right[j]-left[j])*u*u*(3-2*u)+span*u*(1-u)*((1-u)*tangent(i,j)-u*tangent(i+1,j)) for j in range(1,len(left))]
 return keys[-1][1:]


def paint_person(role,coat,light,trim):
 lady=role==1;guard=role==2
 if lady:
  p(ink,-23,-120,23,-120,35,-78,54,-21,31,-13,-23,-10,-61,-15,-33,-70)
  p(coat,-22,-114,21,-114,34,-70,51,-22,27,-16,-23,-13,-56,-17,-32,-65)
  for i in range(-4,5):
   u=i*5;v=i*11;h=-17-abs(i)
   p('102539',u,-104,v-8,h,v+4,h,v-1,h-25)
   p(light,u+3,-96,v+1,h-7,v+5,h-3,v+5,h-21,m=2)
   l('4fa1a0',v+3,h-9,v+2,h-15)
  for i in range(17):
   u=i*6-50;v=-19-round(abs(u)*.09)
   l('bf8e58',u,v,u+6,v);l('73ad96',u,v-4,u+2,v-2);l('77ad9a',u+2,v-2,u+5,v-6)
 # Three silhouettes: a belted travelling ulster, fitted walking dress
 # and a double-breasted railway tunic.
 hem=[-40,-102,-77][role]
 edge=['a26c59','427879','6e7690'][role]
 dark=['291c2c','102237','121c33'][role]
 p(ink,-16,-200,12,-199,36,-181,28,-127,39,hem,5,hem+4,0,hem-12,-6,hem+5,-43,hem,-29,-126,-38,-180)
 p(coat,-15,-197,12,-196,33,-181,25,-124,36,hem-2,7,hem,1,hem-21,-9,hem+2,-40,hem-3,-26,-123,-35,-179)
 p(light,-29,-179,-14,-191,-7,-163,-13,-143,-20,-135,-15,-129,-22,-123,-22,-152,m=2)
 p(dark,-35,hem,-24,-118,-3,-122,-16,-105,-31,hem-4)
 p(light,22,-127,34,hem-5,24,hem-4,17,-92,21,-105,m=3)
 l(edge,-37,hem-5,-10,hem-2);l(brass,9,hem-3,33,hem-6)
 p(dark,-12,-193,13,-194,19,-176,5,-133,-19,-168)
 p('cfac87',-7,-191,10,-191,2,-159)
 p('5c2c32',-4,-181,5,-181,2,-173,5,-164,3,-155,-1,-167)
 p(light,-16,-196,-29,-183,-19,-177,-24,-169,0,-134,-8,-168,m=2)
 p(light,14,-193,25,-180,18,-175,21,-168,5,-141,10,-171,m=3)
 l(edge,19,-167,5,-140)
 p(dark,27,-172,26,-129,9,-122,17,-140)
 for yy in (-150,-135,-124):
  l(dark,-25,yy,-10,yy+4);l(light,12,yy+3,23,yy-3)
 if guard:
  for i in range(5):
   for j in [-9,10]:
    o(ink,j-1,-146+i*11,6,6);o(brass,j,-145+i*11,4,4);b(white,j,-145+i*11,2,1)
  for j in range(22):b(gold,3+j,-148+round(math.sin(j*.15)*6),1,2)
  for i in range(3):b(['af3136','e1b453','789496'][i],11+4*i,-162,4,5)
  o(gold,14,-158,6,7)
  p('151f38',-26,-171,-24,-156,-16,-157,-21,-169)
 else:
  b('1d1428',-27,-119,55,11);b('633839',-26,-118,53,6)
  b(brass,-4,-119,15,10);b(gold,-3,-119,12,1);b('2e1b29',-2,-117,11,6);b(gold,4,-114,7,1)
 if lady:
  for k in range(5):
   o(brass,1,-152+6*k,3,3);b(gold,1,-152+6*k,1,1)
  p('702033',-23,-185,-12,-201,18,-194,21,-180,9,-155,-21,-174)
  p('c03e3c',-24,-184,-17,-193,16,-184,18,-179,1,-171)
  l('ed8154',-22,-187,0,-177);l('ed8154',0,-177,14,-180)
  o('9c5e33',-5,-175,13,13);o(gold,-4,-174,11,11);o('0e6266',-2,-172,7,7);b('a4ffdf',-1,-171,3,2)
 if role==0:
  p('281728',-24,-186,-13,-194,24,-116,15,-110)
  p('985036',-22,-185,-14,-190,22,-116,16,-113)
  l('d88d56',-22,-184,15,-115)
  b(gold,-6,-157,11,7);b('633127',-4,-156,7,5)
  for j in (-1,1):
   p(dark,12*j,-98,31*j,-103,33*j,-94,15*j,-91)
   l(edge,13*j,-98,30*j,-102)
   b(brass,22*j,-98,3,3)
 # Close the entire neck opening behind the portrait, then turn the
 # collar over its base. No translation or other transform at the chin.
 p('4a2932',-15,-199,-12,-215,9,-212,13,-192,1,-179,-13,-188)
 p('94543d',-9,-209,6,-203,7,-191,0,-184,-9,-191)
 skin=portrait(role)
 if lady:
  p('742333',-24,-192,-6,-184,17,-191,9,-181,-3,-178,-18,-184)
  l('ef8551',-18,-190,-5,-184)
 else:
  p('342334',-16,-199,-3,-184,10,-196,6,-181,-4,-175)
  p('e7c499',-14,-197,-3,-184,-7,-179)
  p('b39177',-3,-184,10,-195,5,-181)
  l('4a2831',-8,-181,-4,-183)
 if lady:
  # Narrow braid falls across the lapel, stitched into the chest texture.
  p('671935',-21,-191,-15,-189,-9,-165,-21,-127,-17,-161)
  p('be3940',-21,-191,-18,-190,-14,-163,-21,-139,-18,-168)
  l('ed7650',-21,-190,-16,-175)
 offset(a,68,260)
 # Rest-space trousers, heel, sole and lacing.
 for j in range(2):
  first=len(a)
  u=v=0
  p('12172a',u-17,-106,u+14,-107,u+12,-74,u+8,-46,u+12,-25,u+7,-7,u-11,-7,u-15,-43)
  p('30344c',u-13,-85,u+3,-92,u-6,-51,u+6,-56,u-6,-43,u+3,-43,u-9,-27,u-9,-51)
  l('616076',u-13,-67,u-10,-50);l('454362',u-6,-36,u+7,-41)
  p('191324',u-12,-36,u+8,-35,u+9,v-15,u+24,v-8,u+26,v-2,u+20,v,u-12,v)
  p('492b32',u-9,-34,u+5,-34,u+4,v-15,u+19,v-8,u+23,v-4,u+4,v-6,u-8,v-10)
  l('a76c47',u-9,-31,u+6,-31);l('b4744d',u+8,v-11,u+18,v-8)
  b('6d4841',u-10,v-4,33,1);o('050e21b0',u-11,v,39,4)
  for i in range(3):l('926149',u-3,-26+i*4,u+5,-24+i*4)

  o('090b1a85',-17,-2,45,7)
  offset(a[first:],165+52*j,118)
 # Continuous sleeve cloth. Cross sections narrow on the inside of a bend.
 dark=['302232','0f2c3d','18243e'][role]
 for j in range(2):
  first=len(a)
  b(ink,-14,0,28,90)
  b(coat,-13,0,26,89)
  p(dark,12,0,12,88,-4,88,2,69,-4,50,5,45,2,24,7,9)
  p(light,-12,1,1,0,-5,9,-3,21,-8,32,-6,39,-12,41)
  p(dark,10,26,-9,41,4,36,-5,45,12,42)
  p(light,-12,47,-2,43,-5,48,3,50,-10,51,-6,65,-12,71)
  l('8a7b79',-12,9,-11,21);l('93817c',-11,49,-6,48)
  l(dark,-9,61,3,66);l(light,-12,67,-5,64)
  b('17172b',-13,76,26,13);b(coat,-11,78,17,9)
  l(trim,-12,78,11,77);b(gold,-8,82,3,3)
  if guard:
   l(brass,-11,80,10,79)
   p('674731',-14,0,13,0,10,6,-12,4)
   l(gold,-12,1,9,3)
   for q in range(-10,10,4):b(brass,q,4,2,3)
  p('472433',-9,88,7,87,9,97,5,110,-6,110,-8,102)
  p('ba7351',-8,89,6,89,7,96,3,109,-5,108,-7,98)
  p('e49a68',-7,89,2,89,-1,96,0,107,-5,107)
  for q in [-3,0,3]:l('813c36',q,100,q-1,109)
  l('ffd491',-6,92,-5,103)
  p('88432e',3,90,9,94,10,100,6,99,3,95)
  l('efac70',4,91,9,96)
  offset(a[first:],160+44*j,144)
 first=len(a)
 if role==0:
  b(ink,-58,-77,59,43);b('763831',-56,-75,55,38);b('9e5337',-55,-74,53,13,2)
  l('e69c56',-55,-75,-3,-75);b('421f2a',-54,-62,52,2)
  for u in (-50,-12):
   b('392332',u,-75,6,39);b(brass,u,-65,7,8);b('492229',u+1,-64,5,4)
   for j in range(6):b('df8a52',u+1,-58+j*3,1,1)
  b(gold,-31,-63,9,7);b('64352b',-27,-60,2,3)
  for u in (-55,-8):b(brass,u,-42,6,5)
  b(ink,-37,-81,14,8);l(ink,-40,-76,-35,-85);l(ink,-35,-85,-19,-85);l(ink,-19,-85,-14,-76)

  offset(a[first:],308,223)
 if lady:
  l(ink,56,-105,61,-125);l(ink,61,-125,77,-125);l(ink,77,-125,81,-105)
  l(gold,58,-105,63,-124);l(brass,76,-124,79,-105)
  p(ink,49,-96,61,-106,61,-112,76,-112,76,-106,89,-96,84,-91,81,-62,86,-57,84,-53,51,-53,55,-63,52,-92)
  b('8b4e33',62,-110,13,5)
  for i in range(4):b(ink,63+i*3,-109,1,3)
  p(brass,51,-97,66,-105,74,-104,86,-97);b(gold,55,-98,26,2)
  p('ff7733',55,-93,82,-93,78,-62,58,-62,m=1)
  o('ffb837',59,-88,18,24,1);p(white,64,-68,65,-77,70,-85,69,-78,73,-73,72,-68,m=1)
  for xx in (59,76):b('703626',xx,-94,2,32);b(gold,xx+2,-93,1,28)
  l('993934',61,-92,76,-64);l('993934',61,-64,76,-92)
  b(brass,54,-62,29,3);b(gold,56,-62,24,1);b('bc6932',54,-56,28,2)

  offset(a[first:],210,263)
 def grip(px,py,side=1):
  # Separate the thumb mound, first knuckle and hooked fingertips.
  def at(u,v):return px+side*u,py+v
  def shape(col,*points):p(col,*(c for pt in points for c in at(*pt)))
  shape('3b202c',(-9,-5),(-3,-8),(4,-7),(8,-4),(8,1),(5,7),(-1,8),(-7,4))
  shape('95503d',(-7,-5),(-3,-7),(5,-5),(7,-2),(4,6),(-2,6),(-6,3))
  shape('c57952',(-7,-5),(-2,-7),(5,-5),(6,-3),(1,-1),(-1,3),(-7,1))
  shape('e69b68',(-6,-4),(-2,-7),(3,-5),(-1,-4),(-4,-1))
  for j in range(3):
   q=6-j;v=-2+j*3
   l('663334',*at(q-5,v+1),*at(q+1,v))
   l(['f9b979','db8a56','af6446'][j],*at(q-4,v),*at(q,v-1))
  shape('68302b',(-5,0),(-2,-3),(4,-4),(3,-1),(0,0),(-1,3))
  l('efa268',*at(-4,0),*at(2,-3))

 if not guard:grip(278,138,1 if lady else -1)
 xx=68+(-16 if guard else 7)
 return [['rect',skin,[xx,47,9,6],0],['line','582b30',[xx,52,xx+7,52],0]]

# One performance curve per actor. Pelvis, chest, compression, clavicle
# slope, wrist goals relative to each socket, and finger opening.
BEATS=[
 [(0,0,3,0,1,-5,84,6,79,.6),(58,0,3,0,1,-5,84,6,79,.6),
 (72,2,6,3,2,0,85,11,79,.5),(80,1,2,1,1,-6,84,7,78,.52),
 (96,0,1,0,1,-5,84,5,79,.56),(177,0,1,0,1,-5,84,5,79,.56),
 (192,2,3,-1,1,-4,84,4,79,.55),(231,2,3,-1,1,-4,84,4,79,.55)],
 [(0,-2,-1,0,2,1,82,34,67,.62),(126,-2,-1,0,2,1,82,34,67,.62),
 (135,1,2,3,3,4,81,29,70,.59),(141,-1,-1,2,1,3,81,34,60,.58),
 (149,-3,-4,-1,-2,-3,81,48,31,.54),(158,-2,-2,-2,-4,-4,81,58,4,.54),
 (169,0,2,-2,-6,0,81,67,-10,.6),(177,1,2,-1,-5,0,82,66,-8,.6),
 (211,1,2,-1,-5,1,82,66,-8,.6),(221,1,3,0,-4,2,82,68,0,.62),
 (236,-1,1,1,0,3,81,54,38,.62),(249,-2,-2,2,3,1,81,34,68,.59),
 (256,-2,-1,0,2,0,82,32,67,.61),(272,-2,-1,0,2,1,82,34,67,.62)],
 [(0,0,0,0,0,-4,83,-4,81,.57),(194,0,0,0,0,-4,83,-4,81,.57),
 (205,1,2,1,-1,-1,83,-6,81,.5),(211,0,0,1,0,-5,78,-4,81,.55),
 (218,-1,-1,1,1,-20,61,-2,82,.61),(224,-2,-3,0,2,-43,38,1,83,.79),
 (231,-3,-5,-1,4,-73,21,3,84,.95),(237,-3,-5,-1,4,-82,15,4,84,1),
 (244,-3,-4,0,3,-80,16,3,83,.98),(253,-3,-4,0,3,-80,16,3,83,.98),
 (261,-2,-3,1,2,-71,33,2,83,.92),(271,0,0,2,0,-35,69,-1,82,.68),
 (281,1,1,1,-1,-3,84,-5,81,.55),(287.6,0,0,0,0,-4,83,-4,81,.57)]]

def reach(root,dx,dy,side,depth):
 # Resolve a hand target against a rotating elbow plane. Depth is shared
 # between the upper arm and forearm, so their apparent lengths can change.
 d=math.hypot(dx,dy,depth)
 assert 2<d<88,d
 along=(45**2-43**2+d*d)/(2*d*d)
 normal=math.sqrt(45**2-(along*d)**2)
 pole=(side*.74,.35+.69*(1-ease(dy,10,76)),-.58)
 k=sum(q*v for q,v in zip(pole,[dx,dy,depth]))/(d*d)
 axis=[q-k*v for q,v in zip(pole,[dx,dy,depth])]
 z=normal/math.hypot(*axis)
 a,b,c=[along*v+z*q for v,q in zip((dx,dy,depth),axis)]
 return (root[0]+a,root[1]+b),(root[0]+dx,root[1]+dy),c,depth-c

motion={}
def actor(name,x,y,coat,light,trim,role):
 layer(name,.99)
 lids=paint_person(role,coat,light,trim)
 poses=[];lamp=[];records=motion[name]=[]
 for frame in range(720):
  t=frame*.4
  hip,lean,drop,slope,wx,wy,g,h,opening=pose(BEATS[role],t)
  travel=arrival(t) if role==0 else 0
  stride=(1-ease(t,51,74)) if role==0 else 0
  step,q=gait(t)
  phase=math.pi*(step+q)
  swing=math.cos(phase)*stride
  drop+=2.9*math.cos(2*phase-1.08)*stride
  slope+=swing*1.9
  wx+=10*math.cos(phase-.58)*stride
  wy-=swing*swing*1.7
  g-=24*math.cos(phase-.28)*stride
  h-=swing*swing*5
  points=[];legs=[];cloth=[];arms=[]
  def add(u,v):
   points.append([round(x+travel+u,2),round(y+v,2)])
   return len(points)-1
  def point(k):
   u,v=points[k]
   return u-x-travel,v-y
  def pair(cx,cy,width,angle=0):
   return [add(*polar((cx,cy),-angle,d)) for d in (-width,width)]
  rows={}
  cols=(-65,-40,-15,0,15,40,65)
  for v in [-259,-194,-178,-158,-135,-108,-84,-60,-34,-4]:
   row=[]
   for u in cols:
    load=ease(-v,42,175)
    turn=math.sin(math.pi*ease(-v,80,194))
    drag=stride*math.sin(phase-.7)*4*ease(-v,0,50)*(1-load)
    row.append(add(u+hip+(lean-hip)*load+turn*(swing*4+slope*(.9-abs(u)/48))+drag,
                   v+drop*load+slope*u/29*ease(-v,105,178)*(1-ease(-v,178,194))))
   if rows:
    top=list(rows)[-1]
    for j in range(len(cols)-1):
     quad(cloth,rows[top][j:j+2],row[j:j+2],68+cols[j],260+top,68+cols[j+1],260+v)
   rows[v]=row
  for j,side in enumerate((-1,1)):
   foot,rise=footfall(t,j==0) if role==0 else (18*side,0)
   ankle=foot-travel
   knee=(ankle+side*15+hip)*.5+rise*.67+drop*.5
   top=rows[-108][1:3] if j==0 else rows[-108][4:6]
   u=165+52*j
   top_y=10
   for v,cx,cy in [(-52,knee,-52-rise*.6),(-34,ankle,-34-rise),(5,ankle,5-rise)]:
    roll=rise*.35*math.cos(math.pi*q) if v==5 else 0
    bottom=[add(cx+d,cy+roll*d/24) for d in (-18,29)]
    quad(legs,top,bottom,u-18,top_y,u+29,118+v)
    top=bottom;top_y=118+v
   if j==0:stance=[foot,-rise]
  for j,(goal_x,goal_y) in enumerate(((wx,wy),(g,h))):
   top=rows[-178][1:3] if j==0 else rows[-178][4:6]
   root=tuple(sum(z)/2 for z in zip(*map(point,top)))
   depth=8+14*(1-ease(goal_y,48,83))
   elbow,wrist,ez,wz=reach(root,goal_x,goal_y,2*j-1,depth)
   def direction(a,b):return math.degrees(math.atan2(b[0]-a[0],b[1]-a[1]))
   a1=direction(root,elbow);a2=direction(elbow,wrist)
   if a2-a1>180:a2-=360
   if a2-a1< -180:a2+=360
   # Lift the outer clavicle and roll the sleeve cap as the arm opens.
   # The same two points form the chest seam and the upper sleeve edge.
   rot=math.radians(.43*a1)
   for joint,d in zip(top,(-12.5,12.5)):
    points[joint]=[round(x+travel+root[0]+math.cos(rot)*d,2),
                   round(y+root[1]-math.sin(rot)*d,2)]
   u=160+44*j
   top_y=0
   for dist,width in [(5,13),(13,14),(24,13),(30,12),(39,11),(45,11),(52,12),(67,10),(76,9),(88,8)]:
    bend=ease(dist,30,58)
    def line(a,b,f):return tuple(x+(y-x)*f for x,y in zip(a,b))
    cen=line(root,elbow,dist/45) if dist<=45 else line(elbow,wrist,(dist-45)/43)
    if 30<dist<58:
     curve=(dist-30)/28
     cen=line(line(line(root,elbow,30/45),elbow,curve),line(elbow,line(elbow,wrist,13/43),curve),curve)
    bottom=pair(*cen,width*(1-abs(a1-a2)*.001*math.sin(math.pi*bend)),a1*(.43+.57*ease(dist,0,17))+(a2-a1)*bend)
    quad(arms,top,bottom,u-14,144+top_y,u+14,144+dist)
    top=bottom;top_y=dist
   carrying=(role==0 and j==0) or (role==1 and j==1)
   spread=opening if j==0 else .6
   if carrying:
    grip=polar(wrist,90-a2,6)
    # A shared wrist edge continues into the load, keeping the handle pinned.
    follow=math.sin(phase-.7)*stride*3 if role==0 else -2*beat(t,119,135,142,163)+2*beat(t,198,215,223,236)
    # End the sleeve in the palm. Share the next two vertices with the
    # centre of the grip. Texture corners outside that edge stay upright.
    join=pair(*grip,6)
    quad(arms,top,join,155,234,165,240)
    band=[add(grip[0]-34,grip[1]),*join,add(grip[0]+34,grip[1])]
    for d in (-10,12,81):
     width=(-34,-6,6,34)
     row=[add(grip[0]+du+follow*max(0,d)/60,grip[1]+d) for du in width]
     for k in range(3):
      quad(arms,band[k:k+2],row[k:k+2],278+width[k],138+(12 if d==81 else 0),278+width[k+1],138+d)
     if d==12:band=row
    if role==1:lamp.append([t,x+grip[0]+follow*.8,y+grip[1]+47])
    tip=grip
   else:
    angle=a2+(a1-a2)*.16-(10*beat(t,213,231,256,274) if role==2 and j==0 else 0)
    for d,w in [(9,9),(22,7)]:
     tip=polar(wrist,90-angle,d*(.55+.45*spread))
     bottom=pair(*tip,w,angle)
     quad(arms,top,bottom,u-11,144+top_y,u+11,232+d)
     top=bottom;top_y=88+d
   if j==(1 if role==1 else 0):
    def world(pt):return [pt[0]+travel,pt[1]]
    records.append(dict(shoulder=world(root),elbow=world(elbow),wrist=world(wrist),tip=world(tip),
      upper_depth=ez,depth=wz,foot=stance,planted=stance[1]>-.001,head=world((lean,-207+drop)),torso=world((lean,drop)),
      pelvis=world(point(rows[-108][3])),opening=spread,profile='left' if role==2 else 'right',
      drawing=frame,**({'contact':world(grip)} if carrying else {})))
  if frame==0:faces=legs+cloth+arms
  shut=any(c<=t<c+2.4 for c in BLINKS[role])
  # Keep a single pose at either end of a hold.
  if len(poses)>1 and poses[-2][1:]==poses[-1][1:]==[points,shut]:
   poses.pop()
  poses.append([frame,points,shut])
 surface([320,264],faces,poses,lids)
 if lamp:glow(x+68,y-78,156,[4.7,1.5,.32],lamp)

# Signals and overhead wiring
layer('telegraph wires',.68)
for j in range(3):
 for x in range(463,899,4):
  y=135+j*9-(x-463)*.2+math.sin((x-463)*math.pi/438)*24
  l('292339',x,y,x+4,y-.8+math.cos((x-463)*math.pi/438)*.7)
for x in [203,447,893]:
 for j in range(15):
  b('856759',x,221+j*8,3,2)

actor('station master',714,463,'202a45','46587a','d8a953',2)
actor('traveller',275,487,'442938','854839','c0623e',0)
actor('lantern bearer',412,501,'0d3844','287176','c04335',1)
glow(0,0,321,[1.45,.93,.52],[[t,x+38,261] for t,x,y in rail],'point')
glow(318,256,113,[1.34,.66,.28])
glow(397,286,79,[.53,.32,.23])
glow(689,234,120,[1.12,.7,.43])
glow(265,111,135,[1.15,.66,.2])
glow(120,326,168,[1.8,.82,.22])
# Convert frame numbers once, preserving inclusive ranges and sub-frame curves.
for item in s['layers']+s['lights']+s['chains']+[s]:
 for key in ('root','keys','wind','camera'):
  if key in item:item[key]=[[round(t*2.5),x,y] for t,x,y in item[key]]
 if item.get('range'):item['range']=[round(t*2.5) for t in item['range']]
s.update(frames=720,fps=60)

assert len(s['layers'])<=2048
Path('last-train.motion.json').write_text(json.dumps(motion,separators=(',',':')))
Path('last-train.cine').write_text(json.dumps(s,separators=(',',':')))

# Keep the wide master for checking hidden movements and the cut for delivery.
from portraits import make, CUTS
s['inserts']=[]
for role,(name,start,end) in enumerate(CUTS):
 insert=make(role,end-start)
 Path(name+'.cine').write_text(json.dumps(insert,separators=(',',':')))
 s['inserts'].append(dict(name=name,start=start,shot=insert))
Path('departure.cine').write_text(json.dumps(s,separators=(',',':')))
