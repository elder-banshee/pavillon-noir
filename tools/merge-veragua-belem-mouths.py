"""Respecte les nouvelles limites fluviales de Ronan, sans forcer une ligne au large."""
from pathlib import Path
import json,re,hashlib,math,xml.etree.ElementTree as ET
from svgpathtools import parse_path
from shapely import make_valid
from shapely.geometry import Polygon,Point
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
if 'axe-a-identifier-074-b' in up:raise ValueError('Suppression du 074-b non confirmée')
if 'axe-a-identifier-074-b' not in mp:raise ValueError('Révision déjà intégrée')
data=json.loads((BASE/'diagnostic-reseau.json').read_text(encoding='utf-8'))
water=unary_union([make_valid(Polygon(e['zone']['exterior'],e['zone'].get('holes',[]))) for e in data['bounds'].values()])
def esc(s):return str(s).replace('&','&amp;').replace('"','&quot;')
def tag(a):return '<path '+' '.join(f'{k}="{esc(v)}"' for k,v in a.items())+'/>'
def substitute(id,new):
 global text
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(id)+r'")[^>]*/>',lambda _:new,text)
 if n!=1:raise ValueError((id,n))
checks=[]
for id,source,cell in [('veragua-r-main','veragua-r-main_2_','98_74'),('r-belem-main','r-belem-main_3_','98_75')]:
 curve=parse_path(up[source].get('d'));z=curve.end;c=data['cells'][cell];r=data['radius'];dx,dy=abs(z.real-c['x']),abs(z.imag-c['y'])
 if not(dx<=math.sqrt(3)*r/2 and dy<=r-dx/math.sqrt(3)):raise ValueError('Embouchure hors cellule '+id)
 if not water.covers(Point(z.real,z.imag)):raise ValueError('Embouchure hors masque '+id)
 a={k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in mp[id].attrib.items()}
 a.update({'d':up[source].get('d'),'data-user-revision-source':source,'data-mouth-mask-check':'dans-masque-et-cellule-trace-manuel','data-mouth-extension-policy':'ne-pas-prolonger-vers-le-large'})
 substitute(id,tag(a));checks.append({'svgId':id,'sourceId':source,'mouthCell':cell,'endpoint':[z.real,z.imag],'insideMask':True,'insideRegisteredCell':True,'geometryCopiedExactly':True,'extensionAddedPx':0})
substitute('axe-a-identifier-074-b','')
after=ET.fromstring(text);ap=paths(after)
for id,e in mp.items():
 if id not in ['veragua-r-main','r-belem-main','axe-a-identifier-074-b']:assert e.attrib==ap[id].attrib,id
for id,source in [('veragua-r-main','veragua-r-main_2_'),('r-belem-main','r-belem-main_3_')]:assert ap[id].get('d')==up[source].get('d')
assert [e.attrib for e in mr.iter() if e.tag.endswith('}image')]==[e.attrib for e in after.iter() if e.tag.endswith('}image')]
assert [e.attrib for e in mr.iter() if e.tag.endswith('}circle')]==[e.attrib for e in after.iter() if e.tag.endswith('}circle')]
report={'date':'2026-12-14','source':str(USER),'userSha256':hashlib.sha256(USER.read_bytes()).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'mouthChecks':checks,'removedGuide':'axe-a-identifier-074-b','methodCorrection':'Ne pas rallonger un axe fluvial pour satisfaire un test de visibilité rectiligne de 80 px au large','siteDataUnchanged':True}
serialized=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'corrections-04-suivi.json').write_text(serialized,encoding='utf-8')
batch=json.loads((BASE/'lot-08-suivi.json').read_text(encoding='utf-8'));batch['afterSha256']=report['afterSha256'];batch['preservedNonNavigableCoastalGuide']=None;batch['guide074bRemovedByUser']=True
for check in checks:
 record=next(r for r in batch['courses'] if r['courseId']==check['svgId']);record['mouthCheck']={'endpoint':check['endpoint'],'insideMask':True,'insideRegisteredCell':True,'connectorLengthPx':0,'userCorrectedMouthLimit':True,'straightSeaRayNotRequired':True}
batch['mouthValidationMethodRevision']=report['methodCorrection']
(BASE/'lot-08-suivi.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(serialized)
