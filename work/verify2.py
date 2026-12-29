from scan import *
from xml.etree import ElementTree as ET
import zipfile,hashlib
ET.parse('outputs/Rhine.svg')
with zipfile.ZipFile('outputs/Rhine-0.2.zip') as z:
 for l in z.read('files.txt').decode().splitlines():
  k,old,new=l.split('|')
  assert hashlib.sha256(z.read('data/'+Path(k).as_posix())).hexdigest()==new
  if old!='-':assert hashlib.sha256((d/k).read_bytes()).hexdigest()==old
 for k in ['campaigns/eur_napoleon/startpos.esf','campaign_maps/nap_europe/regions.esf','campaign_maps/nap_europe/poi.esf','campaign_maps/nap_europe/trade_routes.esf']:
  b=z.read('data/'+k)
  print(k,[b.count(('eur_'+s).encode('utf-16le')) for s in ['catalauni','meuse','rheinhessen']])
r=idx(Path('work/Rhine.pack'))
for k,v in r.items():
 if k.startswith('text'):
  b=read(v)
  for t in ['Шалон-сюр-Марн','Верден','Майнц']:assert t.encode('utf-16le') in b
print('OK')
