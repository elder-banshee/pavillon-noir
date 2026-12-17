"""Masque exact, revue des sens et déclarations ponctuelles des 25 raccords inspectés."""
from pathlib import Path
from collections import defaultdict
import json,re,math,csv,hashlib,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
import numpy as np
from scipy.optimize import minimize_scalar
from svgpathtools import parse_path
from shapely.geometry import Polygon,Point
from shapely import make_valid
from shapely.ops import unary_union,nearest_points

repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=b/'Audit-OCEAN'
f=b/'pavillon-noir-reference-fluviale.svg';before=f.read_text(encoding='utf-8');text=before;r=ET.fromstring(before)
mp={e.get('id'):e for e in r.iter() if e.get('id')};grid=json.loads((b/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
audit=json.loads((out/'audit-complet.json').read_text(encoding='utf-8'))
protected={p:hashlib.sha256(p.read_bytes()).hexdigest() for p in [repo/'js/zones-data.js',repo/'js/ocean-hex-grid.js',*b.glob('*corrections*.svg')]}
changes={};original_direction={};reversed_ids={'barania-r-b','r-marateka-b','r-maryowapaneko-b','n-segovia-river-main'}
pending={'r-marateka-d','r-de-costaricha-main','r-panuco-b'}
def attrs(e):return {k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in e.attrib.items()}
def current(k):return changes.setdefault(k,attrs(mp[k]))
def poly(e):
 if e.get('points'):
  ns=[float(v) for v in e.get('points').replace(',',' ').split()];return make_valid(Polygon(list(zip(ns[::2],ns[1::2]))))
 curve=parse_path(e.get('d'));pts=[]
 for seg in curve:
  n=max(2,math.ceil(seg.length()/0.2));pts.extend((seg.point(i/n).real,seg.point(i/n).imag) for i in range(n))
 pts.append((curve.end.real,curve.end.imag));return make_valid(Polygon(pts))
mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in grid['bounds'].values()])
mask_records=[]
def number(v):return str(v)
for k,v in grid['bounds'].items():
 z=v['zone'];rings=[z['exterior']]+z.get('holes',[])
 path=' '.join(' '.join(('M' if i==0 else 'L')+number(p[0])+','+number(p[1]) for i,p in enumerate(ring))+' Z' for ring in rings)
 a=current(k);a['d']=path
 mask_records.append({'svgId':k,'contours':len(rings),'points':sum(len(v) for v in rings)})
targets={
 'amachara-main':'orenoque-main--surface','ashley-r-main':'charleston-harbor--surface','barania-r-b':'barania-r-main','barania-r-c':'barania-r-b',
 'bariquicometo-r-b':'bariquicometo-r-main','bariquicometo-r-c':'bariquicometo-r-main','bariquicometo-r-main':'orenoque-main',
 'buria-o-de-san-pedro-main':'bariquicometo-r-main','capuri-river-main':'orenoque-main--aval','caturi-voari-river-main':'orenoque-main--aval',
 'cooper-r-main':'charleston-harbor--surface','corobana-main':'orenoque-main--surface','coyrama-r-b':'coyrama-r-main','coyrama-r-main':'orenoque-main--aval',
 'maritere-main':'orenoque-main--surface','mississippi-b':'mississippi-main','mississippi-main':'mississippi-main--surface',
 'n-segovia-river-b':'n-segovia-river-main','n-segovia-river-main':'yare-r-main','orenoque-b':'orenoque-main--aval','orenoque-c':'orenoque-main--aval','orenoque-d':'orenoque-main--aval',
 'orenoque-main':'lac-de-caslipa-main','orenoque-main--aval':'orenoque-main--surface','pato-r-b':'pato-r-main','pato-r-main':'bariquicometo-r-main',
 'r-corretine-b':'r-corretine-main','r-corretine-c':'r-corretine-main','r-corretine-main':'r-corretine-main--surface',
 'r-essequebe-main':'r-essequebe-main--surface','r-marateka-b':'r-marateka-main','r-marrawani-b':'r-marrawini-main--surface','r-marrawini-main':'r-marrawini-main--surface',
 'r-maryowapaneko-b':'r-maryowapaneko-main','r-maryowapaneko-main':'orenoque-main--aval','r-ochio-main':'mississippi-main','r-ouachita-main':'mississippi-main',
 'r-panuco-c':'r-tamesi-main--surface','r-panuco-main':'r-panuco-main--surface','r-sablomuere-b':'mississippi-main','r-sablomuere-c':'mississippi-main','r-sablomuere-main':'mississippi-main',
 'r-serapique-main':'r-colorado-main','r-tamesi-main':'r-tamesi-main--surface','r-yayrepo-b':'boccades-r-main',
 'rio-auyamas-main':'rio-cesar-pompatao-main','rio-cesar-pompatao-b':'rio-cesar-pompatao-main','rio-cesar-pompatao-main':'rio-grande-de-la-madalena-main',
 'rio-de-carare-b':'rio-de-carare-main','rio-de-carare-main':'rio-grande-de-la-madalena-main','rio-grande-de-la-madalena-c':'rio-grande-de-la-madalena-main',
 'rio-grande-de-la-madalena-d':'rio-grande-de-la-madalena-main','rio-grande-de-la-madalena-e':'rio-grande-de-la-madalena-d','rio-grande-de-la-madalena-main':'rio-grande-de-la-madalena-main--surface',
 'rio-grande-de-santa-martha-b':'rio-grande-de-santa-martha-main','rio-grande-de-santa-martha-main':'rio-grande-de-la-madalena-main','rio-san-jorge-main':'rio-grande-de-la-madalena-main',
 'rio-zuata-main':'orenoque-main--aval','sebarrima-main':'orenoque-main--surface','suriname-main':'suriname-main--surface','varacoyari-river-main':'varacoyari-river-main--surface',
 'varacoyari-river-main--aval':'orenoque-main--aval','wando-r-main':'charleston-harbor--surface'}
