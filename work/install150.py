from pathlib import Path
import os,zipfile,shutil
g=Path(r'C:\Program Files (x86)\Steam\steamapps\common\Napoleon Total War')
s=Path(os.environ['APPDATA'])/'The Creative Assembly/Napoleon/save_games'
b=Path('outputs/NTW3-before-150.zip')
with zipfile.ZipFile('outputs/NTW3-Europe-150-test.zip') as z:
 files={}
 for n in z.namelist():
  if n=='README.txt':continue
  assert '..' not in n and '\\' not in n and ':' not in n
  if n.startswith(('data/campaign_maps/nap_europe/','data/campaigns/eur_napoleon/')):
   f=g/n
   assert f.is_file() and f.resolve().is_relative_to(g/'data'),n
  else:
   assert n=='save_games/NTW3 Europe 150 October 1807.save'
   f=s/Path(n).name
   assert not f.exists()
  files[n]=f
 assert len(files)==407 and not z.testzip()
 autos=[p for p in s.glob('*.save') if 'auto' in p.name.lower() or 'авто' in p.name.lower() or p.name=='NTW3 Europe October 1807.save']
 assert shutil.disk_usage(g).free>800000000+sum(p.stat().st_size for p in autos)
 if not b.exists():
  with zipfile.ZipFile(b,'x') as out:
   for n,f in files.items():
    if n.startswith('data/'):out.write(f,n)
   for p in autos:out.write(p,'save_games/'+p.name)
 with zipfile.ZipFile(b) as old:
  for n in old.namelist():
   assert old.read(n)==((g/n) if n.startswith('data/') else s/Path(n).name).read_bytes()
  assert all(n in old.namelist() for n in files if n.startswith('data/'))
  print('backup verified',len(old.namelist()),flush=True)
  done=[]
  try:
   for n,f in files.items():
    with f.open('wb' if n.startswith('data/') else 'xb') as w:
     done.append(n)
     w.write(z.read(n))
   for n,f in files.items():assert f.read_bytes()==z.read(n)
   print('verified',len(done))
  except:
   for n in reversed(done):
    if n.startswith('data/'):files[n].write_bytes(old.read(n))
    else:files[n].unlink()
   raise
