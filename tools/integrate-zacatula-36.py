"""Intégration ciblée des géométries utilisateur et identités, sans courants inventés."""
from pathlib import Path
from xml.sax.saxutils import quoteattr
import json, gzip, hashlib, re, subprocess, math, copy
import xml.etree.ElementTree as ET
from svgpathtools import parse_path
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union, nearest_points
from shapely import make_valid
from scipy.optimize import minimize_scalar

repo = Path(__file__).resolve().parents[1]
base = repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out = base/'Audit-OCEAN/Revision-Zacatula-36'
out.mkdir(exist_ok=True)
proofpath = out/'revision-36.json'
assert not proofpath.exists(), 'Révision déjà intégrée.'
sha = lambda b: hashlib.sha256(b).hexdigest()
files = {'svgSource': base/'pavillon-noir-reference-fluviale.svg',
         'correctionsSource': base/'pavillon-noir-reference-fluviale-corrections.svg',
         'oceanSource': repo/'js/ocean-hex-grid.js', 'zonesSource': repo/'js/zones-data.js',
         'familiesSource': repo/'tools/fluvial-research/familles-watercourse-id.json',
         'aliasesSource': repo/'tools/fluvial-research/correspondance-courseids-svg-ocean.json'}
source = {k:p.read_text(encoding='utf-8') for k,p in files.items()}
protected = {p.name:sha(p.read_bytes()) for p in base.glob('*.svg') if p!=files['svgSource']}
loadjs = lambda s: json.loads(s[s.index('{'):s.rfind('}')+1])
grid = loadjs(source['oceanSource']); before = copy.deepcopy(grid)
js = "const fs=require('fs'),vm=require('vm');let c={};vm.createContext(c);vm.runInContext(fs.readFileSync('js/zones-data.js','utf8')+';this.b=ZONES_OCEAN_BOUNDS',c);process.stdout.write(JSON.stringify(c.b));"
bounds = json.loads(subprocess.check_output(['node','-e',js],cwd=repo,encoding='utf-8'))
oldbounds = json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))['bounds']
mask = unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in bounds.values()])
assert mask.is_valid
oldmask = unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in oldbounds.values()])
delta = mask.symmetric_difference(oldmask)
assert not delta.is_empty
print('Retouche utilisateur du masque, emprise réelle :',delta.bounds)
root = ET.fromstring(source['svgSource']); user = ET.fromstring(source['correctionsSource'])
mp = {e.get('id'):e for e in root.iter() if e.get('id')}
um = {e.get('id'):e for e in user.iter() if e.get('id')}
parents = {c:p for p in user.iter() for c in p}
mapping = {'atoyac--axe':'atoyac--axe_2_', 'balsas--axe':'balsas--axe_2_',
           'balsas-a--axe':'balsas-b--axe', 'zacatula--axe':'zacatula--axe'}
updates = {}
for old,new in mapping.items():
    e=um[new]; a=e
    while a is not None:
        assert not a.get('transform'), a.attrib
        a=parents.get(a)
    updates[old]={'d':e.get('d'),'data-user-revision-source':new,'data-user-geometry-confirmed':'2026-12-18'}
updates['balsas-a--axe'].update({'id':'balsas-b--axe','data-course-id':'balsas-b','data-branch':'b'})
# Le label Illustrator ancien est corrigé sans perdre les autres métadonnées.
updates['balsas-a--axe']['inkscape:label']='Rio Balsas [B]'
harbor = ET.Element('{http://www.w3.org/2000/svg}path',{
    'id':'zacatula-harbor--surface','d':um['zacatula-harbor--surface'].get('d'),
    'data-course-id':'zacatula-harbor','data-watercourse-id':'zacatula-harbor',
    'data-river-name':'Baie de Zacatula','data-feature-name':'Baie de Zacatula',
    'data-navigation-geometry':'surface','data-feature-type':'surface-fluviale',
    'data-branch':'main','data-status':'identifie','data-identification-status':'valide-utilisateur',
    'data-user-identification-confirmed':'2026-12-18','data-user-geometry-confirmed':'2026-12-18',
    'data-user-revision-source':'zacatula-harbor--surface','data-zone-editor-status':'cellules-a-reconcilier',
    'fill':'#7a39a4','fill-opacity':'0.18','stroke':'#168046','stroke-width':'2.5'})
def polygon(curve):
    pts=[]
    for seg in curve:
        n=max(2,math.ceil(seg.length()/.02))
        pts.extend((seg.point(i/n).real,seg.point(i/n).imag) for i in range(n))
    pts.append((curve.end.real,curve.end.imag))
    return Polygon(pts)
