from scan import *
cols=['#b77937','#994e36','#267b77']
s="""<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="640" viewBox="0 0 1160 640"><defs><clipPath id="map"><rect x="30" y="115" width="1100" height="410" rx="8"/></clipPath></defs><rect width="1160" height="640" fill="#121e29"/><g font-family="Segoe UI, sans-serif" fill="#fff1d2"><text x="35" y="40" font-size="16" letter-spacing="3" fill="#e1be84">NAPOLEON    /    ЕВРОПА     •     0.2</text><text x="34" y="90" font-family="Georgia" font-size="38">От Шампани до Рейна</text><g clip-path="url(#map)"><rect x="30" y="115" width="1100" height="410" fill="#203545"/>"""
for j,n in enumerate(['stage2','stage3fr','stage']):
 t=Path('work/'+n+'/split.svg').read_text()
 for pts,c in re.findall('<polygon points="([^"]+)" fill="([^"]+)"',t):
  if j==2 and c=='#fb7':continue
  color='#3a5666' if c=='#fb7' else cols[[1,2,0][j]]
  s+=f'<polygon points="{pts}" transform="translate(-10 116) scale(1.02)" fill="{color}" stroke="{color}" stroke-width="1"/>'
for x,y,t in [(319,267,'Реймс'),(432,260,'Шалон'),(560,338,'Верден'),(862,152,'Майнц'),(382,380,'Труа'),(157,173,'Амьен'),(650,299,'Мец'),(790,360,'Страсбург'),(100,300,'Париж')]:
 x=x*1.02-10;y=y*1.02+116
 s+=f'<circle cx="{x}" cy="{y}" r="5" fill="#fadb99" stroke="#1b2633" stroke-width="2"/><text x="{x+10}" y="{y+6}" font-size="18" stroke="#162636" stroke-width="4" paint-order="stroke">{t}</text>'
s+='</g>'
for i,name in enumerate(['Каталаунские поля','Маас','Рейнгессен']):
 x=38+340*i
 s+=f'<rect x="{x}" y="551" width="20" height="20" fill="{cols[i]}"/><text x="{x+32}" y="568" font-size="19">{name}</text>'
s+='<text x="38" y="610" fill="#b3c9ce" font-size="15">Схема игровых провинций. Положение соседних городов приблизительное.</text></g></svg>'
Path('outputs/Rhine.svg').write_text(s,encoding='utf8')
