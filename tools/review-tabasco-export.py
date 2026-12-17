"""Revue en lecture seule de l'export utilisateur, géométrie SVG et contrôle PNG."""
from pathlib import Path
from collections import Counter
import json, math, hashlib, xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont
from svgpathtools import parse_path
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
from shapely import make_valid

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
user_file=base/'ocean-hex-grid→Tabasco.js'
out=base/'Audit-OCEAN/Revue-export-Tabasco'
out.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
protected={p:sha(p) for p in [user_file,repo/'js/ocean-hex-grid.js',repo/'js/zones-data.js',base/'pavillon-noir-reference-fluviale.svg',base/'pavillon-noir-reference-fluviale-corrections.svg']}
def load(p):
    s=p.read_text(encoding='utf-8-sig')
    return json.loads(s[s.index('{'):s.rfind('}')+1])
before=load(repo/'js/ocean-hex-grid.js');grid=load(user_file)
diagnostic=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
root=ET.parse(base/'pavillon-noir-reference-fluviale.svg').getroot()
ids=['tabasco','tabasco-b','tabasco-c','usumacinta','usumacinta-b','usumacinta-c','san-pedro-y-san-pablo','candelaria','laguna-termina']
codes=dict(zip(ids,['T','T-B','T-C','U','U-B','U-C','SP','CA','LT']))
mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in diagnostic['bounds'].values()])
hexes={k:Polygon([(c['x']+grid['radiusPx']*math.cos(math.radians(30+i*60)),c['y']+grid['radiusPx']*math.sin(math.radians(30+i*60))) for i in range(6)]) for k,c in grid['cells'].items()}
curves={};geom={}
for e in root.iter():
    cid=e.get('data-course-id')
    if cid not in ids:continue
    curve=parse_path(e.get('d'));curves[cid]=curve;points=[]
    for seg in curve:
        n=max(2,math.ceil(seg.length()/.1))
        points.extend((seg.point(i/n).real,seg.point(i/n).imag) for i in range(n))
    points.append((curve.end.real,curve.end.imag))
    geom[cid]=make_valid(Polygon(points)).intersection(mask) if cid=='laguna-termina' else LineString(points)
changes=[{'cellule':k,'avant':before['cells'].get(k),'apres':grid['cells'].get(k)} for k in sorted(set(before['cells'])|set(grid['cells']),key=lambda k:tuple(map(int,k.split('_')))) if before['cells'].get(k)!=grid['cells'].get(k)]
coverage={}
for cid,g in geom.items():
    assigned={k for k,c in grid['cells'].items() if any(v['courseId']==cid for v in c.get('fluvialCurrents',[]))}
    hits={k for k,h in hexes.items() if (g.intersection(h).area if cid=='laguna-termina' else g.intersection(h).length)>1e-6}
    coverage[cid]={'attribuees':sorted(assigned),'sansCourantDuCours':sorted(hits-assigned),
        'horsTrace':[{'cellule':k,'distancePx':round(g.distance(hexes[k]),6)} for k in sorted(assigned-hits)]}
    if cid=='laguna-termina':coverage[cid]['airesManquantesPx2']={k:round(g.intersection(hexes[k]).area,3) for k in sorted(hits-assigned)}
flow=[]
for cid,curve in curves.items():
    if cid=='laguna-termina':continue
    for key in coverage[cid]['attribuees']:
        h=hexes[key];sx=sy=weight=0
        for seg in curve:
            n=max(2,math.ceil(seg.length()/.25))
            for i in range(n):
                a,b=seg.point(i/n),seg.point((i+1)/n);z=(a+b)/2
                if h.covers(Point(z.real,z.imag)):sx+=b.real-a.real;sy+=b.imag-a.imag;weight+=abs(b-a)
        if weight and math.hypot(sx,sy)>1e-6:
            direction=math.degrees(math.atan2(sy,sx))%360
            current=next(c for c in grid['cells'][key]['fluvialCurrents'] if c['courseId']==cid)
            delta=abs((current['dirToDeg']-direction+180)%360-180)
            flow.append({'courseId':cid,'cellule':key,'directionCourant':current['dirToDeg'],'directionAxialeMoyenneIndicative':round(direction,2),'ecartDeg':round(delta,2)})
