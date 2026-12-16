"""Qualification de dix cours de Panama–Darién, avec conservation des rives."""
from pathlib import Path
import json,re,hashlib,math,xml.etree.ElementTree as ET
from svgpathtools import parse_path,Path as Curve,Line
from scipy.optimize import minimize_scalar
from shapely import make_valid
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
REPO=Path(__file__).resolve().parents[1]
BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
FILE=BASE/'pavillon-noir-reference-fluviale.svg'
text=FILE.read_text(encoding='utf-8');before=text;root=ET.fromstring(text)
els={e.get('id'):e for e in root.iter() if e.tag.endswith('}path')}
data=json.loads((BASE/'diagnostic-reseau.json').read_text(encoding='utf-8'))
water=unary_union([make_valid(Polygon(e['zone']['exterior'],e['zone'].get('holes',[]))) for e in data['bounds'].values()])
def sid(n):return 'axe-a-identifier-'+str(n).zfill(3)
def p(n):return parse_path(els[sid(n)].get('d'))
def project(c,z):
 candidates=[]
 for i,s in enumerate(c):
  t=minimize_scalar(lambda t:abs(s.point(t)-z)**2,bounds=(0,1),method='bounded',options={'xatol':1e-13})
  candidates.append((float(t.fun**.5),i,float(t.x)))
 dist,i,t=min(candidates);return i,t,c[i].point(t),dist

def split(c,i,t):
 a=list(c[:i]);b=list(c[i+1:])
 if t>1e-12:a.append(c[i].cropped(0,t))
 if t<1-1e-12:b.insert(0,c[i].cropped(t,1))
 return Curve(*a),Curve(*b)
def connect(c,z):
 c=Curve(*list(c))
 if abs(c.end-z)>1e-8:c.append(Line(c.end,z))
 return c

i,t,q,dist=project(p(53),p(57).start);caimito,coast53=split(p(53),i,t)
chepo,coast50=split(p(50),24,0)
i,t,q,db=project(chepo,p(55).start);chepo_b=connect(p(55).reversed(),q)
i,t,q,dist=project(p(51),p(62).start);coast51,congo=split(p(51),i,t);congo=congo.reversed()
cocle,coast60=split(p(60),9,0)
i,t,q,dc=project(p(54),p(56).start);chico=connect(p(56).reversed(),q)
i,t,q,dt=project(p(54),p(61).end);tuquesa=connect(p(61),q)
i,t,q,ds=project(p(54),p(62).end);smaria,coast54=split(p(54),i,t)
tuira,tucuti=split(p(52),8,0);tucuti=tucuti.reversed()
jobs=[('f-98-73-b-main',[53],caimito,None,'Coupe à la jonction du 057 côtier ; conservation de la rive du 053.'),('f-98-73-a-main',[60],cocle,None,'Coupe au changement de direction fluvial/côtier, près du 067.'),('cheapo-r-main',[50],chepo,None,'Coupe au débouché près du 063 ; rive conservée.'),('cheapo-r-b',[55],chepo_b,('cheapo-r-main','99_83',db),'Affluent orienté amont-aval et raccordé au principal.'),('congo-r-main',[51],congo,None,'Partie fluviale isolée au voisinage du 062 ; rive conservée.'),('s-maria-river-main',[54],smaria,None,'Coupe à la rencontre du 062 ; rive vers Tuira conservée. Cellule 107_85 plutôt que 107_84, à vérifier.'),('chico-main',[56],chico,('s-maria-river-main','107_86',dc),'Raccord à Santa Maria.'),('tuquesa-main',[61],tuquesa,('s-maria-river-main','105_87',dt),'Raccord à Santa Maria ; jonction dessinée dans 106_87 plutôt que 105_87, à vérifier.'),('tuira-main',[52],tuira,None,'Partie nord-est du 052 ; embouchure commune avec Tucutí.'),('tucuti-main',[52],tucuti,None,'Partie sud-est du 052 ; embouchure commune avec Tuira.')]
assert not any(k in els for k,*_ in jobs),'Lot déjà appliqué'
def esc(v):return str(v).replace('&','&amp;').replace('"','&quot;').replace('<','&lt;')
def tag(a):return '<path '+' '.join(f'{k}="{esc(v)}"' for k,v in a.items())+'/>'
def hex_contains(z,key):
 c=data['cells'][key];r=data['radius'];dx=abs(z.real-c['x']);dy=abs(z.imag-c['y']);return dx<=math.sqrt(3)*r/2+1e-8 and dy<=r-dx/math.sqrt(3)+1e-8
