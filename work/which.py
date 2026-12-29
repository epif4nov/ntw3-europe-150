from scan import *
from collections import Counter
import zipfile
base=e.parent.parent
m='campaign_maps/nap_europe/europe_lookup.tga'
b=(d/m).read_bytes();c=(base/'Graphics'/m).read_bytes();r=zipfile.ZipFile('outputs/Rhine-0.2.zip').read('data/'+m)
print([i[:18] for i in [b,c,r]],sum(x!=y for x,y in zip(b,c)))
def words(a):
 return Counter(m[0].decode('utf-16le') for m in re.finditer(rb'(?:[A-Za-z0-9_\-]\x00){7,}',a))
w=words(Path('work/October.save').read_bytes());u=words((base/'Scripts/Europe/startpos.esf').read_bytes());v=words((d/'campaigns/eur_napoleon/startpos.esf').read_bytes())
g=words(read(next(v for k,v in idx(e/'db.pack').items() if 'units_tables' in k)))
print(len(set(g)&set(w)-set(v)),list((set(g)&set(w)&set(u))-set(v))[:10])
print([k for k in w if 'france' in k.lower() and 'gen' in k.lower()][:10])
print("palette",[(l,len(set(q[786:786+605*300]))) for l,q in enumerate([b,c,r])])
def col(q,i):return q[18+3*q[i]:21+3*q[i]]
print(Counter((col(b,i).hex(),col(c,i).hex(),col(r,i).hex()) for i in range(786,786+605*300) if col(b,i)!=col(r,i)).most_common(15))
print(sum(col(b,i)!=col(c,i) for i in range(786,786+605*300)))
