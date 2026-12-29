from scan import *
p=Path('outputs/Marshals.pack')
g=idx(e/'gfx.pack')
for j,(k,v) in enumerate(idx(p).items()):
 if 'info' in k:continue
 a=read(g[k]);b=read(v)
 print(j,k,len(a),b[:18].hex())
 Path(f'work/ref{j}').write_bytes(a)
 Path(f'work/pos{j}').write_text(str(v[1]))
