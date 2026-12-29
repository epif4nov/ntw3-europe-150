from scan import *
from slots import slots
import zipfile,hashlib
r=Path('work/stage')
a=(r/'campaigns/eur_napoleon/startpos.esf').read_bytes()
print([k for _,_,k,_ in slots(a) if 'catalauni' in k])
pack=next(r.glob('*.pack'));print(list(idx(pack)))
s=(r/'split.svg').read_text()
svg='''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="700" viewBox="0 0 960 700">
<rect width="960" height="700" fill="#141f2b"/><g font-family="Segoe UI, sans-serif" fill="#f3e8cc">
<text x="38" y="46" font-size="16" letter-spacing="3" fill="#ddb978">NAPOLEON   /   ЕВРОПА     •     01</text>
<text x="36" y="96" font-size="40" font-family="Georgia">Каталаунские поля</text>
<g transform="translate(20 110)">'''
for pts,c in re.findall('<polygon points="([^"]+)" fill="([^"]+)"',s):
 col='#bc7538' if c=='#7fb' else '#375a70'
 svg+=f'<polygon points="{pts}" fill="{col}" stroke="{col}" stroke-width="1"/>'
for pts in re.findall('<polyline points="([^"]+)"',s):svg+=f'<polyline points="{pts}" fill="none" stroke="#f3d9a3" stroke-width="1.3"/>'
for x,y,t in [(60,56,'Кале'),(157,173,'Амьен'),(319,267,'Реймс'),(382,380,'Труа'),(432,260,'Шалон-сюр-Марн')]:
 svg+=f'<circle cx="{x}" cy="{y}" r="5" fill="#ffe1a0" stroke="#121f27" stroke-width="2"/><text x="{x+10}" y="{y+6}" font-size="17" stroke="#152430" stroke-width="4" paint-order="stroke">{t}</text>'
svg+='''</g><g transform="translate(680 177)" font-size="17">
<rect width="17" height="17" fill="#bc7538"/><text x="29" y="15">Новая провинция</text>
<rect y="45" width="17" height="17" fill="#375a70"/><text x="29" y="60">Пикардия и Шампань</text>
<path d="M0 94H235" stroke="#617585"/><text y="135">Владелец — Франция</text><text y="170">2 торговых маршрута</text><text y="205">3 слота столицы</text></g>
<text x="38" y="665" font-size="15" fill="#bbc9d2">Границы из тестовой кампании. Положение Шалона условное.</text></g></svg>'''
Path('outputs/Champagne.svg').write_text(svg,encoding='utf8')
