"""Generate stereo ambience and mux the CelForge PNG sequence. Requires NumPy, SciPy and FFmpeg."""
from pathlib import Path
import sys,subprocess
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io.wavfile import write
out=Path(sys.argv[1]).resolve()
rate=48000
T=216/30
rng=np.random.default_rng(763)
def noise(n,lo,hi):
 x=sosfilt(butter(2,[lo,hi],fs=rate,btype='bandpass',output='sos'),rng.normal(size=n))
 return x/np.std(x)
t=np.arange(round(T*rate))/rate
n=len(t)
sound=np.zeros((n,2))
def send(time,x,pos=0):
 i=round(rate*time)
 m=min(len(x),n-i)
 sound[i:i+m]+=x[:m,None]*np.sqrt([1-pos,1+pos])
# low distant street, open rain and individual drops
send(0,noise(n,40,175)*.017)
for c in range(2):
 sound[:,c]+=(.018*noise(n,440,2800)+.011*noise(n,2800,11000))*(.96+.06*np.cos(1.7*t+c))
for j in range(2800):
 a=rng.uniform(0,T);k=rng.uniform(650,6100);dur=rng.uniform(.004,.038)
 u=t[:int(rate*dur)]
 sig=(np.sin(2*np.pi*k*(u+6*u*u))+.45*rng.normal(size=len(u)))*np.exp(-5*u/dur)
 send(a,sig*.07*rng.random()**3,rng.uniform(-1,1))
for sec,direction in [(1.74,-1),(5.48,1)]:
 v=t-sec
 bed=noise(n,55,225)*.037+noise(n,520,5700)*.023+.019*np.sin(2*np.pi*(116*t-6*np.log(np.cosh(v*3))))
 for c in range(2):sound[:,c]+=bed/(1+(v/.55)**2)*np.sqrt(1+.8*direction*(c*2-1)*np.tanh(v*2))
def step(sec,pan,pitch):
 u=t[:14400]
 body=np.sin(2*np.pi*pitch*(u+.004*(1-np.exp(-u*155))))*.112+noise(len(u),90,330)*.057
 send(sec,body*np.exp(-30*u)+noise(len(u),900,3400)*.078*np.exp(-110*u),pan)
 send(sec+.048,noise(len(u),460,5300)*.048*np.exp(-22*u),pan)
for i in range(4):
 step((17*i+16)/30,-.69+.14*i,94+rng.uniform(-6,6))
 step((7+18*i+17)/30,.67-.14*i,77+rng.uniform(-6,6))
for sec in [3.28,3.8,4.23,5.48]:
 u=t[:16000];send(sec,noise(len(u),340,2100)*.012*np.sin(u*3*np.pi)**2)
send(3.54,.088*noise(6000,190,1150)*np.exp(-54*t[:6000]))
sound*=np.clip(t*9,0,1)[:,None]*np.clip((T-t)*3,0,1)[:,None]
write(out/'City.wav',rate,(sound*27000/np.max(np.abs(sound))).astype('int16'))
subprocess.run(['ffmpeg','-loglevel','error','-y','-framerate','30','-i',str(out/'After-Hours.frames/%05d.png'),'-i',str(out/'City.wav'),'-vf','scale=2304:1296:flags=neighbor,setsar=1','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(out/'After-Hours.mp4')],check=True)
