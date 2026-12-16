"""Import ciblé Orénoque, portions disjointes d'un même cours et retouche Europa."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
from svgpathtools import parse_path
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';source=b/'pavillon-noir-reference-fluviale-corrections.svg'
before=f.read_text(encoding='utf-8');root=ET.fromstring(before);sr=ET.parse(source).getroot();assert sr.get('viewBox')=='0 0 8500 5320'
group=next(e for e in sr.iter() if e.get('id')=='Orenoque');parents={c:p for p in sr.iter() for c in p}
old={e.get('id'):e for e in root.iter() if e.get('id')};hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*.svg') if p!=f}
registry=json.loads((b/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))['courses']
tags=[];records=[]
def native(e):
 p=e
 while p is not None:
  assert not p.get('transform');p=parents.get(p)
def attrs(e):return {k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in e.attrib.items()}
def tag(typ,a):return '<'+typ+' '+' '.join(k+'='+quoteattr(v) for k,v in a.items())+'/>'
for e in group.iter():
 if not e.tag.endswith(('}path','}polygon')):continue
 native(e);sid=e.get('id');kid=re.sub(r'_\d+_$','',sid)
 if sid in ['orenoque-main_1_','varacoyari-river-main_1_']:kid+='--aval'
 assert kid not in old and kid not in {r['svgId'] for r in records}
 course=kid.split('--')[0];surface=e.tag.endswith('}polygon') or '--surface' in kid
 meta=registry.get(course,registry.get(course.rsplit('-',1)[0]+'-main',{}))
 name=meta.get('riverId',{'rio-zuata-main':'Rio Zuata'}.get(course,course));branch=course.rsplit('-',1)[-1]
 a={'id':kid,'inkscape:label':name+(' — surface' if surface else (' ['+branch.upper()+']' if branch!='main' else '')),'data-course-id':course,'data-river-name':name,'data-branch':branch,'data-status':'identifie','data-user-revision-source':sid,'data-user-geometry-confirmed':'2026-12-16','data-zone-editor-status':'mise-a-jour-differee','data-batch':'22-import-utilisateur','fill':'none','stroke':'#7a39a4' if surface else '#168046','stroke-width':'2.5'}
 if meta.get('watercourseId'):a['data-watercourse-id']=meta['watercourseId']
 if surface:a.update({'data-navigation-geometry':'surface','data-feature-type':'surface-fluviale','data-feature-name':name,'data-geometry-mask-policy':'intersection-masque-navigable-existant','data-routing-support':'a-implementer'})
 else:a['data-direction']='dessin-utilisateur-sens-non-revalide'
 geom='d' if e.tag.endswith('}path') else 'points';a[geom]=e.get(geom)
 if surface and geom=='d':assert parse_path(a[geom]).isclosed()
 tags.append(tag('path' if geom=='d' else 'polygon',a));records.append({'svgId':kid,'courseId':course,'sourceId':sid,'geometry':'surface' if surface else 'axe'})
assert len(records)==29 and sum(r['geometry']=='surface' for r in records)==3
text=before.replace('</svg>','<g id="import-orenoque-2026-12-16">'+''.join(tags)+'</g>\n</svg>')
eu=next(e for e in sr.iter() if e.get('id')=='europa-river-main_1_');native(eu)
prev=old['europa-river-main'];a=attrs(prev);newcurve=parse_path(eu.get('d'));oldcurve=parse_path(prev.get('d'))
direct=abs(newcurve.start-oldcurve.start)+abs(newcurve.end-oldcurve.end);reverse=abs(newcurve.end-oldcurve.start)+abs(newcurve.start-oldcurve.end)
a.update({'d':newcurve.reversed().d() if reverse<direct else eu.get('d'),'data-user-revision-source':eu.get('id'),'data-user-geometry-confirmed':'2026-12-16'})
text,n=re.subn(r'<path\b(?=[^>]*\sid="europa-river-main")[^>]*/>',lambda _:tag('path',a),text);assert n==1
after=ET.fromstring(text);mp={e.get('id'):e for e in after.iter() if e.get('id')}
for k,e in old.items():
 if k!='europa-river-main':assert mp[k].attrib==e.attrib
for rec in records:
 user=next(e for e in group.iter() if e.get('id')==rec['sourceId']);a2=mp[rec['svgId']];assert a2.get('d')==user.get('d') and a2.get('points')==user.get('points')
for k,v in prev.attrib.items():
 if k not in ['d','data-user-revision-source','data-user-geometry-confirmed']:assert mp['europa-river-main'].get(k)==v
assert hashes=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*.svg') if p!=f}
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
f.write_text(text,encoding='utf-8',newline='\n')
report={'date':'2026-12-16','source':str(source),'sourceHashes':hashes,'objects':records,'europaGeometryReversedToPreserveDirection':reverse<direct,'outsideObjectsUnchanged':True,'exactUserGeometries':True,'maskAndBackgroundUnchanged':True,'zoneEditorUnchanged':True,'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
(b/'Audit-OCEAN/import-orenoque-europa-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('29 objets Orénoque intégrés ; Europa retouché ; métadonnées conservées.')
