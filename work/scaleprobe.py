from scan import *
from collections import Counter
m=d/'campaign_maps/nap_europe'
for f in m.glob('*.esf'):
 a=f.read_bytes();p=struct.unpack_from('<I',a,12)[0];print(f.name,a[24:68].hex(),re.findall(rb'[A-Za-z_]{3,}',a[p:])[:8])
a=(m/'regions.esf').read_bytes();v=a.index(b'\x80\x0a\x00\x00',100000)
x,y=zip(*struct.iter_unpack('<ff',a[v+13:struct.unpack_from('<I',a,v+4)[0]]));print(min(x),max(x),min(y),max(y))
g=idx(e/'db.pack')
for k,v in g.items():
 if 'campaign_variables' in k or 'unit_movement_mod' in k:
  a=read(v);print(k,a[:30],re.findall(rb'(?:[a-z_]\x00){5,}',a)[:1]);print([s.decode('utf-16le') for s in re.findall(rb'(?:[a-z_]\x00){5,}',a) if b'm\x00o\x00v' in s][:15])