special={
 'barania-r-main':'Amont intérieur puis sortie à l’ouest du cadre Jaillot ; dessin utilisateur conservé.',
 'folly-r-main':'Départ dans Charleston Harbor, débouché côtier au sud-ouest : bras sortant.',
 'rat-island-creek-main':'Départ sur Folly River, extrémité aval côtière au sud-est.',
 'rio-grande-de-la-madalena-b':'Départ sur le principal, débouché côtier distinct au nord-est : bras sortant.',
 'r-sablomuere-b':'Départ sur Sablomuere principal puis arrivée sur Mississippi : branche de liaison aval.',
 'r-sablomuere-c':'Départ sur Sablomuere B puis arrivée sur Mississippi : branche de liaison aval.',
 'r-panuco-c':'Départ sur Pánuco principal et arrivée dans la surface terminale Tamesí.',
 'mississippi-b':'Branche quittant le principal au nord et le retrouvant plus au sud, dans le sens aval du principal.',
 'capuri-river-main':'Liaison dessinée du Bariquicometo vers la portion aval de l’Orénoque.',
 'orenoque-main--aval':'Départ du lac de Caslipa et arrivée dans la surface terminale Orénoque.',
 'varacoyari-river-main--aval':'Départ de la surface Varacoyari et arrivée dans Orénoque aval.',
 'r-yayrepo-b':'Branche orientée vers l’est entre Yayrepo principal et Boccades, cohérente avec les bras sortants du delta.'}
direction_rows=[]
for k,e in mp.items():
 if not e.get('data-course-id') or e.get('data-navigation-geometry')=='surface' or 'non-revalide' not in e.get('data-direction',''):continue
 original_direction[k]=e.get('data-direction')
 if k in pending:
  direction_rows.append({'svgId':k,'decision':'attente_arbitrage','inverse':False,'justification':'Deux extrémités raccordées à des domaines aval ; le sens ne découle pas de la seule géométrie.'});continue
 a=current(k)
 if k in reversed_ids:a['d']=parse_path(a['d']).reversed().d()
 evidence=special.get(k) or ('Extrémité aval raccordée au dessin '+targets[k]+'.' if k in targets else 'Tête intérieure et extrémité côtière lisibles sur le dessin Jaillot validé ; aucune déduction des cellules héritées.')
 if k in reversed_ids:evidence='Inversion : la confluence ou l’exutoire était au début du chemin. '+evidence
 a.update({'data-direction':'amont-aval','data-direction-review':'verifie-geometrie','data-direction-reviewed':'2026-12-17','data-direction-evidence':evidence})
 direction_rows.append({'svgId':k,'decision':'sens_inverse' if k in reversed_ids else 'sens_conserve','inverse':k in reversed_ids,'justification':evidence})
assert len(direction_rows)==88 and len([d for d in direction_rows if d['decision']=='attente_arbitrage'])==3
for k,e in mp.items():
 if e.get('data-navigation-geometry')=='surface' and e.get('data-direction'):
  current(k).pop('data-direction',None)
groups=defaultdict(list)
for k,e in mp.items():
 if e.get('data-course-id') and e.tag.endswith(('}path','}polygon')):groups[e.get('data-course-id')].append(k)
curves={k:parse_path(changes.get(k,attrs(e)).get('d')) for k,e in mp.items() if e.get('data-course-id') and e.get('d') and e.get('data-navigation-geometry')!='surface'}
surfaces={k:poly(e).intersection(mask) for k,e in mp.items() if e.get('data-navigation-geometry')=='surface'}
def nearest_on_curve(c,z):
 best=None
 for i,seg in enumerate(c):
  coeff=np.asarray(seg.poly().c,dtype=complex);coeff[-1]-=z
  deriv=np.polyadd(np.polymul(np.polyder(coeff.real),coeff.real),np.polymul(np.polyder(coeff.imag),coeff.imag))
  roots=np.roots(np.trim_zeros(deriv,'f')) if np.any(deriv) else []
  ts=[0.,1.]+[float(v.real) for v in roots if abs(v.imag)<1e-7 and 0<v.real<1]
  ts.append(float(minimize_scalar(lambda t:abs(seg.point(t)-z)**2,bounds=(0,1),method='bounded').x))
  for t in ts:
   p=seg.point(t);item=(abs(p-z),i,t,p)
   if best is None or item[0]<best[0]:best=item
 return best
