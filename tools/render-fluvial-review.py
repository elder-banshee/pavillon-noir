"""Actualise les aperçus du SVG de travail, sans modifier ce SVG."""
from pathlib import Path
import math,json,sys,xml.etree.ElementTree as ET
from PIL import Image,ImageDraw,ImageFont
from svgpathtools import parse_path

if '--lot59' in sys.argv or '--lot58' in sys.argv or '--lot57' in sys.argv or '--lot56' in sys.argv or '--lot55' in sys.argv or '--lot54' in sys.argv or '--lot52' in sys.argv or '--lot51' in sys.argv or '--lot50' in sys.argv or '--lot49' in sys.argv:
 import runpy
 sys.dont_write_bytecode=True
 runpy.run_path(str(Path(__file__).with_name('render-orenoque-review-44.py')),run_name='__main__')
 raise SystemExit(0)

if '--lot48' in sys.argv:
 import runpy
 sys.dont_write_bytecode=True
 runpy.run_path(str(Path(__file__).with_name('render-orenoque-review-44.py')),run_name='__main__')
 raise SystemExit(0)

if '--lot47' in sys.argv:
 import runpy
 sys.dont_write_bytecode=True
 runpy.run_path(str(Path(__file__).with_name('render-orenoque-review-44.py')),run_name='__main__')
 raise SystemExit(0)

if '--lot46' in sys.argv:
 import runpy
 sys.dont_write_bytecode=True
 runpy.run_path(str(Path(__file__).with_name('render-orenoque-review-44.py')),run_name='__main__')
 raise SystemExit(0)

if '--lot45' in sys.argv:
 import runpy
 sys.dont_write_bytecode=True
 runpy.run_path(str(Path(__file__).with_name('render-orenoque-review-44.py')),run_name='__main__')
 raise SystemExit(0)

if '--lot44' in sys.argv:
 import runpy
 sys.dont_write_bytecode=True
 runpy.run_path(str(Path(__file__).with_name('render-orenoque-review-44.py')),run_name='__main__')
 raise SystemExit(0)

if '--lot43' in sys.argv:
 import runpy
 sys.dont_write_bytecode=True
 runpy.run_path(str(Path(__file__).with_name('render-orenoque-surfaces-43.py')),run_name='__main__')
 raise SystemExit(0)

if '--lot42' in sys.argv:
 import runpy
 sys.dont_write_bytecode=True
 runpy.run_path(str(Path(__file__).with_name('review-ovarabiche-export.py')),run_name='__main__')
 raise SystemExit(0)

if '--lot41' in sys.argv:
 import runpy
 sys.dont_write_bytecode=True
 runpy.run_path(str(Path(__file__).with_name('review-ovarabiche-export.py')),run_name='__main__')
 raise SystemExit(0)

if '--lot40' in sys.argv:
 import runpy
 sys.dont_write_bytecode=True
 runpy.run_path(str(Path(__file__).with_name('review-marateka-export.py')),run_name='__main__')
 raise SystemExit(0)

if '--lot39' in sys.argv:
 import runpy
 sys.dont_write_bytecode=True
 runpy.run_path(str(Path(__file__).with_name('review-marateka-export.py')),run_name='__main__')
 raise SystemExit(0)

if '--lot38' in sys.argv:
 sys.dont_write_bytecode=True
 from render_balsas_proposal import render
 render(integrated=True)
 raise SystemExit(0)

if '--lot37' in sys.argv:
 import runpy
 sys.dont_write_bytecode=True
 runpy.run_path(str(Path(__file__).with_name('review-balsas-export.py')),run_name='__main__')
 raise SystemExit(0)

if '--lot36' in sys.argv:
 sys.dont_write_bytecode=True
 from render_balsas_proposal import render
 render()
 raise SystemExit(0)

if '--lot35' in sys.argv:
 import runpy
 runpy.run_path(str(Path(__file__).with_name('review-charleston-export.py')),run_name='__main__')
 raise SystemExit(0)

if '--lot34' in sys.argv:
 import runpy
 runpy.run_path(str(Path(__file__).with_name('review-charleston-export.py')),run_name='__main__')
 raise SystemExit(0)

if '--lot33' in sys.argv:
 sys.dont_write_bytecode=True
 from render_tabasco_integration import render
 render(lot=33)
 raise SystemExit(0)

if '--lot32' in sys.argv:
 sys.dont_write_bytecode=True
 from render_tabasco_integration import render
 render()
 raise SystemExit(0)

if '--lot31' in sys.argv:
 import runpy
 runpy.run_path(str(Path(__file__).with_name('review-tabasco-export.py')),run_name='__main__')
 raise SystemExit(0)

if '--lot30' in sys.argv:
 sys.dont_write_bytecode=True
 from render_tabasco_reconciliation import render
 render()
 raise SystemExit(0)

