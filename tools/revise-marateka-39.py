"""Coupe autorisée de Marateka et renommage identitaire, sans intégrer l'export courant."""
from pathlib import Path
from xml.sax.saxutils import quoteattr
import json,gzip,copy,re,hashlib,math,xml.etree.ElementTree as ET
from svgpathtools import parse_path,Path as SVGPath,Line
from shapely.geometry import Polygon,Point,LineString
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Revision-Marateka-39';out.mkdir(exist_ok=True)
proofpath=out/'revision-39.json';assert not proofpath.exists(),'Révision déjà appliquée.'
sha=lambda b:hashlib.sha256(b).hexdigest()
files={'svgSource':base/'pavillon-noir-reference-fluviale.svg','oceanSource':repo/'js/ocean-hex-grid.js',
 'familiesSource':repo/'tools/fluvial-research/familles-watercourse-id.json',
 'aliasesSource':repo/'tools/fluvial-research/correspondance-courseids-svg-ocean.json',
 'planSource':repo/'tools/fluvial-research/corrections-donnees-ocean.json',
 'exportSource':base/'ocean-hex-grid→Marateka.js','zonesSource':repo/'js/zones-data.js'}
source={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()}
protected={p.name:sha(p.read_bytes()) for p in base.glob('*.svg') if p!=files['svgSource']}
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
grid=load(source['oceanSource']);before=copy.deepcopy(grid)
root=ET.fromstring(source['svgSource']);mp={e.get('id'):e for e in root.iter() if e.get('id')}
c=grid['cells']['107_162'];rad=grid['radiusPx'];pts=[complex(c['x']+rad*math.cos(math.radians(30+i*60)),c['y']+rad*math.sin(math.radians(30+i*60))) for i in range(6)]
h=Polygon([(p.real,p.imag) for p in pts]);curve=parse_path(mp['marateka--axe'].get('d'))
exits=[]
for i,s in enumerate(curve):
 for a,b in zip(pts,pts[1:]+pts[:1]):
  for t,u in s.intersect(Line(a,b)):
   p=s.point(max(0,t-1e-5));q=s.point(min(1,t+1e-5))
   if h.covers(Point(p.real,p.imag)) and not h.covers(Point(q.real,q.imag)):exits.append((i,t))
assert len(exits)==1
i,t=exits[0];assert i==len(curve)-1
cut=curve[i].ilength(curve[i].length(0,t)-.25)
short=SVGPath(*list(curve)[:i],curve[i].cropped(0,cut))
assert all(a==b for a,b in zip(list(curve)[:i],list(short)[:i]))
assert h.contains(Point(short.end.real,short.end.imag))
def sampled(c):
 points=[]
 for s in c:
  n=max(2,math.ceil(s.length()/.02));points.extend((s.point(j/n).real,s.point(j/n).imag) for j in range(n))
 points.append((c.end.real,c.end.imag));return LineString(points)
c106=grid['cells']['106_162'];h106=Polygon([(c106['x']+rad*math.cos(math.radians(30+j*60)),c106['y']+rad*math.sin(math.radians(30+j*60))) for j in range(6)])
assert sampled(short).intersection(h106).length<1e-6
assert not grid['cells']['106_162'].get('fluvialCurrents')
updates={'marateka--axe':{'d':short.d(),'data-user-geometry-confirmed':'2026-12-18','data-mouth-cell':'107_162','data-mouth-review':'confirme-utilisateur-2026-12-18'},
 'marateka-d--axe':{'id':'copanama-b--axe','data-course-id':'copanama-b','data-watercourse-id':'copanama',
 'data-river-name':'Copanama','data-branch':'b','inkscape:label':'Copanama [B]',
 'data-user-identification-confirmed':'2026-12-18','data-direction-evidence':'De Copanama vers Marateka B ; ancien Marateka D renommé Copanama B sur instruction utilisateur.'}}
def patch(text,key,attrs):
 def replace(m):
  frag=m.group()
  for k,v in attrs.items():
   pat=r'(?<=\s)'+re.escape(k)+r'="[^"]*"'
   if re.search(pat,frag):frag=re.sub(pat,lambda _:k+'='+quoteattr(v),frag,count=1)
   else:frag=frag[:-2]+' '+k+'='+quoteattr(v)+'/>'
  return frag
 text,n=re.subn(r'<path\b[^>]*\sid="'+re.escape(key)+r'"[^>]*>',replace,text);assert n==1;return text
