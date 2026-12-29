from pathlib import Path
s=Path('work/more.py').read_text()
s=s[:s.index('def process')]+'''def process(path,row):
 if path in ('CAI_TAS_ANALYSIS','CAI_BDI_COMPONENT_PROPERTY_SET','CAI_BDI_RECRUITMENT_NEW_FORCE_OF_OR_REINFORCE_TO_STRENGTH','CAI_BDI_UNIT_RECRUITMENT_NEW') and stats[path]<2 and any(a[o]==4 and 4194304<U(o+1)<4290000000 for o in row):
  stats[path]+=1;print(path,' '.join(str(k)+'='+str(struct.unpack_from('<i',a,o+1)[0]) if a[o]==4 else str(k)+':'+str(a[o])+'v'+str(U(o+1)) for k,o in list(enumerate(row))[-27:]))
'''+s[s.index('def run'):]
Path('work/detail.py').write_text(s)
