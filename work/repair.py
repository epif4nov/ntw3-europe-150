from pathlib import Path
s=Path('work/scale15.py').read_text()
s=s.replace('checks=Counter()','polys=[];checks=Counter()').replace('  nxt=list','  polys.append(pts);nxt=list')
s=s[:s.index("(out/'pathfinding.esf')")]
exec(s)
from collections import defaultdict
links=defaultdict(list);conditions=[];changes={}
def at(p):return (round(p[0]*1.5)+changes.get((0,p[0]),0),round(p[1]*1.5)+changes.get((1,p[1]),0))
def bad(i):
 x,y,z,t=conditions[i];return turn(at(x),at(y),at(z))!=t
for poly in polys:
 for j,z in enumerate(poly):
  x,y=poly[j-2],poly[j-1];t=turn(x,y,z)
  i=len(conditions);conditions.append((x,y,z,t))
  for p in (x,y,z):
   for k in (0,1):
    if (p[k]-(ox,oy)[k])%cs:links[k,p[k]].append(i)
wrong={i for i in range(len(conditions)) if bad(i)}
for bound in (1,2,4,8):
 for i in sorted(wrong):
  if i not in wrong:continue
  options=sorted({(k,p[k]) for k in (0,1) for p in conditions[i][:3] if (k,p[k]) in links},key=lambda k:len(links[k]))
  for key in options:
   if len(links[key])>500:continue
   old=changes.get(key,0);aff=set(links[key]);score=len(aff&wrong)
   for v in [bound,-bound]:
    changes[key]=v
    new={j for j in aff if bad(j)}
    if len(new)<score:
     wrong.difference_update(aff);wrong.update(new);break
   else:changes[key]=old;continue
   break
 print(bound,len(wrong))
print('hard',sum(conditions[i][-1]!=0 for i in wrong))
def area(p):return sum(x*v-y*u for (x,y),(u,v) in zip(p,p[1:]+p[:1]))
print('area',sum((area(p)>0)!=(area(list(map(at,p)))>0) for p in polys))
print('order', [sum(y<=x for x,y in zip(xs,xs[1:])) for k in range(2) for xs in [[round(v*1.5)+changes.get((k,v),0) for v in sorted(set(p[k] for p in points[4:]))]]])
Q=1<<20
def move(pt):return tuple(x+y*Q for x,y in zip(at(pt),(53,-5)))
for j in range(4,len(points)):struct.pack_into('<i',a,57+14*j,move(points[j])[0]);struct.pack_into('<i',a,62+14*j,move(points[j])[1])
g=U(U(44)+1)
for k,z in zip([9,14,25],[-562*Q,-290*Q,3*Q]):put(g+k,z)
struct.pack_into('<H',a,g+19,26);struct.pack_into('<H',a,g+22,10)
assert not wrong
(out/'pathfinding.esf').write_bytes(a)
import json
(out/'correction.json').write_text(json.dumps([[k,v,c] for (k,v),c in changes.items() if c]))
print('nudges',sum(bool(x) for x in changes.values()))
