"""Revue sectorielle en lecture seule : export Balsas, SVG et masque courants."""
from pathlib import Path
import json, math, hashlib, xml.etree.ElementTree as ET
from svgpathtools import parse_path
from shapely.geometry import Polygon, LineString, Point
from shapely import make_valid
from shapely.ops import unary_union
from render_balsas_proposal import render, CODES

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Revue-export-Balsas';out.mkdir(exist_ok=True)
userfile=base/'ocean-hex-grid→Balsas.js'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
protected={p:sha(p) for p in [userfile,base/'pavillon-noir-reference-fluviale.svg',
    base/'pavillon-noir-reference-fluviale-corrections.svg',repo/'js/ocean-hex-grid.js',repo/'js/zones-data.js']}
def load(p):
    s=p.read_text(encoding='utf-8-sig');return json.loads(s[s.index('{'):s.rfind('}')+1])
grid=load(userfile);before=load(repo/'js/ocean-hex-grid.js')
diagnostic=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in diagnostic['bounds'].values()])
hexes={k:Polygon([(c['x']+grid['radiusPx']*math.cos(math.radians(30+i*60)),c['y']+grid['radiusPx']*math.sin(math.radians(30+i*60))) for i in range(6)]) for k,c in grid['cells'].items()}
curves={};geom={};objects={}
for e in ET.parse(base/'pavillon-noir-reference-fluviale.svg').getroot().iter():
    cid=e.get('data-course-id')
    if cid not in CODES:continue
    p=parse_path(e.get('d'));curves[cid]=p;objects[cid]=e;pts=[]
    for s in p:
        n=max(2,math.ceil(s.length()/.05));pts.extend((s.point(i/n).real,s.point(i/n).imag) for i in range(n))
    pts.append((p.end.real,p.end.imag))
    geom[cid]=make_valid(Polygon(pts)).intersection(mask) if cid=='zacatula-harbor' else LineString(pts)
coverage={};directions=[];issues=[]
for cid,g in geom.items():
    surface=cid=='zacatula-harbor'
    assigned={k for k,c in grid['cells'].items() if any(v.get('courseId')==cid for v in c.get('fluvialCurrents',[]))}
    hits={k for k,h in hexes.items() if (g.intersection(h).area if surface else g.intersection(h).length)>1e-6}
    extra=[{'cellule':k,'distancePx':g.distance(hexes[k])} for k in sorted(assigned-hits)]
    coverage[cid]={'attribuees':sorted(assigned),'traversees':sorted(hits),'sansGeometrie':extra,'sansCourant':sorted(hits-assigned)}
    for r in extra:issues.append({'type':'affectation-sans-trace','courseId':cid,**r})
    if surface:
        coverage[cid]['airesPx2']={k:g.intersection(hexes[k]).area for k in sorted(hits)}
        continue
    for key in sorted(assigned&hits):
        sx=sy=weight=0
        for s in curves[cid]:
            n=max(2,math.ceil(s.length()/.1))
            for i in range(n):
                a,b=s.point(i/n),s.point((i+1)/n);z=(a+b)/2
                if hexes[key].covers(Point(z.real,z.imag)):sx+=b.real-a.real;sy+=b.imag-a.imag;weight+=abs(b-a)
        if weight and math.hypot(sx,sy)>1e-6:
            angle=math.degrees(math.atan2(sy,sx))%360;v=next(v for v in grid['cells'][key]['fluvialCurrents'] if v['courseId']==cid)
            directions.append({'courseId':cid,'cellule':key,'directionExport':v.get('dirToDeg'),
                'directionAxialeMoyenneIndicative':angle,'ecartDeg':abs((v['dirToDeg']-angle+180)%360-180),'longueurTracePx':weight})
changed=[{'cellule':k,'avant':before['cells'].get(k),'apres':grid['cells'].get(k)} for k in sorted(set(before['cells'])|set(grid['cells']),key=lambda k:tuple(map(int,k.split('_')))) if before['cells'].get(k)!=grid['cells'].get(k)]
for row in changed:
    c=row['apres'];types=c.get('naturesNav',[c.get('natureNav')])
    if c.get('fluvialCurrents') and 'fluviale' not in types:
        issues.append({'type':'nature-fluviale-absente','cellule':row['cellule'],
            'effet':'Nature non renseignée dans Zone Editor, hauturière par défaut dans la navigation.'})
