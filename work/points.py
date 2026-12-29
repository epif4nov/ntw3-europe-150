from scan import *
s=Path('work/kgce/assets/rules/schema_nap.ron').read_text(encoding='utf8')
for k,b in re.findall(r'(?ms)^    "([a-z_]+_tables)": \[(.*?)(?=^    "|\Z)',s):
 if 'name: "campaign_action_points"' in b or 'name: "movement_cost"' in b:print(k)
a=(d/'campaign_maps/nap_europe/pathfinding.esf').read_bytes()
pos=struct.unpack_from('<I',a,44)[0];print(pos,a[pos:pos+60].hex())
p=struct.unpack_from('<I',a,pos+1)[0]
print(a[p:p+54].hex())
from collections import Counter
table='';r=set()
for line in s.splitlines():
 if '_tables": [' in line:table=line.strip()
 if 'name: "campaign_action_points"' in line or 'name: "movement_cost"' in line:r.add(table)
print(r)
for f in d.glob('*.pack'):
 try:g=idx(f)
 except:continue
 for k,v in g.items():
  if 'campaign_ground_types' in k or 'campaign_map_roads' in k:print(f.name,k,read(v)[:55])
for k in ['campaign_ground_types','campaign_map_roads']:
 b=s.split('"'+k+'_tables": [')[1].split('        "')[0]
 print(k,re.findall(r'name: "(.*?)",\s+field_type: (\w+)',b)[:16])
