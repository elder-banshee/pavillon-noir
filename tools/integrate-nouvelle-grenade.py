"""Import ciblé du groupe Nouvelle-Grenade et vérification des contacts dessinés."""
from pathlib import Path
import json,re,hashlib,math,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
from svgpathtools import parse_path
from shapely.geometry import Polygon,LineString,Point
from shapely import make_valid
from shapely.ops import unary_union
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';source=b/'pavillon-noir-reference-fluviale-corrections-01.svg'
before=f.read_text(encoding='utf-8');root=ET.fromstring(before);sr=ET.parse(source).getroot();assert sr.get('viewBox')=='0 0 8500 5320'
group=next(e for e in sr.iter() if e.get('id')=='Nouvelle-Grenade');parents={c:p for p in sr.iter() for c in p}
old={e.get('id'):e for e in root.iter() if e.get('id')};hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*.svg') if p!=f}
names={'rio-auyamas':'Rio Auyamas','rio-cesar-pompatao':'Rio Cesar Pompatao','rio-de-carare':'Rio de Carare','rio-grande-de-la-madalena':'Rio Grande de la Madalena','rio-grande-de-santa-martha':'Rio Grande de Santa Martha','rio-san-jorge':'Rio San Jorge','rio-cenu':'Rio Cenu'}
tags=[];records=[];geoms={};endpoints={}
for e in group.iter():
 if not e.tag.endswith(('}path','}polygon')):continue
 p=e
 while p is not None:
  assert not p.get('transform');p=parents.get(p)
 sid=e.get('id');kid=re.sub(r'_\d+_$','',sid);assert kid not in old
 surface='--surface' in kid;course=kid.split('--surface')[0];family=next(k for k in names if kid.startswith(k+'-'));branch=course[len(family)+1:]
 a={'id':kid,'inkscape:label':names[family]+(' — surface' if surface else (' ['+branch.upper()+']' if branch!='main' else '')),'data-course-id':course,'data-river-name':names[family],'data-branch':branch,'data-status':'identifie','data-user-revision-source':sid,'data-user-geometry-confirmed':'2026-12-16','data-zone-editor-status':'mise-a-jour-differee','data-batch':'21-import-utilisateur','fill':'none','stroke':'#7a39a4' if surface else '#168046','stroke-width':'2.5'}
 if surface:a.update({'data-navigation-geometry':'surface','data-feature-type':'surface-fluviale','data-feature-name':names[family],'data-geometry-mask-policy':'intersection-masque-navigable-existant','data-routing-support':'a-implementer'})
 else:a['data-direction']='dessin-utilisateur-sens-non-revalide'
 geom='d' if e.tag.endswith('}path') else 'points';a[geom]=e.get(geom)
 if geom=='d':
  c=parse_path(a[geom]);pts=[]
  for seg in c:
   n=max(2,math.ceil(seg.length()/0.5));pts.extend((seg.point(i/n).real,seg.point(i/n).imag) for i in range(n))
  pts.append((c.end.real,c.end.imag));g=LineString(pts);endpoints[kid]=[Point(c.start.real,c.start.imag),Point(c.end.real,c.end.imag)]
 else:
  nums=[float(x) for x in a['points'].replace(',',' ').split()];g=make_valid(Polygon(list(zip(nums[::2],nums[1::2]))))
 geoms[kid]=g
 typ='path' if geom=='d' else 'polygon';tags.append('<'+typ+' '+' '.join(k+'='+quoteattr(v) for k,v in a.items())+'/>');records.append({'svgId':kid,'courseId':course,'sourceId':sid,'name':names[family],'geometry':'surface' if surface else 'axe','directionRevalidated':False})
assert len(records)==15
for rec in records:
 if rec['svgId'] not in endpoints:continue
 rec['contactsExtremites']=[]
 for label,point in zip(['debutDessin','finDessin'],endpoints[rec['svgId']]):
  distances=sorted((point.distance(g),k) for k,g in geoms.items() if k!=rec['svgId'])
  rec['contactsExtremites'].append({'extremite':label,'plusProcheObjet':distances[0][1],'distancePx':round(distances[0][0],4),'objetsAmoinsDunPixel':[k for dist,k in distances if dist<=1]})
text=before.replace('</svg>','<g id="import-nouvelle-grenade-2026-12-16">'+''.join(tags)+'</g>\n</svg>')
after=ET.fromstring(text);mp={e.get('id'):e for e in after.iter() if e.get('id')}
for k,e in old.items():assert mp[k].attrib==e.attrib
for rec in records:
 user=next(e for e in group.iter() if e.get('id')==rec['sourceId']);a=mp[rec['svgId']];assert a.get('d')==user.get('d') and a.get('points')==user.get('points')
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
assert hashes=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*.svg') if p!=f}
f.write_text(text,encoding='utf-8',newline='\n')
report={'date':'2026-12-16','source':str(source),'sourceHashes':hashes,'objects':records,'outsideObjectsUnchanged':True,'exactUserGeometries':True,'maskAndBackgroundUnchanged':True,'zoneEditorUnchanged':True,'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
(b/'Audit-OCEAN/import-nouvelle-grenade-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('15 objets Nouvelle-Grenade importés ; tous les autres objets préservés.')
