use kgc_port_editor::atlas::{Plan,geography,campaign};
fn main()->anyhow::Result<()>{
let dir=std::path::Path::new("../testgeo");
let p=Plan::proven();let log=|s:&str|println!("{s}");
let cache=std::path::Path::new("../geocache.json");
let g=if cache.exists(){
let (contract,point_overrides,report)=serde_json::from_slice(&std::fs::read(cache)?)?;
geography::Geography{source_regions:kgc_port_editor::esf::read(&std::fs::read("../region0.esf")?)?,contract,point_overrides,report}
}else{
std::fs::copy(dir.join("campaign_maps/nap_world/regions.esf"),"../region0.esf")?;
let g=geography::transform(dir,&p,&log)?;
std::fs::write(cache,serde_json::to_vec(&(&g.contract,&g.point_overrides,&g.report))?)?;g};
std::fs::write("../geo.json",serde_json::to_string_pretty(&g.report)?)?;
for (mode,f) in [("start","../eu.esf"),("save","../Europe.save")]{
let folder=dir.join("campaigns/wld_napoleon");
std::fs::copy(f,folder.join("startpos.esf"))?;
std::fs::copy("../ntdata/campaigns/eur_napoleon/scripting.lua",folder.join("scripting.lua"))?;
match campaign::transform(dir,&p,&g,&log){
Ok(r)=>{std::fs::write(format!("../{mode}.json"),serde_json::to_string_pretty(&r)?)?;std::fs::copy(folder.join("startpos.esf"),format!("../{mode}15.esf"))?;println!("SUCCESS {mode}");},
Err(e)=>println!("FAIL {mode}: {e:#}")}}Ok(())}