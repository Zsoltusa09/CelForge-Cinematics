"""Optional nearest-neighbor MP4 copies of the original APNG timelines."""
from PIL import Image,ImageSequence
from pathlib import Path
import subprocess,sys,bisect

def movie(root,src,dest,loops,w,h):
    with Image.open(root/src) as a:
        seq=[];ends=[];t=0
        for f in ImageSequence.Iterator(a):
            t+=f.info['duration'];ends.append(t)
            seq.append(f.convert('RGB').resize((w,h),0).tobytes())
    cmd=['ffmpeg','-loglevel','error','-n','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}',
         '-r','60','-i','-','-pix_fmt','yuv420p','-crf','12','-movflags','+faststart',root/dest]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
        for i in range(round(t*loops*.06)):
            p.stdin.write(seq[bisect.bisect_right(ends,(i*1000/60)%t)])
        p.stdin.close()
    assert p.returncode==0
if __name__=='__main__':
    root=Path(sys.argv[1])
    movie(root,'compare-1.apng','walk.mp4',10,1024,560)
    movie(root,'compare-3.apng','slow.mp4',4,1024,560)
    movie(root,'boardwalk.apng','boardwalk.mp4',1,1248,768)
