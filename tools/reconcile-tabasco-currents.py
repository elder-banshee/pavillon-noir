"""Répartit uniquement les courants dont l'hexagone croise un seul axe du secteur.

Aucune copie, suppression ou rotation de vecteur. Les contacts multiples restent
à arbitrer. Les anciens mouthCellKey ne participent jamais au choix d'identité.
"""
from pathlib import Path
from collections import Counter
import json, math, hashlib, gzip, sys, xml.etree.ElementTree as ET
from svgpathtools import parse_path
from shapely.geometry import Polygon, LineString

REPO=Path(__file__).resolve().parents[1]
BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
OUT=BASE/'Audit-OCEAN/Reconciliation-Tabasco'
OUT.mkdir(exist_ok=True)
PROOF=OUT/'repartition-20-courants.json'
COURSES=['tabasco','tabasco-b','tabasco-c','usumacinta','usumacinta-b','usumacinta-c','san-pedro-y-san-pablo']
sha=lambda b:hashlib.sha256(b).hexdigest()

def build_proposal():
    d=json.loads((BASE/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
    svg=BASE/'pavillon-noir-reference-fluviale.svg'
    root=ET.parse(svg).getroot()
    curves={};geometries={}
    for e in root.iter():
        cid=e.get('data-course-id')
        if cid not in COURSES:continue
        curve=parse_path(e.get('d'));curves[cid]=curve
        pts=[]
        for seg in curve:
            n=max(2,math.ceil(seg.length()/.1))
            pts.extend((seg.point(i/n).real,seg.point(i/n).imag) for i in range(n))
        pts.append((curve.end.real,curve.end.imag))
        geometries[cid]=LineString(pts)
    rows=[]
    for key,cell in d['cells'].items():
        for index,current in enumerate(cell.get('fluvialCurrents',[])):
            if current.get('courseId')!='tabasco-r-main':continue
            h=Polygon([(cell['x']+d['radius']*math.cos(math.radians(30+i*60)),cell['y']+d['radius']*math.sin(math.radians(30+i*60))) for i in range(6)])
            lengths={cid:round(g.intersection(h).length,5) for cid,g in geometries.items()}
            hits=[cid for cid,n in lengths.items() if n>1e-4]
            unique=hits[0] if len(hits)==1 else None
            # Ne jamais fusionner deux courants déjà présents dans la même cellule.
            if unique and any(c.get('courseId')==unique for c in cell['fluvialCurrents']):unique=None
            rows.append({'cellule':key,'indexCourant':index,'avant':current,'candidats':hits,
                'longueursDansHexagonePx':lengths,'destinationAutomatique':unique,
                'decision':'intersection-unique' if unique else 'arbitrage-doublon-existant' if len(hits)==1 else 'arbitrage-multiple' if hits else 'arbitrage-sans-intersection',
                'autresCourants':[c for i,c in enumerate(cell['fluvialCurrents']) if i!=index],
                'distancesHexagonePx':{cid:round(g.distance(h),5) for cid,g in geometries.items()}})
    assert len(rows)==20
    return {'date':'2026-12-17','appliquee':False,'methode':'Intersection géométrique de chaque hexagone avec les sept axes du secteur ; densification <=0,1 px. Aucun choix selon ancienne embouchure ou proximité seule.',
        'svgSha256':sha(svg.read_bytes()),'lignes':rows,
        'automatiques':sum(bool(r['destinationAutomatique']) for r in rows),
        'arbitrages':sum(not r['destinationAutomatique'] for r in rows)}

def apply(proof):
    file=REPO/'js/ocean-hex-grid.js';before=file.read_bytes();s=before.decode('utf-8')
    a,z=s.index('{'),s.rfind('}')+1;grid=json.loads(s[a:z])
    baseline=json.loads(json.dumps(grid))
    changes=[]
    for row in proof['lignes']:
        assert grid['cells'][row['cellule']]['fluvialCurrents'][row['indexCourant']]==row['avant']
        cid=row['destinationAutomatique']
        if not cid:continue
        grid['cells'][row['cellule']]['fluvialCurrents'][row['indexCourant']]['courseId']=cid
        changes.append({'cellule':row['cellule'],'indexCourant':row['indexCourant'],'avant':'tabasco-r-main','apres':cid})
    mouth_rules={'66_39':'tabasco','66_40':'usumacinta','66_41':'usumacinta-c'}
    mouths=[]
    for m in grid['fluvialMouths']:
        if m['courseId']=='tabasco-r-main':
            cid=mouth_rules[m['cellKey']]
            assert any(c['courseId']==cid for c in grid['cells'][m['cellKey']]['fluvialCurrents'])
            m['courseId']=cid;mouths.append(dict(m))
    for cid in mouth_rules.values():grid['fluvialCourses'][cid]['terminalPolicy']={'type':'sea','mouthMode':'single'}
    grid['fluvialCourses']['tabasco-r-main']['terminalPolicy']={'type':'unresolved','reason':'Sept courants composites restent à répartir ; leurs embouchures validées sont déjà attribuées aux identités canoniques.'}
    # L'entrée de migration persiste : les sept occurrences et ancrages ne sont pas forcés.
    for key,cell in baseline['cells'].items():
        expected=json.loads(json.dumps(cell))
        for change in changes:
            if change['cellule']==key:expected['fluvialCurrents'][change['indexCourant']]['courseId']=change['apres']
        assert expected==grid['cells'][key],key
    assert grid['fluvialConnections']==baseline['fluvialConnections']
    assert len(changes)==13
    assert sum(c.get('courseId')=='tabasco-r-main' for cell in grid['cells'].values() for c in cell.get('fluvialCurrents',[]))==7
    backup=OUT/'avant-repartition.json.gz';assert not backup.exists()
    with gzip.open(backup,'wt',encoding='utf-8') as f:json.dump(baseline,f,ensure_ascii=False)
    result=(s[:a]+json.dumps(grid,ensure_ascii=False,separators=(',',':'))+s[z:]).encode('utf-8')
    file.write_bytes(result)
    proof.update({'appliquee':True,'changements':changes,'embouchuresActualisees':mouths,
        'sha256OceanAvant':sha(before),'sha256OceanApres':sha(result),
        'vecteursVitessesDirectionsCellulesEtAutresCourantsInchanges':True,
        'connexionsHeriteesInchangees':True,
        'bilanDestinations':dict(Counter(c['apres'] for c in changes))})

if __name__=='__main__':
    if PROOF.exists():
        proof=json.loads(PROOF.read_text(encoding='utf-8'))
        if '--apply' in sys.argv:raise SystemExit('Répartition déjà préparée/appliquée : ne pas écraser le suivi.')
    else:
        proof=build_proposal()
        if '--apply' in sys.argv:apply(proof)
        PROOF.write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({k:proof[k] for k in ['appliquee','automatiques','arbitrages']},ensure_ascii=True))
