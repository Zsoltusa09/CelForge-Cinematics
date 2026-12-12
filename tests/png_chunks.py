"""Verify every APNG control, including full-frame source blend, disposal and exact delay."""
import json,struct,zlib
from pathlib import Path
from PIL import Image
for stem in ('courier','smoke','tile'):
    prefix=Path('tests/fixtures')/stem;doc=json.loads(prefix.with_suffix('.cel').read_text())['state'];b=prefix.with_suffix('.apng').read_bytes()
    pos=8;sequence=0;f=0
    while pos<len(b):
        size=struct.unpack_from('>I',b,pos)[0];tag=b[pos+4:pos+8];payload=b[pos+8:pos+size+8];checksum=struct.unpack_from('>I',b,pos+size+8)[0];assert checksum==zlib.crc32(tag+payload);pos+=size+12
        if tag==b'acTL':assert struct.unpack('>II',payload)==(len(doc['frames']),int(doc['play']=='once'))
        if tag in (b'fcTL',b'fdAT'):
            assert int.from_bytes(payload[:4])==sequence;sequence+=1
        if tag==b'fcTL':
            _,w,h,x,y,n,d,dispose,blend=struct.unpack('>IIIIIHHBB',payload);assert (w,h,x,y,dispose,blend)==(doc['w'],doc['h'],0,0,0,0);assert n*1000==d*doc['frames'][f]['ms'];f+=1
    assert f==len(doc['frames'])
print('PNG CRCs, APNG sequences, rectangles, durations, disposal, blend and plays passed')
