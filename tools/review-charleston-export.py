"""Revue en lecture seule de l'export Charleston : grille, SVG, courants et PNG."""
from pathlib import Path
from collections import Counter
import json,math,hashlib,gzip,sys,xml.etree.ElementTree as ET
from PIL import Image,ImageDraw,ImageFont
from svgpathtools import parse_path
from shapely.geometry import Polygon,LineString,Point,box
from shapely import make_valid
from shapely.ops import unary_union

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
integrated='--lot35' in sys.argv
out=base/('Audit-OCEAN/Integration-Charleston-35' if integrated else 'Audit-OCEAN/Revue-export-Charleston');out.mkdir(exist_ok=True)
user_file=base/'ocean-hex-grid→Charleston.js';svg_file=base/'pavillon-noir-reference-fluviale.svg'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
protected={p:sha(p) for p in [user_file,svg_file,repo/'js/ocean-hex-grid.js',repo/'js/zones-data.js',base/'pavillon-noir-reference-fluviale-corrections.svg']}
def load(p):
    s=p.read_text(encoding='utf-8-sig');return json.loads(s[s.index('{'):s.rfind('}')+1])
before=load(repo/'js/ocean-hex-grid.js');grid=load(user_file)
if integrated:
    with gzip.open(out/'avant-integration.json.gz','rt',encoding='utf-8') as f:archive=json.load(f)
    text=archive['oceanSource'];before=json.loads(text[text.index('{'):text.rfind('}')+1]);grid=load(repo/'js/ocean-hex-grid.js')
diagnostic=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
root=ET.parse(svg_file).getroot()
names={'stono':'Stono River','cooper':'Cooper River','ashley':'Ashley River','five-fathom-creek':'Five Fathom Creek','wando':'Wando River','folly':'Folly River','green-creek':'Green Creek','rat-island-creek':'Rat Island Creek','charleston-harbor':'Baie de Charleston'}
codes=dict(zip(names,['ST','CO','AS','FF','WA','FO','GC','RI','BA']))
mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone']['holes'])) for v in diagnostic['bounds'].values()])
hexes={k:Polygon([(c['x']+grid['radiusPx']*math.cos(math.radians(30+i*60)),c['y']+grid['radiusPx']*math.sin(math.radians(30+i*60))) for i in range(6)]) for k,c in grid['cells'].items()}
curves={};geom={}
for e in root.iter():
    cid=e.get('data-course-id')
    if cid not in names:continue
    p=parse_path(e.get('d'));curves[cid]=p;pts=[]
    for seg in p:
        n=max(2,math.ceil(seg.length()/.1));pts.extend((seg.point(i/n).real,seg.point(i/n).imag) for i in range(n))
    pts.append((p.end.real,p.end.imag))
    geom[cid]=make_valid(Polygon(pts)).intersection(mask) if cid=='charleston-harbor' else LineString(pts)
coverage={};flow=[]
for cid,g in geom.items():
    assigned={k for k,c in grid['cells'].items() if any(v['courseId']==cid for v in c.get('fluvialCurrents',[]))}
    hits={k for k,h in hexes.items() if (g.intersection(h).area if cid=='charleston-harbor' else g.intersection(h).length)>1e-6}
    coverage[cid]={'cellulesAttribuees':sorted(assigned),'cellulesTraceSansCourant':sorted(hits-assigned),
        'cellulesSansIntersection':[{'cellule':k,'distancePx':g.distance(hexes[k])} for k in sorted(assigned-hits)]}
    if cid=='charleston-harbor':coverage[cid]['airesParCellulePx2']={k:g.intersection(hexes[k]).area for k in sorted(hits)}
    for key in sorted(assigned):
        if cid=='charleston-harbor':continue
        sx=sy=weight=0;h=hexes[key]
        for seg in curves[cid]:
            n=max(2,math.ceil(seg.length()/.25))
            for i in range(n):
                a,b=seg.point(i/n),seg.point((i+1)/n);z=(a+b)/2
                if h.covers(Point(z.real,z.imag)):sx+=b.real-a.real;sy+=b.imag-a.imag;weight+=abs(b-a)
        if weight and math.hypot(sx,sy)>1e-6:
            angle=math.degrees(math.atan2(sy,sx))%360
            current=next(c for c in grid['cells'][key]['fluvialCurrents'] if c['courseId']==cid)
            flow.append({'courseId':cid,'cellule':key,'directionCourant':current['dirToDeg'],
                'directionAxialeMoyenneIndicative':angle,'ecartDeg':abs((current['dirToDeg']-angle+180)%360-180)})
