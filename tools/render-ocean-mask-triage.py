"""Vues du triage de masque : fond, hexagones et débords mesurés."""
from pathlib import Path
import json,math,sys
from PIL import Image,ImageDraw,ImageFont
from shapely.geometry import shape,box,Polygon
from shapely import make_valid
from shapely.ops import unary_union
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=b/('Audit-OCEAN/Masque-61' if '--lot61' in sys.argv else 'Audit-OCEAN/Masque-60' if '--lot60' in sys.argv else 'Audit-OCEAN/Triage-masque');d=json.loads((b/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'));r=json.loads((out/'mesures-masque.json').read_text(encoding='utf-8'));gs=json.loads((out/'geometries-triage.json').read_text(encoding='utf-8'));mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in d['bounds'].values()]);bg=Image.open(repo/'medias/cartes/jaillot-1708.jpg').convert('RGB');font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',15)
def parts(g,kind):
 if g.is_empty:return []
 if g.geom_type==kind:return [g]
 return [p for v in getattr(g,'geoms',[]) for p in parts(v,kind)]
def centered(sid,half=100):
 row=next((v for v in r['axes'] if v['svgId']==sid),None)
 if row is None:row=next(v for v in json.loads((b/'Audit-OCEAN/Triage-masque/mesures-masque.json').read_text(encoding='utf-8'))['axes'] if v['svgId']==sid)
 x,y=row['pointMax'];return (x-half,y-half,x+half,y+half)
regions=[('barania',(80,1740,810,2320)),('brave',centered('brave-north--axe',100)),('dulce',(1730,3070,2110,3340)),('chiriqui',(3290,4290,3650,4470)),('bariquicometo',(6070,4350,6390,4660)),('pato',(6090,4670,6430,5040)),('guyanes',(7830,4750,8230,5000)),('orenoque',(7080,4320,7310,4660)),('st-marks',centered('st-marks--axe',65)),('carare',centered('de-carare--axe',65))];paths=[]
if '--lot60' in sys.argv or '--lot61' in sys.argv:regions += [('bariquicometo-c',(6790,4840,7110,5100)),('tondelo',centered('tondelo--axe',100)),('meracaybo',(5780,4200,6150,4480)),('riviere-vaches',centered('riviere-aux-vaches--axe',100))]
for name,bounds in regions:
 x0,y0,x1,y1=bounds;scale=min(4,1600/max(x1-x0,y1-y0));xy=lambda x,y:((x-x0)*scale,(y-y0)*scale);clip=box(*bounds);im=bg.crop(bounds).resize((round((x1-x0)*scale),round((y1-y0)*scale)),Image.Resampling.LANCZOS).convert('RGBA');overlay=Image.new('RGBA',im.size);od=ImageDraw.Draw(overlay)
 for p in parts(mask.intersection(clip),'Polygon'):
  od.polygon([xy(*v) for v in p.exterior.coords],fill=(20,180,210,35));od.line([xy(*v) for v in p.exterior.coords],fill=(0,160,195,255),width=2)
  for ring in p.interiors:od.polygon([xy(*v) for v in ring.coords],fill=(0,0,0,0));od.line([xy(*v) for v in ring.coords],fill=(0,160,195,255),width=2)
 im=Image.alpha_composite(im,overlay).convert('RGB');draw=ImageDraw.Draw(im)
 for k,c in d['cells'].items():
  if not (x0-25<c['x']<x1+25 and y0-25<c['y']<y1+25):continue
  pts=[xy(c['x']+d['radius']*math.cos(math.radians(30+j*60)),c['y']+d['radius']*math.sin(math.radians(30+j*60))) for j in range(6)];draw.line(pts+[pts[0]],fill='#777777',width=1);x,y=xy(c['x'],c['y']);draw.text((x-20,y-12),k,font=font,fill='#555555',stroke_width=2,stroke_fill='white')
 for g in gs:
  if ('--lot60' in sys.argv or '--lot61' in sys.argv) and g['courseId'] in {'barania','barania-b','barania-c','lac-de-mexico'}:
   for line in parts(shape(g['axe']).intersection(clip),'LineString'):draw.line([xy(*v) for v in line.coords],fill='#888888',width=3)
   continue
  for key,color,width in [('axe','#168046',3),('horsMasque','#e19320',4),('horsMasqueDansCellulesAttribuees','#cf2424',4)]:
   for line in parts(shape(g[key]).intersection(clip),'LineString'):draw.line([xy(*v) for v in line.coords],fill=color,width=width)
 title=Image.new('RGB',(im.width,im.height+65),'#faf8f2');td=ImageDraw.Draw(title);td.text((8,5),name+' — masque cyan ; axes verts ; hors masque orange / rouge',font=font,fill='#333333');td.text((8,29),'Rouge : cellules du cours ; orange : autres ; gris : non navigable. Tracés préservés.',font=font,fill='#333333');title.paste(im,(0,65));path=out/('triage-masque-'+name+'.png');title.save(path);paths.append(path)
sheet=Image.new('RGB',(2000,math.ceil(len(paths)/2)*700),'white');sd=ImageDraw.Draw(sheet)
for i,p in enumerate(paths):
 im=Image.open(p);im.thumbnail((990,665));x=i%2*1000;y=i//2*700;sd.text((x+5,y+5),p.stem,font=font,fill='#333333');sheet.paste(im,(x,y+30))
sheet.save(out/'triage-masque-planche.png');print(str(len(paths))+' détails et planche de masque produits.')
