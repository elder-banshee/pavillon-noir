"""Corrections utilisateur de géométrie, sens Poumaron et coupes terminales autorisées."""
from pathlib import Path
import json,re,math,hashlib,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
from svgpathtools import parse_path,Path as Curve
from shapely.geometry import Polygon,Point
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';source=b/'pavillon-noir-reference-fluviale-corrections.svg'
before=f.read_text(encoding='utf-8');text=before;r=ET.fromstring(before);sr=ET.parse(source).getroot();assert sr.get('viewBox')=='0 0 8500 5320'
parents={c:p for p in sr.iter() for c in p};mp={e.get('id'):e for e in r.iter() if e.get('id')}
changes=json.loads((b/'Audit-OCEAN/diagnostic-corrections-25.json').read_text(encoding='utf-8'))
grid=json.loads((b/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*.svg') if p!=f};records=[]
def hexa(key):
 v=grid['cells'][key];rr=grid['radius'];return Polygon([(v['x']+rr*math.cos(math.radians(30+i*60)),v['y']+rr*math.sin(math.radians(30+i*60))) for i in range(6)])
def inside(h,z):return h.covers(Point(z.real,z.imag))
def trim(c,key):
 h=hexa(key).buffer(-0.25)
 if inside(h,c.end):return c,0
 for i in range(len(c)-1,-1,-1):
  seg=c[i];n=max(2,math.ceil(seg.length()/0.1));outside=1.0
  for j in range(n-1,-1,-1):
   t=j/n
   if inside(h,seg.point(t)):
    lo,hi=t,outside
    for _ in range(45):
     mid=(lo+hi)/2
     if inside(h,seg.point(mid)):lo=mid
     else:hi=mid
    cut=Curve(*list(c[:i]),seg.cropped(0,lo));assert inside(hexa(key),cut.end)
    return cut,c.length()-cut.length()
   outside=t
 raise ValueError('Aucune portion de courbe dans la cellule cible : '+key)
for rec in changes:
 k=rec['target'];e=next(e for e in sr.iter() if e.get('id')==rec['source']);p=e
 while p is not None:
  assert not p.get('transform');p=parents.get(p)
 a={key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in mp[k].attrib.items()};c=parse_path(e.get('d'));reversed_curve=False
 if k=='r-poumaron-main':c=c.reversed();reversed_curve=True;a['data-direction']='amont-aval'
 removed=0;target={'r-waymy-main':'101_156','rio-cenu-main':'98_94'}.get(k)
 if target:c,removed=trim(c,target)
 a.update({'d':c.d() if reversed_curve or removed else e.get('d'),'data-user-revision-source':rec['source'],'data-user-geometry-confirmed':'2026-12-17'})
 if target:a.update({'data-mouth-cell':target,'data-geometric-mouth-cells':target,'data-mouth-cell-alignment':'conforme-apres-coupe-terminale'})
 tag='<path '+' '.join(key+'='+quoteattr(v) for key,v in a.items())+'/>'
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>',lambda _:tag,text);assert n==1,k
 records.append({**rec,'reversedWithoutShapeChange':reversed_curve,'trimmedPx':round(removed,6),'targetCell':target})
for k,key in [('ovarabiche-r-main','96_145'),('cano-bariquen-main','95_144')]:
 a={attr.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for attr,v in mp[k].attrib.items()};a.update({'data-mouth-cell':key,'data-mouth-cells':key,'data-geometric-mouth-cells':key,'data-user-mouth-confirmed':'2026-12-17','data-zone-editor-status':'embouchure-a-reaffecter-dans-ocean'})
 c=parse_path(a['d']);assert inside(hexa(key),c.end)
 tag='<path '+' '.join(attr+'='+quoteattr(v) for attr,v in a.items())+'/>'
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>',lambda _:tag,text);assert n==1
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.get('id')};changed={rec['target'] for rec in changes}|{'ovarabiche-r-main','cano-bariquen-main'}
for k,e in mp.items():
 if k not in changed:assert ap[k].attrib==e.attrib
for rec in records:
 if not rec['reversedWithoutShapeChange'] and not rec['trimmedPx']:assert ap[rec['target']].get('d')==next(e for e in sr.iter() if e.get('id')==rec['source']).get('d')
for k in ['ovarabiche-r-main','cano-bariquen-main']:assert ap[k].get('d')==mp[k].get('d')
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
assert hashes=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*.svg') if p!=f}
f.write_text(text,encoding='utf-8',newline='\n')
report={'date':'2026-12-17','source':str(source),'sourceHashes':hashes,'geometryUpdates':records,'mouthsConfirmed':{'ovarabiche-r-main':['96_145'],'cano-bariquen-main':['95_144']},'ignoredExportRoundingThresholdPx':0.15,'outsideObjectsUnchanged':True,'maskAndBackgroundUnchanged':True,'zoneEditorUnchanged':True,'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
(b/'Audit-OCEAN/corrections-25-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(records,ensure_ascii=True,indent=2))
