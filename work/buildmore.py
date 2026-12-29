from pathlib import Path
s=Path('work/migrate.py').read_text()
s=s[:s.index('def process')]+'''look.update(re.findall(r'/([A-Z_0-9\\[\\]]+): ',Path('work/extra.log').read_text()))
def process(path,row):
 if path not in seen or path=='CAI_TAS_ANALYSIS' and len(seen)<0:
  if path=='CAI_TAS_ANALYSIS' and not any(a[o]==4 and U(o+1)>4194304 and U(o+1)<4000000000 for o in row):return
  seen.add(path);print(path,len(row),' '.join(str(k)+'='+str(round(struct.unpack_from('<i',a,o+1)[0]/1048576,2)) for k,o in enumerate(row) if a[o]==4 and (U(o+1) or len(row)<25)))
 if path=='CAI_BASIC_REGION_GROUP_ANALYSIS' and len(xy[path,7])==15:print(xy[path,7][:6])
'''+s[s.index('def run'):]
Path('work/more.py').write_text(s)
