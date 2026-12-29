from scan import *
r=idx(e/'model.pack')
for tag in ['Hats/Officer_Bicorn','hands/Gloves','belts/Officer_Sash']:
 print(sorted({x[29:] for k,v in r.items() if '.officer.' in k for x in re.findall('[ -~]{3,}',read(v).decode('utf-16le',errors='ignore')) if tag.lower() in x.lower()})[:22])
