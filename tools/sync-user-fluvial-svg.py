"""Intègre l'export utilisateur sans réimporter son masque arrondi ni perdre les métadonnées."""
from pathlib import Path
import hashlib, json, re, math, xml.etree.ElementTree as ET
from svgpathtools import parse_path, Path as SvgPath, Line
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union, nearest_points
from shapely import make_valid

ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
USER=ROOT/'pavillon-noir-reference-fluviale.svg'
MASTER=BASE/'pavillon-noir-reference-fluviale.svg'
source=USER.read_text(encoding='utf-8'); text=MASTER.read_text(encoding='utf-8')
before=text
user=ET.fromstring(source); master=ET.fromstring(text)
paths=lambda r:{e.get('id'):e for e in r.iter() if e.tag.endswith('}path')}
up,mp=paths(user),paths(master)
if any(e.get('transform') for e in user.iter()):raise ValueError('Transformation utilisateur à résoudre')
if 'r-tispe-main' in mp:raise ValueError('Import déjà effectué ; aucune écriture')
if 'axe-a-identifier-211_2_' not in up:raise ValueError('Export utilisateur inattendu')
def esc(s):return str(s).replace('&','&amp;').replace('"','&quot;').replace('<','&lt;')
def tag(attrs):return '<path '+' '.join(f'{k}="{esc(v)}"' for k,v in attrs.items())+'/>'
def substitute(id,new):
 global text
 text,n=re.subn(r'<path\b(?=[^>]*\bid="'+re.escape(id)+r'")[^>]*/>',lambda _:new,text)
 if n!=1:raise ValueError((id,n))
added=set(up)-set(mp);removed=set(mp)-set(up)
replacements={'axe-a-identifier-203':['axe-a-identifier-203_2_','axe-a-identifier-203_3_'],
 'axe-a-identifier-210':['axe-a-identifier-210_1_'],'axe-a-identifier-211':['axe-a-identifier-211_2_']}
def unqualified(id):return tag({'id':id,'inkscape:label':id,'data-status':'a-identifier','d':up[id].get('d'),'fill':'none','stroke':'#e55816','stroke-width':'2.5'})
for id,el in mp.items():
 if not id.startswith('axe-a-identifier-'):continue
 if id in up:
  # Préserver toutes les courbes enregistrées par Ronan, y compris les petites retouches.
  new=re.sub(r'\bd="[^"]*"',lambda _:f'd="{esc(up[id].get("d"))}"',re.search(r'<path\b(?=[^>]*\bid="'+re.escape(id)+r'")[^>]*/>',text).group())
 elif id in replacements:new='\n'.join(unqualified(k) for k in replacements[id])
 else:new=''
 substitute(id,new)

data=json.loads((BASE/'diagnostic-sud-donnees.json').read_text(encoding='utf-8'))
water=unary_union([make_valid(Polygon(e['zone']['exterior'],e['zone'].get('holes',[]))) for e in data['bounds'].values()])
mouth_checks=[]
# Raccorder les deux coupes précédentes à la frontière exacte, puis 0,25 px dans l'eau.
for id in ['riviere-aux-vaches-main','brave-north-river-main']:
 el=mp[id];curve=parse_path(el.get('d'));z=curve.end;pt=Point(z.real,z.imag)
 # Sur ces deux embouchures de la côte ouest du Golfe, la mer est à l'est.
 # Le point d'eau le plus proche peut appartenir à un chenal étroit : exiger
 # un accès continu vers le large plutôt qu'une simple projection minimale.
 direction=1+0j
 steps=[i/20 for i in range(1,81)]
 entry=next((v for v in steps if water.covers(Point((z+direction*v).real,(z+direction*v).imag))),None)
 if entry is None:raise ValueError('Pas de sortie est à moins de 4 px')
 lo,hi=max(0,entry-.05),entry
 for _ in range(40):
  mid=(lo+hi)/2;p=z+direction*mid
  if water.covers(Point(p.real,p.imag)):hi=mid
  else:lo=mid
 distance=hi;q=z+direction*distance;end=q+direction*.25
 if not water.covers(Point(end.real,end.imag)):raise ValueError('Raccord encore hors eau')
 sea_tests=[water.covers(Point((q+direction*d).real,(q+direction*d).imag)) for d in [.25,1,2,5,10,20]]
 if not all(sea_tests):raise ValueError('Pas de continuité locale vers la mer')
 curve.append(Line(z,end))
 attrs={k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in el.attrib.items()}
 attrs.update({'d':curve.d(),'data-mouth-mask-check':'dans-masque-et-continuite-locale','data-mouth-extension-px':str(abs(end-z))})
 substitute(id,tag(attrs))
 mouth_checks.append({'courseId':id,'eastwardGapPx':distance,'extensionPx':abs(end-z),'endpoint':[end.real,end.imag],'waterCoversEndpoint':True,'localSeaChecksPx':[.25,1,2,5,10,20]})

