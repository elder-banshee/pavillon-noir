"""Import ciblé Medelin/Aluerado ; annule le redimensionnement de l'export utilisateur."""
from pathlib import Path
import ast, json, math, re, hashlib, xml.etree.ElementTree as ET
from collections import deque
import numpy as np
from svgpathtools import parse_path, Path as SvgPath, Line
from shapely import make_valid, contains_xy
from shapely.geometry import Polygon, Point, LineString
from shapely.ops import unary_union

REPO=Path(__file__).resolve().parents[1]
BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
USER=REPO.parent/'pavillon-noir-reference-fluviale.svg'
FILE=BASE/'pavillon-noir-reference-fluviale.svg'
source=USER.read_text(encoding='utf-8');text=FILE.read_text(encoding='utf-8');before=text
ur,mr=ET.fromstring(source),ET.fromstring(text)
paths=lambda r:{e.get('id'):e for e in r.iter() if e.tag.endswith('}path')}
up,mp=paths(ur),paths(mr)
if ur.get('viewBox')!='0 0 8192 5320' or mr.get('viewBox')!='0 0 8500 5320':raise ValueError('Repère inattendu')
if 'r-de-medelin-main' in mp:raise ValueError('Révision déjà intégrée')
scale=8192/8500;offset=(5320-5320*scale)/2
def normalized(id):return parse_path(up[id].get('d')).translated(-offset*1j).scaled(1/scale)
errors=[]
for id in sorted(up.keys()&mp.keys()):
 suffix=id.replace('axe-a-identifier-','')
 if not id.startswith('axe-a-identifier-') or not suffix.isdigit() or int(suffix)>160:continue
 a,b=normalized(id),parse_path(mp[id].get('d'))
 errors.extend([abs(a.start-b.start),abs(a.end-b.end)])
if len(errors)<200 or max(errors)>1.2:raise ValueError('Transformation non confirmée par les points témoins')
data=json.loads((BASE/'diagnostic-reseau.json').read_text(encoding='utf-8'))
water=unary_union([make_valid(Polygon(e['zone']['exterior'],e['zone'].get('holes',[]))) for e in data['bounds'].values()])
# Réutiliser uniquement la fonction de contrôle, pas le script de mutation du lot 01.
helper=(REPO/'tools/qualify-fluvial-batch-01.py').read_text(encoding='utf-8')
node=next(n for n in ast.parse(helper).body if isinstance(n,ast.FunctionDef) and n.name=='connect_mouth')
exec(compile(ast.Module(body=[node],type_ignores=[]),'<connect_mouth>','exec'),globals())
def substitute(id,new):
 global text
 text,n=re.subn(r'<path\b(?=[^>]*\bid="'+re.escape(id)+r'")[^>]*/>',lambda _:new,text)
 if n!=1:raise ValueError((id,n))
def esc(s):return str(s).replace('&','&amp;').replace('"','&quot;')
def tag(attrs):return '<path '+' '.join(f'{k}="{esc(v)}"' for k,v in attrs.items())+'/>'
changes=[]
for user_id,old_id,course,reverse in [
 ('axe-a-identifier-217__x2192__Medelin','axe-a-identifier-217','r-de-medelin-main',True),
 ('axe-a-identifier-215_1_','axe-a-identifier-215','rio-de-aluerado-main',False)]:
 curve=normalized(user_id)
 if reverse:curve=curve.reversed()
 completed,check=connect_mouth(curve)
 if completed is None:raise ValueError((course,check))
 meta=data['courses'][course];mouth=next(m['cellKey'] for m in data['mouths'] if m['courseId']==course)
 c=data['cells'][mouth];z=completed.end;r=data['radius'];dx,dy=abs(z.real-c['x']),abs(z.imag-c['y'])
 if not(dx<=math.sqrt(3)*r/2 and dy<=r-dx/math.sqrt(3)):raise ValueError('Bouche hors cellule attendue')
 attrs={'id':course,'inkscape:label':meta['riverId'],'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-source-id':user_id,'data-status':'identifie','data-direction':'amont-aval','data-mouth-cell':mouth,'data-geometric-mouth-cells':mouth,'data-mouth-cell-alignment':'conforme','data-mouth-mask-check':'dans-masque-et-acces-marin-continu','data-batch':'revision-02','d':completed.d(),'fill':'none','stroke':'#168046','stroke-width':'2.5'}
 substitute(old_id,tag(attrs))
 changes.append({'courseId':course,'sourceId':user_id,'mouthCell':mouth,'mouthCheck':check,'upstreamGapToMaskPx':water.distance(Point(completed.start.real,completed.start.imag))})
