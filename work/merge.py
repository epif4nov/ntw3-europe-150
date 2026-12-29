from slots import *
import zipfile,hashlib
stages=[Path('work/'+n) for n in ('stage','stage2','stage3fr')]
files={};members={};extra=[];loc='text\\localisation.loc'
for root in stages:
 for p in root.rglob('*'):
  if p.is_file() and p.suffix not in ['.svg','.pack']:files[p.relative_to(root)]=p.read_bytes()
 r=idx(next(root.glob('*.pack')))
 for k in r:
  if k!=loc:members[k]=read(r[k])
 b=read(r[loc]);count=struct.unpack_from('<I',b,10)[0];i=14
 for j in range(count):
  if j==count-6:
   if extra:assert base==b[:i]
   base=b[:i];extra.append(b[i:])
  for _ in range(2):i+=2+2*struct.unpack_from('<H',b,i)[0]
  i+=1
 assert i==len(b)
members[loc]=base[:10]+struct.pack('<I',count+12)+base[14:]+b''.join(extra)
assert len(members)==7
index=b''.join(struct.pack('<I',len(b))+k.encode()+b'\0' for k,b in sorted(members.items()))
pack=Path('work/Rhine.pack')
pack.write_bytes(struct.pack('<4s5I',b'PFH0',3,0,0,7,len(index))+index+b''.join(b for k,b in sorted(members.items())))
assert {k:read(v) for k,v in idx(pack).items()}==members
files[Path(pack.name)]=pack.read_bytes()
sp=files[Path('campaigns/eur_napoleon/startpos.esf')]
for region,town in [('catalauni','chalons'),('meuse','verdun'),('rheinhessen','mainz')]:
 key=f'settlement:eur_{region}:{town}'
 ss=[k for i,j,k,x in slots(sp) if k.startswith(key+':')]
 print(town,len(ss));assert len(ss)==3 and key.encode('utf-16le') in members[loc]
sha=lambda b:hashlib.sha256(b).hexdigest()
lines=[]
with zipfile.ZipFile('outputs/Rhine-0.2.zip','w',8) as z:
 for k,b in files.items():
  old=(d/k).read_bytes() if (d/k).exists() else None
  if old==b:continue
  z.writestr('data/'+k.as_posix(),b)
  lines.append(f'{k}|{sha(old) if old else "-"}|{sha(b)}')
 z.writestr('files.txt','\n'.join(lines))
 for n in ['Rhine.svg','Rhine.txt']:z.write('outputs/'+n,n)
print(len(lines),[l.split('|')[0] for l in lines if '|-|' in l])
with zipfile.ZipFile('outputs/Rhine-0.2.zip') as z:assert not z.testzip()
