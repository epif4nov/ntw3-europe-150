import json
over=json.load(open('work/geocache.json'))[1]['charts']['europe']
fixed=dict(CAI_BORDER_PATROL_POINT=[0],CAI_BORDER_PATROL_ANALYSIS_AREA_SPECIFIC=[3],CAI_HLPP_INFO=[1],CAI_RPTA_EXTERNAL_TRANSITION=[2,5,8],CAI_RPTA_INTERNAL_TRANSITION=[2,4,7],OBSTACLE=[7,9],CAMPAIGN_MISSION=[2],PENDING_BATTLE=[0,2],FAMOUS_BATTLE_INFO=[0],CAI_BDIM_WAIT_HERE=[0,6],CAI_BDIM_MOVE_TO_POSITION=[1,6],CAI_BDIM_COMPLEX_EMBARK_TO=[3,7],CAI_BDIM_OCCUPY_GARRISONABLE_SH=[3],CAI_BDIM_SIEGE_SH=[5],CAI_BDIM_SPLIT=[4],CAI_TRADE_ROUTE_POI_RAID_ANALYSIS=[3],CAI_BDI_UNIT_RECRUITMENT_NEW=[0],CAI_BDI_RECRUITMENT_NEW_FORCE_OF_OR_REINFORCE_TO_STRENGTH=[4])
look=set(fixed)|{'CHARACTER','CAI_TAS_ANALYSIS','CAI_BDI_COMPONENT_PROPERTY_SET','CAI_BASIC_REGION_GROUP_ANALYSIS'}
Q=1048576
def I(o):return struct.unpack_from('<i',a,o)[0]
def pair(p,x,y):
 u,v=I(x),I(y)
 if (u,v)==(0,0) or -2147483648 in (u,v):return
 assert abs(u)<460*Q and abs(v)<210*Q,(p,u,v)
 for o,z,key,shift in [(x,u,'x',53),(y,v,'y',-5)]:
  w=over[key].get(str(z),round(z*1.5)+shift*Q)
  assert abs(w)<(640 if key=='x' else 320)*Q
  struct.pack_into('<i',a,o,w)
 stats[p]+=1
def process(p,r):
 if check:return
 if p=='CHARACTER':
  o=r[12];assert a[o]==72 and (U(o+1)-o-5)%8==0
  for x in range(o+5,U(o+1),8):pair(p,x,x+4)
  return
 if p=='CAI_BASIC_REGION_GROUP_ANALYSIS':
  o=r[7]+1;assert a[o-1]==12
  x,y=struct.unpack_from('<ff',a,o)
  if x or y:struct.pack_into('<ff',a,o,x*1.5+53,y*1.5-5);stats[p]+=1
  return
 if p=='CAI_TAS_ANALYSIS':
  ks=[k for k in range(len(r)-4,0,-2) if a[r[k]]==a[r[k+1]]==4 and max(abs(I(r[k]+1)),abs(I(r[k+1]+1)))>100000]
 elif p=='CAI_BDI_COMPONENT_PROPERTY_SET':
  ks=[k for k in range(1,len(r)-1) if a[r[k-1]]==1 and a[r[k]]==a[r[k+1]]==4]
 else:ks=fixed[p]
 for k in ks:
  assert k+1<len(r) and a[r[k]]==a[r[k+1]]==4,(p,k,len(r))
  pair(p,r[k]+1,r[k+1]+1)
