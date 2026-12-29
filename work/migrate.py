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
look={'CAI_TAS_ANALYSIS','CAI_BASIC_REGION_GROUP_ANALYSIS','CHARACTER','BATTLE_SETUP_INFO','OBSTACLE'}
def process(path,row):
 if path=='CAI_TAS_ANALYSIS':
  for k,o in enumerate(row):
   if a[o]==4 and abs(struct.unpack_from('<i',a,o+1)[0])>4194304:stats[len(row)-k]+=1
 elif path=='CHARACTER':
  stats['char',a[row[12]]]+=1
 elif path not in seen:
  seen.add(path);print(path,[(k,a[o],struct.unpack_from('<ff',a,o+1) if a[o]==12 else U(o+1) if a[o]==4 else '') for k,o in enumerate(row)][:22])
def run(file):
 global a,tags,vals,xy,obs,cache,stats,seen
 a=bytearray(Path('work/'+file).read_bytes());i=U(12);n=h(i);i+=2;tags=[];vals=defaultdict(list);xy=defaultdict(list);obs={};cache=[];stats=Counter();seen=set()
 for j in range(n):
  l=h(i);i+=2;tags.append(a[i:i+l].decode());i+=l
 walk(16,U(12),'')
 print(stats.most_common(12))
run('Europe.save')
