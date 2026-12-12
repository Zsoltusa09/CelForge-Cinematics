"""Autosave conflict, invalid observation rollback, historical idempotent image, import limits."""
from protocol import *
def verify(d):
    import shutil
    shutil.copyfile(ROOT/'tests/fixtures/courier.cel',d/'source.cel')
    a=Client(False,d);b=Client(False,d)
    rev=a.call('edit',dict(open='source.cel',autosave=True))[0]['rev'];b.call('edit',dict(open='source.cel',autosave=True))
    edit=dict(doc='courier',base=rev,target=dict(layer='satchel',frame='f3'),ops=[['pixel',12,21,1]])
    assert 'error' in a.wire(edit|dict(observe=dict(mode='crop',rect=[100,0,1,1])))
    assert a.call('inspect',{})[0]['rev']==rev
    old,im=a.call('edit',edit|dict(key='persist',observe=dict(mode='full')))
    assert 'stale' in b.wire(edit)['error'];assert b.call('inspect',{})[0]['rev']==rev
    a.call('edit',edit|dict(base=rev+1,ops=[['pixel',12,21,2]]));a.close();b.close()
    c=Client(False,d);c.call('edit',dict(open='source.cel'));rr,replayed=c.call('edit',edit|dict(key='persist',observe=dict(mode='full')));assert old['rev']==rr['rev'] and im.tobytes()==replayed.tobytes()
    im=Image.new('RGBA',(32,16));im.putdata([(i%256,i//256,25,255) for i in range(512)]);im.save(d/'many.png')
    q={'import':'many.png','id':'imported'};assert 'quantize' in c.wire(q)['error'];c.call('edit',q|dict(quantize=True));assert len(c.call('inspect',{})[0]['palette'])==256;c.close()
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as d:verify(Path(d))
    print("sessions: disk conflict, observation rollback, cached revision pixels, explicit quantization passed")
