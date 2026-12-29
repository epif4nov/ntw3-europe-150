from pathlib import Path
import re
base=Path('work/kgce')
for town,src,city,region,rus,title,color,area,A,B,pts,center in [
('verdun','picardie_champagne','reims','meuse','Верден','Маас','143, 91, 67',0,157,197,'[[-171.0,-7.0],[-171.0,-3.0],[-171.0,1.0],[-170.0,3.0]]','[-166.0,0.2]'),
('mainz','hessen_nassau','kassel','rheinhessen','Майнц','Рейнгессен','57, 134, 168',1,132,153,'[[-139.0,22.0],[-134.0,21.0],[-132.0,19.5],[-132.0,17.0]]','[-135.8,18.8]')]:
 f=base/'examples/split_lithuania.rs'
 s=f.read_text();c=(base/'src/regionmap/campaign_rows.rs').read_text()
 def edit(t):
  for x,y in [('picardie_champagne',src),('reims',city),('catalauni',region),('chalons',town),('Шалон-сюр-Марн',rus),('Каталаунские поля',title),('Повстанцы Шампани','Местные повстанцы'),('142, 180, 106',color)]:t=t.replace(x,y)
  return t
 (f.parent/(town+'_db.rs.inc')).write_text(edit(c).replace('use crate::','use kgc_port_editor::'))
 s=edit(s).replace('use kgc_port_editor::regionmap::campaign_rows as cr;',f'#[path="{town}_db.rs.inc"] mod cr;')
 s=s.replace('area: 0,',f'area: {area},').replace('(SRC, 0usize)',f'(SRC, {area}usize)').replace('rd.index(SRC)?].areas[0]',f'rd.index(SRC)?].areas[{area}]')
 s=s.replace('usize = 72;',f'usize = {A};').replace('usize = 94;',f'usize = {B};')
 s=re.sub('const INTERIOR: .*',f'const INTERIOR: [[f32;2];4] = {pts};',s).replace('[-178.8, 8.0]',center).replace('[-178.8,8.0]',center)
 s=s.replace('open_vanilla_packs(data)','open_vanilla_packs(Path::new(&args[3]))')
 s=s.replace('let spec = NewRegion {','''for ss in &new_sett {let pt=ss[3].as_xy()?;anyhow::ensure!(rd.locate([pt[0] as f64,pt[1] as f64]).map(|c|c>>16)==Some(new_index as u32),"slot outside {:?}",pt);}
    let spec = NewRegion {''')
 (f.parent/(town+'.rs')).write_text(s)
