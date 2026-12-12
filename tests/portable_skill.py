"""Reproduce the approved shots from an extracted skill with no checkout or CLI on PATH."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

archive=Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    with zipfile.ZipFile(archive) as z:
        z.extractall(root)
    skill=root/'celforge-cinematics'
    cli=skill/'scripts/studio.py'
    target=skill/'references/frames'
    work=root/'clean project'
    work.mkdir()
    def run(*args,fail=False):
        result=subprocess.run([sys.executable,'-I',cli,*args],cwd=work,
            env={'PATH':'','HOME':tmp,'TMPDIR':tmp},text=True,capture_output=True)
        if fail:
            assert result.returncode!=0 and 'preserve' in result.stderr,result
            return
        assert result.returncode==0,result
        return json.loads(result.stdout)
    for study,frames in [('city',[(84,'street'),(123,'after-hours')]),('rail',[(184,'portrait'),(400,'wide')])]:
        info=run('start',study,study)
        assert info['meshes'] and info['inserts']
        for f,name in frames:
            src=work/study/'reference'/f'{f:05}-beauty.png'
            assert src.read_bytes()==(target/(name+'.png')).read_bytes(),src
        run('start',study,study,fail=True)
    # A new scene, changed texture and fresh native crop, followed by APNG export.
    script=work/'original.py'
    script.write_text("""s=dict(version=3,w=96,h=64,frames=4,fps=24,ambient=[1,1,1],
        layers=[dict(name='sky',z=.2,paint=[['rect','352557',[0,0,96,64]]]),
                dict(name='moon',z=.4,paint=[['oval','fed680',[0,0,24,24]]],keys=[[0,10,8],[3,40,8]])])
""")
    run('proof',script,'take1','--frames','0','3','--movie')
    assert (work/'take1/film.apng').is_file()
    run('proof','take1/scene.cine','crop','--frames','0','--crop','10','8','24','24')
    script.write_text(script.read_text().replace('fed680','aabbaa'))
    run('proof',script,'take2','--frames','0','3')
    assert (work/'take1/00000-beauty.png').read_bytes()!=(work/'take2/00000-beauty.png').read_bytes()
    run('proof',skill/'examples/After-Hours.cinez','loaded','--frames','123')
    assert (work/'loaded/00123-beauty.png').read_bytes()==(target/'after-hours.png').read_bytes()
print('Offline skill passed both generators, four reference frames, new shot, crop, edit, export and reopen')