surface=polygon(parse_path(harbor.get('d')))
assert surface.is_valid
effective=surface.intersection(mask)
assert effective.area>0
declarations=[]
for old,target in [('balsas--axe','zacatula-harbor--surface'),('balsas-a--axe','zacatula-harbor--surface'),('atoyac--axe','zacatula-harbor--surface'),('zacatula--axe','atoyac--axe')]:
    c=parse_path(updates[old]['d']); p=c.end
    segment=t=None
    if target.endswith('--surface'):
        dest=nearest_points(Point(p.real,p.imag),effective)[1]; q=complex(dest.x,dest.y)
        method='projection-interface-surface-masque'
    else:
        curve=parse_path(updates[target]['d']); best=None
        for i,s in enumerate(curve):
            sol=minimize_scalar(lambda t:abs(s.point(t)-p)**2,bounds=(0,1),method='bounded',options={'xatol':1e-14})
            for v in [0.,1.,float(sol.x)]:
                candidate=(abs(s.point(v)-p),i,v,s.point(v))
                if best is None or candidate[0]<best[0]: best=candidate
        _,segment,t,q=best; method='projection-courbe-exacte'
    gap=abs(q-p); assert gap<.5,(old,gap)
    prefix='data-end-connection-'
    attrs={prefix+'course':target.split('--')[0],prefix+'object':target,
           prefix+'point':f'{q.real:.9f},{q.imag:.9f}',prefix+'gap-px':f'{gap:.9f}',
           prefix+'tolerance-px':'0.5',prefix+'status':'declaree-verifiee',
           prefix+'reviewed':'2026-12-18',prefix+'method':method}
    if segment is not None: attrs.update({prefix+'target-segment':str(segment),prefix+'target-t':f'{t:.15f}'})
    updates[old].update(attrs)
    declarations.append({'sourceSvgId':updates[old].get('id',old),'targetSvgId':target,'gapPx':gap})
def patch(text,svgid,attrs):
    def replace(m):
        frag=m.group()
        for k,v in attrs.items():
            pattern=r'(?<=\s)'+re.escape(k)+r'="[^"]*"'
            if re.search(pattern,frag): frag=re.sub(pattern,lambda _:k+'='+quoteattr(v),frag,count=1)
            else: frag=frag[:-2]+' '+k+'='+quoteattr(v)+'/>'
        return frag
    text,n=re.subn(r'<path\b[^>]*\sid="'+re.escape(svgid)+r'"[^>]*>',replace,text)
    assert n==1,svgid
    return text
svg=source['svgSource']
for old,attrs in updates.items(): svg=patch(svg,old,attrs)
def pathtext(z):
    return ' '.join(' '.join(('M' if i==0 else 'L')+str(p[0])+','+str(p[1]) for i,p in enumerate(r))+' Z' for r in [z['exterior']]+z.get('holes',[]))
for key,record in bounds.items():
    if record!=oldbounds[key]: svg=patch(svg,key,{'d':pathtext(record['zone'])})
# Ajouter et trier seulement les fragments réseau ; fond et masque non réécrits.
start=svg.index('>',svg.index('<g id="reseau-fluvial"'))+1 if '<g id="reseau-fluvial"' in svg else None
if start is None:
    m=re.search(r'<g\b[^>]*\sid="reseau-fluvial"[^>]*>',svg); assert m; start=m.end()
end=svg.index('</g>',start)
body=svg[start:end]
frags=re.findall(r'<(?:path|polygon)\b[^>]*/>',body)
assert len(frags)==234 and not re.sub(r'<(?:path|polygon)\b[^>]*/>','',body).strip()
frags.append('<path '+' '.join(k+'='+quoteattr(v) for k,v in harbor.attrib.items())+'/>')
frags.sort(key=lambda f:re.search(r'(?<=\s)id="([^"]+)"',f)[1])
svg=svg[:start]+'\n'+'\n'.join(frags)+'\n'+svg[end:]
newroot=ET.fromstring(svg); nm={e.get('id'):e for e in newroot.iter() if e.get('id')}
assert len([e for e in newroot.iter() if e.get('data-course-id')])==235
for key,e in mp.items():
    expected=dict(e.attrib); attrs=updates.get(key,{})
    for k,v in attrs.items(): expected['{http://www.inkscape.org/namespaces/inkscape}label' if k=='inkscape:label' else k]=v
    if key in bounds and bounds[key]!=oldbounds[key]: expected['d']=pathtext(bounds[key]['zone'])
    assert nm[attrs.get('id',key)].attrib==expected,key