invalid=[]
for key,cell in grid['cells'].items():
    currents=cell.get('fluvialCurrents',[]);course_ids=[c.get('courseId') for c in currents]
    if len(course_ids)!=len(set(course_ids)):invalid.append({'cellule':key,'type':'doublon-courseId'})
    for current in currents:
        if current.get('courseId') not in grid['fluvialCourses']:invalid.append({'cellule':key,'type':'courseId-absent-registre'})
for connection in grid['fluvialConnections']:
    for side in ['from','to']:
        if connection[side+'CourseId'] not in grid['fluvialCourses']:invalid.append({'connexion':connection,'type':'reference-absente'})
report={'date':'2026-12-17','source':user_file.name,'sourceSha256':sha(user_file),'integrationEffectuee':False,
    'cellulesModifiees':changes,'couverture':coverage,'directionsIndicatives':flow,'referencesInvalides':invalid,
    'courantsTransitoiresRestants':sum(c.get('courseId')=='tabasco-r-main' for cell in grid['cells'].values() for c in cell.get('fluvialCurrents',[])),
    'registreTransitoireSupprime':'tabasco-r-main' not in grid['fluvialCourses'],
    'connexionsAjoutees':[c for c in grid['fluvialConnections'] if c not in before['fluvialConnections']],
    'connexionsRetirees':[c for c in before['fluvialConnections'] if c not in grid['fluvialConnections']],
    'candelariaContactSurfaceReel':geom['laguna-termina'].covers(Point(curves['candelaria'].end.real,curves['candelaria'].end.imag)),
    'metadataMigrationEncoreObsolete':grid.get('fluvialIdentityMigration',{}).get('pendingCourseIds')}
connection_checks=[]
for connection in report['connexionsAjoutees']:
    source,target=connection['fromCourseId'],connection['toCourseId']
    point=curves[source].end if connection['type']=='junction' else curves[target].start
    g=geom[target] if connection['type']=='junction' else geom[source]
    location=Point(point.real,point.imag)
    result={'connexion':connection,'distanceContactPx':round(g.distance(location),6),
        'pointDansCellulesDeclarees':all(hexes[connection[k]].covers(location) for k in ['fromCellKey','toCellKey'])}
    assert result['distanceContactPx']<=.5 and result['pointDansCellulesDeclarees'],result
    connection_checks.append(result)
report['verificationGeometriqueConnexions']=connection_checks
assert set(before)==set(grid)
assert all(before[k]==grid[k] for k in before if k not in ['cells','fluvialCourses','fluvialConnections'])
for row in changes:
    assert {k:v for k,v in row['avant'].items() if k!='fluvialCurrents'}=={k:v for k,v in row['apres'].items() if k!='fluvialCurrents'}
(out/'revue-export.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')

# Contrôle visuel : l'export relu directement, sans remplacer la grille du site.
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16)
title=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',23)
box=(1605,2800,2185,3150);x0,y0,x1,y1=box;scale=3
xy=lambda x,y:((x-x0)*scale,(y-y0)*scale)
im=Image.open(repo/'medias/cartes/jaillot-1708.jpg').convert('RGB').crop(box).resize((1740,1050),Image.Resampling.LANCZOS).convert('RGBA')
overlay=Image.new('RGBA',im.size,(0,0,0,0));draw=ImageDraw.Draw(overlay)
areas=[geom['laguna-termina']] if geom['laguna-termina'].geom_type=='Polygon' else list(geom['laguna-termina'].geoms)
for area in areas:
    if area.geom_type!='Polygon':continue
    draw.polygon([xy(x,y) for x,y in area.exterior.coords],fill=(140,70,180,38),outline=(120,50,160,230),width=3)
    for hole in area.interiors:draw.polygon([xy(x,y) for x,y in hole.coords],fill=(0,0,0,0))
changed={c['cellule'] for c in changes}
special={'70_37','71_36','69_38','66_41','66_42','67_42'}
for key,cell in grid['cells'].items():
    if not (x0-20<cell['x']<x1+20 and y0-20<cell['y']<y1+20):continue
    points=[xy(x,y) for x,y in hexes[key].exterior.coords]
    color=(167,118,35,255) if key in special else (30,130,80,240) if key in changed else (95,100,100,130)
    if key in changed:draw.polygon(points,fill=(60,200,130,30))
    draw.line(points,fill=color,width=3 if key in changed or key in special else 1)
