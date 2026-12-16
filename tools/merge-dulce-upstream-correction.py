"""Import ciblé des deux retouches utilisateur juste en amont d'Izabal."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from scipy.optimize import minimize_scalar
from svgpathtools import parse_path,Line
from shapely import make_valid
from shapely.geometry import Polygon,Point,LineString
from shapely.ops import unary_union
REPO=Path(__file__).resolve().parents[1]
BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
USER=BASE/'pavillon-noir-reference-fluviale-corrections.svg'
FILE=BASE/'pavillon-noir-reference-fluviale.svg'
text=FILE.read_text(encoding='utf-8');before=text
ur,mr=ET.parse(USER).getroot(),ET.fromstring(text)
paths=lambda r:{e.get('id'):e for e in r.iter() if e.get('id')}
up,mp=paths(ur),paths(mr)
if ur.get('viewBox')!='0 0 8500 5320' or any(e.get('transform') for e in ur.iter()):raise ValueError('Repère à vérifier')
main_source='r-dulce-main--amont-izabal_1_';aff_source='r-dulce-1_2_'
main=parse_path(up[main_source].get('d'));aff=parse_path(up[aff_source].get('d'))
if mp['r-dulce-main--amont-izabal'].get('d')==main.d():raise ValueError('Retouches déjà intégrées')
def project(curve,z):
 candidates=[]
 for i,s in enumerate(curve):
  t=minimize_scalar(lambda t:abs(s.point(t)-z)**2,bounds=(0,1),method='bounded',options={'xatol':1e-13})
  candidates.append((float(t.fun**.5),i,float(t.x)))
 distance,i,t=min(candidates)
 return curve[i].point(t),distance
q,distance=project(main,aff.end)
if distance>1:raise ValueError('Confluence incertaine')
aff.append(Line(aff.end,q))
def esc(s):return str(s).replace('&','&amp;').replace('"','&quot;')
def tag(a):return '<path '+' '.join(f'{k}="{esc(v)}"' for k,v in a.items())+'/>'
def substitute(kind,id,new):
 global text
 text,n=re.subn(r'<'+kind+r'\b(?=[^>]*\sid="'+re.escape(id)+r'")[^>]*/>',lambda _:new,text)
 if n!=1:raise ValueError((id,n))
def attrs(e):return {k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in e.attrib.items()}
for id,curve,source in [('r-dulce-main--amont-izabal',main,main_source),('r-dulce-1',aff,aff_source)]:
 a=attrs(mp[id]);a.update({'d':curve.d(),'data-user-revision-source':source})
 substitute('path',id,tag(a))
# Recaler le raccord de l'affluent 2, déplacé de 0,033 px par l'arrondi du
# nouveau principal ; les courbes des autres affluents restent intactes.
aff2=parse_path(mp['r-dulce-2'].get('d'));q2,gap2=project(main,aff2.end)
if gap2>.1:raise ValueError('Affluent 2 déplacé significativement')
if gap2>1e-7:
 aff2.append(Line(aff2.end,q2));a=attrs(mp['r-dulce-2']);a['d']=aff2.d();substitute('path','r-dulce-2',tag(a))
port=mp['dulce-entree-izabal'];a=attrs(port);a.update({'cx':str(main.end.real),'cy':str(main.end.imag)})
substitute('circle','dulce-entree-izabal','<circle '+' '.join(f'{k}="{esc(v)}"' for k,v in a.items())+'/>')
lake=mp[port.get('data-feature-id')];boundary=parse_path(lake.get('d'))
candidate=[]
for s in boundary:
 t=minimize_scalar(lambda t:abs(s.point(t)-main.end)**2,bounds=(0,1),method='bounded',options={'xatol':1e-13});candidate.append(float(t.fun**.5))
shore_gap=min(candidate)
if shore_gap>.1:raise ValueError('Entrée décalée de la rive du lac')
data=json.loads((BASE/'diagnostic-reseau.json').read_text(encoding='utf-8'))
water=unary_union([make_valid(Polygon(e['zone']['exterior'],e['zone'].get('holes',[]))) for e in data['bounds'].values()])
last=main[-1];terminal=LineString([(last.start.real,last.start.imag),(last.end.real,last.end.imag)])
if not water.covers(Point(main.end.real,main.end.imag)):raise ValueError('Entrée du lac hors eau')
if terminal.difference(water).length>.1:raise ValueError('Raccord terminal à revoir')
after=ET.fromstring(text);ap=paths(after)
affected={'r-dulce-main--amont-izabal','r-dulce-1','r-dulce-2','dulce-entree-izabal'}
for id,e in mp.items():
 if id not in affected:assert e.attrib==ap[id].attrib,id
assert len([e for e in after.iter() if e.get('data-node-type','').startswith('lake-')])==4
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
report={'date':'2026-12-14','source':str(USER),'userSha256':hashlib.sha256(USER.read_bytes()).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'stableIdsRestored':{'r-dulce-main--amont-izabal':main_source,'r-dulce-1':aff_source},'affluent1SnapPx':distance,'junctionPoint':[q.real,q.imag],'affluent2RoundingSnapPx':gap2,'izabalEntry':[main.end.real,main.end.imag],'shoreGapPx':shore_gap,'terminalOutsideMaskPx':terminal.difference(water).length,'lakePorts':4,'otherGeometryUnchanged':True}
serialized=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'correction-dulce-amont-suivi.json').write_text(serialized,encoding='utf-8')
batch=json.loads((BASE/'lot-05-suivi.json').read_text(encoding='utf-8'));batch['afterSha256']=report['afterSha256'];batch['upstreamUserCorrection']=report
node=next(n for n in batch['lakeNodes'] if n['id']=='dulce-entree-izabal');node.update({'point':report['izabalEntry'],'sourceGapPx':0,'shoreDistancePx':shore_gap})
batch['junctionSnapPx']['1']=distance;batch['junctionSnapPx']['2_additionalRounding']=gap2
batch['checks']=[{'svgId':'r-dulce-main--amont-izabal','manualGeometryImported':True,'terminalLineLengthPx':last.length(),'terminalOutsideMaskPx':terminal.difference(water).length}]
(BASE/'lot-05-suivi.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(serialized)
