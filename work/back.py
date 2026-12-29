from scan import *
a=(d/'campaign_maps/nap_europe/regions.esf').read_bytes()
u=lambda i:struct.unpack_from('<I',a,i)[0]
h=lambda i:struct.unpack_from('<H',a,i)[0]
p=u(a.index(b'\x80\x0a\x00\x00',100000)+4)+18
i=p+12
for _ in range(u(p+8)):
 j=i+7;key=a[j:j+2*h(j-2)].decode('utf-16le');j+=2*h(j-2)+1;j+=h(j)+2+18
 t=j+12
 for ai in range(u(j+8)):
  xy=struct.unpack_from('<ff',a,t+11)+struct.unpack_from('<ff',a,t+20)
  if min(xy)<=-639 or max(xy)>=639:print(key,ai,xy)
  t=u(t)
 i=u(i)
