from scan import *
from PIL import Image
import io
for k,v in idx(e/'gfx.pack').items():
 if 'davout' in k and 'info' not in k:
  a=read(v); im=Image.open(io.BytesIO(a));print(k,a[:18],im.getbbox(),im.getpixel((0,0)));im.save('work/'+k.split('\\')[-1]+'.png')