for layer in ['fond-jaillot','connexions-a-declarer']:
    pattern=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>'
    assert re.search(pattern,svg,re.S)[0]==re.search(pattern,source['svgSource'],re.S)[0]
families=json.loads(source['familiesSource']); families['courseFamilies']['balsas-b']=families['courseFamilies'].pop('balsas-a')
families['courseFamilies']['zacatula-harbor']='zacatula-harbor'
families['courseFamilies']=dict(sorted(families['courseFamilies'].items()))
def remap(obj):
    if isinstance(obj,dict): return {('balsas-b' if k=='balsas-a' else k):remap(v) for k,v in obj.items()}
    if isinstance(obj,list): return [remap(v) for v in obj]
    if obj=='balsas-a': return 'balsas-b'
    if obj=='balsas-a--axe': return 'balsas-b--axe'
    return obj
grid=remap(grid); grid['fluvialCourses']['balsas-b']['branch']='b'
grid['fluvialCourses']['zacatula-harbor']={'watercourseId':'zacatula-harbor','riverId':'Baie de Zacatula','branch':'main',
    'svgObjects':[{'id':'zacatula-harbor--surface','geometry':'surface','featureName':'Baie de Zacatula'}],
    'svgConnections':[],'modernNames':[],'legacyCourseIds':[],'cellReconciliation':'a-faire',
    'terminalPolicy':{'type':'unresolved','reason':'Interface surfacique Pacifique et axes ; cellules à réconcilier.'}}
for cid in ['balsas','balsas-b','atoyac','zacatula']:
    grid['fluvialCourses'][cid]['svgConnections']=[{'sourceSvgId':cid+'--axe','extremite':'end',
        'targetCourseId':nm[cid+'--axe'].get('data-end-connection-course'),
        'targetSvgId':nm[cid+'--axe'].get('data-end-connection-object'),'status':'declaree-verifiee'}]
    grid['fluvialCourses'][cid]['cellReconciliation']='a-faire'
grid['fluvialIdentityMigration']['svgSha256']=sha(svg.encode())
assert grid['cells']==before['cells'] # aucun courant de Balsas A existant à transférer
assert grid['fluvialMouths']==before['fluvialMouths'] and grid['fluvialConnections']==before['fluvialConnections']
aliases=json.loads(source['aliasesSource'])
# Préserver les clés historiques, ne changer que les destinations actives.
for field in ['aliases','svgIds']:
    if field in aliases: aliases[field]={k:remap(v) for k,v in aliases[field].items()}
# Autres tables de destinations et notes : clés actives renommées, provenance conservée.
for k,v in list(aliases.items()):
    if k not in ['aliases','svgIds']: aliases[k]=remap(v)
aliases.setdefault('aliases',{})['balsas-a']='balsas-b'
aliases['validationsBalsasZacatula']['balsas-b']='Rio Balsas, bras B validé (ancien bras A)'
ocean=source['oceanSource']; ocean=ocean[:ocean.index('{')]+json.dumps(grid,ensure_ascii=False,separators=(',',':'))+ocean[ocean.rfind('}')+1:]
texts={'svgSource':svg,'oceanSource':ocean,'familiesSource':json.dumps(families,ensure_ascii=False,indent=2)+'\n','aliasesSource':json.dumps(aliases,ensure_ascii=False,indent=2)+'\n'}
with gzip.open(out/'avant-revision.json.gz','wt',encoding='utf-8') as f: json.dump(source,f,ensure_ascii=False)
proof={'date':'2026-12-18','svgUpdates':updates,'declarationsAjoutees':declarations,
       'masqueDeltaBounds':list(delta.bounds),'masqueDeltaAire':delta.area,'masqueApres':bounds,
       'sourcesUtilisateurProtegees':protected,'fichiersAvantSha256':{k:sha(p.read_bytes()) for k,p in files.items()},
       'attributsSVGApres':{k:e.attrib for k,e in nm.items()},
       'objets':235,'cours':214,'familles':168,'courants':1607,'cellulesModifiees':[]}
for k,t in texts.items(): files[k].write_text(t,encoding='utf-8',newline='\n')
assert all(sha((base/n).read_bytes())==v for n,v in protected.items())
assert files['zonesSource'].read_text(encoding='utf-8')==source['zonesSource']
proof['fichiersApresSha256']={k:sha(p.read_bytes()) for k,p in files.items()}
proofpath.write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({k:proof[k] for k in ['objets','cours','familles','courants','declarationsAjoutees','masqueDeltaBounds']},ensure_ascii=False))
