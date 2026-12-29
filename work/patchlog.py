from pathlib import Path
p=Path('work/full/src/atlas/campaign/convert.rs');s=p.read_text().replace('for p in problems.iter().take(limit) {','let mut seen=std::collections::BTreeSet::new();for p in problems.iter().filter(|p|seen.insert((p.at.clone(),p.detail.clone()))).take(100) {')
p.write_text(s)
p=Path('work/full/examples/eu.rs');s=p.read_text().split('let r=campaign::transform')[0]+'''for (mode,f) in [("start","../eu.esf"),("save","../Europe.save")]{
let folder=dir.join("campaigns/wld_napoleon");
std::fs::copy(f,folder.join("startpos.esf"))?;
std::fs::copy("../ntdata/campaigns/eur_napoleon/scripting.lua",folder.join("scripting.lua"))?;
match campaign::transform(dir,&p,&g,&log){
Ok(r)=>{std::fs::write(format!("../{mode}.json"),serde_json::to_string_pretty(&r)?)?;std::fs::copy(folder.join("startpos.esf"),format!("../{mode}15.esf"))?;println!("SUCCESS {mode}");},
Err(e)=>println!("FAIL {mode}: {e:#}")}}Ok(())}'''
p.write_text(s)