junctions=[]
selected=[x for x in audit['connexions'] if x.get('diagnostic')=='proximite_a_verifier'];assert len(selected)==25
for rel in selected:
 source=rel['fromCourseIdNormalise'];target=rel['toCourseIdNormalise'];options=[]
 for sk in groups[source]:
  if sk not in curves:continue
  for endpoint,z in [('start',curves[sk].start),('end',curves[sk].end)]:
   for tk in groups[target]:
    if tk in surfaces:
     p=nearest_points(Point(z.real,z.imag),surfaces[tk])[1];tz=complex(p.x,p.y);options.append((abs(z-tz),sk,endpoint,tk,tz,None,None,z))
    elif tk in curves:
     distance,i,t,tz=nearest_on_curve(curves[tk],z);options.append((distance,sk,endpoint,tk,tz,i,t,z))
 distance,sk,endpoint,tk,tz,i,t,z=min(options,key=lambda item:item[0]);assert distance<=0.5,(source,target,distance)
 a=current(sk);prefix='data-'+endpoint+'-connection-'
 assert endpoint=='end',(source,target,'La direction revue doit déboucher sur cette cible')
 a.update({prefix+'course':target,prefix+'object':tk,prefix+'point':f'{tz.real:.9f},{tz.imag:.9f}',prefix+'gap-px':f'{distance:.9f}',prefix+'tolerance-px':'0.5',prefix+'status':'declaree-verifiee',prefix+'reviewed':'2026-12-17',prefix+'method':'projection-controlee'})
 if i is not None:a.update({prefix+'target-segment':str(i),prefix+'target-t':f'{t:.12f}'})
 junctions.append({'sourceCourseId':source,'sourceSvgId':sk,'sourceExtremite':endpoint,'sourcePoint':[z.real,z.imag],'targetCourseId':target,'targetSvgId':tk,'targetPoint':[tz.real,tz.imag],'ecartExactPx':distance,'projectionSegment':i,'projectionT':t,'decision':'connexion_declaree_sans_modification_des_formes','toleranceLocaleMaxPx':0.5})
for k,a in changes.items():
 typ=mp[k].tag.split('}')[-1];tag='<'+typ+' '+' '.join(key+'='+quoteattr(value) for key,value in a.items())+'/>'
 text,n=re.subn(r'<'+typ+r'\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>',lambda _:tag,text);assert n==1,k
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.get('id')}
for k,e in mp.items():
 if k not in changes:assert ap[k].attrib==e.attrib
 if e.get('data-course-id'):
  if k in reversed_ids:assert parse_path(ap[k].get('d')).d()==parse_path(e.get('d')).reversed().d()
  else:assert ap[k].get('d')==e.get('d') and ap[k].get('points')==e.get('points')
for k,v in grid['bounds'].items():
 rings=parse_path(ap[k].get('d')).continuous_subpaths();expected=[v['zone']['exterior']]+v['zone'].get('holes',[])
 def normalize(pts):
  pts=[tuple(p) for p in pts]
  if pts[0]==pts[-1]:pts.pop()
  return pts
 assert [normalize([(s.start.real,s.start.imag) for s in ring]) for ring in rings]==[normalize(ring) for ring in expected]
assert [e.attrib for e in after.iter() if e.tag.endswith('}image')]==[e.attrib for e in r.iter() if e.tag.endswith('}image')]
for p,h in protected.items():assert hashlib.sha256(p.read_bytes()).hexdigest()==h
assert list(ap['reseau-fluvial'])==sorted(list(ap['reseau-fluvial']),key=lambda e:e.get('id'))
f.write_text(text,encoding='utf-8',newline='\n')
report={'date':'2026-12-17','mask':mask_records,'directions':direction_rows,'junctions':junctions,'sensEnAttente':sorted(pending),'reversedIds':sorted(reversed_ids),'protectedHashes':{str(p):h for p,h in protected.items()},'courseShapesUnchanged':True,'backgroundUnchanged':True,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'oceanDataUnchanged':True,'navigationOperational':False}
(out/'passe-technique-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
for filename,rows in [('revue-sens-88.csv',direction_rows),('jonctions-declarees-25.csv',junctions)]:
 with (out/filename).open('w',encoding='utf-8',newline='') as file:
  writer=csv.DictWriter(file,fieldnames=list(rows[0]),delimiter=';',lineterminator='\n');writer.writeheader();writer.writerows(rows)
print('Masque synchronisé ; 25 raccords déclarés ; 85 sens vérifiés dont 4 inversés ; 3 arbitrages en attente.')