svg=source['svgSource']
for key,attrs in updates.items():svg=patch(svg,key,attrs)
m=re.search(r'<g\b[^>]*\sid="reseau-fluvial"[^>]*>',svg);start=m.end();end=svg.index('</g>',start)
body=svg[start:end];frags=re.findall(r'<(?:path|polygon)\b[^>]*/>',body)
assert len(frags)==235 and not re.sub(r'<(?:path|polygon)\b[^>]*/>','',body).strip()
frags.sort(key=lambda f:re.search(r'(?<=\s)id="([^"]+)"',f)[1]);svg=svg[:start]+'\n'+'\n'.join(frags)+'\n'+svg[end:]
nm={e.get('id'):e for e in ET.fromstring(svg).iter() if e.get('id')}
for key,e in mp.items():
 expected=dict(e.attrib);u=updates.get(key,{})
 for k,v in u.items():expected['{http://www.inkscape.org/namespaces/inkscape}label' if k=='inkscape:label' else k]=v
 assert nm[u.get('id',key)].attrib==expected,key
for layer in ['fond-jaillot','masque-navigable','connexions-a-declarer']:
 pat=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>'
 assert re.search(pat,svg,re.S)[0]==re.search(pat,source['svgSource'],re.S)[0]
def remap(o):
 if isinstance(o,dict):return {('copanama-b' if k=='marateka-d' else k):remap(v) for k,v in o.items()}
 if isinstance(o,list):return [remap(v) for v in o]
 if o=='marateka-d':return 'copanama-b'
 if o=='marateka-d--axe':return 'copanama-b--axe'
 return o
grid=remap(grid);entry=grid['fluvialCourses']['copanama-b'];entry.update({'watercourseId':'copanama','riverId':'Copanama','branch':'b'})
grid['fluvialIdentityMigration']['svgSha256']=sha(svg.encode())
families=json.loads(source['familiesSource']);families['courseFamilies'].pop('marateka-d');families['courseFamilies']['copanama-b']='copanama';families['courseFamilies']=dict(sorted(families['courseFamilies'].items()))
aliases=json.loads(source['aliasesSource'])
for k,v in list(aliases.items()):
 if isinstance(v,dict) and k in ['aliases','renommagesObjetsSVG']:aliases[k]={a:remap(b) for a,b in v.items()}
 else:aliases[k]=remap(v)
aliases['aliases']['marateka-d']='copanama-b'
plan=remap(json.loads(source['planSource']));plan['embouchuresValidees']['marateka']=['107_162']
plan['correctionsNomenclature']['copanama-b']='Ancien Marateka D : Copanama → Copanama B → Marateka B ; relations OCEAN héritées à corriger.'
texts={'svgSource':svg,'oceanSource':source['oceanSource'][:source['oceanSource'].index('{')]+json.dumps(grid,ensure_ascii=False,separators=(',',':'))+source['oceanSource'][source['oceanSource'].rfind('}')+1:],
 'familiesSource':json.dumps(families,ensure_ascii=False,indent=2)+'\n','aliasesSource':json.dumps(aliases,ensure_ascii=False,indent=2)+'\n','planSource':json.dumps(plan,ensure_ascii=False,indent=2)+'\n'}
assert grid['cells']==remap(before['cells']) and grid['fluvialConnections']==remap(before['fluvialConnections'])
with gzip.open(out/'avant-revision.json.gz','wt',encoding='utf-8') as f:json.dump(source,f,ensure_ascii=False)
proof={'date':'2026-12-18','svgUpdates':updates,'fichiersAvantSha256':{k:sha(p.read_bytes()) for k,p in files.items()},
 'sourcesSVGProtegees':protected,'longueurRetireePx':curve.length()-short.length(),'segmentCoupe':i,'parametreSortie':t,'parametreCoupe':cut,
 'margeLongitudinalePx':.25,'pointTerminalApres':[short.end.real,short.end.imag],'dAvant':curve.d(),'dApres':short.d(),
 'renommage':{'avant':'marateka-d','apres':'copanama-b','famille':'copanama'},'exportCourantsNonIntegre':True,'cours':214,'familles':168,'courants':1611}
for k,s in texts.items():files[k].write_text(s,encoding='utf-8',newline='\n')
for k in ['zonesSource','exportSource']:assert sha(files[k].read_bytes())==proof['fichiersAvantSha256'][k]
assert all(sha((base/n).read_bytes())==v for n,v in protected.items())
proof['fichiersApresSha256']={k:sha(p.read_bytes()) for k,p in files.items()}
proofpath.write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'longueurRetireePx':proof['longueurRetireePx'],'terminal':'107_162','renommage':'copanama-b','courantsExportNonIntegres':True}))
