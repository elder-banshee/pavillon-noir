"""Le 177 ne démontre pas un axe Yellow River : conserver un candidat non navigable."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
b=Path(__file__).resolve().parents[2]/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';t=f.read_text(encoding='utf-8');r=ET.fromstring(t);e=next(e for e in r.iter() if e.get('id')=='yellow-river-main')
a={k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in e.attrib.items()}
a.pop('data-course-id');a.update({'id':'candidat-yellow-river-lot13','data-candidate-course-id':'yellow-river-main','data-status':'a-identifier','data-navigable':'false','data-feature-type':'candidat-non-axial','data-river-name':'Yellow River — axe à dessiner','data-review-required':'axe-svg-manquant-rive-baie-a-ne-pas-utiliser'})
tag='<path '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
t,n=re.subn(r'<path\b(?=[^>]*\sid="yellow-river-main")[^>]*/>',lambda _:tag,t);assert n==1
f.write_text(t,encoding='utf-8',newline='\n');q=b/'lot-13-suivi.json';report=json.loads(q.read_text(encoding='utf-8'));record=next(v for v in report['courses'] if v['courseId']=='yellow-river-main');record.update({'qualificationStatus':'non-qualifie-axe-a-dessiner','svgId':'candidat-yellow-river-lot13','reviewReasons':['axe-svg-manquant'],'note':'Le 177 suit la baie : candidat ocre non navigable, sans courseId axial actif. Le cours visible sur Jaillot au nord-est reste à tracer.'});report.update({'afterSha256':hashlib.sha256(t.encode()).hexdigest(),'coursesExamined':10,'qualifiedAxialCourses':9});q.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
