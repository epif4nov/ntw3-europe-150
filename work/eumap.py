from scan import *
from html import escape
a=(d/'campaign_maps/nap_europe/regions.esf').read_bytes()
u=lambda i:struct.unpack_from('<I',a,i)[0]
h=lambda i:struct.unpack_from('<H',a,i)[0]
v=a.index(b'\x80\x0a\x00\x00',100000)
verts=list(struct.iter_unpack('<ff',a[v+13:u(v+4)]))
p=u(v+4)+18;cnt=u(p+8);p+=12
art=[];cities=[]
for i in range(cnt):
 end=u(p);k=p+4;l=h(k+1);key=a[k+3:k+3+l*2].decode('utf-16le');k+=3+l*2;kind=a[k+3:k+3+h(k+1)];k+=3+h(k+1)+18
 if kind==b'land':
  shape=''
  j=k+12
  for _ in range(u(k+8)):
   b=u(j+35);r=b+12
   for __ in range(u(b+8)):
    assert a[r+24]==72,(key,j,b,r,a[j:j+48].hex(),a[r:r+40].hex());ring=[verts[u(q)] for q in range(r+29,u(r+25),4)]
    shape+='M'+' '.join('%.2f,%.2f'%(x+410,195-y) for x,y in ring)+'Z'
    r=u(r)
   j=u(j)
  title=key.removeprefix('eur_').replace('_',' ').title()
  c={'eur_znojmo':'Цнайм','eur_oberschlesien':'Оппельн','eur_catalauni':'Шалон','eur_meuse':'Верден','eur_rheinhessen':'Майнц'}.get(key)
  art.append(f'<path class="{"added" if c else "region"}" d="{shape}"><title>{escape(title)}</title></path>')
  if a[j+5:j+8]==b'\x80\x10\0':
   x,y=struct.unpack_from('<ff',a,j+14)
   s=re.search(rb'(?:[a-z_]+:)?eur_[a-z_]+:([^:]+):',a[j:end].replace(b'\x00',b''))
   city=c or (s[1].decode('ascii','ignore').replace('_',' ').title() if s else title)
   cities.append(f'<g class="{"new" if c else "old"}" transform="translate({x+410:.2f} {195-y:.2f})"><circle r="1.25"/><text x="2" y="-1.7">{escape(city)}</text></g>')
 p=end
print(len(art),len(cities),cities[:1])
Path('work/eumap.txt').write_text(''.join(art+cities),encoding='utf8')


