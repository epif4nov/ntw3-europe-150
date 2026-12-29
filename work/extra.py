from pathlib import Path
import re
p=Path('work/full/src/atlas/campaign/convert.rs')
names=set(re.findall(r'/([A-Z_0-9\[\]]+): ',Path('work/extra.log').read_text()))
print(names)
p.write_text(p.read_text().replace('"AUTO_GENERATOR_INPUT"|',''.join('"'+n+'"|' for n in sorted(names))+'"AUTO_GENERATOR_INPUT"|'))
