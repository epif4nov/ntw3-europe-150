from scan import *
from pathlib import Path
import shutil
nt=Path('work/euData');nt.mkdir(exist_ok=True)
def u(i):return struct.pack('<I',i)
def get(p):return {k:read(v) for k,v in idx(p).items()}
def pack(n,r,t):
 b=b''.join(u(len(v))+k.encode()+b'\0' for k,v in r.items())
 f=nt/n;f.write_bytes(struct.pack('<4s5I',b'PFH0',t,0,0,len(r),len(b))+b+b''.join(r.values()))
 assert get(f)==r
loc='text\\localisation.loc'
r=get(Path('work/ntdata/NTW3_Rhine.pack'));m=get(e/'txt.pack')
del r[loc]
def string(s):return struct.pack('<H',len(s))+s.encode('utf-16le')
names=[('catalauni','chalons','Champs Catalauniques','Chalons-sur-Marne'),('meuse','verdun','Meuse','Verdun'),('rheinhessen','mainz','Rheinhessen','Mainz'),('znojmo','znaim','South Moravia','Znaim'),('oberschlesien','oppeln','Upper Silesia','Oppeln')]
extra={}
for region,t,province,city in names:
 k='eur_'+region
 for pre in ['regions_onscreen_','regions_battle_name_']:extra[pre+k]=province
 for end in ['-1000001','1000002','']:extra['start_pos_settlements_onscreen_name_settlement:'+k+':'+t+end]=city
 for end in ['eur_napoleon','mp_eur_napoleon']:extra['start_pos_regions_rebel_faction_name_'+k+end]=province+' Rebels'
b=m[loc];m[loc]=b[:10]+u(int.from_bytes(b[10:14],'little')+len(extra))+b[14:]+b''.join(string(k)+string(v)+b'\0' for k,v in extra.items())
pack('NTW3_txt.pack',m,4)
for stage in ['stage4','stage5']:
 p=Path('work')/stage
 if (p/'campaign_maps').exists():shutil.copytree(p/'campaign_maps',nt/'campaign_maps',dirs_exist_ok=True)
 for f in p.glob('*.pack'):
  more=get(f);del more[loc];r.update(more)
r[loc]=m[loc];pack('NTW3_Rhine.pack',r,3)
print(len(r),len(extra))
assert len(r)==11
key='campaign_maps/nap_europe/europe_lookup.tga'
b=(Path('work/stage3fr')/key).read_bytes();t=(nt/key).read_bytes();c=bytearray((Path('work/ntdata')/key).read_bytes())
ids={};used=set(c[786:182286])
for i in range(786,182286):
 if b[i]==t[i]:continue
 if t[i] not in ids:
  j=min(set(range(256))-used);ids[t[i]]=j;used.add(j)
  c[18+3*j:21+3*j]=t[18+3*t[i]:21+3*t[i]]
 c[i]=ids[t[i]]
assert len(ids)==2
(nt/key).write_bytes(c)
for f in ['Europe.save','eu.esf']:
 a=Path('work/'+f).read_bytes()
 for reg,town,province,city in names:
  for k in ['regions_onscreen_eur_'+reg,'start_pos_settlements_onscreen_name_settlement:eur_'+reg+':'+town+'-1000001']:
   assert string(k) in a and string(k)+string(extra[k]) in m[loc],k
 print(f,'OK')
q=nt/'campaigns/eur_napoleon/startpos.esf';q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile('work/eu.esf',q)