REPO=Path(__file__).resolve().parents[1]
BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
def image_path(name):
 folder=BASE/('Archives/2026-12-15-images-diagnostic' if name.startswith('diagnostic-') or '-avant' in name else 'Controles')
 folder.mkdir(parents=True,exist_ok=True)
 return folder/name
root=ET.parse(BASE/'pavillon-noir-reference-fluviale.svg').getroot()
# Les cadrages/placements historiques restent exprimés dans les anciens ID.
# Une copie en mémoire utilise ces clés de placement ; le SVG n'est jamais écrit.
migration_path=BASE/'Audit-OCEAN/Harmonisation/migration-identifiants.json'
if migration_path.exists():
 migration=json.loads(migration_path.read_text(encoding='utf-8'))
 old_objects={v:k for k,v in migration['objetsSVG'].items()}
 old_courses={v:k for k,v in migration['courseIds'].items()}
 for e in root.iter():
  if e.get('id') in old_objects:e.set('id',old_objects[e.get('id')])
  if e.get('data-course-id') in old_courses:e.set('data-course-id',old_courses[e.get('data-course-id')])
technical=json.loads((BASE/'Audit-OCEAN/passe-technique-suivi.json').read_text(encoding='utf-8')) if '--lot27' in sys.argv else None
mask_review=json.loads((BASE/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))['bounds'] if technical else {}
source=Image.open(REPO/'medias/cartes/jaillot-1708.jpg').convert('RGB')
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
regions=[('controle-lot-01.png',(850,2300,1500,2900),2),('controle-lot-02.png',(1530,2790,1930,3100),3),('controle-lot-03.png',(1700,2820,2110,3100),3),('controle-lot-04.png',(1350,3000,2390,3550),1.5),('controle-lot-05.png',(1720,3090,2290,3340),2.5),('controle-izabal-amont.png',(1900,3130,2050,3260),4),('controle-239.png',(1780,2990,1910,3110),5),('controle-lacs.png',(1650,3070,2350,3500),1.8),('controle-sud.png',(700,2100,1550,2920),1.5),('apercu-reference-fluviale.jpg',(0,0,8500,5320),.2)]
regions.append(('controle-lot-06.png',(2300,3180,3230,3630),1.6))
regions.append(('controle-lot-07.png',(3380,3950,3750,4330),3))
regions.append(('controle-lot-08.png',(3600,4160,4140,4470),3))
regions.append(('controle-lot-09.png',(3770,4240,4440,4830),2))
regions.append(('controle-lot-09-darien.png',(4170,4440,4430,4800),3))
regions.append(('controle-lot-10.png',(4350,4430,4680,5070),3))
regions.append(('controle-lot-11.png',(5350,3780,6100,4440),2))
regions.append(('controle-lot-11-detail.png',(5420,3830,5600,4070),4))
regions.append(('controle-lot-11-maracaibo.png',(5750,4000,6100,4430),3))
regions.append(('diagnostic-lot-11-maracaibo.png',(5820,4000,6100,4430),2))
regions.append(('diagnostic-lot-11-buchia.png',(5350,3780,5610,4070),2))
regions.append(('diagnostic-lot-12-est.png',(7850,4500,8450,5050),1.5))
regions.append(('diagnostic-lot-12-ouest.png',(7680,4390,8080,5070),1.5))
regions.append(('diagnostic-lot-12-bouches.png',(7950,4490,8310,4770),3))
regions.append(('controle-lot-12.png',(7700,4400,8450,5070),2))
regions.append(('controle-guyanes-surfaces-est.png',(8150,4500,8450,5050),2.5))
regions.append(('controle-corrections-08-paria.png',(6800,4000,7400,4480),2))
regions.append(('diagnostic-lot-13.png',(1550,350,3600,1050),.8))
regions.append(('controle-lot-13.png',(1540,350,3660,1050),1))
regions.append(('controle-lot-13-ouest.png',(1540,550,2260,1050),2))
regions.append(('controle-lot-13-est.png',(2250,350,3660,900),1.5))
regions.append(('diagnostic-lot-14.png',(170,2280,1500,3370),1))
regions.append(('controle-lot-14.png',(170,2280,1420,3220),1.2))
regions.append(('controle-lot-14-ouest.png',(170,2280,810,2860),2))
regions.append(('controle-lot-14-est.png',(700,2500,1420,3220),2))
regions.append(('diagnostic-lot-15.png',(2700,3480,3510,4170),1.5))
regions.append(('controle-lot-15.png',(2700,3480,3510,4170),1.5))
regions.append(('controle-lot-15-detail.png',(3250,3650,3490,4030),3))
regions.append(('controle-corrections-14-st-pedro.png',(700,2100,1220,2360),2))
regions.append(('controle-corrections-14-st-ann.png',(1710,2810,1850,2950),4))
regions.append(('diagnostic-lot-16-panuco.png',(170,1750,780,2220),1.5))
regions.append(('diagnostic-lot-16-charlestown.png',(4280,370,4490,590),3))
regions.append(('diagnostic-lot-16-pacifique.png',(1850,3500,2150,3800),2))
regions.append(('controle-lot-16-barania.png',(170,1750,780,2220),1.5))
regions.append(('controle-lot-16-charlestown.png',(4280,370,4490,590),3))
regions.append(('controle-lot-16-pacifique.png',(1850,3500,2150,3800),2))
regions.append(('diagnostic-nicaragua-restant.png',(2600,3700,3110,4100),2))
regions.append(('controle-lot-17.png',(2600,3720,3210,4100),2))
regions.append(('controle-lot-17-affluents.png',(2680,3750,3020,4090),3))
regions.append(('controle-lot-18.png',(6800,4000,7400,4480),2))
regions.append(('controle-lot-18-detail.png',(7050,4080,7340,4430),3))
regions.append(('controle-lot-12-corentyne.png',(7890,4570,8130,5010),3))
regions.append(('controle-lot-12-marateka.png',(8010,4550,8240,4870),3))
regions.extend([('controle-lot-19-cadre.png',(140,1870,400,2100),3),('controle-lot-19-terminos.png',(1980,2840,2180,3010),4),('controle-lot-19-salvador.png',(1850,3500,2180,3800),3)])
regions.extend([('controle-lot-20-mississipi.png',(650,290,2010,1440),1.5),('controle-lot-20-panuco.png',(560,1280,1280,2200),2),('controle-lot-20-panuco-detail.png',(1080,1870,1240,2180),3)])
regions.extend([('controle-lot-21.png',(4600,3880,5770,5090),1.5),('controle-lot-21-nord.png',(4600,3880,5550,4350),2),('controle-lot-21-sud.png',(4750,4350,5760,5090),2)])
regions.extend([('controle-lot-22.png',(6100,4220,7850,5090),1.3),('controle-lot-22-delta.png',(7070,4230,7840,4780),2),('controle-lot-22-ouest.png',(6100,4330,7200,5090),1.5),('controle-lot-22-europa.png',(6840,4070,7400,4500),2)])
regions.extend([('controle-lot-23-nicaragua.png',(2490,3730,3470,4180),1.5),('controle-lot-23-maracaibo.png',(5770,3930,6100,4340),2),('controle-lot-23-floride.png',(3830,830,4140,1290),2),('controle-lot-23-chiriqui.png',(3300,4280,3630,4520),3),('controle-lot-23-valladolid.png',(2700,2490,2880,2640),3)])
regions.extend([('controle-lot-24-testa.png',(2360,3890,2590,4080),3),('controle-lot-24-waymy.png',(7650,4250,7830,4420),3)])
regions.extend([('controle-lot-25-embouchures-nord.png',(3430,730,4120,960),2),('controle-lot-25-paria.png',(6800,4020,7340,4300),2),('controle-lot-25-guyanes.png',(7670,4280,8210,4910),1.7),('controle-lot-25-darien.png',(4160,4420,4440,4680),2.5),('controle-lot-25-barania.png',(570,2040,760,2230),3),('controle-lot-25-nicaragua.png',(2870,3960,3040,4100),3),('controle-lot-25-maracaibo.png',(5820,4190,6080,4440),2),('controle-lot-25-cenu.png',(4600,4150,4800,4350),2)])
regions.extend([('controle-lot-26.png',(340,2280,690,2740),2.5),('controle-lot-26-detail.png',(460,2520,670,2730),3)])
regions.extend([('controle-lot-27-masque.png',(0,0,8500,5320),.18),('controle-lot-27-panuco.png',(1070,1870,1240,2180),2.5),('controle-lot-27-marateka.png',(8020,4560,8210,4860),2.5),('controle-lot-27-costaricha.png',(3130,3910,3290,4200),2.5),('controle-lot-27-barania.png',(570,2040,760,2230),2.5),('controle-lot-27-maryowapaneko.png',(7420,4330,7560,4560),2.5),('controle-lot-27-segovia.png',(2760,3500,3480,3830),1.3),('controle-lot-27-mississippi-nord.png',(1080,330,1600,540),1.8),('controle-lot-27-nouvelle-grenade.png',(4600,3880,5770,5090),1.1),('controle-lot-27-orenoque.png',(6100,4220,7850,5090),1),('controle-lot-27-guyanes.png',(7850,4500,8450,5070),1.5),('controle-lot-27-mississippi-sud.png',(650,730,1390,1440),1.4),('controle-lot-27-charleston.png',(4280,370,4490,590),3),('controle-lot-27-floride.png',(3830,830,4140,1290),1.5),('controle-lot-27-chiriqui.png',(3300,4280,3630,4520),2),('controle-lot-27-testa.png',(2360,3890,2590,4080),2),('controle-lot-27-valladolid.png',(2700,2490,2880,2640),2),('controle-lot-27-nicaragua.png',(2490,3500,3500,4210),1)])
regions.extend([('controle-lot-28.png',(1640,2790,2110,3130),2.5),('controle-lot-28-detail.png',(1820,2850,2070,3060),3)])
if '--lot29' in sys.argv:
 regions=[('controle-lot-29-tabasco.png',(1640,2790,2110,3130),2.5),('controle-lot-29-dulce.png',(1930,3120,2200,3290),3),('controle-lot-29-panuco.png',(1070,1870,1240,2180),2.5),('controle-lot-29-charleston.png',(4280,370,4490,590),3)]
