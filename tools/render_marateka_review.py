"""Contrôle sectoriel sur Jaillot, courants de l'export, grille et masque courant."""
from pathlib import Path
import math,json
from PIL import Image,ImageDraw,ImageFont
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
CODES={'marateka':'M','marateka-b':'M-B','copanama':'C','copanama-b':'C-B','saramacca':'S','marrawini-b':'MW-B','marrawini':'MW','suriname':'SU'}
def render(grid,curves,coverage,surfaces=None,lot=39):
 bg=Image.open(repo/'medias/cartes/jaillot-1708.jpg').convert('RGB');g=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
 font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18);small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',15)
 highlights={r['cellule'] for v in coverage.values() for r in v['sansTrace']}|{'106_165','106_164','111_164','107_162'}
 if lot==40:highlights=set()
 def view(box,scale,name):
  x0,y0,x1,y1=box;xy=lambda x,y:((x-x0)*scale,(y-y0)*scale)
  im=bg.crop(box).resize((round((x1-x0)*scale),round((y1-y0)*scale)),Image.Resampling.LANCZOS);d=ImageDraw.Draw(im)
  from shapely.geometry import box as clipbox
  overlay=Image.new('RGBA',im.size,(0,0,0,0));od=ImageDraw.Draw(overlay)
  def polys(g):
   if g.is_empty:return []
   if g.geom_type=='Polygon':return [g]
   return [p for child in getattr(g,'geoms',[]) for p in polys(child)]
  for cid,geoms in (surfaces or {}).items():
   for geom in geoms:
    for poly in polys(geom.intersection(clipbox(*box))):
     od.polygon([xy(*p) for p in poly.exterior.coords],fill=(140,70,180,60),outline=(125,50,160,230),width=2)
     for ring in poly.interiors:od.polygon([xy(*p) for p in ring.coords],fill=(0,0,0,0))
  im=Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB');d=ImageDraw.Draw(im)
  for v in g['bounds'].values():
   for ring in [v['zone']['exterior']]+v['zone'].get('holes',[]):
    for a,b in zip(ring,ring[1:]+ring[:1]):
     if all(x0<=p[0]<=x1 and y0<=p[1]<=y1 for p in [a,b]):d.line([xy(*a),xy(*b)],fill='#699da3',width=1)
  for k,c in grid['cells'].items():
   if not(x0-30<c['x']<x1+30 and y0-30<c['y']<y1+30):continue
   pts=[xy(c['x']+grid['radiusPx']*math.cos(math.radians(30+j*60)),c['y']+grid['radiusPx']*math.sin(math.radians(30+j*60))) for j in range(6)]
   d.line(pts+[pts[0]],fill='#168046' if lot==40 and k=='111_164' else '#aa731e' if k in highlights else '#999999',width=3 if lot==40 and k=='111_164' else 2 if k in highlights else 1)
   x,y=xy(c['x'],c['y']);d.text((x-20,y-25),k,font=small,fill='#77521c',stroke_width=2,stroke_fill='white')
   currents=[v for v in c.get('fluvialCurrents',[]) if v.get('courseId') in CODES]
   for j,v in enumerate(currents):
    cx=x+25*(j-(len(currents)-1)/2);angle=math.radians(v['dirToDeg']);ux,uy=math.cos(angle),math.sin(angle);b=(cx+17*ux,y+17*uy)
    d.line([(cx-12*ux,y-12*uy),b],fill='#215fa0',width=3);d.polygon([b,(b[0]-8*ux+4*uy,b[1]-8*uy-4*ux),(b[0]-8*ux-4*uy,b[1]-8*uy+4*ux)],fill='#215fa0')
    d.text((x-35,y+20+j*18),f"{CODES[v['courseId']]} {v['speedKnot']} nd / {v['dirToDeg']}°",font=small,fill='#215fa0',stroke_width=2,stroke_fill='white')
  for cid,paths in curves.items():
   color='#168046' if cid not in ['suriname','marrawini'] else '#777777'
   for p in paths:
    if cid in (surfaces or {}) and p.isclosed():continue
    for s in p:
     n=max(2,math.ceil(s.length()/.2));d.line([xy(s.point(j/n).real,s.point(j/n).imag) for j in range(n+1)],fill=color,width=4 if color!='#777777' else 2)
    for mark,z in [('début',p.start),('fin',p.end)]:
     x,y=xy(z.real,z.imag)
     if not(0<x<im.width and 0<y<im.height):continue
     d.ellipse((x-5,y-5,x+5,y+5),fill=color,outline='white',width=2)
     dx,dy=(8,-35) if mark=='fin' else (8,8)
     if cid=='copanama-b':dx,dy=(-110,-30) if mark=='fin' else (10,22)
     d.text((max(3,min(im.width-110,x+dx)),y+dy),CODES[cid]+' '+mark,font=small,fill=color,stroke_width=2,stroke_fill='white')
  sheet=Image.new('RGB',(im.width,im.height+150),'#faf8f2');sd=ImageDraw.Draw(sheet)
  lines=['Lot 39 — première version Marateka : revue des courants, sans intégration',
   'M / M-B = Marateka ; C / C-B = Copanama ; S = Saramacca ; MW-B = Marrawini B.',
   'Axes verts ; voisins gris ; surface navigable violette ; masque cyan ; courants bleus ; points à revoir ocres.',
   'Marateka tronqué dans 107_162 ; ancien Marateka D renommé Copanama B. Terminaux ronds.']
  if lot==40:
   lines[0]='Lot 40 — Marateka / Copanama / Saramacca et Marrawini B intégrés : 1612 courants'
   lines[2]='Axes verts ; surface navigable violette ; masque cyan ; courants utilisateur bleus ; terminaux ronds.'
   lines[3]='Saramacca arrêté en 107_164 ; Marateka en 107_162 ; origine Copanama 111_164 confirmée (vert).'
  headerfont=font
  while max(sd.textbbox((0,0),line,font=headerfont)[2] for line in lines)>im.width-24:
   headerfont=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',headerfont.size-1)
  for j,line in enumerate(lines):sd.text((12,8+j*29),line,font=headerfont,fill='#333333')
  sheet.paste(im,(0,140));sheet.save(base/'Controles'/name)
 view((7970,4490,8380,4900),3.5,f'controle-lot-{lot}.png')
 view((8025,4675,8210,4810),6,f'controle-lot-{lot}-detail.png')
 view((8005,4570,8110,4650),8,f'controle-lot-{lot}-detail-embouchure.png')
 view((8270,4725,8345,4780),10,f'controle-lot-{lot}-detail-marrawini.png')
 if lot==40:view((8130,4560,8235,4660),8,'controle-lot-40-detail-saramacca.png')