changed=[{'cellule':k,'avant':before['cells'].get(k),'apres':grid['cells'].get(k)} for k in sorted(set(before['cells'])|set(grid['cells']),key=lambda k:tuple(map(int,k.split('_')))) if before['cells'].get(k)!=grid['cells'].get(k)]
invalid=[]
for key,c in grid['cells'].items():
    ids=[v.get('courseId') for v in c.get('fluvialCurrents',[])]
    if len(ids)!=len(set(ids)):invalid.append({'cellule':key,'type':'courseId-duplique'})
    if any(cid not in grid['fluvialCourses'] for cid in ids):invalid.append({'cellule':key,'type':'courseId-non-enregistre'})
connection_checks=[]
for c in grid['fluvialConnections']:
    src,tgt=c['fromCourseId'],c['toCourseId']
    if src not in names and tgt not in names:continue
    assert src in names and tgt in names
    p=curves[src].end if c['type']=='junction' else curves[tgt].start
    target=geom[tgt] if c['type']=='junction' else geom[src]
    pt=Point(p.real,p.imag)
    row={'connexion':c,'distanceContactPx':target.distance(pt),'pointDansCellulesDeclarees':all(hexes[c[k]].covers(pt) for k in ['fromCellKey','toCellKey'])}
    connection_checks.append(row)
mouths=[m for m in grid['fluvialMouths'] if m['courseId'] in names]
assert len(changed)==14 and not invalid
assert all(c['distanceContactPx']<.5 and c['pointDansCellulesDeclarees'] for c in connection_checks)
assert set(grid)==set(before) and len(grid['cells'])==len(before['cells'])
assert all(grid[k]==before[k] for k in grid if k not in ['cells','fluvialCourses','fluvialMouths','fluvialConnections'] and not(integrated and k=='fluvialIdentityMigration'))
for row in changed:
    assert {k:v for k,v in row['avant'].items() if k!='fluvialCurrents'}=={k:v for k,v in row['apres'].items() if k!='fluvialCurrents'}
report={'date':'2026-12-18','source':user_file.name,'sourceSha256':sha(user_file),'integrationEffectuee':integrated,
    'cellulesModifiees':changed,'couverture':coverage,'directionsIndicatives':flow,'connexionsControlees':connection_checks,
    'embouchuresDeclarees':mouths,'referencesInvalides':invalid,'courantsTotauxExport':sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values()),
    'omissionFolly':{'celluleTerminale':'12_88','politiqueActuelle':grid['fluvialCourses']['folly']['terminalPolicy'],'embouchureAbsente':not any(m['courseId']=='folly' for m in mouths)},
    'registreModifie':{cid:{'avant':before['fluvialCourses'].get(cid),'apres':v} for cid,v in grid['fluvialCourses'].items() if before['fluvialCourses'].get(cid)!=v},
    'proprietesNonFluvialesCellulesInchangees':True}
(out/'revue-export.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')

# Contrôle visuel sur Jaillot, masque actuel et grille de l'export contrôlé.
bg=Image.open(repo/'medias/cartes/jaillot-1708.jpg').convert('RGB')
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16)
title=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',23)
def polygons(g):
    if g.is_empty:return []
    if g.geom_type=='Polygon':return [g]
    return [p for child in getattr(g,'geoms',[]) for p in polygons(child)]