if '--lot28' in sys.argv:regions=[r for r in regions if r[0].startswith('controle-lot-28')]
if '--lot27' in sys.argv:regions=[r for r in regions if r[0].startswith('controle-lot-27')]
if '--lot26' in sys.argv:regions=[r for r in regions if r[0].startswith('controle-lot-26')]
if '--lot25' in sys.argv:regions=[r for r in regions if r[0].startswith('controle-lot-25')]
if '--lot24' in sys.argv:regions=[r for r in regions if r[0].startswith('controle-lot-24')]
if '--lot23' in sys.argv:regions=[r for r in regions if r[0].startswith('controle-lot-23')]
if '--lot22' in sys.argv:regions=[r for r in regions if r[0].startswith('controle-lot-22')]
if '--lot21' in sys.argv:regions=[r for r in regions if r[0].startswith('controle-lot-21')]
if '--lot20' in sys.argv:regions=[r for r in regions if r[0].startswith('controle-lot-20-')]
if '--lot19' in sys.argv:regions=[r for r in regions if r[0].startswith('controle-lot-19-')]
for filename,crop,scale in regions:
 x0,y0,x1,y1=crop
 im=source.crop(crop).resize((round((x1-x0)*scale),round((y1-y0)*scale)));draw=ImageDraw.Draw(im)
 if technical and filename.startswith('controle-lot-27-'):
  for value in mask_review.values():
   for ring in [value['zone']['exterior']]+value['zone'].get('holes',[]):
    for a,b in zip(ring,ring[1:]+ring[:1]):
     if x0<=a[0]<=x1 and y0<=a[1]<=y1 and x0<=b[0]<=x1 and y0<=b[1]<=y1:draw.line([((x-x0)*scale,(y-y0)*scale) for x,y in [a,b]],fill='#559eaa',width=1)
 if filename.startswith('controle-lot-19-'):
  zones=json.loads((BASE/'diagnostic-zones-lot19.json').read_text(encoding='utf-8'))
  for contours in zones.values():
   if not isinstance(contours,list):continue
   for pts in contours:
    if not isinstance(pts,list) or len(pts)<3:continue
    for a,b in zip(pts,pts[1:]+pts[:1]):
     if not isinstance(a,list) or not isinstance(b,list):continue
     if x0<=a[0]<=x1 and y0<=a[1]<=y1 and x0<=b[0]<=x1 and y0<=b[1]<=y1:draw.line([((x-x0)*scale,(y-y0)*scale) for x,y in [a,b]],fill='#4689b5',width=1)
  if 'terminos' in filename:
   grid=json.loads((BASE/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
   for key,c in grid['cells'].items():
    if not c.get('fluvialCurrents') or not(x0<c['x']<x1 and y0<c['y']<y1):continue
    pts=[((c['x']+grid['radius']*math.cos(math.radians(30+i*60))-x0)*scale,(c['y']+grid['radius']*math.sin(math.radians(30+i*60))-y0)*scale) for i in range(6)]
    draw.line(pts+[pts[0]],fill='#b49fa5',width=1);draw.text(((c['x']-x0)*scale,(c['y']-y0)*scale),key,font=font,fill='#6f5261',stroke_width=1,stroke_fill='white')
 for e in root.iter():
  if not e.tag.endswith('}polygon') or not e.get('data-feature-type'):continue
  values=[float(v) for v in e.get('points','').replace(',',' ').split()];pts=list(zip(values[::2],values[1::2]))
  if not pts or max(x for x,y in pts)<x0 or min(x for x,y in pts)>x1 or max(y for x,y in pts)<y0 or min(y for x,y in pts)>y1:continue
  xy=[((x-x0)*scale,(y-y0)*scale) for x,y in pts]
  draw.line(xy+[xy[0]],fill=e.get('stroke','#7a39a4'),width=1 if scale<.5 else 3)
  if e.get('data-feature-type')=='obstacle-ile':draw.polygon(xy,fill='#80522a')
  if scale>.5 and e.get('data-feature-type') in ['plan-eau-provisoire','surface-fluviale']:
   z=(sum(x for x,y in pts)/len(pts),sum(y for x,y in pts)/len(pts))
   caption=(e.get('data-river-name') or e.get('data-feature-name','Surface'))+' (surface)' if e.get('data-navigation-geometry')=='surface' else 'San Juan / Colorado (plan d’eau)';caption+=(' [B1]' if e.get('id')=='r-panuco-b--surface-1' else '');box=draw.textbbox((0,0),caption,font=font);tx=max(6,min(im.width-(box[2]-box[0])-6,(z[0]-x0)*scale-120))
   draw.text((tx,(z[1]-y0)*scale+15),caption,font=font,fill='#7a39a4',stroke_width=2,stroke_fill='white')
 for e in root.iter():
  if not e.tag.endswith('}path') or not(e.get('data-course-id') or e.get('data-status') in ['a-identifier','classe-non-axial']):continue
  curve=parse_path(e.get('d'));b=curve.bbox()
  if b[1]<x0 or b[0]>x1 or b[3]<y0 or b[2]>y1:continue
  visible=[]
  for seg in curve:
   n=max(2,math.ceil(seg.length()/2));pts=[seg.point(i/n) for i in range(n+1)]
   for a,b in zip(pts,pts[1:]):
    if x0<=a.real<=x1 and y0<=a.imag<=y1 and x0<=b.real<=x1 and y0<=b.imag<=y1:
     draw.line([((a.real-x0)*scale,(a.imag-y0)*scale),((b.real-x0)*scale,(b.imag-y0)*scale)],fill=e.get('stroke'),width=1 if scale<.5 else 3);visible.append(a)
  if visible and scale>.5:
   if technical and e.get('data-direction-review') and len(visible)>6:
    mid=max(3,int(len(visible)*.28));a,b=visible[max(0,mid-3)],visible[min(len(visible)-1,mid+3)];delta=b-a
    if abs(delta)>1e-8:
     u=delta/abs(delta);center=complex((visible[mid].real-x0)*scale,(visible[mid].imag-y0)*scale);tip=center+10*u;base=center-9*u;side=complex(-u.imag,u.real);color='#b8283b' if e.get('id') in technical['reversedIds'] else '#2358a0'
     draw.line([(base.real,base.imag),(tip.real,tip.imag)],fill=color,width=4);draw.polygon([(tip.real,tip.imag),((tip-8*u+4*side).real,(tip-8*u+4*side).imag),((tip-8*u-4*side).real,(tip-8*u-4*side).imag)],fill=color)
   z=visible[len(visible)//2];label=e.get('data-river-name') or e.get('data-feature-name') or e.get('id').replace('axe-a-identifier-','')
   if e.get('data-navigation-geometry')=='surface':label+=' (surface)'
   if e.get('id')=='r-panuco-b--surface-2':label+=' [B2]'
   if e.get('data-branch') and e.get('data-branch')!='main' and not label.endswith('['+e.get('data-branch').upper()+']'):label+=' ['+e.get('data-branch').upper()+']'
   if e.get('data-course-id','').startswith('lac-nicaragua-bras-'):label='Affluent du lac ['+e.get('data-course-id')[-1]+']'
   if '--embouchure-' in e.get('id','') and e.get('data-mouth-cell'):label+=' ('+e.get('data-mouth-cell')+')'
   if e.get('data-feature-type')=='rive-baie':label='Baie de St Ann'
   if e.get('data-feature-type')=='repere-cotier':label='Rive '+e.get('data-source-id',e.get('id','')).replace('axe-a-identifier-','').replace('repere-cotier-','')
   if e.get('data-feature-type')=='lac':label=e.get('data-feature-name','Lac')
   if e.get('id')=='tabasco-r-main--segment-239':label='Tabasco [239]'
   if e.get('id')=='tabasco-r-f':label='Affluent du Tabasco [F, provisoire]'
   if e.get('id')=='r-dulce-main--izabal-golfete':label='Rio Dulce (canal)'
   if filename.startswith('controle-lot-12') and e.get('data-course-id')=='r-marateka-b':label='Marateka [B]'
   if filename.startswith('controle-lot-12') and e.get('data-course-id')=='r-marateka-d':label='Marateka [D]'
   offset=(-80,-20) if e.get('data-course-id')=='tabasco-r-b' else (0,0)
   if filename.startswith('controle-lot-13'):
    offset={'marpequeue-main':(10,-22),'yellow-river-main':(12,6),'escambia-r-main':(10,-15),'perdido-main':(-80,-10),'rio-del-spirito-sancto-main':(-180,-15)}.get(e.get('data-course-id'),offset)
   if filename.startswith('controle-lot-14') and e.get('id')=='axe-a-identifier-162':offset=(10,-25)
   if filename.startswith('controle-lot-15') and e.get('id','').startswith('r-colorado-delta--bras-'):offset=(-100,-10)
   if filename.startswith(('controle-lot-12','controle-guyanes')) and e.get('data-navigation-geometry')!='surface':
    offset={'suriname-main':(25,-28),'r-saramacca-main':(0,15)}.get(e.get('id'),offset)
   if filename.startswith('controle-lot-16'):
    offset={'repere-cotier-164-lot16':(10,-30),'barania-r-b':(-80,10),'cooper-r-main':(0,-35),'five-fathom-creek-main':(0,-65),'wando-r-main':(-20,-20)}.get(e.get('id'),offset)
   if filename.startswith(('controle-lot-22','controle-lot-27-orenoque')):
    offset={'orenoque-main--aval':(15,28),'orenoque-c':(-85,-18),'orenoque-b':(-65,-22),'r-maryowapaneko-main':(-135,-18),'corobana-main':(15,-12)}.get(e.get('id'),offset)
   if filename.startswith('controle-lot-25'):
    offset={'r-corretine-b':(-125,-10),'r-corretine-main':(10,12),'r-corretine-c':(-120,10),'r-marateka-main':(-60,-12),'r-marateka-b':(10,20),'r-marateka-d':(-75,10),'r-saramacca-main':(-80,-30),'r-copanama-main':(-100,-5)}.get(e.get('id'),offset)
   if filename.startswith('controle-lot-27'):
    offset={'r-panuco-b':(-110,5),'r-marateka-b':(-110,15),'r-marateka-d':(-100,-35),'r-corretine-b':(-115,-15),'r-marateka-main':(-95,-15)}.get(e.get('id'),offset)
   if filename.startswith(('controle-lot-28','controle-lot-29-tabasco')):
    label={'san-pedro-y-san-pablo-river-main':'San Pedro y San Pablo','rio-tabasco-main':'Rio Tabasco / Grijalva','rio-tabasco-b':'Tabasco [B]','rio-tabasco-c':'Tabasco [C]','rio-usumacinta-main':'Rio Usumacinta','rio-usumacinta-b':'Usumacinta [B]','rio-usumacinta-c':'Usumacinta [C]'}.get(e.get('id'),label)
    offset={'laguna-termina-main':(-40,40),'rio-tabasco-main':(-210,-5),'rio-tabasco-b':(-100,-35),'rio-tabasco-c':(-130,5),'san-pedro-y-san-pablo-river-main':(-50,30),'rio-usumacinta-b':(-145,-25),'rio-usumacinta-c':(10,10)}.get(e.get('id'),offset)
   if filename.startswith('controle-lot-29') and 'tabasco' not in filename:
    offset={'r-dulce-main--izabal-golfete':(-20,-40),'lago-de-izabal':(-160,35),'r-panuco-b':(-140,-35),'r-panuco-b--surface-2':(-150,25),'charleston-harbor--surface':(-140,45),'cooper-r-main':(-30,-25),'five-fathom-creek-main':(-160,-65),'ashley-r-main':(-140,-35),'wando-r-main':(-100,10)}.get(e.get('id'),offset)
   tx,ty=(z.real-x0)*scale+offset[0],(z.imag-y0)*scale+offset[1]
   if filename.startswith('controle-lot-19-'):
    dx,dy={'axe-a-identifier-226_3_':(-170,5),'axe-a-identifier-240':(18,30),'axe-a-identifier-241':(-175,-35),'axe-a-identifier-201_3_':(15,0)}.get(e.get('id'),(10,-20));tx+=dx;ty+=dy
    box=draw.textbbox((0,0),label,font=font);tx=max(5,min(im.width-(box[2]-box[0])-5,tx));ty=max(5,min(im.height-25,ty))
   if filename.startswith(('controle-lot-16','controle-lot-25','controle-lot-27','controle-lot-28','controle-lot-29')):
    box=draw.textbbox((0,0),label,font=font);tx=max(5,min(im.width-(box[2]-box[0])-5,tx));ty=max(5,min(im.height-25,ty))
   draw.text((tx,ty),label,font=font,fill=e.get('stroke'),stroke_width=2,stroke_fill='white')
   if (e.get('data-course-id') or filename.startswith('controle-lot-19-')) and e.get('data-navigation-geometry')!='surface':
    z=curve.end;cx,cy=(z.real-x0)*scale,(z.imag-y0)*scale
    draw.ellipse((cx-4,cy-4,cx+4,cy+4),fill=e.get('stroke'),outline='white')
    if filename.startswith('controle-lot-28') and e.get('data-mouth-cell') and 0<cx<im.width and 0<cy<im.height:draw.text((max(5,min(im.width-75,cx+8)),min(im.height-25,cy+10)),e.get('data-mouth-cell'),font=font,fill='#333333',stroke_width=2,stroke_fill='white')
    if filename.startswith('controle-lot-25'):
     cell={'s-maria-river-main':'107_84','may-r-main':'20_82','rio-del-spirito-sancto-main':'18_70','r-waymy-main':'101_156','r-poumaron-main':'103_157','rio-cenu-main':'98_94','ovarabiche-r-main':'96_145','cano-bariquen-main':'95_144'}.get(e.get('id'))
     if cell and 0<cx<im.width and 0<cy<im.height:draw.text((max(5,min(im.width-75,cx+(10 if e.get('id')=='r-waymy-main' else -45))),max(5,min(im.height-25,cy+(-35 if e.get('id')=='r-waymy-main' else 10)))),cell,font=font,fill='#333333',stroke_width=2,stroke_fill='white')
    if filename.startswith(('controle-lot-19-','controle-lot-29-')):
     z=curve.start;cx,cy=(z.real-x0)*scale,(z.imag-y0)*scale;draw.rectangle((cx-3,cy-3,cx+3,cy+3),outline=e.get('stroke'),width=2)
 im.save(image_path(filename))
panels=[('Barania et lac de Mexico','controle-lot-16-barania.png'),('Charles Town — révision utilisateur','controle-lot-16-charlestown.png'),('Jiboa et Lempa','controle-lot-16-pacifique.png')]
imgs=[Image.open(image_path(name)).convert('RGB') for _,name in panels]
w=imgs[0].width+imgs[1].width+40;top=max(imgs[0].height,imgs[1].height)+45
sheet=Image.new('RGB',(w,top+imgs[2].height+55),'#faf8f2');sd=ImageDraw.Draw(sheet)
for i,((title,_),im) in enumerate(zip(panels,imgs)):
 x,y=[(10,35),(imgs[0].width+30,35),(10,top+35)][i]
 sd.text((x,y-25),title,font=font,fill='#222222');sheet.paste(im,(x,y))
sheet.save(image_path('controle-lot-16.png'))
if '--lot19' in sys.argv:
 panels=[('Términos — Logwood Creek et Rio Candelaria','controle-lot-19-terminos.png'),('Salvador — rives 134, 135 et 138 supprimées','controle-lot-19-salvador.png'),('Barania — 166 supprimé','controle-lot-19-cadre.png')]
 imgs=[Image.open(image_path(name)).convert('RGB') for _,name in panels]
 sheet=Image.new('RGB',(max(im.width for im in imgs)+30,sum(im.height+50 for im in imgs)+75),'#faf8f2');sd=ImageDraw.Draw(sheet);y=10
 sd.text((15,y),'Vert : identifié | Ocre : à vérifier | Orange : non identifié | Gris : repère | Violet : surface',font=font,fill='#222222');y+=27
 sd.text((15,y),'Bleu fin : contours zones-data ; carrés / ronds : extrémités, sans sens imposé aux candidats.',font=font,fill='#222222');y+=40
 for (title,_),im in zip(panels,imgs):
  sd.text((15,y),title,font=font,fill='#222222');sheet.paste(im,(15,y+25));y+=im.height+50
 sheet.save(image_path('controle-lot-19.png'))
if '--lot20' in sys.argv:
 panels=[('Mississippi et affluents — dessin utilisateur','controle-lot-20-mississipi.png'),('Pánuco et Tamesí — axes et surfaces','controle-lot-20-panuco.png')]
 imgs=[Image.open(image_path(name)).convert('RGB') for _,name in panels]
 sheet=Image.new('RGB',(max(im.width for im in imgs)+30,sum(im.height+50 for im in imgs)+15),'#faf8f2');sd=ImageDraw.Draw(sheet);y=10
 for (title,_),im in zip(panels,imgs):
  sd.text((15,y),title,font=font,fill='#222222');sheet.paste(im,(15,y+25));y+=im.height+50
 sheet.save(image_path('controle-lot-20.png'))
if '--lot23' in sys.argv:
 panels=[('Lac Nicaragua — surface utilisateur','controle-lot-23-nicaragua.png'),('Lac Maracaibo — surface utilisateur','controle-lot-23-maracaibo.png'),('May et Arba de Canaveral','controle-lot-23-floride.png'),('Chiriquí Viejo, Chiriquí et David','controle-lot-23-chiriqui.png'),('Valladolid','controle-lot-23-valladolid.png')]
 imgs=[Image.open(image_path(name)).convert('RGB') for _,name in panels]
 colwidth=[max(imgs[i].width for i in [0,2,4]),max(imgs[i].width for i in [1,3])]
 rowheight=[max(imgs[0].height,imgs[1].height)+50,max(imgs[2].height,imgs[3].height)+50,imgs[4].height+50]
 sheet=Image.new('RGB',(sum(colwidth)+45,sum(rowheight)+20),'#faf8f2');sd=ImageDraw.Draw(sheet)
 for i,((title,_),im) in enumerate(zip(panels,imgs)):
  x=15 if i%2==0 else colwidth[0]+30;y=10+sum(rowheight[:i//2])
  sd.text((x,y),title,font=font,fill='#222222');sheet.paste(im,(x,y+25))
 sheet.save(image_path('controle-lot-23.png'))
if '--lot24' in sys.argv:
 panels=[('Rio Testa (Jaillot) / Rio Chiquito (moderne)','controle-lot-24-testa.png'),('R. Waymy','controle-lot-24-waymy.png')]
 imgs=[Image.open(image_path(name)).convert('RGB') for _,name in panels]
 sheet=Image.new('RGB',(sum(im.width for im in imgs)+45,max(im.height for im in imgs)+55),'#faf8f2');sd=ImageDraw.Draw(sheet);x=15
 for (title,_),im in zip(panels,imgs):
  sd.text((x,10),title,font=font,fill='#222222');sheet.paste(im,(x,35));x+=im.width+15
 sheet.save(image_path('controle-lot-24.png'))
if '--lot25' in sys.argv:
 panels=[('May et Spirito Sancto','controle-lot-25-embouchures-nord.png'),('Ovarabiche 96_145 / Bariquen 95_144','controle-lot-25-paria.png'),('Poumaron, Corretine et Marateka','controle-lot-25-guyanes.png'),('Santa Maria et Rio Chico','controle-lot-25-darien.png'),('Jonctions Barania','controle-lot-25-barania.png'),('Affluent Nicaragua 1','controle-lot-25-nicaragua.png'),('Chama / Maracaibo','controle-lot-25-maracaibo.png'),('Cenu — extrémité raccourcie','controle-lot-25-cenu.png')]
 imgs=[Image.open(image_path(name)).convert('RGB') for _,name in panels]
 # Deux colonnes ; chaque secteur reste également accessible en PNG individuel.
 widths=[max(imgs[i].width for i in range(c,len(imgs),2)) for c in [0,1]]
 heights=[max(imgs[i].height,imgs[i+1].height)+45 for i in range(0,len(imgs),2)]
 sheet=Image.new('RGB',(sum(widths)+45,sum(heights)+20),'#faf8f2');sd=ImageDraw.Draw(sheet)
 for i,((title,_),im) in enumerate(zip(panels,imgs)):
  x=15 if i%2==0 else widths[0]+30;y=10+sum(heights[:i//2])
  sd.text((x,y),title,font=font,fill='#222222');sheet.paste(im,(x,y+25))
 sheet.save(image_path('controle-lot-25.png'))
if '--lot27' in sys.argv:
 panels=[('Masque synchronisé et réseau complet','controle-lot-27-masque.png'),('Pánuco B : B1 sud vers B2 nord','controle-lot-27-panuco.png'),('Copanama vers Marateka B','controle-lot-27-marateka.png'),('Costaricha vers San Juan / Colorado','controle-lot-27-costaricha.png'),('Barania B : lac vers principal','controle-lot-27-barania.png'),('Maryowapaneko B : vers le principal','controle-lot-27-maryowapaneko.png'),('N. Segovia : vers Yare','controle-lot-27-segovia.png'),('Ochio / Mississippi : contrôle des raccords','controle-lot-27-mississippi-nord.png')]
 imgs=[Image.open(image_path(name)).convert('RGB') for _,name in panels];widths=[max(imgs[i].width for i in range(c,len(imgs),2)) for c in [0,1]];heights=[max(imgs[i].height,imgs[i+1].height)+45 for i in range(0,len(imgs),2)]
 sheet=Image.new('RGB',(sum(widths)+45,sum(heights)+65),'#faf8f2');sd=ImageDraw.Draw(sheet)
 sd.text((15,10),'Bleu : sens conservé | Rouge : sens inversé | Cyan : masque synchronisé | Aucun changement OCEAN',font=font,fill='#222222')
 for i,((title,_),im) in enumerate(zip(panels,imgs)):
  x=15 if i%2==0 else widths[0]+30;y=50+sum(heights[:i//2]);sd.text((x,y),title,font=font,fill='#222222');sheet.paste(im,(x,y+25))
 sheet.save(image_path('controle-lot-27.png'))
if '--lot29' in sys.argv:
 panels=[('tabasco / usumacinta — bras distincts','controle-lot-29-tabasco.png'),('dulce — axes et surfaces de même courseId','controle-lot-29-dulce.png'),('panuco-b — surface-1 / axe / surface-2','controle-lot-29-panuco.png'),('charleston-harbor — surface distincte','controle-lot-29-charleston.png')]
 imgs=[Image.open(image_path(name)).convert('RGB') for _,name in panels]
 widths=[max(imgs[i].width for i in [0,2]),max(imgs[i].width for i in [1,3])]
 heights=[max(imgs[0].height,imgs[1].height)+45,max(imgs[2].height,imgs[3].height)+45]
 sheet=Image.new('RGB',(sum(widths)+45,sum(heights)+90),'#faf8f2');sd=ImageDraw.Draw(sheet)
 sd.text((15,10),'Harmonisation : 213 courseId, 234 objets ; géométries, masque et noms conservés.',font=font,fill='#222222')
 sd.text((15,35),'Vert : axes identifiés | Violet : surfaces | Points / carrés : extrémités',font=font,fill='#222222')
 for i,((title,_),im) in enumerate(zip(panels,imgs)):
  x=15 if i%2==0 else widths[0]+30;y=75+sum(heights[:i//2])
  sd.text((x,y),title,font=font,fill='#222222');sheet.paste(im,(x,y+25))
 sheet.save(image_path('controle-lot-29.png'))
print('Aperçus actualisés.')
