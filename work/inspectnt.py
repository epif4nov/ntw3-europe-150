from scan import *
g=idx(e/'db.pack')
for k,v in g.items():
 if 'units_tables' in k or 'settlements_tables' in k:print(k,read(v)[:105])
for p in [d/'NTW3_txt.pack',e/'txt.pack',Path('work/Rhine.pack'),e/'db.pack',d/'Marshals.pack']:
 print(p.name,p.open('rb').read(8),[(k,read(v)[:14]) for k,v in idx(p).items() if k.endswith('.loc')])
for p in (e.parent.parent/'Graphics').rglob('*.tga'):
 import hashlib
 print(p.name,hashlib.sha256(p.read_bytes()).digest()==hashlib.sha256((d/'campaign_maps/nap_europe'/p.name).read_bytes()).digest())
