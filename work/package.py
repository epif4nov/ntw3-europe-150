from preview import *
assert 'Шалон-сюр-Марн'.encode('utf-16le') in pack.read_bytes()
files=[p for p in r.rglob('*') if p.is_file() and p.suffix!='.svg' and (not (d/p.relative_to(r)).exists() or (d/p.relative_to(r)).read_bytes()!=p.read_bytes())]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else '-'
with zipfile.ZipFile('outputs/Champagne-0.1.zip','w',8) as z:
 lines=[]
 for p in files:
  rel=p.relative_to(r)
  z.write(p,'data/'+rel.as_posix())
  lines.append(f'{rel}|{sha(d/rel)}|{sha(p)}')
 z.writestr('files.txt','\n'.join(lines))
 for n in ['Champagne.svg','Champagne.txt']:z.write('outputs/'+n,n)
print(len(files))
with zipfile.ZipFile('outputs/Champagne-0.1.zip') as z:assert not z.testzip()
