from pathlib import Path
p=Path('work/scaler/src/atlas/display/vector.rs');s=p.read_text()
s=s.replace('ns == (1..=ns.len() as u64).collect::<Vec<_>>()','ns.windows(2).all(|x|x[0]<x[1])').replace('let out_names: Vec<String> = if pieces.len() == 1 && plain {','let out_names: Vec<String> = if pieces.len()==src_names.len(){src_names.clone()}else if pieces.len() == 1 && plain {')
s=s.replace('eq(1..=nums.len())','eq(0..nums.len())').replace('eq(1..=pieces.len())','eq(0..pieces.len())').replace('(1..=pieces.len()).collect::<Vec<_>>()','(0..pieces.len()).collect::<Vec<_>>()').replace('format!("rivers/{:02}.rigid_spline", i + 1)','format!("rivers/{:02}.rigid_spline", i)')
s=s.replace('stats.input_points += pts.len();','''stats.input_points += pts.len();
        if geo.charts.len()==1 && xy.iter().all(|p| (-440.0..=360.0).contains(&p[0]) && (-200.0..=200.0).contains(&p[1])){
          let c=&geo.charts[0];stats.output_points+=pts.len();*stats.per_chart.entry(c.key.clone()).or_default()+=1;
          return vec![(c.key.clone(),pts.iter().map(|p|[(p[0] as f64*geo.scale+c.offset[0]/SPLINE_UNIT) as f32,p[1],(p[2] as f64*geo.scale+c.offset[1]/SPLINE_UNIT) as f32]).collect())];
        }''')
p.write_text(s)
