from slots import *
for i,j,k,x in slots(a):
 if re.search('france:|champagne|lorraine|burgundy|rhineland|hessen|picardy|flanders|belgium|normandy|brittany',k) and ('settlement' not in k or k.endswith(':0')):
  print(k,round(struct.unpack_from('<i',a,x+11)[0]/16777216,2),round(struct.unpack_from('<i',a,x+16)[0]/16777216,2))
