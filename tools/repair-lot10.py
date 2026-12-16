from pathlib import Path
import re,json,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path
b=Path(__file__).resolve().parents[2]/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';t=f.read_text(encoding='utf-8');p={e.get('id'):e for e in ET.fromstring(t).iter() if e.tag.endswith('path')}
for n,k in [(46,'rio-negro-main'),(47,'rio-de-los-redes-main')]:
 g=f'repere-cotier-{n:03}-lot10';a=p[k].get('d');c=p[g].get('d')
 for ident,d in [(k,c),(g,parse_path(a).reversed().d())]:
  t=re.sub(r'<path\b(?=[^>]*\sid="'+ident+r'")[^>]*/>',lambda m:re.sub(r' d="[^"]*"',lambda _:' d="'+d+'"',m.group()),t)
f.write_text(t,encoding='utf-8',newline='\n')
q=b/'lot-10-suivi.json';report=json.loads(q.read_text(encoding='utf-8'));report['afterSha256']=hashlib.sha256(t.encode()).hexdigest()
p={e.get('id'):e for e in ET.fromstring(t).iter() if e.tag.endswith('path')}
for rec in report['courses']:
 z=parse_path(p[rec['courseId']].get('d')).end;rec['mouth']=[z.real,z.imag]
q.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
