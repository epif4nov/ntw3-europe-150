from scan import *
for k,v in idx(e/'model.pack').items():
 if 'francec_gen_' in k and '.officer' in k:
  a=read(v);print(k.split('_')[-1], [x.split('\\')[-1] for x in re.findall('[ -~]{3,}',a.decode('utf-16le'))][:24])
a=read(list(idx(e/'db.pack').values())[1]);i=5
while i<len(a):
 l=int.from_bytes(a[i:i+2],'little')*2;i+=2;print(a[i:i+l].decode('utf-16le'),struct.unpack_from('<f',a,i+l)[0],end=' ');i+=l+4
