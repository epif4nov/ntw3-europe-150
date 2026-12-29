from scan import *
for k,v in idx(e/'db.pack').items():
 if 'campaign_map_' in k:print(k,v[2],read(v)[:190])
for p in [d/'campaigns/eur_napoleon/startpos.esf',e.parent.parent/'Scripts/Europe/startpos.esf',*(d/'campaign_maps/nap_europe').glob('*.esf')]:
 a=p.read_bytes();print(p.name,len(a),a[:20].hex(),re.findall(rb'[a-z_]{7,}',a)[:4])
