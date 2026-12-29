from scan import *
from collections import defaultdict,Counter
def U(i):return struct.unpack_from('<I',a,i)[0]
def h(i):return struct.unpack_from('<H',a,i)[0]
def walk(i,end,path):
 n=0; row=[]
 while i<end:
  row.append(i);t=a[i];i+=1
  if t in (128,129):
   tag=tags[h(i)];stop=U(i+3);i+=7
   if t==128:walk(i,stop,tag)
   else:
    num=U(i);i+=4
    for _ in range(num):
     q=U(i);walk(i+4,q,tag+'[]');i=q
    if num and 'OBSTACLE' in tag:obs[tag]=num
   i=stop
  elif t in (14,15):i+=2+h(i)*(16-t)
  elif t>=64:
   q=U(i)
   if path=='CHARACTER' and n==12 and q-i>4:cache.append((q-i-4,a[i+4:min(i+24,q)].hex()))
   i=q
  else:
   if path in look or 'OBSTACLE' in path:
    if t==4:vals[path,n].append(struct.unpack_from('<i',a,i)[0])
    if t==12:xy[path,n].append(struct.unpack_from('<ff',a,i))
   i+=[0,1,1,2,4,8,1,2,4,8,4,8,8,12,0,0,2][t]
  n+=1
 assert i==end
 if path in look:process(path,row)
import json
over=json.load(open('work/geocache.json'))[1]['charts']['europe']
fixed=dict(CAI_BORDER_PATROL_POINT=[0],CAI_BORDER_PATROL_ANALYSIS_AREA_SPECIFIC=[3],CAI_HLPP_INFO=[1],CAI_RPTA_EXTERNAL_TRANSITION=[2,5,8],CAI_RPTA_INTERNAL_TRANSITION=[2,4,7],OBSTACLE=[7,9],CAMPAIGN_MISSION=[2],PENDING_BATTLE=[0,2],FAMOUS_BATTLE_INFO=[0],CAI_BDIM_WAIT_HERE=[0,6],CAI_BDIM_MOVE_TO_POSITION=[1,6],CAI_BDIM_COMPLEX_EMBARK_TO=[3,7],CAI_BDIM_OCCUPY_GARRISONABLE_SH=[3],CAI_BDIM_SIEGE_SH=[5],CAI_BDIM_SPLIT=[4],CAI_TRADE_ROUTE_POI_RAID_ANALYSIS=[3],CAI_BDI_UNIT_RECRUITMENT_NEW=[0],CAI_BDI_RECRUITMENT_NEW_FORCE_OF_OR_REINFORCE_TO_STRENGTH=[4])
look=set(fixed)|{'CHARACTER','CAI_TAS_ANALYSIS','CAI_BDI_COMPONENT_PROPERTY_SET','CAI_BASIC_REGION_GROUP_ANALYSIS'}
Q=1048576
def I(o):return struct.unpack_from('<i',a,o)[0]
def pair(p,x,y):
 u,v=I(x),I(y)
 if (u,v)==(0,0) or -2147483648 in (u,v):return
 assert abs(u)<460*Q and abs(v)<210*Q,(p,u,v)
 for o,z,key,shift in [(x,u,'x',53),(y,v,'y',-5)]:
  w=over[key].get(str(z),round(z*1.5)+shift*Q)
  assert abs(w)<(640 if key=='x' else 320)*Q
  struct.pack_into('<i',a,o,w)
 stats[p]+=1
def process(p,r):
 if check:return
 if p=='CHARACTER':
  o=r[12] if a[r[12]]==72 else r[13];assert a[o]==72 and (U(o+1)-o-5)%8==0,[(i,a[j]) for i,j in enumerate(r[:17])]
  for x in range(o+5,U(o+1),8):pair(p,x,x+4)
  return
 if p=='CAI_BASIC_REGION_GROUP_ANALYSIS':
  o=r[7]+1;assert a[o-1]==12
  x,y=struct.unpack_from('<ff',a,o)
  if x or y:struct.pack_into('<ff',a,o,x*1.5+53,y*1.5-5);stats[p]+=1
  return
 if p=='CAI_TAS_ANALYSIS':
  ks=[k for k in range(len(r)-4,0,-2) if a[r[k]]==a[r[k+1]]==4 and max(abs(I(r[k]+1)),abs(I(r[k+1]+1)))>100000]
 elif p=='CAI_BDI_COMPONENT_PROPERTY_SET':
  ks=[k for k in range(1,len(r)-1) if a[r[k-1]]==1 and a[r[k]]==a[r[k+1]]==4]
 elif p=='CAI_TRADE_ROUTE_POI_RAID_ANALYSIS':ks=[len(r)-2] if a[r[-1]]==a[r[-2]]==4 else []
 else:ks=fixed[p]
 for k in ks:
  assert k+1<len(r) and a[r[k]]==a[r[k+1]]==4,(p,k,len(r))
  pair(p,r[k]+1,r[k+1]+1)

def run(file):
 global a,tags,vals,xy,obs,cache,stats,seen
 a=bytearray(Path('work/'+file).read_bytes());i=U(12);n=h(i);i+=2;tags=[];vals=defaultdict(list);xy=defaultdict(list);obs={};cache=[];stats=Counter();seen=set()
 for j in range(n):
  l=h(i);i+=2;tags.append(a[i:i+l].decode());i+=l
 walk(16,U(12),'')

for mode in ('save','start'):
 check=False
 run(mode+'15.esf')
 print(mode,sum(stats.values()),stats)
 out=mode+'final.esf'
 Path('work/'+out).write_bytes(a)
 check=True
 run(out)