results=[];named=[]
for course,ns,curve,target,note in jobs:
 meta=data['courses'][course];z=curve.end;expected=target[1] if target else next(m['cellKey'] for m in data['mouths'] if m['courseId']==course)
 geometric=[k for k in data['cells'] if hex_contains(z,k)]
 attrs={'id':course,'inkscape:label':meta['riverId']+(' [B]' if meta['branch']=='b' else ''),'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-source-id':' '.join(sid(n) for n in ns),'data-status':'identifie','data-direction':'amont-aval','data-batch':'09','d':curve.d(),'fill':'none','stroke':'#168046','stroke-width':'2.5'}
 if target:
  assert target[2]<1.5,(course,target,z)
  if not hex_contains(z,expected):
   assert course=='tuquesa-main'
   attrs.update({'data-review-required':'cellule-confluence','stroke':'#b77a00','data-connection-cell-alignment':'a-verifier','data-geometric-connection-cells':' '.join(geometric)})
  attrs.update({'data-end-connection-course':target[0],'data-end-connection-cell':expected})
 else:
  assert water.covers(Point(z.real,z.imag)),(course,'hors masque')
  aligned=hex_contains(z,expected)
  attrs.update({'data-mouth-cell':expected,'data-geometric-mouth-cells':' '.join(geometric),'data-mouth-cell-alignment':'conforme' if aligned else 'a-verifier','data-mouth-mask-check':'dans-masque-sans-prolongement','data-mouth-extension-policy':'ne-pas-prolonger-vers-le-large'})
  if not aligned:
   assert course=='s-maria-river-main'
   attrs.update({'data-review-required':'cellule-embouchure','stroke':'#b77a00'})
 if course in ['tuira-main','tucuti-main']:attrs['data-shared-mouth-group']='estuaire-tuira-tucuti'
 named.append(tag(attrs));results.append({'courseId':course,'name':meta['riverId'],'sourceIds':[sid(n) for n in ns],'terminalCellExpected':expected,'terminalCellsGeometric':geometric,'terminalCellAligned':hex_contains(z,expected),'endpoint':[z.real,z.imag],'target':target,'note':note})
# Retirer seulement les huit sources consommées, les autres repères restent en place.
consumed={sid(n) for _,ns,*_ in jobs for n in ns}
for ident in consumed:
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(ident)+r'")[^>]*/>','',text);assert n==1,ident
# Chaque excédent reste disponible comme repère non navigable ; aucune rive détruite.
guides=[]
for n,curve in [(53,coast53),(50,coast50),(51,coast51),(60,coast60),(54,coast54)]:
 guides.append(tag({'id':f'repere-cotier-{n:03d}-lot09','inkscape:label':f'Rive issue du {n:03d} (repère)','data-source-id':sid(n),'data-status':'classe-non-axial','data-feature-type':'repere-cotier','data-navigable':'false','data-batch':'09','d':curve.d(),'fill':'none','stroke':'#777777','stroke-width':'1.8'}))
text=text.replace('</svg>','<g id="lot-09" inkscape:groupmode="layer" inkscape:label="Lot 09 — Panama et Darién">'+''.join(named)+'</g>\n<g id="reperes-lot-09" inkscape:groupmode="layer" inkscape:label="Repères côtiers du lot 09 (non navigables)">'+''.join(guides)+'</g>\n</svg>')
after=ET.fromstring(text);ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
after_paths={e.get('id'):e for e in after.iter() if e.tag.endswith('}path')}
for ident,e in els.items():
 if ident not in consumed:assert e.attrib==after_paths[ident].attrib,ident
# Les autres éléments, notamment le fond incorporé et les marqueurs lacustres, sont inchangés.
for typ in ['image','circle']:
 assert [ET.tostring(e) for e in root.iter() if e.tag.endswith('}'+typ)]==[ET.tostring(e) for e in after.iter() if e.tag.endswith('}'+typ)]
FILE.write_text(text,encoding='utf-8',newline='\n')
report={'batch':'09','beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'courses':results,'preservedCoastalGuides':[50,51,53,60,54],'sourceFileCorrectionsUntouched':True}
(BASE/'lot-09-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
