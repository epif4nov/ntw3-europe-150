from scan import *
from zipfile import ZipFile,ZIP_DEFLATED
import hashlib
root=Path('work/test15/campaign_maps/nap_world')
base=d/'campaign_maps/nap_europe'
files={}
for f in base.rglob('*'):
 if not f.is_file():continue
 rel=f.relative_to(base)
 if 'tut_napoleon' in rel.parts:continue
 src=(Path('work/testgeo/campaign_maps/nap_world') if f.suffix=='.esf' else root)/rel
 assert src.exists(),rel
 if src.read_bytes()!=f.read_bytes():files['data/campaign_maps/nap_europe/'+rel.as_posix()]=src
files['data/campaigns/eur_napoleon/startpos.esf']=Path('work/startfinal.esf')
files['data/campaigns/eur_napoleon/scripting.lua']=Path('work/testgeo/campaigns/wld_napoleon/scripting.lua')
files['save_games/NTW3 Europe 150 October 1807.save']=Path('work/savefinal.esf')
print(len(files),sum(f.stat().st_size for f in files.values()))
out=Path('outputs/NTW3-Europe-150-test.zip')
with ZipFile(out,'w',ZIP_DEFLATED,compresslevel=2) as z:
 z.writestr('README.txt',Path('work/read150.txt').read_bytes())
 for k,f in files.items():z.write(f,k)
with ZipFile(out) as z:
 for k,f in files.items():assert z.read(k)==f.read_bytes()
print('verified',out.stat().st_size)