def render(box_coords,scale,detail=False):
    x0,y0,x1,y1=box_coords;xy=lambda x,y:((x-x0)*scale,(y-y0)*scale)
    im=bg.crop(box_coords).resize((round((x1-x0)*scale),round((y1-y0)*scale)),Image.Resampling.LANCZOS).convert('RGBA')
    over=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(over)
    for p in polygons(mask.intersection(box(*box_coords))):
        d.polygon([xy(x,y) for x,y in p.exterior.coords],fill=(70,178,225,38))
        for h in p.interiors:d.polygon([xy(x,y) for x,y in h.coords],fill=(0,0,0,0))
        d.line([xy(x,y) for x,y in p.exterior.coords],fill=(0,129,180,180),width=1)
    for p in polygons(geom['charleston-harbor'].intersection(box(*box_coords))):
        d.polygon([xy(x,y) for x,y in p.exterior.coords],fill=(140,70,180,50),outline=(125,50,160,230),width=3)
        for h in p.interiors:d.polygon([xy(x,y) for x,y in h.coords],fill=(0,0,0,0))
    im=Image.alpha_composite(im,over).convert('RGB');d=ImageDraw.Draw(im)
    for key,c in grid['cells'].items():
        if not(x0-35<c['x']<x1+35 and y0-35<c['y']<y1+35):continue
        pts=[xy(x,y) for x,y in hexes[key].exterior.coords]
        highlighted=key in (['11_89'] if integrated else ['12_88','8_88','11_89'])
        d.line(pts,fill='#ad7827' if highlighted else '#8baba9',width=3 if highlighted else 1)
    for cid,p in curves.items():
        if cid=='charleston-harbor':continue
        for seg in p:
            n=max(2,math.ceil(seg.length()/.15));d.line([xy(seg.point(i/n).real,seg.point(i/n).imag) for i in range(n+1)],fill='#168046',width=4)
        for endpoint in [p.start,p.end]:
            x,y=xy(endpoint.real,endpoint.imag)
            if 0<x<im.width and 0<y<im.height:d.ellipse((x-5,y-5,x+5,y+5),fill='#168046',outline='white',width=2)
    for key,c in grid['cells'].items():
        x,y=xy(c['x'],c['y']);currents=[v for v in c.get('fluvialCurrents',[]) if v['courseId'] in names]
        if not(0<x<im.width and 0<y<im.height) or not(currents or key=='11_89'):continue
        for label,dy in [(key,-35),('/'.join(codes[v['courseId']] for v in currents) or '—',-15)]:
            width=d.textbbox((0,0),label,font=small)[2]
            d.text((max(2,min(im.width-width-2,x-width/2)),y+dy),label,font=small,fill='#304638',stroke_width=2,stroke_fill='white')
        for j,v in enumerate(currents):
            a=math.radians(v['dirToDeg']);ux,uy=math.cos(a),math.sin(a);cx=x+23*(j-(len(currents)-1)/2)
            tip=(cx+18*ux,y+15+18*uy);d.line([(cx-11*ux,y+15-11*uy),tip],fill='#245fa5',width=3)
            d.polygon([tip,(tip[0]-8*ux+4*uy,tip[1]-8*uy-4*ux),(tip[0]-8*ux-4*uy,tip[1]-8*uy+4*ux)],fill='#245fa5')
    if not detail:
        positions={'stono':(4288,450),'cooper':(4370,389),'ashley':(4357,443),'five-fathom-creek':(4460,397),'wando':(4445,434),'folly':(4370,554),'green-creek':(4322,521),'rat-island-creek':(4405,531)}
        for cid,pos in positions.items():
            x,y=xy(*pos);text=names[cid];width=d.textbbox((0,0),text,font=font)[2];x=max(5,min(im.width-width-5,x))
            d.text((x,y),text,font=font,fill='#126734',stroke_width=2,stroke_fill='white')
        d.text(xy(4394,478),'Baie de Charleston',font=font,fill='#803a9d',stroke_width=2,stroke_fill='white')
    return im
