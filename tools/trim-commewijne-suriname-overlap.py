"""Retire le débord Commewijne, en conservant une interface avec Suriname."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path
from shapely.geometry import Polygon,LineString
from shapely import make_valid
from shapely.ops import unary_union
REPO=Path(__file__).resolve().parents[1];b=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';before=f.read_text(encoding='utf-8');root=ET.fromstring(before);objects={e.get('id'):e for e in root.iter() if e.get('id')}
e=objects['commewijne-main--surface'];values=[float(v) for v in e.get('points').replace(',',' ').split()];original=Polygon(list(zip(values[::2],values[1::2])))
c=parse_path(objects['suriname-main--surface'].get('d'))
# Les bords de coupe locaux sont rectilignes ; les courbes sont éloignées de
# l'intersection. Vérifier ce fait en comparant avec une discrétisation dense.
vertices=[c.start]+[s.end for s in c];suriname=Polygon([(z.real,z.imag) for z in vertices])
dense=Polygon([(s.point(i/100).real,s.point(i/100).imag) for s in c for i in range(100)])
assert original.intersection(suriname).symmetric_difference(original.intersection(dense)).area<1e-8
result=original.difference(suriname);assert result.geom_type=='Polygon' and result.is_valid and not result.interiors
assert result.intersection(suriname).area<1e-8
interface=result.boundary.intersection(suriname.boundary);assert interface.length>1
axis=parse_path(objects['suriname-main'].get('d'));line=LineString([(s.point(i/100).real,s.point(i/100).imag) for s in axis for i in range(101)])
assert line.intersection(result).length<1e-8
data=json.loads((b/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'));water=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in data['bounds'].values()])
usable=interface.intersection(water);assert usable.length>1
a={k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in e.attrib.items()};a.update({'points':' '.join(str(x)+','+str(y) for x,y in list(result.exterior.coords)[:-1]),'data-local-revision':'retrait-debord-sur-suriname-interface-conservee'})
tag='<polygon '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
text,n=re.subn(r'<polygon\b(?=[^>]*\sid="commewijne-main--surface")[^>]*/>',lambda _:tag,before);assert n==1
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.get('id')}
for k,obj in objects.items():
 if k!='commewijne-main--surface' and obj.tag.endswith(('path','polygon','image','circle')):assert ap[k].attrib==obj.attrib,k
report={'date':'2026-12-15','svgId':'commewijne-main--surface','removedAreaPx2':original.area-result.area,'axisIntersectionLengthBeforePx':line.intersection(original).length,'axisIntersectionLengthAfterPx':line.intersection(result).length,'axisPointContactMayRemain':not line.intersection(result).is_empty,'sharedBoundaryLengthPx':interface.length,'sharedBoundaryInsideCurrentMaskLengthPx':usable.length,'maskUnchanged':True,'userExportsUntouched':True,'runtimeUnchanged':True,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
f.write_text(text,encoding='utf-8',newline='\n');(b/'correction-commewijne-interface-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');q=b/'lot-12-suivi.json';lot=json.loads(q.read_text(encoding='utf-8'));lot.update({'afterSha256':report['afterSha256'],'latestInterfaceCorrection':'correction-commewijne-interface-suivi.json'});q.write_text(json.dumps(lot,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(report,ensure_ascii=False,indent=2))