# Le 225 a été raccourci par Ronan à la même embouchure : conserver sa correction
# sans l'identifier comme fleuve ; le 216 côtier a été supprimé dans son export.
attrs={k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in mp['axe-a-identifier-225'].attrib.items()}
attrs.update({'id':'axe-a-identifier-225_2_','inkscape:label':'axe-a-identifier-225_2_','d':normalized('axe-a-identifier-225_2_').d(),'data-source-id':'axe-a-identifier-225'})
substitute('axe-a-identifier-225',tag(attrs))
if 'axe-a-identifier-216' in up:raise ValueError('Suppression du 216 non confirmée')
substitute('axe-a-identifier-216','')

# Sampoval : conserver 57_23 puis entrer dans 56_23, sans déplacer l'axe entier.
id='sampoval-r-main';el=mp[id];curve=parse_path(el.get('d'));z=curve.end;c=data['cells']['56_23'];r=data['radius']
def in_cell(q):
 dx,dy=abs(q.real-c['x']),abs(q.imag-c['y'])
 return dx<=math.sqrt(3)*r/2 and dy<=r-dx/math.sqrt(3)
lo,hi=0.,1.
if not in_cell(z-1j*hi):raise ValueError('Sampoval : prolongement non local')
for _ in range(40):
 mid=(lo+hi)/2
 if in_cell(z-1j*mid):hi=mid
 else:lo=mid
end=z-1j*(hi+.25)
if not water.covers(LineString([(z.real,z.imag),(end.real,end.imag)])):raise ValueError('Sampoval hors eau')
if not water.covers(LineString([(end.real,end.imag),(end.real+80,end.imag)])):raise ValueError('Sampoval : pas de continuité marine')
curve.append(Line(z,end));attrs={k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in el.attrib.items()}
attrs.update({'d':curve.d(),'data-mouth-cells':'56_23 57_23','data-geometric-mouth-cells':'56_23','data-mouth-cell-alignment':'conforme','data-mouth-extension-revision-02-px':str(abs(end-z))})
substitute(id,tag(attrs));changes.append({'courseId':id,'additionalExtensionPx':abs(end-z),'terminalCells':['56_23','57_23'],'endpointCell':'56_23','endpoint':[end.real,end.imag],'gridUnchanged':True})

after=ET.fromstring(text);ap=paths(after)
affected={'axe-a-identifier-217','axe-a-identifier-215','axe-a-identifier-216','axe-a-identifier-225','sampoval-r-main'}
for id,el in mp.items():
 if id not in affected:assert el.attrib==ap[id].attrib,id
assert [e.attrib for e in mr.iter() if e.tag.endswith('}image')]==[e.attrib for e in after.iter() if e.tag.endswith('}image')]
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
FILE.write_text(text,encoding='utf-8',newline='\n')
report={'date':'2026-12-14','userSha256':hashlib.sha256(USER.read_bytes()).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(FILE.read_bytes()).hexdigest(),'normalization':{'scaleToUndo':scale,'verticalOffsetToUndo':offset,'controlEndpoints':len(errors),'maxControlErrorPx':max(errors)},'changes':changes,'staleSourceNotReimported':True,'previousBatchPreserved':True,'maskAndBackgroundUnchanged':True,'sourceUserUnchanged':True,'identifiedAxes':sum(bool(e.get('data-course-id')) for e in ap.values()),'unqualified':sum(e.get('data-status')=='a-identifier' for e in ap.values())}
(BASE/'revision-02-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
