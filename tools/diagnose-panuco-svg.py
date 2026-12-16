"""Vue de rapprochement, sans modification des sources ; données-secteur exportées depuis le JS."""
from pathlib import Path
import json, math, xml.etree.ElementTree as ET
from collections import Counter
from PIL import Image, ImageDraw, ImageFont
from svgpathtools import parse_path

REPO = Path(__file__).resolve().parents[1]
BASE = REPO.parent / 'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
OUT = BASE / 'Diagnostic-Panuco'
D = json.loads((OUT / 'donnees-secteur.json').read_text(encoding='utf-8'))
NS = {'s': 'http://www.w3.org/2000/svg'}
root = ET.parse(BASE / 'pavillon-noir-reference-fluviale.svg').getroot()
layer = root.find("s:g[@id='axes-a-qualifier']", NS)
colors = {'panuco-main': '#be2436', 'f-12-4-a-main': '#1269bb', 'panuco-b': '#8d3bad', 'panuco-c': '#168046'}
records = []
for el in layer.findall('.//s:path', NS):
    curve = parse_path(el.get('d'))
    box = curve.bbox()
    if box[1] < 500 or box[0] > 1400 or box[3] < 1250 or box[2] > 2300:
        continue
    pts = []
    for seg in curve:
        n = max(2, math.ceil(seg.length(error=1e-3) / 2))
        pts.extend(seg.point(i / n) for i in range(n + 1))
    # Appartenance géométrique au véritable hexagone, pas au seul centre.
    def inside(z, cell):
        x, y = abs(z.real-cell['x']), abs(z.imag-cell['y'])
        r = D['radius']
        return x <= math.sqrt(3)*r/2 and y <= r-x/math.sqrt(3)
    hits = {key: int(sum(inside(z, c) for z in pts)) for key, c in D['cells'].items() if c.get('fluvialCurrents')}
    hits = {k: n for k, n in hits.items() if n}
    votes = Counter()
    for key, n in hits.items():
        for current in D['cells'][key].get('fluvialCurrents', []):
            votes[current['courseId']] += n
    records.append({'id': el.get('id'), 'bbox': list(box), 'start': [curve.start.real,curve.start.imag], 'end':[curve.end.real,curve.end.imag], 'sampledCellHits': hits, 'courseSampleVotes': dict(votes.most_common()), '_pts': pts})

font_path = Path('C:/Windows/Fonts/arial.ttf')
def font(n):
    return ImageFont.truetype(str(font_path),n) if font_path.exists() else ImageFont.load_default()
source = Image.open(REPO/'medias/cartes/jaillot-1708.jpg').convert('RGB')
for name, crop, scale in [('ensemble',(500,1250,1400,2300),1.2),('embouchures',(1010,1810,1310,2200),3)]:
    x0,y0,x1,y1=crop
    w,h=round((x1-x0)*scale),round((y1-y0)*scale)
    im=Image.new('RGB',(w+440,h+100),'#faf8f2')
    im.paste(source.crop(crop).resize((w,h)),(0,60))
    draw=ImageDraw.Draw(im)
    def xy(x,y):return ((x-x0)*scale,(y-y0)*scale+60)
    draw.text((12,12),'Pánuco–Tamesí : cellules enregistrées et tracés SVG',font=font(22),fill='#222222')
    # Surfaces cellulaires légères, limites et centres ; aucun raccord déduit.
    for key,c in D['cells'].items():
        cs=[v['courseId'] for v in c.get('fluvialCurrents',[]) if v['courseId'] in colors]
        if not cs or not(x0-30<c['x']<x1+30 and y0-30<c['y']<y1+30):continue
        poly=[xy(c['x']+D['radius']*math.cos(math.radians(30+i*60)),c['y']+D['radius']*math.sin(math.radians(30+i*60))) for i in range(6)]
        draw.line(poly+[poly[0]],fill=colors[cs[0]],width=2)
        p=xy(c['x'],c['y']);draw.ellipse((p[0]-3,p[1]-3,p[0]+3,p[1]+3),fill=colors[cs[0]])
        if name=='embouchures':draw.text((p[0]+4,p[1]+2),key,font=font(12),fill='#111111',stroke_width=1,stroke_fill='white')
    for rec in records:
        pts=rec['_pts']
        for a,b in zip(pts,pts[1:]):
            if x0<=a.real<=x1 and y0<=a.imag<=y1 and x0<=b.real<=x1 and y0<=b.imag<=y1:
                draw.line([xy(a.real,a.imag),xy(b.real,b.imag)],fill='#ee7000',width=3)
        visible=[z for z in pts if x0+10<z.real<x1-10 and y0+10<z.imag<y1-10]
        if visible:
            z=visible[len(visible)//2];p=xy(z.real,z.imag)
            draw.text(p,rec['id'][-3:],font=font(17),fill='#873700',stroke_width=2,stroke_fill='white')
    lx=w+18;y=75
    for title,col in [('Pánuco principal','#be2436'),('Tamesí : f-12-4-a-main','#1269bb'),('Pánuco B : panuco-b','#8d3bad'),('Pánuco C : panuco-c','#168046'),('Chemins SVG à identifier','#ee7000')]:
        draw.text((lx,y),title,font=font(18),fill=col);y+=32
    for line in ['Contours = cellules renseignées','Chiffres orange = fin des ID SVG','Aucune connexion nouvelle déduite.','Les cellules ne prouvent pas le rôle','ni l’identité hydrologique du chemin.']:
        draw.text((lx,y+15),line,font=font(16),fill='#333333');y+=27
    y+=35
    for m in D['mouths']:
        draw.text((lx,y),f"Embouchure : {m['cellKey']}",font=font(16),fill='#333333');y+=26
    draw.rectangle((0,0,w+440,59),fill='#faf8f2')
    draw.text((12,12),'Pánuco–Tamesí : cellules enregistrées et tracés SVG',font=font(22),fill='#222222')
    im.save(OUT/f'panuco-{name}.png')
public=[{k:v for k,v in r.items() if k!='_pts'} for r in records]
(OUT/'rapprochement-traces.json').write_text(json.dumps(public,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for r in public:
    print(r['id'], 'bbox', [round(v,1) for v in r['bbox']], 'votes',r['courseSampleVotes'])
