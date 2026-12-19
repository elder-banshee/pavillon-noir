"""Jaillot, grille OCEAN, masque utilisateur courant et deux cours vérifiés."""
from pathlib import Path
import math,json
from PIL import Image,ImageDraw,ImageFont
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
codes={'ovarabiche':'OV','cano-bariquen':'CB'}
def render(grid,curves,contact,lot=41):
 bg=Image.open(repo/'medias/cartes/jaillot-1708.jpg').convert('RGB');diag=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
 font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18);small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',15)
 def view(box,scale,name):
  x0,y0,x1,y1=box;xy=lambda x,y:((x-x0)*scale,(y-y0)*scale)
  im=bg.crop(box).resize((round((x1-x0)*scale),round((y1-y0)*scale)),Image.Resampling.LANCZOS);d=ImageDraw.Draw(im)
  for v in diag['bounds'].values():
   for ring in [v['zone']['exterior']]+v['zone'].get('holes',[]):
    for a,b in zip(ring,ring[1:]+ring[:1]):
     if all(x0<=p[0]<=x1 and y0<=p[1]<=y1 for p in [a,b]):d.line([xy(*a),xy(*b)],fill='#4c9aa8',width=2)
  for k,c in grid['cells'].items():
   if not(x0-30<c['x']<x1+30 and y0-30<c['y']<y1+30):continue
   pts=[xy(c['x']+grid['radiusPx']*math.cos(math.radians(30+j*60)),c['y']+grid['radiusPx']*math.sin(math.radians(30+j*60))) for j in range(6)]
   d.line(pts+[pts[0]],fill=('#168046' if lot==42 else '#aa731e') if k=='97_142' else '#999999',width=3 if k=='97_142' else 1)
   x,y=xy(c['x'],c['y']);d.text((x-20,y-25),k,font=small,fill='#77521c',stroke_width=2,stroke_fill='white')
   currents=[v for v in c.get('fluvialCurrents',[]) if v.get('courseId') in codes]
   for j,v in enumerate(currents):
    cx=x+25*(j-(len(currents)-1)/2);angle=math.radians(v['dirToDeg']);ux,uy=math.cos(angle),math.sin(angle);b=(cx+17*ux,y+17*uy)
    d.line([(cx-12*ux,y-12*uy),b],fill='#215fa0',width=3);d.polygon([b,(b[0]-8*ux+4*uy,b[1]-8*uy-4*ux),(b[0]-8*ux-4*uy,b[1]-8*uy+4*ux)],fill='#215fa0')
    d.text((x-35,y+20+j*18),f"{codes[v['courseId']]} {v['speedKnot']} nd / {v['dirToDeg']}°",font=small,fill='#215fa0',stroke_width=2,stroke_fill='white')
  for cid,p in curves.items():
   for s in p:
    n=max(2,math.ceil(s.length()/.2));d.line([xy(s.point(j/n).real,s.point(j/n).imag) for j in range(n+1)],fill='#168046',width=4)
   for mark,z in [('début',p.start),('fin',p.end)]:
    x,y=xy(z.real,z.imag)
    if 0<x<im.width and 0<y<im.height:
     d.ellipse((x-5,y-5,x+5,y+5),fill='#168046',outline='white',width=2)
     dx,dy=(8,-35) if mark=='fin' else (8,10)
     d.text((max(3,min(im.width-110,x+dx)),y+dy),codes[cid]+' '+mark,font=small,fill='#168046',stroke_width=2,stroke_fill='white')
  x,y=xy(*contact['point'])
  if 0<x<im.width and 0<y<im.height:
   d.ellipse((x-8,y-8,x+8,y+8),outline='#168046' if lot==42 else '#aa731e',width=3)
   d.text((max(3,x-100),y-45),'Fork exact intégré' if lot==42 else 'Raccord exact — fork absent',font=small,fill='#168046' if lot==42 else '#805114',stroke_width=2,stroke_fill='white')
  sheet=Image.new('RGB',(im.width,im.height+150),'#faf8f2');sd=ImageDraw.Draw(sheet)
  lines=['Lot 41 — Ovarabiche / Caño Bariquen : première revue, sans intégration des courants',
   'OV = Ovarabiche ; CB = Caño Bariquen. Axes verts, terminaux ronds ; courants utilisateur bleus.',
   'Masque utilisateur synchronisé (cyan) ; ocre : départ du Caño en 97_142, connexion à déclarer.',
   'Embouchures : OV 96_145 ; CB 95_144. Fond Jaillot, aucune géométrie de cours modifiée.']
  if lot==42:
   lines[0]='Lot 42 — Ovarabiche / Caño Bariquen intégrés : 1613 courants, 50 connexions SVG valides'
   lines[2]='Masque utilisateur synchronisé (cyan) ; vert renforcé : fork exact validé en 97_142.'
  f=font
  while max(sd.textbbox((0,0),line,font=f)[2] for line in lines)>im.width-24:f=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',f.size-1)
  for j,line in enumerate(lines):sd.text((12,8+j*29),line,font=f,fill='#333333')
  sheet.paste(im,(0,140));sheet.save(base/'Controles'/name)
 view((6820,4050,7250,4300),3.5,f'controle-lot-{lot}.png')
 view((7040,4150,7130,4220),9,f'controle-lot-{lot}-detail-raccord.png')
 view((7080,4070,7240,4180),6,f'controle-lot-{lot}-detail-embouchures.png')