invalid=[]
for key,c in grid['cells'].items():
    ids=[v.get('courseId') for v in c.get('fluvialCurrents',[])]
    if len(ids)!=len(set(ids)):invalid.append({'cellule':key,'type':'courseId-duplique'})
    if any(cid not in grid['fluvialCourses'] for cid in ids):invalid.append({'cellule':key,'type':'courseId-inconnu'})
contacts=[]
for cid,e in objects.items():
    target=e.get('data-end-connection-course')
    if not target:continue
    p=curves[cid].end;point=Point(p.real,p.imag)
    cells=[k for k,h in hexes.items() if h.covers(point)]
    found=[c for c in grid['fluvialConnections'] if c['type']=='junction' and c['fromCourseId']==cid and c['toCourseId']==target]
    checks=[{'connexion':c,'sourceDansCellule':hexes[c['fromCellKey']].covers(point),'contactDansCelluleCible':hexes[c['toCellKey']].distance(geom[target])<.5} for c in found]
    contacts.append({'source':cid,'cible':target,'cellulesTerminales':cells,'distancePx':geom[target].distance(point),'declarationsExport':checks})
    if not found:issues.append({'type':'connexion-manquante','courseId':cid,'cible':target,'cellule':','.join(cells)})
policies={cid:grid['fluvialCourses'][cid]['terminalPolicy'] for cid in CODES}
for cid,p in policies.items():
    if p.get('type')=='unresolved':issues.append({'type':'politique-terminale-non-resolue','courseId':cid})
mouths=[m for m in grid['fluvialMouths'] if m['courseId'] in CODES]
mouthchecks=[{'embouchure':m,'aireSurfacePx2':geom[m['courseId']].intersection(hexes[m['cellKey']]).area if m['courseId']=='zacatula-harbor' else None} for m in mouths]
anchors=[{'cellule':k,'courseId':v['courseId'],'mouthCellKey':v['mouthCellKey']} for k,c in grid['cells'].items() for v in c.get('fluvialCurrents',[]) if v.get('courseId') in CODES and 'mouthCellKey' in v]
outside=[r['cellule'] for r in changed if any(v.get('courseId') not in CODES for v in r['avant'].get('fluvialCurrents',[])+r['apres'].get('fluvialCurrents',[])) or not(320<r['apres']['x']<810 and 2260<r['apres']['y']<2780)]
registry={cid:{'avant':before['fluvialCourses'].get(cid),'apres':grid['fluvialCourses'].get(cid)} for cid in set(before['fluvialCourses'])|set(grid['fluvialCourses']) if before['fluvialCourses'].get(cid)!=grid['fluvialCourses'].get(cid)}
report={'source':userfile.name,'sourceSha256':sha(userfile),'integrationEffectuee':False,'cellulesModifiees':changed,
    'couverture':coverage,'directionsIndicatives':directions,'contacts':contacts,'politiquesTerminales':policies,
    'embouchures':mouthchecks,'ancragesHerites':anchors,'registreModifie':registry,'referencesInvalides':invalid,
    'differencesHorsSecteur':outside,'autresProprietesGlobalesModifiees':[k for k in set(before)|set(grid) if k not in ['cells','fluvialCourses','fluvialMouths','fluvialConnections'] and before.get(k)!=grid.get(k)],
    'courantsExport':sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values()),'pointsARevoir':issues,
    'connexionsAjoutees':[c for c in grid['fluvialConnections'] if c not in before['fluvialConnections']],
    'connexionsRetirees':[c for c in before['fluvialConnections'] if c not in grid['fluvialConnections']],
    'registresHorsSecteurModifies':[cid for cid in registry if cid not in CODES]}
report['directionsTerminalesAxiales']={cid:math.degrees(math.atan2(curve.derivative(1).imag,curve.derivative(1).real))%360 for cid,curve in curves.items() if cid!='zacatula-harbor'}
report['sourcesProtegeesSha256']={str(p.relative_to(repo.parent)):value for p,value in protected.items()}
(out/'revue-export.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
render(export_grid=grid,review_conflicts=[r['cellule'] for r in issues if r.get('cellule')])
assert all(sha(p)==value for p,value in protected.items()),'Une source a changé pendant la revue.'
print(json.dumps({'cellulesModifiees':len(changed),'courantsExport':report['courantsExport'],'pointsARevoir':issues,
    'contacts':contacts,'ancragesHerites':len(anchors),'ecartsDirectionSuperieurs45':[v for v in directions if v['ecartDeg']>45],
    'horsSecteur':outside,'referencesInvalides':invalid},ensure_ascii=False,indent=2))
