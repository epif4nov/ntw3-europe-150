from pathlib import Path
base=Path('work/kgce')
f=base/'src/regionmap/regions.rs'
s=f.read_text().replace('area.outlines.len() == 1 && area.outlines[0].outer','(area.outlines.len() == 1 || (split.key=="eur_picardie_champagne" && area.outlines.len()==3)) && area.outlines[0].outer').replace('let faces_s = self.triangulate_ring(&ring_s);','''let mut rings=vec![ring_s.as_slice()];
        for hole in area.outlines.iter().skip(1){rings.push(hole.ring.as_slice());}
        let faces_s=self.triangulate_area(&rings);'''.replace('in area.outlines','in self.regions[ri].areas[split.area].outlines'))
f.write_text(s)
for f in [base/'examples/split_lithuania.rs',base/'src/regionmap/campaign_rows.rs']:
 s=f.read_text()
 for x,y in [('Lithuanian Rebels','Повстанцы Шампани'),('Samogitian Rebels','Повстанцы Шампани'),('Samogitia','Каталаунские поля'),('Siauliai','Шалон-сюр-Марн'),('eur_lithuania','eur_picardie_champagne'),('vilnius','reims'),('samogitia','catalauni'),('siauliai','chalons'),('area: 1,','area: 0,'),('areas[1]','areas[0]'),('(SRC, 1usize)','(SRC, 0usize)'),('usize = 203;', 'usize = 72;'),('usize = 238;', 'usize = 94;'),('[[88.5, 81.8], [86.0, 82.2], [83.0, 82.6], [80.0, 82.8]]','[[-168.0,3.8],[-177.0,3.7],[-183.8,4.0],[-184.0,10.5]]'),('[83.3, 87.3]','[-178.8, 8.0]'),('let src_center =','let old_errors=rd.topology_check(); let src_center ='),('rd.store(&mut file.root)?;', '''for p in rd.topology_check(){anyhow::ensure!(old_errors.contains(&p),"{p}");}
    anyhow::ensure!(rd.locate([-178.8,8.0]).map(|c|c>>16)==Some(new_index as u32));
    rd.store(&mut file.root)?;''')]:s=s.replace(x,y)
 f.write_text(s)
