"""Largeurs utilisateur sur Jaillot, avec masque exact et courants natifs inchangés."""
from pathlib import Path
import json,math,xml.etree.ElementTree as ET
from PIL import Image,ImageDraw,ImageFont
from svgpathtools import parse_path
from shapely.geometry import Polygon,box as clipbox
from shapely import make_valid
from shapely.ops import unary_union
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
proof=json.loads((base/'Audit-OCEAN/Revision-Orenoque-43/revision-43.json').read_text(encoding='utf-8'))
g=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
root=ET.parse(base/'pavillon-noir-reference-fluviale.svg').getroot()
codes={'orenoque':'OR','bariquicometo':'BA','orenoque-b':'OR-B','orenoque-c':'OR-C','orenoque-d':'OR-D','capuri':'CA'}
curves=[];surfaces=[]
mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in g['bounds'].values()])
for e in root.iter():
 cid=e.get('data-course-id')
 if cid not in set(codes)|{'lac-de-caslipa','varacoyari'}:continue
 if e.get('data-navigation-geometry')=='surface':
  if e.get('points'):
   v=[float(x) for x in e.get('points').replace(',',' ').split()];poly=Polygon(list(zip(v[::2],v[1::2])))
  else:
   pts=[]
   for s in parse_path(e.get('d')):
    n=max(2,math.ceil(s.length()/.1));pts.extend((s.point(j/n).real,s.point(j/n).imag) for j in range(n))
   poly=Polygon(pts)
  surfaces.append((e.get('id'),make_valid(poly).intersection(mask)))
 elif e.get('d'):curves.append((cid,parse_path(e.get('d'))))
bg=Image.open(repo/'medias/cartes/jaillot-1708.jpg').convert('RGB')
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18);small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',15)
def polys(g):
 if g.is_empty:return []
 if g.geom_type=='Polygon':return [g]
 return [p for child in getattr(g,'geoms',[]) for p in polys(child)]
