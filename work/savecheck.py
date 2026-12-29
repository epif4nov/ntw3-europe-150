from scan import *
from slots import slots
for p in [Path('work/October.save'),e.parent.parent/'Scripts/Europe/startpos.esf',d/'campaigns/eur_napoleon/startpos.esf']:
 a=p.read_bytes()
 print(p.name,len(a),[(k,a.lower().count(k.encode('utf-16le')),a.lower().count(k.encode())) for k in ['ntw3','francec','eur_picardie_champagne','eur_hessen_nassau','marshals.pack','eur_napoleon']])
 print(re.findall(r'[a-zA-Z0-9_./\\]+\.pack',a[:1000000].decode('utf-16le','ignore'))[:12])
for p in [d/'NTW3_txt.pack',e/'txt.pack',Path('work/Rhine.pack')]:
 print(p.name,list(idx(p))[:5])
