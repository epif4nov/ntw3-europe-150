from scan import *
from collections import Counter
import json
m=d/'campaign_maps/nap_europe'
out=Path('work/scale15');Q=1<<20
changes={(k,v):c for k,v,c in json.loads((out/'correction.json').read_text())}
def move(x,k):return round(x*1.5)+changes.get((k,x),0)+(53,-5)[k]*Q
def U(i):return struct.unpack_from('<I',a,i)[0]
def h(i):return struct.unpack_from('<H',a,i)[0]
def I(i):return struct.unpack_from('<i',a,i)[0]
def tagset():
 global tags
 p=U(12);tags=[]
 for j in range(h(p)):
  if not j:p+=2
  tags.append(a[p+2:p+2+h(p)].decode());p+=h(p)+2
a=(m/'regions.esf').read_bytes();tagset()
v=a.index(b'\x80\x0a\x00\x00',100000)
verts=list(struct.iter_unpack('<ff',a[v+13:U(v+4)]))
def mapped(x,k):
 lo,hi,mn,mx=[(-410,340,-640,640),(-190,195,-320,320)][k];off=[53,-5][k]
 if x<lo:return mn+(x-mn)*(lo*1.5+off-mn)/(lo-mn)
 if x>hi:return mx+(x-mx)*(mx-hi*1.5-off)/(mx-hi)
 return x*1.5+off
new=[(mapped(x,0),mapped(y,1)) for x,y in verts]
def tri(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
bad=total=0
stop=a.index(b"\x80"+struct.pack("<H",tags.index("groundtypes")),v)
for match in re.finditer(rb'\x80\x0d\x00\x00....\x48',a[v:stop],re.S):
 p=match.start()+v
 if U(p+4)!=U(p+9) or (U(p+4)-p-13)%12:continue
 for ids in struct.iter_unpack('<III',a[p+13:U(p+4)]):
  if max(ids)>=len(verts):continue
  total+=1
  if tri(*(verts[i] for i in ids))*tri(*(new[i] for i in ids))<0:bad+=1
print('mesh',len(verts),total,bad)
a=bytearray(Path('work/Europe.save').read_bytes());tagset()
for t,j in [('LOCOMOTABLE',0),('CAI_SITUATED',0),('SIEGEABLE_GARRISON_RESIDENCE',10),('REGION_SLOT',6)]:
 coords=[]
 for match in re.finditer(re.escape(b'\x80'+struct.pack('<H',tags.index(t)))+b'.',a,re.S):
  p=match.start()+8
  if not p<U(p-4)<len(a) or (t=="REGION_SLOT" and a[p]!=128):continue
  for _ in range(j):
   z=a[p];p+=1
   if z>=128:p=U(p+3)
   elif z>=64:p=U(p)
   elif z in (14,15):p+=2+h(p)*(16-z)
   elif z>16:break
   else:p+=[0,1,1,2,4,8,1,2,4,8,4,8,8,12,0,0,2][z]
  if a[p]!=4 or a[p+5]!=4:continue
  coords.append((move(I(p+1),0)/Q,move(I(p+6),1)/Q))
 print(t,len(coords),sum(not(-562<=x<=563 and -290<=y<=287.5) for x,y in coords))

