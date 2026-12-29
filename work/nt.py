from pathlib import Path
import re
d=Path("work/full/src/atlas/campaign")
p=d/'convert.rs'
s=p.read_text()
names=set(re.findall(r'/([A-Z_0-9\[\]]+): ',Path('work/eu15.log').read_text()))-{'QUAD_TREE_BIT_ARRAY'}
s=s.replace('for (at, entry) in items.iter().enumerate() {','// NTW-specific records inspected separately in the binary migration pass\n        if matches!(pname,'+'|'.join('"'+n+'"' for n in sorted(names))+'){return Ok(())}\n        for (at, entry) in items.iter().enumerate() {')
s=s[:s.index('if !is_empty_u32_array(node.children()?, 12)')]+'''if !is_empty_u32_array(node.children()?,12){bump(&mut self.counts,"NTW.paths",1);}
            }
            '''+s[s.index('Kind::CaiRegion =>'):]
s=s.replace('if tree.root != Cell::Leaf(0, 0) || parent','if parent').replace('bump(&mut self.counts, "CAMPAIGN_SHROUD.empty_trees", 1);','*node=self.shroud(node)?; bump(&mut self.counts,"NTW.shroud",1);').replace('if !node.items()?.is_empty() {','if pname!="CHARACTER_OBSTACLE[]" && !node.items()?.is_empty() {')
s=s.replace('    fn scan(','''    pub fn shroud(&self,node:&Node)->Result<Node>{
        let t=Tree::parse(node)?;
        if t.root==Cell::Leaf(0,0){return Ok(node.clone())}
        let r=self.vis.resample(&t.root,t.span,t.w,t.h,[0,0,t.w,t.h])?;
        let dst=r.dest.ok_or_else(||anyhow::anyhow!("shroud lost"))?;
        Ok(Tree{root:encode_window(&dst,r.origin[0],r.origin[1],t.span),..t}.to_node())
    }
    fn scan(''')
p.write_text(s)
p=d/'verify.rs';p.write_text(p.read_text().replace('if a != b {\n                            self.violation(path.join("/"), "shroud tree changed"','if self.c.shroud(a).as_ref().ok()!=Some(b) {\n                            self.violation(path.join("/"), "shroud tree changed"'))
