from scan import *
from PIL import Image
import io
for file in ['gfx','model','db']:
 for k,v in idx(e/(file+'.pack')).items():
  if 'davout' in k or '_kv_fatigue' in k:
   a=read(v)
   if file=='gfx':
    im=Image.open(io.BytesIO(a));print(k,im.size,im.mode)
   else:print(k,a[:220])