def view(bounds,scale,name):
 x0,y0,x1,y1=bounds;xy=lambda x,y:((x-x0)*scale,(y-y0)*scale)
 im=bg.crop(bounds).resize((round((x1-x0)*scale),round((y1-y0)*scale)),Image.Resampling.LANCZOS)
 overlay=Image.new('RGBA',im.size,(0,0,0,0));od=ImageDraw.Draw(overlay)
 for key,geo in sorted(surfaces,key=lambda pair:pair[0] in proof['nouveauxObjets']):
  new=key in proof['nouveauxObjets']
  for poly in polys(geo.intersection(clipbox(*bounds))):
   od.polygon([xy(*p) for p in poly.exterior.coords],fill=(140,70,180,85) if new else (100,110,125,35),outline=(125,50,160,230) if new else (110,110,110,170),width=2)
   for ring in poly.interiors:od.polygon([xy(*p) for p in ring.coords],fill=(0,0,0,0))
 im=Image.alpha_composite(im.convert('RGBA'),overlay).convert('RGB');d=ImageDraw.Draw(im)
 for v in g['bounds'].values():
  for ring in [v['zone']['exterior']]+v['zone'].get('holes',[]):
   for a,b in zip(ring,ring[1:]+ring[:1]):
    if all(x0<=p[0]<=x1 and y0<=p[1]<=y1 for p in [a,b]):d.line([xy(*a),xy(*b)],fill='#5998a4',width=1)
 for k,c in g['cells'].items():
  if not(x0-30<c['x']<x1+30 and y0-30<c['y']<y1+30):continue
  pts=[xy(c['x']+g['radius']*math.cos(math.radians(30+j*60)),c['y']+g['radius']*math.sin(math.radians(30+j*60))) for j in range(6)]
  ok=k in proof['cellulesOrenoqueConfirmees'];d.line(pts+[pts[0]],fill='#168046' if ok else '#999999',width=3 if ok else 1)
  x,y=xy(c['x'],c['y']);d.text((x-20,y-25),k,font=small,fill='#155b33' if ok else '#555555',stroke_width=2,stroke_fill='white')
  currents=[v for v in c.get('fluvialCurrents',[]) if v.get('courseId') in codes]
  for j,v in enumerate(currents):
   cx=x+25*(j-(len(currents)-1)/2);angle=math.radians(v['dirToDeg']);ux,uy=math.cos(angle),math.sin(angle);b=(cx+17*ux,y+17*uy)
   d.line([(cx-12*ux,y-12*uy),b],fill='#215fa0',width=3);d.polygon([b,(b[0]-8*ux+4*uy,b[1]-8*uy-4*ux),(b[0]-8*ux-4*uy,b[1]-8*uy+4*ux)],fill='#215fa0')
   d.text((x-25,y+20+j*17),f"{codes[v['courseId']]} {v['speedKnot']} / {v['dirToDeg']}°",font=small,fill='#215fa0',stroke_width=2,stroke_fill='white')
 for cid,p in curves:
  for s in p:
   n=max(2,math.ceil(s.length()/.2));d.line([xy(s.point(j/n).real,s.point(j/n).imag) for j in range(n+1)],fill='#168046' if cid in codes else '#777777',width=3)
  for mark,z in [('début',p.start),('fin',p.end)]:
   x,y=xy(z.real,z.imag)
   if 0<x<im.width and 0<y<im.height:
    d.ellipse((x-4,y-4,x+4,y+4),fill='#168046',outline='white',width=1)
    d.text((max(3,min(im.width-110,x+8)),y-18),(codes.get(cid,cid))+' '+mark,font=small,fill='#168046',stroke_width=2,stroke_fill='white')
 labels={'orenoque--surface-amont':(7240,4805),'orenoque--surface-aval':(7320,4445),'bariquicometo--surface':(7040,4930)}
 anchors={'orenoque--surface-amont':(7113,4780),'orenoque--surface-aval':(7240,4430),'bariquicometo--surface':(7070,4905)}
 for key,(x,y) in labels.items():
  if not(x0<x<x1 and y0<y<y1):continue
  tx,ty=xy(x,y);label={'orenoque--surface-amont':'Surface Orénoque amont','orenoque--surface-aval':'Surface Orénoque aval','bariquicometo--surface':'Surface Bariquicometo'}[key]
  width=d.textbbox((0,0),label,font=font)[2];tx=max(5,min(im.width-width-5,tx));d.line([xy(*anchors[key]),(tx,ty+8)],fill='#7a39a4',width=1);d.text((tx,ty),label,font=font,fill='#7a39a4',stroke_width=2,stroke_fill='white')
 sheet=Image.new('RGB',(im.width,im.height+170),'#faf8f2');sd=ImageDraw.Draw(sheet)
 lines=['Lot 43 — surfaces de largeur ajoutées ; axes et courants conservés',
  'Violet : nouvelles surfaces utilisables (polygone ∩ masque) ; gris : surfaces existantes ; masque cyan.',
  'Axes identifiés verts, terminaux ronds ; bleu : courants natifs (nd / degrés), aucune valeur inventée.',
  'Six cellules Orénoque maintenant couvertes : contour vert. OR = Orénoque ; BA = Bariquicometo.',
  'Index moderne : Ovarabiche → Caño Guariquén ; Europa → Caño Manamo.']
 f=font
 while max(sd.textbbox((0,0),line,font=f)[2] for line in lines)>im.width-24:f=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',f.size-1)
 for j,line in enumerate(lines):sd.text((12,8+j*29),line,font=f,fill='#333333')
 sheet.paste(im,(0,160));sheet.save(base/'Controles'/name)
view((6970,4300,7510,5060),2.3,'controle-lot-43.png')
view((6990,4665,7260,5050),3.5,'controle-lot-43-detail-amont.png')
view((7080,4310,7500,4690),3,'controle-lot-43-detail-aval.png')
view((6990,4850,7180,4940),5,'controle-lot-43-detail-bariquicometo.png')
print('Contrôles lot 43 et trois détails enregistrés.')