im=Image.alpha_composite(im,overlay).convert('RGB');draw=ImageDraw.Draw(im)
for cid,curve in curves.items():
    if cid=='laguna-termina':continue
    for seg in curve:
        n=max(2,math.ceil(seg.length()/.4));draw.line([xy(seg.point(i/n).real,seg.point(i/n).imag) for i in range(n+1)],fill='#168046',width=4)
    for p in [curve.start,curve.end]:
        x,y=xy(p.real,p.imag);draw.ellipse((x-5,y-5,x+5,y+5),fill='#168046',outline='white',width=2)
for key,cell in grid['cells'].items():
    x,y=xy(cell['x'],cell['y']);currents=[c for c in cell.get('fluvialCurrents',[]) if c['courseId'] in ids]
    if not (0<x<im.width and 0<y<im.height) or not(currents or key in special):continue
    label=key+' '+('/'.join(codes[c['courseId']] for c in currents) or '—')
    draw.text((max(2,min(im.width-155,x-50)),y-29),label,font=small,fill='#6e4b17' if key in special else '#26392f',stroke_width=2,stroke_fill='white')
    for index,current in enumerate(currents):
        a=math.radians(current['dirToDeg']);ux,uy=math.cos(a),math.sin(a);cx=x+(index-(len(currents)-1)/2)*21
        tip=(cx+18*ux,y+18*uy);color='#7951ab' if current['courseId']=='laguna-termina' else '#245ea5'
        draw.line([(cx-11*ux,y-11*uy),tip],fill=color,width=3)
        draw.polygon([tip,(tip[0]-8*ux+4*uy,tip[1]-8*uy-4*ux),(tip[0]-8*ux-4*uy,tip[1]-8*uy+4*ux)],fill=color)
sheet=Image.new('RGB',(2380,1220),'#faf8f2');sd=ImageDraw.Draw(sheet)
sd.text((15,12),'Revue de l’export utilisateur — Tabasco, Usumacinta, Laguna Termina et Candelaria',font=title,fill='#222222')
sd.text((15,48),'Axes verts identifiés | Surface violette : Laguna ∩ masque | Contours verts : cellules modifiées | Ocre : points à vérifier',font=font,fill='#333333')
sd.text((15,76),'Flèches : courants de l’export (bleu = axes, violet = Laguna). Export contrôlé sans intégration.',font=font,fill='#333333')
sheet.paste(im,(10,110));x=1775;y=122
notes=[('Bilan','12 cellules modifiées ; aucun courseId invalide.','Les 7 transitoires ont été répartis.'),
    ('Omission : Tabasco C','Aucun courant en 70_37 et 71_36.','Jonction C → Tabasco à déclarer en 70_37.'),
    ('Candelaria : cohérent','Courants en 68_42 puis 67_41.','Contact réel avec Laguna ; jonction correcte.'),
    ('Laguna : couverture à décider','Surface praticable aussi en 66_41,','66_42 et 67_42, sans courant LT propre.'),
    ('69_38 : écart très faible','Le tracé Tabasco reste à 0,234 px du bord.','Approximation à documenter, pas à redessiner.'),
    ('Directions à affiner éventuellement','U-B / 68_39 : 277,5°, axe moyen ≈230°.','T / 72_36 : 300°, axe moyen ≈343°.'),
    ('Connexions corrigées','Les six nouvelles relations suivent le SVG.','Aucune inversion axiale >90° détectée.'),
    ('Note technique','pendingCourseIds garde l’ancienne entrée.','Nettoyage à faire à l’intégration.'),
    ('Codes','T = Tabasco ; U = Usumacinta ; SP = San Pedro','CA = Candelaria ; LT = Laguna Termina.')]
for heading,a,b in notes:
    sd.text((x,y),heading,font=font,fill='#73501c' if heading.startswith(('Omission','Laguna','69_38')) else '#21583a')
    sd.text((x,y+25),a,font=small,fill='#333333');sd.text((x,y+47),b,font=small,fill='#333333');y+=108
