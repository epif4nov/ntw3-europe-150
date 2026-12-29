from scan import *
a=(d/'campaign_maps/nap_europe/regions.esf').read_bytes()
u=lambda i:struct.unpack_from('<I',a,i)[0]
h=lambda i:struct.unpack_from('<H',a,i)[0]
i=u(12);n=h(i);i+=2;tags=[]
for j in range(n):
 l=h(i);i+=2;tags.append(a[i:i+l].decode());i+=l
print(list(enumerate(tags))[:32])
for m in re.finditer('eur_picardie_champagne'.encode('utf-16le'),a):
 if m.start()>100000:
  print(m.start(),a[m.start()-9:m.start()+165].hex());break
v=a.index(b'\x80\x0a\x00\x00',100000);print(v,a[v:v+30].hex(),a[0x7256a2:0x7256a2+55].hex())
def xy(k):return struct.unpack_from('<ff',a,v+13+8*k)
ring=[xy(u(i)) for i in range(0x7256a2+41,0x725a33,4)]
print(len(ring), ' '.join('%s:%.1f,%.1f'%(i,*p) for i,p in enumerate(ring) if p[0]>-185 and -9<p[1]<16 and i%3==0))
print(a[0x726f92:0x726f92+110].hex())
for i in [0x725b82,u(0x725b82)]:
 print([struct.unpack_from('<ff',a,i+x) for x in [7,16]])
print([(i,tuple(round(x,1) for x in ring[i])) for i in [30,33,36,39,89,91,94,96]])
