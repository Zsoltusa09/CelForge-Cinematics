"""X11 integration smoke. Use xvfb-run; all edits go to a temporary project."""
import ctypes as C,ctypes.util,json,shutil,subprocess,tempfile,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
x=C.CDLL(ctypes.util.find_library("X11"));xt=C.CDLL(ctypes.util.find_library("Xtst"))
x.XOpenDisplay.argtypes=[C.c_char_p];x.XOpenDisplay.restype=C.c_void_p
display=x.XOpenDisplay(None)
assert display,"start with xvfb-run"
for fn,args in [(xt.XTestFakeMotionEvent,[C.c_void_p,C.c_int,C.c_int,C.c_int,C.c_ulong]),(xt.XTestFakeButtonEvent,[C.c_void_p,C.c_uint,C.c_int,C.c_ulong]),(x.XFlush,[C.c_void_p])]:fn.argtypes=args
def click(xx,yy):
    xt.XTestFakeMotionEvent(display,-1,xx,yy,0);xt.XTestFakeButtonEvent(display,1,1,0);x.XFlush(display);time.sleep(.07)
    xt.XTestFakeButtonEvent(display,1,0,0);x.XFlush(display);time.sleep(.07)
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/'edit.cel';shutil.copyfile(ROOT/'tests/fixtures/courier.cel',p)
    proc=subprocess.Popen([ROOT/'target/release/cel-editor',p])
    try:
        for i in range(50):
            if 'Cel.Forge | courier' in subprocess.check_output(['xwininfo','-root','-tree'],text=True):break
            time.sleep(.1)
        else:raise RuntimeError('window missing')
        click(600,30);time.sleep(.2);click(600,30) # play and pause
        click(275,30);click(275,30) # next layer twice
        click(340,540);click(90,510) # f3 and palette 1
        click(192+12*13+6,60+21*13+6);click(680,30);click(760,30)
        doc=json.loads(p.read_text())['state'];cel=doc['cels']['f3/satchel'];assert doc['data'][str(cel['data'])][21*32+12]==1
        from sys import path;path.insert(0,str(ROOT/'bench'));from check import verify
        verify(p.with_suffix(''))
        print('Linux window: play, pause, layer, frame, swatch, pencil, save and export passed')
    finally:proc.terminate();proc.wait()
