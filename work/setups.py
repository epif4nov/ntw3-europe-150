from scan import *
import json,shutil
root=Path('work/scaler');x=root/'src';k=Path('work/kgce')
root.mkdir(exist_ok=True)
(root/'Cargo.toml').write_text('[package]\nname="eu15"\nversion="0.1.0"\nedition="2024"\n[dependencies]'+(k/'Cargo.toml').read_text().split('[dependencies]')[1].split('zip =')[0]+'\n[profile.release]\nopt-level=2\n')
for f in ['atlas/display','atlas/display.rs','atlas.rs','terrain/formats.rs','terrain/art/grid.rs','terrain/art/stpx.rs']:
 a=k/'src'/f;b=x/f;b.parent.mkdir(exist_ok=True,parents=True)
 if a.is_dir():shutil.copytree(a,b,dirs_exist_ok=True)
 else:shutil.copyfile(a,b)
p=json.loads((k/'assets/policy/connected_atlas.json').read_text());rect=[[-410,-190],[340,195]];p.update(scale=1.5,supertexture_levels=6,world=[[-640,-320],[640,320]],source_world=[[-640,-320],[640,320]],charts=[dict(key='europe',theatres=['1244818741'],theatre_rects={'1244818741':rect},crop_rects=[[[-440,-200],[360,200]]],offset=[53,-5])])
(x/'eu.json').write_text(json.dumps(p))
f=x/'atlas.rs';f.write_text(f.read_text().replace('pub mod campaign;','').replace('pub mod geography;','').replace('../assets/policy/connected_atlas.json','eu.json').replace('1.3516979217529297','1.5'))
(x/'main.rs').write_text('''mod atlas;
mod terrain{pub mod formats;pub mod art{pub mod grid;pub mod stpx;}}
mod model{pub type Progress<'a>=dyn Fn(&str)+Send+Sync+'a;}
fn main()->anyhow::Result<()>{
let report=atlas::display::transform(std::path::Path::new("../test15"),&atlas::Plan::proven(),&|s|println!("{s}"))?;
std::fs::write("../display.json",serde_json::to_string_pretty(&report)?)?;Ok(())}''')
shutil.copytree(d/'campaign_maps/nap_europe',Path('work/test15/campaign_maps/nap_world'),dirs_exist_ok=True)
