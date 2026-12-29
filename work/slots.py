from esf import *
def slots(a):
 for m in re.finditer(rb'\x80\x7c\x00.',a,re.S):
  i=m.start();j=int.from_bytes(a[i+4:i+8],'little')
  if not i<j<len(a):continue
  t=re.search(rb'\x0e(..)((?:[a-z]\x00)+(?:\x3a\x00)(?:[a-z0-9_:.-]\x00){5,})',a[i+8:j],re.S)
  if not t:continue
  x=i+8+t.end()
  yield i,j,t[2].decode('utf-16le'),x
if __name__=='__main__':
 import collections
 for b in [a,(e.parent.parent/'Scripts/Europe/startpos.esf').read_bytes()]:
  r=list(slots(b));print(len(r),collections.Counter(k.split(':')[0] for i,j,k,x in r).most_common(15))
  for i,j,k,x in r:
   if 'alsace' in k or 'eur_france:' in k:print(i,j-i,k,b[x:x+37].hex())