sd.text((15,1180),'Les tangentes sont un diagnostic d’orientation, pas une source physique de vitesse ni une obligation d’alignement exact.',font=font,fill='#333333')
(base/'Controles').mkdir(exist_ok=True);sheet.save(base/'Controles/controle-lot-31.png')
lines=['# Revue de l’export utilisateur Tabasco','',
    'Export ocean-hex-grid→Tabasco.js examiné en lecture seule ; aucune intégration ni correction automatique de cet export. Comparaison au SVG principal et à la grille courante après lot 30.','',
    '## Bilan','',
    'Globalement cohérent : douze cellules modifiées, tous les sept transitoires réattribués, ancienne entrée de registre retirée, aucun doublon de courseId dans une cellule et aucune référence absente du registre. Deux courants ajoutés (Usumacinta C en 67_39, Candelaria en 67_41) : 1 596 au total. Les six nouvelles connexions correspondent aux contacts réels du SVG. La couverture des axes Tabasco B, Usumacinta principal/B/C, San Pedro y San Pablo et Candelaria est complète dans la grille.','',
    'Cellules effectivement modifiées : '+', '.join(c['cellule'] for c in changes)+'. 67_40 est identique à la grille actuellement intégrée.','',
    '## Omission claire : Tabasco C','',
    'tabasco-c ne possède toujours aucun courant, alors que son axe traverse 71_36 et 70_37. Les courants Tabasco/B de ces cellules sont correctement conservés ; ils ne remplacent pas un courant propre à C. Ajouter les deux courants avec leurs valeurs voulues, déclarer C → tabasco en 70_37, et passer sa terminalPolicy de unresolved à junction. Ces valeurs ne sont pas déduites automatiquement du SVG.','',
    '## Laguna Termina : couverture à décider','',
    'Le remplacement de Laguna par Candelaria en 68_42 est correct : aucune partie praticable de la surface Laguna n’y intersecte la cellule, tandis que Candelaria la traverse. En 67_41, les deux identités sont légitimes et le terminal de Candelaria est réellement dans la surface navigable. La direction de Laguna en 68_41 n’est pas évaluée d’après un axe : une surface n’a pas de tangente d’écoulement unique.','',
    'La surface effective (polygone ∩ masque) couvre aussi 66_41 (641,50 px², 30,2 % de l’hexagone), 66_42 (351,86 px², 16,6 %) et 67_42 (24,62 px², 1,2 %), sans courant laguna-termina propre. C’est une couverture de courant à décider, pas la preuve d’une erreur de navigation ou d’une obligation d’ajouter un courant dans chaque intersection. 66_42 et 67_42 restent côtières ; si un courant fluvial Laguna y est créé, adapter la nature en côtière + fluviale. Ne pas inventer sa vitesse ni modifier les courants marins.','',
    '## Approximations et directions','',
    '69_38 conserve Tabasco alors que l’axe passe à seulement 0,234 px hors de l’hexagone. Ce très faible écart peut être une convention locale acceptable, à documenter ; il ne justifie pas un redessin du SVG. San Pedro y San Pablo y possède bien son propre axe et son propre courant.','',
    'Aucune inversion franche (>90° par rapport à la direction axiale moyenne dans l’hexagone) détectée. Deux écarts plus marqués, hérités des anciens vecteurs : Usumacinta B en 68_39, courant 277,5° contre direction axiale moyenne d’environ 230,4° ; Tabasco en 72_36, 300° contre environ 343,1°. Ce sont des suggestions d’affinement, pas des corrections imposées : la géométrie ne fournit pas de mesure physique du courant.','',
    '## Métadonnée technique','',
    'fluvialIdentityMigration.pendingCourseIds mentionne encore tabasco-r-main, désormais supprimé du registre et des courants. Cette métadonnée de suivi devra être nettoyée à l’intégration ; ce n’est pas une erreur de saisie de vos cellules. Les anciennes indications mouthCellKey sur les cellules non modifiées restent historiques.','',
    '## Pièces de contrôle','',
    '- [PNG inspecté](../../Controles/controle-lot-31.png) : export utilisateur, axes, surface effective, grille et vecteurs.',
    '- [Différences exactes et mesures](revue-export.json).',
    '- SHA-256 de l’export : '+report['sourceSha256']+'.',
    '- Aucune intégration, aucune mutation du SVG, du fichier de corrections ou de la grille du site. La navigation surfacique reste à implémenter dans l’import et le routage.','']
(out/'REVUE-EXPORT-TABASCO.md').write_text('\n'.join(lines),encoding='utf-8',newline='\n')
assert all(sha(p)==value for p,value in protected.items())
assert not invalid
print(json.dumps({'modifiedCells':len(changes),'pendingCurrents':report['courantsTransitoiresRestants'],'invalidReferences':len(invalid),'missingTabascoC':coverage['tabasco-c']['sansCourantDuCours'],'reviewOnly':True}))
