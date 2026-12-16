"""Rio Dulce : trois tronçons principaux, cinq affluents et raccords lacustres explicites."""
from pathlib import Path
import json,math,re,hashlib,xml.etree.ElementTree as ET
from scipy.optimize import minimize_scalar
from svgpathtools import parse_path,Path as SvgPath,Line
from shapely import make_valid
from shapely.geometry import Polygon,Point,LineString
from shapely.ops import unary_union
REPO=Path(__file__).resolve().parents[1]
BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
FILE=BASE/'pavillon-noir-reference-fluviale.svg'
text=FILE.read_text(encoding='utf-8');before=text;root=ET.fromstring(text)
els={e.get('id'):e for e in root.iter() if e.tag.endswith('}path')}
if 'r-dulce-main' in els:raise ValueError('Lot déjà appliqué')
data=json.loads((BASE/'diagnostic-reseau.json').read_text(encoding='utf-8'))
water=unary_union([make_valid(Polygon(e['zone']['exterior'],e['zone'].get('holes',[]))) for e in data['bounds'].values()])
def p(n):return parse_path(els['axe-a-identifier-'+str(n)].get('d'))
IZ=next(k for k in els if '126__' in k and els[k].get('data-feature-type')=='lac')
GO=next(k for k in els if '123-a_' in k and els[k].get('data-feature-type')=='lac')
def project(curve,z,limit=2):
 candidates=[]
 for i,s in enumerate(curve):
  t=minimize_scalar(lambda t:abs(s.point(t)-z)**2,bounds=(0,1),method='bounded',options={'xatol':1e-13})
  candidates.append((float(t.fun**.5),i,float(t.x)))
 distance,i,t=min(candidates)
 if distance>limit:raise ValueError(('Projection hors tolérance',distance))
 return curve[i].point(t),i,t,distance
def append(curve,q):
 result=SvgPath(*list(curve))
 if abs(result.end-q)>1e-9:result.append(Line(result.end,q))
 return result
def prepend(curve,q):
 result=SvgPath()
 if abs(curve.start-q)>1e-9:result.append(Line(q,curve.start))
 for seg in curve:result.append(seg)
 return result
nodes=[];checks=[]
def lakepoint(lake,z,id,kind,limit=2):
 q,_,_,distance=project(parse_path(els[lake].get('d')),z,limit)
 nodes.append({'id':id,'featureId':lake,'kind':kind,'point':[q.real,q.imag],'sourceGapPx':distance})
 return q

# 124 contient l'affluent 2, puis le cours principal vers l'amont.
q,i,t,d2=project(p(124),p(130).end)
aff2=SvgPath(*list(p(124)[:i]),p(124)[i].cropped(0,t))
west=SvgPath(p(124)[i].cropped(t,1),*list(p(124)[i+1:])).reversed()
west=append(west,p(130).end)
for seg in p(130).reversed():west.append(seg)
entry=lakepoint(IZ,west.end,'dulce-entree-izabal','entry',10)
# La ligne directe longeait une berge du masque : petit raccord à l'intérieur
# de l'eau, après une tolérance initiale de 0,5 px au dessin source.
route=[complex(west.end.real,west.end.imag-.75),complex(entry.real,west.end.imag-.75),entry]
line=LineString([(west.end.real,west.end.imag)]+[(z.real,z.imag) for z in route])
outside=line.difference(water).length
if outside>.6:raise ValueError('Raccord Izabal hors masque')
for z in route:west=append(west,z)
checks.append({'svgId':'r-dulce-main--amont-izabal','lakeConnectorLengthPx':line.length,'initialOutsideMaskPx':outside,'note':'Écart de berge au point source, pas de trajet sec à travers le lac'})

canal=p(131).reversed()
exit_iz=lakepoint(IZ,canal.start,'dulce-sortie-izabal','exit')
entry_go=lakepoint(GO,canal.end,'dulce-entree-golfete','entry')
canal=append(prepend(canal,exit_iz),entry_go)
marine=p('123-b')
exit_go=lakepoint(GO,marine.start,'dulce-sortie-golfete','exit')
marine=prepend(marine,exit_go)
z=marine.end;v=complex(2**-.5,-2**-.5)
if not water.covers(Point(z.real,z.imag)) or not water.covers(LineString([(z.real,z.imag),((z+80*v).real,(z+80*v).imag)])):
 raise ValueError('Dulce : sortie marine nord-est non valide')

aff1=p(125)
q1,_,_,d1=project(west,aff1.end);aff1=append(aff1,q1)
q3,_,_,d3=project(west,p(129).end);aff3=append(p(129),q3)
q4,_,_,d4=project(west,p(120).start);aff4=append(p(120).reversed(),q4)
q5,_,_,d5=project(canal,p(122).start);aff5=append(p(122).reversed(),q5)

