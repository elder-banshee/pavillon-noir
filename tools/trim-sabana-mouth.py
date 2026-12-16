"""Raccourcit Sabana à sa dernière portion dans la cellule 70_19."""
from pathlib import Path
import json,re,hashlib,math,xml.etree.ElementTree as ET
from svgpathtools import parse_path,Path as Curve
REPO=Path(__file__).resolve().parents[1];b=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';before=f.read_text(encoding='utf-8');root=ET.fromstring(before)
e=next(e for e in root.iter() if e.get('id')=='r-sabana-main');c=parse_path(e.get('d'))
d=json.loads((b/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'));cell=d['cells']['70_19'];radius=d['radius']
def inside(z,margin=0):
 dx,dy=abs(z.real-cell['x']),abs(z.imag-cell['y']);return dx<=math.sqrt(3)*radius/2-margin and dy<=radius-dx/math.sqrt(3)-margin
assert not inside(c.end),'Déjà dans la cellule'
hits=[(i,j/1000) for i,s in enumerate(c) for j in range(1001) if inside(s.point(j/1000),.5)]
assert hits,'Aucune portion de Sabana en 70_19'
i,t=max(hits);lo=t;hi=min(1,t+.001)
for _ in range(45):
 mid=(lo+hi)/2
 if inside(c[i].point(mid),.5):lo=mid
 else:hi=mid
trimmed=Curve(*c[:i],c[i].cropped(0,lo));assert inside(trimmed.end)
a={k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in e.attrib.items()}
a.update({'d':trimmed.d(),'data-mouth-cell':'70_19','data-geometric-mouth-cells':'70_19','data-mouth-cell-alignment':'conforme','data-user-revision':'raccourcissement-terminal-demande-70_19'})
tag='<path '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
text,n=re.subn(r'<path\b(?=[^>]*\sid="r-sabana-main")[^>]*/>',lambda _:tag,before);assert n==1
report={'date':'2026-12-15','courseId':'r-sabana-main','mouthCell':'70_19','oldEndpoint':[c.end.real,c.end.imag],'newEndpoint':[trimmed.end.real,trimmed.end.imag],'removedLengthPx':c.length()-trimmed.length(),'boundaryMarginPx':.5,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
f.write_text(text,encoding='utf-8',newline='\n');(b/'correction-sabana-70-19-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
q=b/'lot-14-suivi.json';lot=json.loads(q.read_text(encoding='utf-8'));lot.update({'afterSha256':report['afterSha256'],'latestSabanaCorrection':'correction-sabana-70-19-suivi.json'});q.write_text(json.dumps(lot,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(report,ensure_ascii=False,indent=2))
