from slots import *
a0=a
a=Path('work/stage/campaign_maps/nap_europe/regions.esf').read_bytes()
u=lambda i:struct.unpack_from('<I',a,i)[0]
v=a.index(b'\x80\x0a\x00\x00',100000)
def xy(k):return struct.unpack_from('<ff',a,v+13+8*k)
def rings(n):
 x=a.index(('eur_'+n).encode('utf-16le')+b'\x0f\x04\x00land',v)
 j=a.index(b'\x81\x0c\x00',x)
 t=j+12
 for i in range(u(j+8)):
  b=a.index(b'\x81\x0e\x00',t)
  yield i,u(b+8),[xy(u(k)) for k in range(b+41,u(b+37),4)]
  t=u(t)
if __name__=='__main__':
 for n in 'picardie_champagne normandie alsace_lorraine cleves_mark hessen_nassau france'.split():
  print(n,[(i,h,len(r),*[round(f(p[z] for p in r)) for z in range(2) for f in (min,max)]) for i,h,r in rings(n)])
  print(' '.join('%s:%d,%d'%(k.split(':')[2],round(struct.unpack_from('<i',a0,x+11)[0]/1048576),round(struct.unpack_from('<i',a0,x+16)[0]/1048576)) for i,j,k,x in slots(a0) if ':eur_'+n+':' in k and ('settlement' not in k or k.endswith(':0'))))
