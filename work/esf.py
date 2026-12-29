from scan import *
p=d/'campaigns/eur_napoleon/startpos.esf'
a=p.read_bytes()
u=lambda i:struct.unpack_from('<I',a,i)[0]
h=lambda i:struct.unpack_from('<H',a,i)[0]
i=u(12);n=h(i);i+=2;tags=[]
for j in range(n):
 l=h(i);i+=2;tags.append(a[i:i+l].decode());i+=l
if __name__=='__main__':
 print([(j,t) for j,t in enumerate(tags) if re.search('SLOT|TOWN|SETTLEMENT|REGION_MANAGER|ROAD',t)])
 for s in ['town:eur_alsace_lorraine:metz','settlement:eur_alsace_lorraine:strasbourg']:
  ix=[m.start() for m in re.finditer(s.encode('utf-16le'),a)];print(ix[:16])
  for x in ix[:2]:print(a[x-32:x].hex(),a[x+len(s)*2:x+len(s)*2+50].hex())
 for k,v in idx(e/'db.pack').items():
  if 'towns_and_ports' in k:print(u(12),read(v)[:5],re.findall('[a-z_]+:eur_[a-z_]+:[a-z_]+',read(v)[5:].decode('utf-16le',errors='ignore'))[:10])
