from scan import *
from collections import Counter
import math
m=d/'campaign_maps/nap_europe';out=Path('work/scale2')
def U(i):return struct.unpack_from('<I',a,i)[0]
def h(i):return struct.unpack_from('<H',a,i)[0]
def scale(i,fmt='f',sent=False):
 x=struct.unpack_from('<'+fmt,a,i)[0]
 assert math.isfinite(x)
 if sent and x==-1:return
 struct.pack_into('<'+fmt,a,i,x*2)
 counts[fmt]+=1
def walk(i,end,path):
 n=0
 while i<end:
  t=a[i];i+=1
  if t in (128,129):
   tag=tags[h(i)];stop=U(i+3);i+=7
   if t==128:walk(i,stop,tag)
   else:
    num=U(i);i+=4
    for _ in range(num):
     q=U(i);walk(i+4,q,tag);i=q
    assert i==stop
   i=stop
  elif t in (14,15):i+=2+h(i)*(2 if t==14 else 1)
  elif t>=64:
   q=U(i);i+=4
   if t in (76,77):
    for j in range(i,q,8 if t==76 else 12):scale(j);scale(j+4)
   i=q
  else:
   if t==12:scale(i);scale(i+4)
   if t==13:scale(i);scale(i+8)
   if t==10:
    if name!='regions':scale(i,sent=True)
    else:other[path]+=1
   if name=='poi' and t==4 and a[i-1-2]==1 and a[i+4]==4:
    scale(i,'i');scale(i+5,'i');counts['poi']+=1
   i+=[0,1,1,2,4,8,1,2,4,8,4,8,8,12,0,0,2][t]
  n+=1
 assert i==end
for name in ['regions','poi','sea_grids','trade_routes']:
 a=bytearray((m/(name+'.esf')).read_bytes());i=U(12);n=h(i);i+=2;tags=[];counts=Counter();other=Counter()
 for j in range(n):
  l=h(i);i+=2;tags.append(a[i:i+l].decode());i+=l
 walk(16,U(12),'')
 print(name,counts,other.most_common(6))
 if name=='poi':assert counts['poi']==U(25)
 (out/(name+'.esf')).write_bytes(a)

