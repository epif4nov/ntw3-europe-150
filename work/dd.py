from pathlib import Path
p=Path('work/scaler/src/atlas/display/rasters.rs')
s=p.read_text().replace('&bytes[84..88] == b"DXT5"','(&bytes[84..88] == b"DXT5" || &bytes[84..88]==b"DXT3")')
s=s.replace('let src_px = dxt::blocks_to_pixels','let d3=&self.header[84..88]==b"DXT3";let mut src_px = dxt::blocks_to_pixels').replace('let fill_px = match &fill {','''if d3{for (j,b) in self.blocks0.chunks_exact(16).enumerate(){for k in 0..16{let x=j%(self.w/4)*4+k%4;let y=j/(self.w/4)*4+k/4;src_px[4*(y*self.w+x)+3]=((b[k/2]>>((k%2)*4))&15)*17;}}}
        let mut fill_px = match &fill {''').replace('let mut canvas = vec![0u8; ow * oh * 4];','''if d3{if let Some(b)=&fill{for k in 0..16{fill_px[k][3]=((b[k/2]>>((k%2)*4))&15)*17;}}}
        let mut canvas = vec![0u8; ow * oh * 4];''')
s=s.replace('out.extend_from_slice(&level0);','''fn alpha3(data:&mut [u8],px:&[u8],w:usize){for (j,b) in data.chunks_exact_mut(16).enumerate(){let block=dxt::gather_block(px,w,j%(w/4),j/(w/4));for i in 0..8{b[i]=((block[i*2][3] as u16+8)/17) as u8 | ((((block[i*2+1][3] as u16+8)/17) as u8)<<4);}}}
        if d3 {alpha3(&mut level0,&canvas,ow);}
        out.extend_from_slice(&level0);''').replace('out.extend_from_slice(&dxt::pixels_to_blocks(&padded, ph, pw));','let mut mip=dxt::pixels_to_blocks(&padded,ph,pw);if d3{alpha3(&mut mip,&padded,pw);}out.extend_from_slice(&mip);')
p.write_text(s)