# Le Tispe est désormais isolé par Ronan ; son sens SVG est aval -> amont.
tid='axe-a-identifier-211_2_';curve=parse_path(up[tid].get('d')).reversed()
mouth=data['cells']['50_23'];z=curve.end;dx,dy=abs(z.real-mouth['x']),abs(z.imag-mouth['y']);radius=data['radius']
if not (dx<=math.sqrt(3)*radius/2 and dy<=radius-dx/math.sqrt(3)):raise ValueError('Tispe hors cellule embouchure')
if not water.covers(Point(z.real,z.imag)):raise ValueError('Tispe coupé avant le masque')
direction=curve[-1].unit_tangent(1)
sea_checks=[water.covers(Point((z+direction*d).real,(z+direction*d).imag)) for d in [0,1,2,5]]
if not all(sea_checks):raise ValueError('Tispe : sortie locale incertaine')
attrs={'id':'r-tispe-main','inkscape:label':'Rio Tispe','data-course-id':'r-tispe-main','data-watercourse-id':'tispe','data-river-name':'Rio Tispe','data-branch':'main','data-source-id':tid,'data-status':'identifie','data-direction':'amont-aval','data-mouth-cell':'50_23','data-mouth-mask-check':'dans-masque-et-continuite-locale','d':curve.d(),'fill':'none','stroke':'#168046','stroke-width':'2.5'}
substitute(tid,tag(attrs));mouth_checks.append({'courseId':'r-tispe-main','endpoint':[z.real,z.imag],'waterCoversEndpoint':True,'mouthCell':'50_23','localSeaChecksPx':[0,1,2,5],'directionReversed':True})

# Contours identifiés par Ronan : conserver la géométrie, exclure du réseau axial.
features=[]
for n,kind,label,color in [(229,'lagune-baie','Lagune / baie — contour 229','#7a39a4'),(235,'ile','Île dans la lagune — contour 235','#80522a')]:
 id=f'axe-a-identifier-{n}';p=up[id]
 attrs={'id':id,'inkscape:label':label,'data-source-id':id,'data-feature-type':kind,'data-status':'classe-non-axial','d':p.get('d'),'fill':'none','stroke':color,'stroke-width':'2.5'}
 substitute(id,'');features.append(tag(attrs))
text=text.replace('<g id="connexions-a-declarer"','<g id="contours-non-axiaux" inkscape:groupmode="layer" inkscape:label="05 — Lagunes et îles (hors axes)">\n'+'\n'.join(features)+'\n</g>\n<g id="connexions-a-declarer"')
after=ET.fromstring(text);ap=paths(after)
for id in ['ocean-bounds-atlantique','ocean-bounds-pacifique']:assert ET.tostring(mp[id])==ET.tostring(ap[id])
assert [e.attrib for e in master.iter() if e.tag.endswith('}image')]==[e.attrib for e in after.iter() if e.tag.endswith('}image')]
for id in added:assert id in ap or id==tid
for id in removed:assert id not in ap
assert len({e.get('id') for e in after.iter() if e.get('id')})==len([e for e in after.iter() if e.get('id')])
MASTER.write_text(text,encoding='utf-8',newline='\n')
report={'date':'2026-12-14','userFile':str(USER),'userSha256':hashlib.sha256(USER.read_bytes()).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(MASTER.read_bytes()).hexdigest(),'sourceAddedIds':sorted(added),'sourceRemovedIds':sorted(removed),'mouthChecks':mouth_checks,'nonAxial':[229,235],'identifiedAxes':sum(bool(e.get('data-course-id')) for e in ap.values()),'unqualified':sum(e.get('data-status')=='a-identifier' for e in ap.values()),'maskUnchanged':True,'backgroundUnchanged':True,'userSourceUnchanged':True}
(BASE/'suivi-import-utilisateur.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
