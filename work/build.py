from scan import *
from PIL import Image
import io,zipfile
out=Path('outputs')
names='berthier murat moncey jourdan massena augereau bernadotte soult brune lannes mortier ney davout bessieres kellermann lefebvre perignon serurier victor macdonald marmont oudinot suchet saint_cyr poniatowski grouchy'.split()
ru='Бертье Мюрат Монсей Журдан Массена Ожеро Бернадот Сульт Брюн Ланн Мортье Ней Даву Бессьер Келлерман Лефевр Периньон Серюрье Виктор Макдональд Мармон Удино Сюше Сен-Сир Понятовский Груши'.split()
gfx=idx(e/'gfx.pack');model=idx(e/'model.pack')
def pack(name,r):
 f=out/(name+'.pack')
 index=b''.join(struct.pack('<I',len(v))+k.encode()+b'\0' for k,v in sorted(r.items()))
 f.write_bytes(struct.pack('<4s5I',b'PFH0',3,0,0,len(r),len(index))+index+b''.join(v for k,v in sorted(r.items())))
 assert {k:read(v) for k,v in idx(f).items()}==r
 print(name,len(r))
def officer(n):return 'variantmodels/units/francec_gen_'+n+'.officer.unit_variant'
def key(s):return s.replace('/','\\')
por={};units={};models={};roster=[];seen=set()
with zipfile.ZipFile(out/'Atelier.zip','w',8) as z:
 for i,n in enumerate(names):
  for path,size in [('ui/portraits/custom/cards/gen_'+n+'.tga',66),('ui/portraits/custom/info/gen_'+n+'.jpg',204),('ui/units/icons/francec_gen_'+n+'_icon.tga',66),('ui/units/info/francec_gen_'+n+'_info.tga',280)]:
   im=Image.open(f'work/{i}-{size}.png');buf=io.BytesIO()
   if size==204:im.convert('RGB').save(buf,'JPEG',quality=96)
   else:im.convert('RGBA').save(buf,'TGA')
   z.writestr(path,buf.getvalue())
   if key(path) in gfx:
    ref=Image.open(io.BytesIO(read(gfx[key(path)])))
    assert ref.size==im.size,(path,ref.size)
    (por if 'portraits' in path else units)[key(path)]=buf.getvalue()
  exists=key(officer(n)) in model
  base=n if exists else ['ney','massena','bernadotte'][i%3]
  raw=read(model[key(officer(base))])
  for j in range(36):
   q=(i+j)%36
   a=raw
   for x,y in [('Gloves_2','Gloves_'+str(1+q%2)),('Officer_Sash_1','Officer_Sash_'+str(1+q//2%3)),('Officer_Bicorn/2/texture','Officer_Bicorn/'+str(1+q//6%3)+'/texture'),('Officer_Bicorn_3/tex','Officer_Bicorn_'+str(3+2*(q//6%2))+'/tex'),('Officer_Bicorn_5/mesh','Officer_Bicorn_'+str(3+2*(q//12%2))+'/mesh')]:
    a=a.replace(x.encode('utf-16le'),y.encode('utf-16le'))
   if a!=raw and a not in seen:break
  assert len(a)==len(raw) and a not in seen and a!=raw,n
  seen.add(a);z.writestr(officer(n),a)
  if exists:models[key(officer(n))]=a
  roster.append(f'{i+1:02}  {ru[i]} ({n})  '+('портрет и офицер' if exists else 'портрет' if key('ui/portraits/custom/cards/gen_'+n+'.tga') in por else 'резерв'))
 z.writestr('Маршалы.txt','\n'.join(roster).encode('utf-8-sig'))
print(roster)
pack('Marshals',por|units);pack('Officers',models)
k,v=list(idx(e/'db.pack').items())[1];b=bytearray(read(v));i=5
delta={'idle_rain':-10,'idle_snow':-8,'gradient_shallow':6,'gradient_steep':12,'gradient_very_steep':25,'running':9,'running_cavalry':11}
while i<len(b):
 l=int.from_bytes(b[i:i+2],'little')*2;i+=2;s=b[i:i+l].decode('utf-16le');i+=l
 if s in delta:struct.pack_into('<f',b,i,delta.pop(s))
 i+=4
assert not delta and i==len(b)
pack('Terrain',{k:b})
