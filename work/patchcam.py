from pathlib import Path
p=Path('work/full/src/atlas/campaign/convert.rs')
s=p.read_text().replace('str_at(children, 0)?.to_string(), hint','str_at(children, if children[0].name()==Some("LINE_OF_SIGHT"){1}else{0})?.to_string(), hint').replace('|| KNOWN_I32_IDS.contains','|| (pname=="REGION" && at==5 && items[0].name()==Some("LINE_OF_SIGHT")) || KNOWN_I32_IDS.contains')
p.write_text(s)
p=p.parent/'script.rs';s=p.read_text();i=s.index('    let call = Regex');j=s.index('\n#[cfg(test)]',i)
p.write_text(s[:i]+r'''    let mut counts=BTreeMap::new();
    let mut out=String::new();
    let mut n=0;let mut pan=false;
    let re=Regex::new(r#"(?P<lead>SetCameraTargetInstant\(|show_message_event\("[^"]+",\s*|\{\s*)(?P<x>-?[\d.]+),\s*(?P<y>-?[\d.]+)"#)?;
    for line in source.split_inclusive('\n'){
        if line.contains("ScrollCamera("){pan=true;}
        if pan || line.contains("SetCameraTargetInstant(")||line.contains("show_message_event("){
            let mut last=0;
            for m in re.captures_iter(line){
                let x:f64=m["x"].parse()?;let y:f64=m["y"].parse()?;
                let q=plan.xy([x,y],&plan.charts[0]);
                ensure!(Plan::contains(plan.world,q),"camera out of range {q:?}");
                out.push_str(&line[last..m.name("x").unwrap().start()]);out.push_str(&format!("{:.5}, {:.5}",q[0],q[1]));last=m.get(0).unwrap().end();
                *counts.entry(if pan{"pan"}else if line.contains("show_message_event"){"event"}else{"target"}).or_insert(0)+=1;n+=1;
            }
            out.push_str(&line[last..]);if line.contains(')'){pan=false;}
        }else{out.push_str(line);}
    }
    ensure!(n>0 && !pan && !source.contains("set_map_bounds("));
    Ok((out,json!({"counts":counts,"bounds":[src_bounds,new_bounds]})))
}
'''+s[j:])
f=Path('work/full/examples/eu.rs');s=f.read_text();s=s.replace('let g=geography::transform(dir,&p,&log)?;', '''let cache=std::path::Path::new("../geocache.json");
let g=if cache.exists(){
let (contract,point_overrides,report)=serde_json::from_slice(&std::fs::read(cache)?)?;
geography::Geography{source_regions:kgc_port_editor::esf::read(&std::fs::read("../region0.esf")?)?,contract,point_overrides,report}
}else{
std::fs::copy(dir.join("campaign_maps/nap_world/regions.esf"),"../region0.esf")?;
let g=geography::transform(dir,&p,&log)?;
std::fs::write(cache,serde_json::to_vec(&(&g.contract,&g.point_overrides,&g.report))?)?;g};''')
f.write_text(s)