jobs=[
 ('r-dulce-main--amont-izabal','r-dulce-main',['124','130'],west,{'data-end-feature':IZ,'data-end-node':'dulce-entree-izabal','data-terminal-type':'lac'}),
 ('r-dulce-main--izabal-golfete','r-dulce-main',['131'],canal,{'data-start-feature':IZ,'data-start-node':'dulce-sortie-izabal','data-end-feature':GO,'data-end-node':'dulce-entree-golfete','data-terminal-type':'lac'}),
 ('r-dulce-main','r-dulce-main',['123-b'],marine,{'data-start-feature':GO,'data-start-node':'dulce-sortie-golfete','data-terminal-type':'sea','data-mouth-cell':'74_45','data-geometric-mouth-cells':'74_45','data-mouth-cell-alignment':'conforme','data-mouth-mask-check':'dans-masque-et-acces-marin-nord-est'}),
 ('r-dulce-1','r-dulce-1',['125'],aff1,{'data-end-connection-svg':'r-dulce-main--amont-izabal','data-end-connection-course':'r-dulce-main','data-end-connection-cell':'74_40','data-terminal-type':'junction'}),
 ('r-dulce-2','r-dulce-2',[],aff2,{'data-source-id':'axe-a-identifier-124','data-end-connection-svg':'r-dulce-main--amont-izabal','data-end-connection-course':'r-dulce-main','data-end-connection-cell':'74_39','data-terminal-type':'junction'}),
 ('r-dulce-3','r-dulce-3',['129'],aff3,{'data-end-connection-svg':'r-dulce-main--amont-izabal','data-end-connection-course':'r-dulce-main','data-end-connection-cell':'74_37','data-terminal-type':'junction'}),
 ('r-dulce-4','r-dulce-4',['120'],aff4,{'data-end-connection-svg':'r-dulce-main--amont-izabal','data-end-connection-course':'r-dulce-main','data-end-connection-cell':'75_38','data-terminal-type':'junction'}),
 ('r-dulce-5','r-dulce-5',['122'],aff5,{'data-end-connection-svg':'r-dulce-main--izabal-golfete','data-end-connection-course':'r-dulce-main','data-end-connection-cell':'74_41','data-terminal-type':'junction'}),
]
def esc(s):return str(s).replace('&','&amp;').replace('"','&quot;')
def tag(a):return '<path '+' '.join(f'{k}="{esc(v)}"' for k,v in a.items())+'/>'
groups={};records=[]
for svg_id,course,sources,curve,extra in jobs:
 meta=data['courses'][course];label='Rio Dulce'+(' ['+meta['branch']+']' if meta['branch']!='main' else '')
 attrs={'id':svg_id,'inkscape:label':label,'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-source-id':' '.join('axe-a-identifier-'+s for s in sources),'data-status':'identifie','data-direction':'amont-aval','data-batch':'05','data-network-continuity':'transit-lacustre-a-implementer','d':curve.d(),'fill':'none','stroke':'#168046','stroke-width':'2.5'}
 attrs.update(extra)
 if course=='r-dulce-2':groups.setdefault('axe-a-identifier-124',[]).append(tag(attrs))
 else:
  for j,s in enumerate(sources):groups.setdefault('axe-a-identifier-'+s,[]).append(tag(attrs) if j==0 else '')
 terminal_cell=attrs.get('data-end-connection-cell') or attrs.get('data-mouth-cell')
 if terminal_cell:
  z=curve.end;c=data['cells'][terminal_cell];r=data['radius'];dx,dy=abs(z.real-c['x']),abs(z.imag-c['y'])
  if not(dx<=math.sqrt(3)*r/2 and dy<=r-dx/math.sqrt(3)):raise ValueError('Point terminal hors cellule : '+svg_id)
 records.append({'svgId':svg_id,'courseId':course,'sources':attrs['data-source-id'],'terminalType':attrs.get('data-terminal-type'),'terminalCell':terminal_cell,'startNode':attrs.get('data-start-node'),'endNode':attrs.get('data-end-node'),'startFeature':attrs.get('data-start-feature'),'endFeature':attrs.get('data-end-feature')})
for id,parts in groups.items():
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(id)+r'")[^>]*/>',lambda _:'\n'.join(parts),text)
 if n!=1:raise ValueError((id,n))
circles=[]
for n in nodes:
 x,y=n['point']
 circles.append('<circle id="'+esc(n['id'])+'" inkscape:label="'+esc(n['id'])+'" data-feature-id="'+esc(n['featureId'])+'" data-node-type="lake-'+n['kind']+'" cx="'+str(x)+'" cy="'+str(y)+'" r="1.5" fill="#7a39a4" stroke="white" stroke-width="0.5"/>')
text,n=re.subn(r'<g id="connexions-a-declarer"[^>]*/>',lambda _:'<g id="connexions-a-declarer" inkscape:groupmode="layer" inkscape:label="04 — Raccords déclarés">\n'+'\n'.join(circles)+'\n</g>',text)
if n!=1:raise ValueError('Calque de raccords non vide : fusion à adapter')
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.tag.endswith('}path')}
for id,el in els.items():
 if id not in groups:assert el.attrib==ap[id].attrib,id
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
report={'date':'2026-12-14','batch':'05','beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'segments':records,'lakeNodes':nodes,'lakeNodeCount':len(nodes),'checks':checks,'junctionSnapPx':{'1':d1,'2':d2,'3':d3,'4':d4,'5':d5},'marineDirection':'north-east','marineMouthsAddedToRegistry':False,'lakeTransitsNotDrawn':True,'siteDataUnchanged':True,'identifiedCourseIds':len({e.get('data-course-id') for e in ap.values() if e.get('data-course-id')}),'namedSegments':sum(bool(e.get('data-course-id')) for e in ap.values()),'unqualified':sum(e.get('data-status')=='a-identifier' for e in ap.values())}
serialized=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'lot-05-suivi.json').write_text(serialized,encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
