from scan import *
s=Path('work/October-Rhine.save').read_bytes()
for m in re.finditer('eur_catalauni'.encode('utf-16le'),s):
 k=m.start();print(re.findall('[A-Za-z0-9_:-]{6,}',s[k-110:k+80].decode('utf-16le','ignore')))
for p in [d/'NTW3_txt.pack',d/'NTW3_Rhine.pack',d/'local_ru.pack']:
 for k,v in idx(p).items():
  if k.endswith('localisation.loc'):
   a=read(v);print(p.name,a.count('eur_catalauni'.encode('utf-16le')),a.count('eur_picardie_champagne'.encode('utf-16le')))
for p in [d/'NTW3_txt.pack',d/'NTW3_Rhine.pack']:
 a=read(idx(p)['text\\localisation.loc']);i=14
 while i<len(a):
  x=[]
  for _ in range(2):
   n=int.from_bytes(a[i:i+2],'little');i+=2;x.append(a[i:i+2*n].decode('utf-16le'));i+=n*2
  i+=1
  if ('eur_catalauni' in x[0] or p.name=='NTW3_txt.pack' and ('eur_picardie_champagne:reims' in x[0] or x[0].endswith('eur_picardie_champagne'))):print(*x)
