from scan import *
import shutil,json
k=Path('work/kgce');f=Path('work/full');f.mkdir(exist_ok=True)
for n in ['Cargo.toml','Cargo.lock']:shutil.copyfile(k/n,f/n)
for n in ['src','assets']:shutil.copytree(k/n,f/n,dirs_exist_ok=True)
p=json.loads(Path('work/scaler/src/eu.json').read_text());p['background_region'].update(key='eur_map_west',source_area=9)
(f/'assets/policy/connected_atlas.json').write_text(json.dumps(p))
a=f/'src/atlas.rs';a.write_text(a.read_text().replace('1.3516979217529297','1.5'))
(f/'examples').mkdir(exist_ok=True)
(f/'examples/eu.rs').write_text('''use kgc_port_editor::atlas::{Plan,geography,campaign};
fn main()->anyhow::Result<()>{
let dir=std::path::Path::new("../testgeo");
let p=Plan::proven();let log=|s:&str|println!("{s}");
let g=geography::transform(dir,&p,&log)?;
std::fs::write("../geo.json",serde_json::to_string_pretty(&g.report)?)?;
let r=campaign::transform(dir,&p,&g,&log)?;
std::fs::write("../campaign.json",serde_json::to_string_pretty(&r)?)?;Ok(())}''')
