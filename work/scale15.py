from scan import *
from collections import Counter
import math
m=d/'campaign_maps/nap_europe'
out=Path('work/scale15');out.mkdir(exist_ok=True)
a=bytearray((m/'pathfinding.esf').read_bytes())
def U(i):return struct.unpack_from('<I',a,i)[0]
def I(i):return struct.unpack_from('<i',a,i)[0]
def put(i,x):struct.pack_into('<i',a,i,x)
def sc(p):return tuple(round(x*1.5) for x in p)
assert U(32)==1
p=52;points=[]
for j in range(U(48)):
 assert U(p)==p+14
 pt=I(p+5),I(p+10);points.append(pt)
 if j>=4:
  x,y=sc(pt);put(p+5,x);put(p+10,y)
 p+=14
assert p==U(44)
stream=memoryview(a)[p+5:U(p+1)].cast('I');p=U(p+1)
ox,oy,cs,cols,rows=[I(p+i) for i in [9,14,25,30,35]]
print('grid',ox,oy,cs,cols,rows,len(points))
for i in [9,14,25]:put(p+i,round(I(p+i)*1.5))
p+=50
assert a[p]==67
for _ in range(2):p=U(p+1)
assert a[p]==129
cells=U(p+8);p+=12;index=0
def turn(x,y,z):
 cross=(y[0]-x[0])*(z[1]-y[1])-(y[1]-x[1])*(z[0]-y[0])
 return (cross>0)-(cross<0)
checks=Counter();examples=[]
for _ in range(cells):
 end=U(p);x=ox+cs*(index%cols);y=oy+cs*(index//cols)
 corners=[(x,y),(x,y+cs),(x+cs,y),(x+cs,y+cs)]
 p+=4
 assert a[p]==70
 p=U(p+1);assert a[p]==129
 endb=U(p+4);n=U(p+8);p+=12
 for j in range(n):
  off=U(p+10)&0x1fffff;p=U(p)
  pts=[points[i] if i>3 else corners[i] for i in stream[off+1:off+1+stream[off]]]
  nxt=list(map(sc,pts));checks['total']+=1
  for i in range(len(pts)):
   t=turn(pts[i-2],pts[i-1],pts[i]);q=turn(nxt[i-2],nxt[i-1],nxt[i])
   if t!=q:
    checks['flip' if t*q<0 else 'flat']+=1
    if len(examples)<2:examples.append((pts[i-2],pts[i-1],pts[i]))
 assert p==endb
 index+=1
 while p<end:
  if a[p]>=64:
   index+=(U(p+1)-p-5)//12;p=U(p+1)
  else:p+={1:2,2:2,3:3,4:5,6:2,7:3,8:5}[a[p]]
 assert p==end
print(index,cols*rows,checks,examples)
assert index==cols*rows
(out/'pathfinding.esf').write_bytes(a)
