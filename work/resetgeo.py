from scan import *
import shutil
t=Path('work/testgeo')
m=t/'campaign_maps/nap_world';m.mkdir(exist_ok=True,parents=True)
for p in (d/'campaign_maps/nap_europe').glob('*.esf'):shutil.copyfile(p,m/p.name)
shutil.copytree(d/'campaigns/eur_napoleon',t/'campaigns/wld_napoleon',dirs_exist_ok=True)
