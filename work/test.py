from scan import *
from PIL import Image
import io
r=idx(Path('work/Marshals.pack'));assert len(r)==26
for k,v in r.items():
 im=Image.open(io.BytesIO(read(v)));im.load()
 if im.size==(66,88):
  assert im.getpixel((0,0))[3]==0
  if 'cards' in k:im.save('work/'+k.split('\\')[-1]+'.png')
