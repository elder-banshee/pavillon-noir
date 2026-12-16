"""Import des nouvelles découpes et des trois axes redessinés après le lot 07."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path
from shapely import make_valid
from shapely.geometry import Polygon,Point,LineString
from shapely.ops import unary_union
REPO=Path(__file__).resolve().parents[1]
BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
USER=BASE/'pavillon-noir-reference-fluviale-corrections.svg'
FILE=BASE/'pavillon-noir-reference-fluviale.svg'
text=FILE.read_text(encoding='utf-8');before=text
ur,mr=ET.parse(USER).getroot(),ET.fromstring(text)
paths=lambda r:{e.get('id'):e for e in r.iter() if e.tag.endswith('}path')}
up,mp=paths(ur),paths(mr)
if ur.get('viewBox')!='0 0 8500 5320' or any(e.get('transform') for e in ur.iter()):raise ValueError('Repère à contrôler')
aliases={'vergues-main':'vergues-main_1_','r-auzuelos-main':'r-auzuelos-main_1_','r-caranaco-main':'r-caranaco-main_1_'}
if any(k in mp for k in ['axe-a-identifier-075_1_','axe-a-identifier-091_2_']):raise ValueError('Corrections déjà intégrées')
named={id for id,e in mp.items() if e.get('data-course-id')}
if any((aliases.get(id,id) not in up) for id in named):raise ValueError('Un axe nommé manque dans l’export')
added=set(up)-set(mp);removed=set(mp)-set(up);handled=set()
def esc(s):return str(s).replace('&','&amp;').replace('"','&quot;')
def attrs(e):return {k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in e.attrib.items()}
def tag(a):return '<path '+' '.join(f'{k}="{esc(v)}"' for k,v in a.items())+'/>'
def substitute(id,new):
 global text
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(id)+r'")[^>]*/>',lambda _:new,text)
 if n!=1:raise ValueError((id,n))
for id,el in mp.items():
 if id.startswith('ocean-bounds-'):continue
 source_id=aliases.get(id,id)
 if source_id in up:
  a=attrs(el);a['d']=up[source_id].get('d')
  if id in aliases:a['data-user-revision-source']=source_id;handled.add(source_id)
  substitute(id,tag(a))
 elif id.startswith('axe-a-identifier-'):
  base=re.match(r'axe-a-identifier-(\d+)',id).group(1)
  replacements=[k for k in sorted(added) if k.startswith('axe-a-identifier-') and re.match(r'axe-a-identifier-(\d+)',k).group(1)==base]
  new=[]
  for k in replacements:
   new.append(tag({'id':k,'inkscape:label':k,'data-status':'a-identifier','data-source-id':id,'d':up[k].get('d'),'fill':'none','stroke':'#e55816','stroke-width':'2.5'}));handled.add(k)
  substitute(id,'\n'.join(new))
 else:raise ValueError('Suppression inattendue : '+id)
assert handled==added,(handled,added)
after=ET.fromstring(text);ap=paths(after)
for id in ['ocean-bounds-atlantique','ocean-bounds-pacifique']:assert mp[id].attrib==ap[id].attrib
for id in named:
 original={k:v for k,v in mp[id].attrib.items() if k not in ['d','data-user-revision-source']}
 updated={k:v for k,v in ap[id].attrib.items() if k not in ['d','data-user-revision-source']}
 assert original==updated,id
for kind in ['image','circle']:
 assert [e.attrib for e in mr.iter() if e.tag.endswith('}'+kind)]==[e.attrib for e in after.iter() if e.tag.endswith('}'+kind)]
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
data=json.loads((BASE/'diagnostic-reseau.json').read_text(encoding='utf-8'))
water=unary_union([make_valid(Polygon(e['zone']['exterior'],e['zone'].get('holes',[]))) for e in data['bounds'].values()])
mouth_checks=[]
for id,e in ap.items():
 if not e.get('data-course-id') or not e.get('data-mouth-cell'):continue
 z=parse_path(e.get('d')).end
 if not water.covers(Point(z.real,z.imag)):raise ValueError('Bouche à revoir : '+id)
 mouth_checks.append(id)
new_checks=[]
for id,source in aliases.items():
 z=parse_path(ap[id].get('d')).end;vector=-1j if id=='r-auzuelos-main' else complex(2**-.5,-2**-.5)
 if not water.covers(LineString([(z.real,z.imag),((z+80*vector).real,(z+80*vector).imag)])):raise ValueError('Continuité marine à revoir : '+id)
 new_checks.append({'svgId':id,'sourceId':source,'endpoint':[z.real,z.imag],'marineDirection':'north' if id=='r-auzuelos-main' else 'north-east','marineDistancePx':80})
report={'date':'2026-12-14','source':str(USER),'userSha256':hashlib.sha256(USER.read_bytes()).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'addedSourceIds':sorted(added),'removedSourceIds':sorted(removed),'stableNamedIdsRestored':aliases,'newMouthChecks':new_checks,'allNamedMouthsInsideMask':mouth_checks,'auzuelosAutomaticConnectorReplacedByUserGeometry':True,'rawCutsLeftUnidentified':True,'maskBackgroundLakePortsUnchanged':True,'siteDataUnchanged':True,'identifiedCourseIds':len({e.get('data-course-id') for e in ap.values() if e.get('data-course-id')}),'namedSegments':sum(bool(e.get('data-course-id')) for e in ap.values()),'unqualified':sum(e.get('data-status')=='a-identifier' for e in ap.values())}
serialized=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'corrections-03-suivi.json').write_text(serialized,encoding='utf-8')
print(json.dumps({k:report[k] for k in ['stableNamedIdsRestored','newMouthChecks','identifiedCourseIds','namedSegments','unqualified']},ensure_ascii=False,indent=2))