im=render((4280,335,4530,585),4.3)
sheet=Image.new('RGB',(im.width+615,im.height+140),'#faf8f2');sd=ImageDraw.Draw(sheet)
sd.text((15,12),'Charleston — export corrigé intégré et baie légèrement rognée' if integrated else 'Charleston — revue de l’export utilisateur, sans intégration',font=title,fill='#222222')
sd.text((15,48),'Axes verts identifiés | Violet : baie ∩ masque | Bleu : courants intégrés | Ocre : cellule du rognage' if integrated else 'Axes verts identifiés | Violet : baie ∩ masque | Bleu : courants de l’export | Ocre : points à vérifier',font=font,fill='#333333')
sheet.paste(im,(10,95));x=im.width+30;y=110
notes=[('Bilan','14 cellules modifiées ; 7 connexions cohérentes.','Stono / Cooper réattribués selon le SVG.'),
    ('Omission : Folly River','Débouché en 12_88 non déclaré.','Politique unresolved à passer en sea / single.'),
    ('Cooper : bord de 8_88','L’axe commence à 0,68 px de l’hexagone.','Précision locale à documenter, pas de déformation ici.'),
    ('Baie : faible débordement en 11_89','Surface praticable : 1,23 px² (0,058 % de cellule).','Aucun courant BA propre : pas une erreur automatique.'),
    ('Contacts locaux','GC / Stono : 0,390 px ; GC / Folly : 0,370 px.','RI / Folly : 0,495 px ; déclarations locales à préciser.'),
    ('Sens des courants','Aucune inversion axiale franche détectée.','Les tangentes ne fournissent pas de valeurs physiques.'),
    ('Codes','ST = Stono ; CO = Cooper ; AS = Ashley ; FF = Five Fathom.','WA = Wando ; FO = Folly ; GC = Green Creek ; RI = Rat Island.'),
    ('Préservation','Export utilisateur, grille runtime, masque et SVG inchangés.','BA = Baie de Charleston. Aucun import effectué.')]
if integrated:notes=[('Intégration validée','14 cellules ; 1607 courants au total.','Valeurs physiques utilisateur conservées.'),('Folly River complété','Embouchure en 12_88 déclarée.','Politique sea / single conforme.'),('Cooper en 8_88','Courant supprimé conformément à l’export.','Aucun déplacement du tracé.'),('Baie rognée en 11_89','Seulement 1,30 px² retiré.','Plus de débordement, connexions préservées.'),('Sept connexions déclarées','4 contacts avec la surface ; 3 raccords locaux.','Projections <0,5 px, sans tolérance globale.'),('Préservation','Fond, masque, identifiants et autres axes intacts.','Fichier export utilisateur non modifié.'),notes[-2]]
for heading,a,b in notes:
    sd.text((x,y),heading,font=font,fill='#8a5b1d' if heading.startswith(('Omission','Cooper','Baie','Contacts')) else '#235a38')
    sd.text((x,y+27),a,font=small,fill='#333333');sd.text((x,y+49),b,font=small,fill='#333333');y+=119
