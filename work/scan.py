from pathlib import Path
import struct,re
d=Path(r'C:\Program Files (x86)\Steam\steamapps\common\Napoleon Total War\data')
e=d/'NTW3/Version94/Campaign/Packs/Europe'
def idx(p):
 with p.open('rb') as f:
  h,t,n,s,c,z=struct.unpack('<4s5I',f.read(24))
  if h!=b'PFH0':return {}
  f.seek(s,1);a=f.read(z);o=f.tell();i=0;r={}
  for _ in range(c):
   l=struct.unpack_from('<I',a,i)[0];j=a.index(0,i+4);k=a[i+4:j].decode('latin1');i=j+1;r[k]=(p,o,l);o+=l
  assert o==p.stat().st_size
  return r
def read(v):
 p,o,l=v
 with p.open('rb') as f:f.seek(o);return f.read(l)
if __name__=='__main__':
 for p in (d/'NTW3').rglob('*.pack'):
  if p.stat().st_size<24:continue
  try:r=idx(p)
  except:continue
  m=[k for k in r if re.search(r'davout|massena|mur(at|a_)|soult|berthier',k,re.I)]
  if m:print(p.name,len(m),m[:2])
  if p.parent==e:Path('work/'+p.stem+'.txt').write_text('\n'.join(r),encoding='utf8')