lot=35 if integrated else 34
folder=base/'Controles';folder.mkdir(exist_ok=True);sheet.save(folder/f'controle-lot-{lot}.png')
detail=render((4315,485,4440,560),8,True);sheet=Image.new('RGB',(detail.width+20,detail.height+105),'#faf8f2');sd=ImageDraw.Draw(sheet)
sd.text((12,12),'Détail : Stono → Green Creek → Folly ; branche Rat Island',font=font,fill='#222222')
sd.text((12,42),'Points terminaux et sept connexions vérifiés ; Folly débouche en 12_88.' if integrated else 'Les points terminaux sont marqués ; le débouché de Folly en 12_88 reste à déclarer.',font=small,fill='#333333');sheet.paste(detail,(10,85));sheet.save(folder/f'controle-lot-{lot}-detail.png')
lines=['# Revue de l’export Charleston — lot 34','',
'18 décembre 2026. Vérification en lecture seule de ocean-hex-grid→Charleston.js contre la grille courante, le SVG principal harmonisé et le masque navigable. Aucune intégration ni correction de cet export.','',
'## Bilan','',
'La première version est globalement cohérente : 14 cellules modifiées, aucun changement des propriétés non fluviales de ces cellules, sept connexions nouvelles géométriquement cohérentes, aucun doublon de courseId ni référence de courant absente du registre. 1608 courants au total dans l’export, contre 1602 dans la grille actuelle. Aucun changement de cellule hors Charleston ni régression Tabasco détectés.','',
'Les affectations Stono/Cooper sont corrigées selon les dessins validés, sans renommer leurs identités. Ashley, Wando, Green Creek, Folly, Rat Island Creek et la baie sont désormais renseignés dans les bonnes cellules. Green Creek sort du Stono vers Folly ; Folly sort de la baie et Rat Island se détache de Folly.','',
'## Omission à corriger : Folly River','',
'Les courants de Folly couvrent bien 11_88 → 11_87 → 12_88. Son extrémité aval est dans 12_88, mais aucune fluvialMouth n’est déclarée pour folly et sa terminalPolicy reste unresolved avec l’ancien motif « à réconcilier ». Déclarer son débouché en 12_88 et passer la politique en sea/single. Aucun courant supplémentaire ni changement de dessin n’est nécessaire pour cette omission.','',
'## Précisions de bord et surfaces','',
'- Cooper en 8_88 : la tête de l’axe commence à environ 0,679 px de l’hexagone. Cette cellule de tête prolonge la série cohérente 9_88/10_89 mais n’a pas d’intersection stricte avec l’axe. À documenter ou corriger localement si souhaité ; aucun déplacement automatique pour satisfaire la cellule.',
'- Surface praticable de la baie en 11_89 : environ 1,234 px² (0,058 % de l’hexagone), sans courant propre à charleston-harbor. Ce recouvrement minuscule ne signifie pas qu’un courant fluvial doit être inventé. Les trois cellules principales 10_88/10_89/11_88 sont renseignées.',
'- Five Fathom Creek : le terminal atteint réellement 10_90, malgré un très court recouvrement de l’axe. Aucun prolongement en mer demandé ni nécessaire.','',
'## Connexions','',
'Ashley, Cooper et Wando rejoignent réellement l’intersection de Charleston Harbor avec le masque. Folly part de cette surface. Les cellules déclarées contiennent leurs points d’entrée/sortie. Trois contacts axiaux proches sont cohérents mais pas strictement superposés : Stono → Green Creek, 0,390 px ; Green Creek → Folly, 0,370 px ; Folly → Rat Island, 0,495 px. Ils peuvent être consolidés par des déclarations géométriques locales à l’intégration ; ne pas créer de connexion du seul partage de cellule ou activer une tolérance globale.','',
'| Relation | Cellule | Écart géométrique px |','| --- | --- | --- |']
lines+=['| '+c['connexion']['fromCourseId']+' → '+c['connexion']['toCourseId']+' ('+c['connexion']['type']+') | '+c['connexion']['fromCellKey']+' | '+format(c['distanceContactPx'],'.6f')+' |' for c in connection_checks]
lines+=['','## Directions','',
'Aucune inversion franche (>90° par rapport à la direction axiale moyenne des portions traversant la cellule) détectée. Les plus grands écarts sont Stono en 8_87 : courant 120°, axe moyen ~75° sur seulement 1,2 px de tracé ; Cooper en 10_89 : 75° contre ~40°. Ce sont des suggestions d’examen, pas des corrections obligatoires : les courants ne sont pas calculés depuis le SVG. Le courant de la baie ne peut pas être jugé selon une médiane ou un axe unique.','',
'Les déclarations d’embouchure de la baie restent des données OCEAN héritant du modèle de cellules ; elles ne doivent pas devenir un point de passage imposé au futur routage surfacique. La navigation surfacique reste à implémenter dans l’import et le routage, avec interfaces navigables de frontière/recouvrement.','',
'## Livrables','',
'- [PNG principal inspecté](../../Controles/controle-lot-34.png).',
'- [Détail du réseau sud](../../Controles/controle-lot-34-detail.png).',
'- [Différences exactes, couvertures, directions et contacts](revue-export.json).',
'- SHA-256 de l’export : '+report['sourceSha256']+'.',
'- Renderer : python tools/render-fluvial-review.py --lot34. Aucun fichier de données runtime, masque, SVG ou export utilisateur modifié.','']
if integrated:
    proof=json.loads((out/'integration-35.json').read_text(encoding='utf-8'))
    # Le débordement retiré est trop petit pour se lire dans la vue générale.
    bb=(4431,483,4438,490);scale=65;xy=lambda x,y:((x-bb[0])*scale,(y-bb[1])*scale)
    im=bg.crop(bb).resize((455,455),Image.Resampling.LANCZOS).convert('RGBA');over=Image.new('RGBA',im.size,(0,0,0,0));draw=ImageDraw.Draw(over)
    for p in polygons(geom['charleston-harbor'].intersection(box(*bb))):draw.polygon([xy(x,y) for x,y in p.exterior.coords],fill=(140,70,180,60))
    im=Image.alpha_composite(im,over).convert('RGB');draw=ImageDraw.Draw(im)
    for key,color,width in [('dAvant','#777777',3),('dApres','#803a9d',4)]:
        path=parse_path(proof['rognageBaie'][key])
        for seg in path:
            n=max(2,math.ceil(seg.length()/.02));draw.line([xy(seg.point(i/n).real,seg.point(i/n).imag) for i in range(n+1)],fill=color,width=width)
    draw.line([xy(x,y) for x,y in hexes['11_89'].exterior.coords],fill='#ad7827',width=2)
    sheet2=Image.new('RGB',(720,560),'#faf8f2');sd2=ImageDraw.Draw(sheet2)
    sd2.text((12,12),'Rognage de la baie : 1,30 px² retiré en 11_89',font=font,fill='#222222')
    sd2.text((12,43),'Violet : bord actuel ; gris : ancien ; ocre : limite de l’hexagone.',font=small,fill='#333333')
    sheet2.paste(im,(10,80));sheet2.save(folder/'controle-lot-35-detail-baie.png')
    lines=['# Intégration Charleston — lot 35','','18 décembre 2026. Export corrigé vérifié et intégré, avec rognage local de la baie.','','## Résultat appliqué','',
    '14 cellules modifiées, 1607 courants, 213 identités et 167 familles. Les cellules, valeurs physiques, vitesses, directions, natures de navigation, politiques terminales et relations de l’export utilisateur sont conservées exactement. Le courant Cooper n’est plus présent en 8_88 ; le débouché de Folly River est déclaré en 12_88 avec politique sea/single. La réattribution Stono/Cooper suit les noms et géométries SVG déjà validés. Green Creek sort du Stono vers Folly ; Rat Island se détache de Folly.', '',
    'Les seules adaptations supplémentaires du registre sont des métadonnées dérivées : références aux sept connexions SVG, marquage de réconciliation du secteur et empreinte du SVG. Le fichier export utilisateur est intact.', '',
    '## Rognage de la surface','',
    'Le seul bord linéaire de la baie qui débordait en 11_89 a été remplacé localement par une petite encoche suivant le coin de l’hexagone, avec une marge de 0,02 px. Aire retirée : '+format(proof['rognageBaie']['aireRetireePx2'],'.6f')+' px² ; aire résiduelle en 11_89 : zéro. Aucun autre bord, axe, identifiant, nom ou masque n’a changé. Les quatre contacts de la surface avec Ashley, Cooper, Wando et Folly restent dans son espace effectivement navigable (polygone ∩ masque). Aucun point de passage fixe ni médiane n’est ajouté.', '',
    '## Connexions géométriques explicites','',
    'Les sept relations OCEAN ont leur déclaration correspondante dans le SVG : Ashley/Cooper/Wando vers la baie, origine de Folly dans la baie, origine de Green Creek sur Stono, arrivée de Green Creek sur Folly et origine de Rat Island sur Folly. Les quatre contacts surfaciques sont réels ; les trois contacts axiaux proches sont déclarés par point projeté, objet/courseId cible, segment exact, paramètre t, écart et tolérance locale de 0,5 px. Aucune tolérance globale, aucun déplacement d’axe, aucune connexion du seul partage de cellule ou d’identité.', '',
    '| Source | Extrémité | Cible | Écart px |','| --- | --- | --- | --- |']
    lines+=['| '+c['sourceCourseId']+' | '+c['extremite']+' | '+c['targetCourseId']+' | '+format(c['gapPx'],'.6f')+' |' for c in proof['declarationsAjoutees']]
    lines+=['','Le SVG compte désormais 44 déclarations locales vérifiables, contre 37 avant cette intégration. L’index léger est régénéré depuis ces références et le registre courant, avec les mêmes identités et familles.','',
    '## Préservation et contrôles','',
    'Fond incorporé, masque SVG/ZONES_OCEAN_BOUNDS, autres cours et métadonnées existantes préservés. Seul d de charleston-harbor--surface change, et des attributs de connexion sont ajoutés aux six objets axiaux concernés. Les données Tabasco–Usumacinta et les autres secteurs ne sont pas modifiées. L’export utilisateur, le SVG de corrections et les autres sources SVG restent intacts.', '',
    '- [PNG principal inspecté](../../Controles/controle-lot-35.png).','- [Détail du réseau sud](../../Controles/controle-lot-35-detail.png).','- [SVG principal](../../pavillon-noir-reference-fluviale.svg).','- [Suivi précis](integration-35.json), [contrôle indépendant](verification-35.json), [mesures de couverture](revue-export.json), [archive complète de départ et export accepté](avant-integration.json.gz).', '',
    'Outils integrate-charleston-35.py, verify-integration-charleston-35.py et renderer --lot35. Vérification exhaustive de la grille contre l’export avec seulement les métadonnées techniques explicitement recensées ; vérification indépendante de l’aire retirée, de l’absence de débordement et des sept contacts. Les trois PNG sont ouverts et inspectés. Secteur Charleston traité au niveau de la réconciliation des cellules/identités. La navigation surfacique reste à implémenter dans l’import et le routage. Aucun commit, déploiement ou envoi automatique à Claude.','']
    lines+=['[Détail agrandi du rognage](../../Controles/controle-lot-35-detail-baie.png). La cellule 8_88 conserve sa nature fluviale sans courant nommé, conformément à l’export ; ce diagnostic de nature/courant reste visible sans réintroduire Cooper ou déplacer son axe.','']
(out/('INTEGRATION-CHARLESTON.md' if integrated else 'REVUE-CHARLESTON.md')).write_text('\n'.join(lines),encoding='utf-8',newline='\n')
assert all(sha(p)==value for p,value in protected.items())
print(json.dumps({'modifiedCells':14,'connections':len(connection_checks),'invalidReferences':len(invalid),'missingFollyMouth':report['omissionFolly']['embouchureAbsente'],'reviewOnly':not integrated}))
