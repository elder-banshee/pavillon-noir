"""Contrôles de revue : export utilisateur, géométries comparées et coupes proposées."""
from pathlib import Path
import json,math,sys
from PIL import Image,ImageDraw,ImageFont
from shapely.geometry import shape,box
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
lot=59 if '--lot59' in sys.argv else 58 if '--lot58' in sys.argv else 57 if '--lot57' in sys.argv else 56 if '--lot56' in sys.argv else 55 if '--lot55' in sys.argv else 54 if '--lot54' in sys.argv else 52 if '--lot52' in sys.argv else 51 if '--lot51' in sys.argv else 50 if '--lot50' in sys.argv else 49 if '--lot49' in sys.argv else 48 if '--lot48' in sys.argv else 47 if '--lot47' in sys.argv else 46 if '--lot46' in sys.argv else 45 if '--lot45' in sys.argv else 44
integrated58=lot==58 and (base/'Audit-OCEAN/Integration-Affluents-Mississippi-58/integration-58.json').exists()
integrated57=lot==57 and (base/'Audit-OCEAN/Integration-Floride-57/integration-57.json').exists()
integrated56=lot==56 and (base/'Audit-OCEAN/Integration-Dulce-56/integration-56.json').exists()
integrated55=lot==55 and (base/'Audit-OCEAN/Integration-Panuco-55/integration-55.json').exists()
integrated54=lot==54 and (base/'Audit-OCEAN/Integration-Guyanes-54/integration-54.json').exists()
integrated52=lot==52 and (base/'Audit-OCEAN/Integration-Panama-52/integration-52.json').exists()
integrated51=lot==51 and (base/'Audit-OCEAN/Integration-Nicaragua-51/integration-51.json').exists()
integrated50=lot==50 and (base/'Audit-OCEAN/Integration-Mississippi-50/integration-50.json').exists()
integrated49=lot==49 and (base/'Audit-OCEAN/Integration-Mississippi-49/integration-49.json').exists()
out=base/('Audit-OCEAN/Cloture-OCEAN-59' if lot==59 else 'Audit-OCEAN/Revue-export-Affluents-Mississippi-58' if lot==58 else 'Audit-OCEAN/Integration-Floride-57' if integrated57 else 'Audit-OCEAN/Revue-export-Floride-57' if lot==57 else 'Audit-OCEAN/Revue-export-Dulce-56' if lot==56 else 'Audit-OCEAN/Integration-Panuco-55' if integrated55 else 'Audit-OCEAN/Revue-export-Panuco-55' if lot==55 else 'Audit-OCEAN/Integration-Guyanes-54' if integrated54 else 'Audit-OCEAN/Revue-export-Guyanes-54' if lot==54 else 'Audit-OCEAN/Integration-Panama-52' if integrated52 else 'Audit-OCEAN/Revue-export-Panama-52' if lot==52 else 'Audit-OCEAN/Integration-Nicaragua-51' if integrated51 else 'Audit-OCEAN/Revue-export-Nicaragua-51' if lot==51 else 'Audit-OCEAN/Integration-Mississippi-50' if integrated50 else 'Audit-OCEAN/Revue-export-Mississippi-50' if lot==50 else 'Audit-OCEAN/Integration-Mississippi-49' if integrated49 else 'Audit-OCEAN/Revue-surfaces-Mississippi-49' if lot==49 else 'Audit-OCEAN/Integration-Madalena-48' if lot==48 else 'Audit-OCEAN/Revue-export-Madalena-47' if lot==47 else f'Audit-OCEAN/Integration-Orenoque-{lot}' if lot==46 else f'Audit-OCEAN/Revue-export-Orenoque-{lot}')
integrated48=lot==48 and (out/'integration-48.json').exists()
if lot==59:
 report={'coupesCandidates':[],'coupesPreparees':[]};proof={}
 objects=json.loads((out/'geometries-controle.json').read_text(encoding='utf-8'))
elif lot in (56,57,58):
 report=json.loads(((base/'Audit-OCEAN/Revue-export-Floride-57' if integrated57 else out)/'revue-export.json').read_text(encoding='utf-8'));report.update({'coupesPreparees':[],'coupesCandidates':[]});proof={'reaffectationsPreparees':[]}
 objects=json.loads(((base/'Audit-OCEAN/Revue-export-Floride-57' if integrated57 else out)/'geometries-revue.json').read_text(encoding='utf-8'))
 if integrated57:proof=json.loads((out/'integration-57.json').read_text(encoding='utf-8'))
elif lot==55:
 report=json.loads((base/'Audit-OCEAN/Revue-export-Panuco-55/revue-export.json').read_text(encoding='utf-8'));proof={'reaffectationsPreparees':[]}
 objects=json.loads((base/'Audit-OCEAN/Revue-export-Panuco-55/geometries-revue.json').read_text(encoding='utf-8'))
 if integrated55:
  import xml.etree.ElementTree as ET
  from svgpathtools import parse_path
  from shapely.geometry import LineString,mapping
  for e in ET.parse(base/'pavillon-noir-reference-fluviale.svg').getroot().iter():
   if e.get('data-course-id') not in ['brave-north','riviere-aux-vaches']:continue
   p=parse_path(e.get('d'));points=[]
   for seg in p:
    n=max(2,math.ceil(seg.length()/.2));points.extend((seg.point(j/n).real,seg.point(j/n).imag) for j in range(n))
   points.append((p.end.real,p.end.imag));objects.append({'svgId':e.get('id'),'courseId':e.get('data-course-id'),'surface':False,'geometry':mapping(LineString(points)),'origine':[p.start.real,p.start.imag],'terminal':[p.end.real,p.end.imag]})
elif lot==54:
 report=json.loads((base/'Audit-OCEAN/Revue-export-Guyanes-54/revue-export.json').read_text(encoding='utf-8'));proof={'reaffectationsPreparees':[]}
 objects=json.loads((base/'Audit-OCEAN/Revue-export-Guyanes-54/geometries-revue.json').read_text(encoding='utf-8'))
elif lot==52:
 report=json.loads((base/'Audit-OCEAN/Revue-export-Panama-52/revue-export.json').read_text(encoding='utf-8'));proof={'reaffectationsPreparees':[]}
 objects=json.loads((base/'Audit-OCEAN/Revue-export-Panama-52/geometries-revue.json').read_text(encoding='utf-8'))
elif lot==51:
 report=json.loads((base/'Audit-OCEAN/Revue-export-Nicaragua-51/revue-export.json').read_text(encoding='utf-8'));proof={'reaffectationsPreparees':[]}
 objects=json.loads((base/'Audit-OCEAN/Revue-export-Nicaragua-51/geometries-revue.json').read_text(encoding='utf-8'))
elif lot==50:
 report=json.loads((base/'Audit-OCEAN/Revue-export-Mississippi-50/revue-export.json').read_text(encoding='utf-8'));report.update({'coupesPreparees':[],'coupesCandidates':[]})
 proof={'reaffectationsPreparees':[]}
 objects=json.loads((base/'Audit-OCEAN/Revue-export-Mississippi-50/geometries-revue.json').read_text(encoding='utf-8'))
elif lot==49:
 proof=json.loads((out/('integration-49.json' if integrated49 else 'revue-49.json')).read_text(encoding='utf-8'))
 report={'coupesPreparees':[c['svgId'] for c in proof['coupesPreparees']],'coupesCandidates':proof['coupesPreparees']}
 if not integrated49:objects=json.loads((out/'geometries-controle.json').read_text(encoding='utf-8'))
elif lot in (46,48):
 proof=json.loads((out/('integration-46.json' if lot==46 else 'integration-48.json' if integrated48 else 'preparation-48.json')).read_text(encoding='utf-8'))
 report={'coupesPreparees':[c['svgId'] for c in proof['coupesAppliquees']],'coupesCandidates':proof['coupesAppliquees']}
else:
 objects=json.loads((out/'geometries-revue.json').read_text(encoding='utf-8'))
 report=json.loads((out/'revue-export.json').read_text(encoding='utf-8'))
 if lot==47:report.update({'coupesPreparees':[],'coupesCandidates':[]})
s=(repo/'js/ocean-hex-grid.js' if lot==59 else repo/'js/ocean-hex-grid.js' if integrated58 else repo/'js/ocean-hex-grid.js' if integrated57 else repo/'js/ocean-hex-grid.js' if integrated56 else out/'export-nettoye.js' if lot in (56,57,58) else repo/'js/ocean-hex-grid.js' if integrated55 else out/'export-nettoye.js' if lot==55 else repo/'js/ocean-hex-grid.js' if integrated54 else out/'export-nettoye.js' if lot==54 else repo/'js/ocean-hex-grid.js' if integrated52 else out/'export-nettoye.js' if lot==52 else repo/'js/ocean-hex-grid.js' if integrated51 else out/'export-nettoye.js' if lot==51 else repo/'js/ocean-hex-grid.js' if integrated50 else out/'export-nettoye.js' if lot==50 else repo/'js/ocean-hex-grid.js' if integrated49 else out/'ocean-hex-grid-Mississippi-preaffectations-49.js' if lot==49 else out/'export-prepare.js' if lot==48 and not integrated48 else repo/'js/ocean-hex-grid.js' if lot==48 else out/'ocean-hex-grid-Magdalena-nettoye-lot-47.js' if lot==47 else repo/'js/ocean-hex-grid.js' if lot==46 else base/'ocean-hex-grid→Orenoque.js.js').read_text(encoding='utf-8-sig');grid=json.loads(s[s.index('{'):s.rfind('}')+1])
diag=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
if lot in (46,48) or integrated49 or integrated57:
 import xml.etree.ElementTree as ET
 from svgpathtools import parse_path
 from shapely.geometry import Polygon,LineString,mapping
 from shapely import make_valid
 from shapely.ops import unary_union
 mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in diag['bounds'].values()]);objects=[]
 for e in ET.parse(out/'svg-prepare.svg' if lot==48 and not integrated48 else base/'pavillon-noir-reference-fluviale.svg').getroot().iter():
  cid=e.get('data-course-id')
  if cid not in proof['secteur']:continue
  surface=e.get('data-navigation-geometry')=='surface';curve=None
  if e.get('points'):
   vals=[float(v) for v in e.get('points').replace(',',' ').split()];geo=Polygon(list(zip(vals[::2],vals[1::2])))
  else:
   curve=parse_path(e.get('d'));points=[]
   for seg in curve:
    n=max(2,math.ceil(seg.length()/.2));points.extend((seg.point(j/n).real,seg.point(j/n).imag) for j in range(n))
   points.append((curve.end.real,curve.end.imag));geo=Polygon(points) if surface else LineString(points)
  if surface:geo=make_valid(geo).intersection(mask)
  objects.append({'svgId':e.get('id'),'courseId':cid,'surface':surface,'geometry':mapping(geo),'terminal':[curve.end.real,curve.end.imag] if curve is not None and not surface else None,'origine':[curve.start.real,curve.start.imag] if curve is not None and not surface else None})
 (out/'geometries-controle.json').write_text(json.dumps(objects,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
codes=dict(zip(['orenoque','orenoque-b','orenoque-c','orenoque-d','bariquicometo','bariquicometo-b','bariquicometo-c','capuri','caturi-voari','coyrama','coyrama-b','maryowapaneko','maryowapaneko-b','europa','uracoa','san-juan-monagas','varacoyari','lac-de-caslipa','zuata','corobana','maritere','amachara','amacuro','sebarrima'],['OR','OR-B','OR-C','OR-D','BA','BA-B','BA-C','CAP','CAT','COY','COY-B','MAR','MAR-B','EUR','URA','SJ','VAR','CAS','ZUA','COR','MIT','AMA','AMU','SEB']))
if lot in (47,48):codes={'grande-de-la-madalena':'MG','grande-de-la-madalena-b':'MG-B','grande-de-la-madalena-c':'MG-C','grande-de-la-madalena-d':'MG-D','grande-de-la-madalena-e':'MG-E','cesar-pompatao':'CE','cesar-pompatao-b':'CE-B','grande-de-santa-martha':'SM','grande-de-santa-martha-b':'SM-B','de-carare':'CA','de-carare-b':'CA-B','san-jorge':'SJ','auyamas':'AU'}
if lot in (49,50):codes={'mississippi':'MS','mississippi-b':'MS-B','ochio':'OC','ochio-b':'OC-B','sablomuere':'SA','sablomuere-b':'SA-B','sablomuere-c':'SA-C','ouachita':'OU'}
if lot==51:codes={'lac-nicaragua':'NIC','lac-nicaragua-bras-1':'NIC-1','lac-nicaragua-bras-2':'NIC-2','lac-nicaragua-bras-3':'NIC-3','lac-nicaragua-bras-4':'NIC-4','lac-nicaragua-bras-5':'NIC-5','colorado':'COL','colorado-bras-1':'COL-1','colorado-bras-2':'COL-2','boccades':'BOC','boccades-b':'BOC-B','trigu':'TRI','yayrepo':'YAY','yayrepo-b':'YAY-B','serapique':'SER','de-costaricha':'COS'}
if lot==52:codes={'chagre':'CHG','chagre-b':'CHG-B','chagre-c':'CHG-C','indio':'IND','chepo':'CHE','chepo-b':'CHE-B','coqueto':'COQ','coqueto-b':'COQ-B','grande-de-cocle':'COC','santa-maria':'SM','chico':'CHI','tuquesa':'TUQ','tuira':'TUI','tucuti':'TUC','negro':'NEG'}
if lot==54:codes={'spruyt':'SPR','poumaron':'POU','essequebe':'ESS','berbice':'BER','corretine':'COR','corretine-b':'COR-B','corretine-c':'COR-C','suriname':'SUR','commewijne':'COM','marrawini':'MRW','marrawini-b':'MRW-B'}
if lot==55:codes={'panuco':'PAN','panuco-b':'PAN-B','panuco-c':'PAN-C','tamesi':'TAM','san-pedro':'SP','san-pedro-b':'SP-B','sampoval':'SAM','tispe':'TIS','almaria':'ALM','brave-north':'BR-N','riviere-aux-vaches':'RV'}
if lot==56:codes={'dulce':'DU','dulce-1':'DU-1','dulce-2':'DU-2','dulce-3':'DU-3','dulce-4':'DU-4','dulce-5':'DU-5','pech':'PE','pech-b':'PE-B','xagua':'XA','xagua-b':'XA-B','granda':'GR','guaiapo':'GU','yare':'YA','n-segovia':'NS','n-segovia-b':'NS-B'}
if lot==57:codes={'marpequeue':'MP','yellow':'YE','del-canaveral':'DC','flores':'FL','nieves':'NI','ochlockonee':'OC','st-marks':'SM','del-spirito-sancto':'SS','may':'MA','arba-de-canaveral':'AC'}
if lot==58:codes={'mississippi':'MS','ochio':'OC','ochio-b':'OC-B','sablomuere':'SA','sablomuere-b':'SA-B','sablomuere-c':'SA-C','ouachita':'OU'}
if lot==59:codes={'barania':'BA','brave-north':'BR','carrizal':'CA','coyuquilla':'CO','de-los-yopes':'YO','lac-maracaibo':'LAC','meracaybo':'ME','pato':'PA','testa':'TE','vergues':'VE','auzuelos':'AU','chama':'CH'}
bg=Image.open(repo/'medias/cartes/jaillot-1708.jpg').convert('RGB')
font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16)
def components(g,kind):
 if g.is_empty:return []
 if g.geom_type==kind:return [g]
 return [p for c in getattr(g,'geoms',[]) for p in components(c,kind)]
def view(bounds,scale,name):
 x0,y0,x1,y1=bounds;xy=lambda x,y:((x-x0)*scale,(y-y0)*scale)
 clip=box(*bounds);im=bg.crop(bounds).resize((round((x1-x0)*scale),round((y1-y0)*scale)),Image.Resampling.LANCZOS).convert('RGBA')
 overlay=Image.new('RGBA',im.size);od=ImageDraw.Draw(overlay)
 for o in objects:
  if not o['surface']:continue
  for p in components(shape(o['geometry']).intersection(clip),'Polygon'):
   od.polygon([xy(*v) for v in p.exterior.coords],fill=(140,70,180,80),outline=(125,50,160,230),width=2)
   for r in p.interiors:od.polygon([xy(*v) for v in r.coords],fill=(0,0,0,0))
 im=Image.alpha_composite(im,overlay).convert('RGB');d=ImageDraw.Draw(im)
 def text(pos,value,color='#285a38'):d.text(pos,value,font=font,fill=color,stroke_width=2,stroke_fill='white')
 for v in diag['bounds'].values():
  for ring in [v['zone']['exterior']]+v['zone'].get('holes',[]):
   for a,b in zip(ring,ring[1:]+ring[:1]):
    if clip.intersects(shape({'type':'LineString','coordinates':[a,b]})):d.line([xy(*a),xy(*b)],fill='#4c9eac',width=1)
 for k,c in grid['cells'].items():
  if not(x0-30<c['x']<x1+30 and y0-30<c['y']<y1+30):continue
  pts=[xy(c['x']+grid['radiusPx']*math.cos(math.radians(30+j*60)),c['y']+grid['radiusPx']*math.sin(math.radians(30+j*60))) for j in range(6)]
  highlighted=lot==49 and k in {v['cellule'] for v in proof['reaffectationsPreparees']}
  d.line(pts+[pts[0]],fill='#168046' if highlighted else '#888888',width=3 if highlighted else 1);x,y=xy(c['x'],c['y']);text((x-25,y-24),k,'#555555')
  if scale<1.5:continue
  currents=[v for v in c.get('fluvialCurrents',[]) if v.get('courseId') in codes]
  for j,v in enumerate(currents):
   angle=math.radians(v['dirToDeg']);ux,uy=math.cos(angle),math.sin(angle);cx=x+25*(j-(len(currents)-1)/2);b=(cx+16*ux,y+16*uy)
   d.line([(cx-12*ux,y-12*uy),b],fill='#215fa0',width=3);d.polygon([b,(b[0]-8*ux+4*uy,b[1]-8*uy-4*ux),(b[0]-8*ux-4*uy,b[1]-8*uy+4*ux)],fill='#215fa0')
   d.text((x-33,y+10+j*26),f"{codes[v['courseId']]} {v['speedKnot']} nd",font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',12),fill='#215fa0',stroke_width=2,stroke_fill='white')
   d.text((x-22,y+23+j*26),f"{v['dirToDeg']}°",font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',12),fill='#215fa0',stroke_width=2,stroke_fill='white')
 for o in objects:
  if o['surface']:continue
  for p in components(shape(o['geometry']).intersection(clip),'LineString'):d.line([xy(*v) for v in p.coords],fill='#168046',width=3)
  for side in ['origine','terminal']:
   a=o[side]
   if a and clip.covers(shape({'type':'Point','coordinates':a})):
    x,y=xy(*a);d.ellipse((x-4,y-4,x+4,y+4),fill='#168046',outline='white')
    text((max(2,min(im.width-100,x+6)),y-18),codes[o['courseId']]+(' fin' if side=='terminal' else ' début'))
 for c in report['coupesCandidates']:
  if c['svgId'] not in report['coupesPreparees']:continue
  x,y=xy(*c['terminal'])
  if 0<x<im.width and 0<y<im.height:d.ellipse((x-7,y-7,x+7,y+7),outline='#a65300',width=3)
 sheet=Image.new('RGB',(im.width,im.height+170),'#faf8f2');sd=ImageDraw.Draw(sheet)
 lines=[f'Lot {lot} — INTÉGRÉ : géométries et export validés ; quatre coupes appliquées, 99 ancrages nettoyés.' if lot==46 else f'Lot {lot} — REVUE : export non intégré ; {len(report["coupesPreparees"])} coupes préparées aux entrées des surfaces.',
 'Fond Jaillot ; grille OCEAN ; masque cyan ; surfaces utiles violettes ; axes verts ; coupes cerclées orange.',
 'Courants natifs intégrés en bleu : code / vitesse nd / direction degrés. Terminaux et origines indiqués.' if lot==46 else 'Courants de l’export en bleu : code / vitesse nd / direction degrés. Terminaux et origines indiqués.',
 'BA Bariquicometo ; CAP Capuri ; COY Coyrama ; MAR Maryowapaneko ; EUR Europa ; URA Uracoa ; SJ San Juan.',
 'OR Orénoque ; VAR Varacoyari ; CAS Caslipa ; CAT Caturi Voari ; ZUA Zuata ; COR Corobana ; AMA Amachara.']
 if lot==47:lines=['Lot 47 — Madalena : PREMIÈRE PASSE NON INTÉGRÉE ; masque synchronisé, sept cellules natives vides retirées.',
  'Fond Jaillot ; grille de la copie export nettoyée (20 cellules vides retirées) ; masque cyan ; surface utile violette.',
  'Axes identifiés verts, origines et terminaux ; bleu : courants utilisateur (nd / degrés), aucune valeur inventée.',
  'MG Madalena et bras B/C/D/E ; CE Cesar Pompatao et B ; SM Santa Martha et B ; CA Carare et B.',
  'SJ San Jorge ; AU Auyamas. Ancrages hérités et écarts de la première passe à vérifier dans le rapport.']
 if lot==48:
  lines=[('Lot 48 — INTÉGRÉ : nouvelle surface Madalena, quatre coupes, cellules vides et ancrages nettoyés.' if integrated48 else 'Lot 48 — PRÉPARATION NON INTÉGRÉE : nouvelle surface Madalena et quatre coupes proposées.'),
   'Fond Jaillot ; grille nettoyée ; masque cyan ; surfaces utiles violettes ; axes verts ; coupes cerclées orange.',
   'Courants utilisateur préservés en bleu : code / vitesse nd / direction degrés. Origines et terminaux indiqués.',
   'MG Madalena et B/C/D/E ; CE Cesar Pompatao et B ; SM Santa Martha et B ; CA Carare et B.',
   'SJ San Jorge ; AU Auyamas. Les repères graphiques retirés ne suppriment aucune déclaration de raccord.']
 if lot==49:
  lines=[('Lot 49 — INTÉGRÉ PARTIELLEMENT : 3 réattributions certaines, 6 coupes et113 ancrages nettoyés.' if integrated49 else 'Lot 49 — PRÉPARATION NON APPLIQUÉE : 4 ID réattribués, 6 coupes proposées ; valeurs physiques conservées.'),
   'Fond Jaillot ; grille OCEAN ; masque cyan ; surfaces utiles violettes ; axes verts ; coupes cerclées orange.',
   'Cellules de réattribution bordées en vert. Courants : code / vitesse nd / direction degrés.',
   'MS Mississippi ; MS-B Mississippi B ; OC Ochio ; OC-B Ochio B ; SA Sablomuere et B/C ; OU Ouachita.',
   'Aucun nouveau courant, aucune vitesse ou direction calculée. 7_23 et les cellules partagées restent à traiter.']
 if lot==50:
  lines=[('Lot 50 — INTÉGRÉ : 7_23 vers B, raccords Mississippi / B et six cellules vides supprimées.' if integrated50 else 'Lot 50 — REVUE NON INTÉGRÉE : export Mississippi ; six cellules vides retirées de la copie.'),
   'Fond Jaillot ; grille OCEAN ; masque cyan ; surfaces violettes ; axes verts ; origines et terminaux.',
   'Courants utilisateur en bleu (nd / degrés), sans modification des valeurs.',
   'MS Mississippi ; MS-B Mississippi B ; OC Ochio ; OC-B Ochio B ; SA Sablomuere et B/C ; OU Ouachita.',
   ('Fork 8_24 et jonction 10_22 déclarés ; embouchures Mississippi 30_25 / 31_24 conservées.' if integrated50 else '7_23 reste MS ; fork 8_24 et jonction 10_22 absents du registre OCEAN.')]
 if lot==51:
  lines=[('Lot 51 — INTÉGRÉ : Nicaragua ; trois vides supprimés, 89 ancrages nettoyés, fork 91_65 retiré.' if integrated51 else 'Lot 51 — REVUE NON INTÉGRÉE : export Nicaragua ; trois cellules vides retirées de la copie.'),
   'Fond Jaillot ; grille OCEAN ; masque cyan ; surfaces violettes ; axes verts ; origines et terminaux.',
   ('Courants utilisateur préservés en bleu (nd / degrés) ; aucun courant ajouté aux surfaces.' if integrated51 else 'Courants utilisateur en bleu (nd / degrés), valeurs préservées ; 89 ancrages obsolètes nettoyés dans la copie.'),
   'NIC lac Nicaragua et affluents 1–5 ; COL Colorado et bras 1/2 ; YAY Yayrepo/B ; BOC Boccades/B.',
   ('TRI Trigu ; SER Serapique ; COS Costaricha. Trigu 89_68 et Yayrepo 89_65 confirmés ; six bouches vérifiées.' if integrated51 else 'TRI Trigu ; SER Serapique ; COS Costaricha. Double fork Yayrepo 91_65 / 91_66 encore présent.')]
 if lot==52:
  lines=[('Lot 52 — INTÉGRÉ : Panama ; quatre affectations confirmées, deux vides et 34 ancrages nettoyés.' if integrated52 else 'Lot 52 — SVG ACTUALISÉ ; export Panama EN REVUE, NON INTÉGRÉ ; deux cellules vides retirées de la copie.'),
   'Fond Jaillot ; grille OCEAN ; masque cyan ; axes verts ; origines et terminaux. Negro / Tucuti actualisés.',
   ('Courants utilisateur préservés en bleu (nd / degrés) ; raccord Tuquesa 105_87 vers Santa Maria 106_87.' if integrated52 else 'Courants utilisateur en bleu (nd / degrés), valeurs préservées ; 34 ancrages obsolètes nettoyés dans la copie.'),
   'CHG Chagre et B/C ; IND Indio ; CHE Chepo et B ; COQ Coqueto et B ; COC Grande de Coclé ; NEG Negro.',
   'SM Santa Maria ; CHI Chico ; TUQ Tuquesa ; TUI Tuira ; TUC Tucuti. Huit embouchures vérifiées.']
 if lot==54:
  lines=[('Lot 54 — INTÉGRÉ : Guyanes ; Corretine 111_161 confirmé, quatre cellules vides supprimées.' if integrated54 else 'Lot 54 — SVG ACTUALISÉ ; export Guyanes EN REVUE, NON INTÉGRÉ ; quatre cellules vides retirées de la copie.'),
   'Fond Jaillot ; grille OCEAN ; masque cyan ; axes verts ; surfaces violettes ; origines et terminaux.',
   ('Courants utilisateur préservés (nd / degrés). Aucun courant ajouté à ESS 105_157 ni COM 107_165.' if integrated54 else 'Courants utilisateur en bleu (nd / degrés), valeurs préservées. COR-B, SUR et surface SUR actualisés ; axe COM ajouté.'),
   'SPR Spruyt ; POU Poumaron ; ESS Essequebe ; BER Berbice ; COR Corretine et B/C ; SUR Suriname ; COM Commewijne.',
   'MRW Marrawini et B en référence hors secteur. Sept bouches de l’export vérifiées, dont deux pour Corretine.']
 if lot==55:
  lines=[('Lot 55 — INTÉGRÉ : Pánuco et directions complémentaires ; quatre cellules vides supprimées.' if integrated55 else 'Lot 55 — REVUE NON INTÉGRÉE : export Panuco ; quatre cellules vides retirées de la copie.'),
   'Fond Jaillot ; grille OCEAN ; masque cyan ; axes verts ; surfaces violettes ; origines et terminaux.',
   'Courants utilisateur en bleu (nd / degrés), valeurs préservées. Jonction SP-B 53_22 vérifiée.',
   'PAN Pánuco et B/C ; TAM Tamesí ; SP San Pedro et B ; SAM Sampoval ; TIS Tispe / ALM Almaria en référence.',
   ('Delta PAN 45_23 / 47_23 sans courant principal conservé ; BR-N Brave North et RV Rivière aux Vaches actualisés.' if integrated55 else 'Delta PAN 45_23 / 47_23 sans courant principal : choix à confirmer ; aucun changement requis au chaînage PAN-B.')]
 if lot==56:
  lines=[('Lot 56 — INTÉGRÉ : export Dulce, cinq vides supprimés ; masque Granda actualisé.' if integrated56 else 'Lot 56 — SVG ACTUALISÉ ; export Dulce EN REVUE, NON INTÉGRÉ ; cinq vides retirés de la copie.'),
   'Fond Jaillot ; grille OCEAN ; masque cyan ; axes verts ; surfaces violettes ; origines et terminaux.',
   'Courants utilisateur en bleu (nd / degrés), valeurs préservées ; cinq bouches et dix raccords vérifiés.',
   'DU Dulce et 1–5 ; PE Pech/B ; XA Xagua/B ; GR Granda ; GU Guaiapo ; YA Yare ; NS N. Segovia/B.',
   ('Bords DU-2 74_38, DU-5 75_41, NS-B 86_62 confirmés ; directions PE 77_43 et NS 85_64 corrigées.' if integrated56 else 'Bords à confirmer : DU-2 74_38, DU-5 75_41, NS-B 86_62 ; débords Granda hors masque à examiner.')]
 if lot==57:
  lines=[('Lot 57 — INTÉGRÉ : Florida, surface Spirito Sancto, masque actualisé ; trois vides supprimés.' if integrated57 else 'Lot 57 — SVG ACTUALISÉ ; export Florida EN REVUE, NON INTÉGRÉ ; trois vides retirés de la copie.'),
   'Fond Jaillot ; grille OCEAN ; masque cyan ; axes verts ; surface violette ; terminaux ; courants bleus (nd / degrés).',
   'MP Marpequeue ; YE Yellow ; DC del Canaveral ; FL Flores ; NI Nieves ; OC Ochlockonee ; SM St Marks.',
   'SS Spirito Sancto ; MA May ; AC Arba de Canaveral. Dix bouches cohérentes ; aucune connexion entre ces bassins.',
   ('SS 19_70 couvert par la surface terminale ; NI 16_58 à 45° ; bouches et tracés préservés.' if integrated57 else 'Reste SS 19_70 à 1,93 px de l’axe ; NI 16_58 corrigé à 45° ; tracés MP et SS actualisés.')]
 if lot==58:
  lines=[('Lot 58 — INTÉGRÉ : affluents Mississippi ; quatre cellules vides supprimées.' if integrated58 else 'Lot 58 — REVUE NON INTÉGRÉE : affluents Mississippi ; quatre vides retirés de la copie export.'),
   'Fond Jaillot ; grille OCEAN ; masque cyan ; axes verts ; surfaces Mississippi violettes en référence ; courants bleus (nd / degrés).',
   'OC Ochio/B ; SA Sablomuere/B/C ; OU Ouachita ; MS Mississippi en référence, données préservées.',
   'Neuf raccords vérifiés ; SA 25_17 corrigé à 96° ; aucune bouche maritime propre aux affluents.',
   ('Bords confirmés : OC 9_36 / 9_39, OC-B 12_28 / 12_29, SA 20_16.' if integrated58 else 'Bords à confirmer : OC 9_36 / 9_39, OC-B 12_28 / 12_29, SA 20_16.')]
 if lot==59:
  lines=['Lot 59 — DERNIÈRE PASSE INTÉGRÉE : sept affectations et trois absences confirmées ; trois vides supprimés.',
   'Fond Jaillot ; grille OCEAN ; masque cyan ; axes verts ; surface violette ; courants natifs bleus (nd / degrés).',
   'BA Barania ; BR Brave North ; CA Carrizal ; CO Coyuquilla ; YO de los Yopes ; LAC Maracaibo ; ME Meracaybo.',
   'PA Pato ; TE Testa ; VE Vergues ; AU Auzuelos et CH Chama en référence. Aucune valeur physique inventée.',
   'Absences LAC 92_119 / 92_120 et VE 94_69 conservées ; masque et SVG inchangés.']
 f=font
 while max(sd.textbbox((0,0),v,font=f)[2] for v in lines)>im.width-20:f=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',f.size-1)
 for j,v in enumerate(lines):sd.text((10,7+j*29),v,font=f,fill='#333333')
 sheet.paste(im,(0,160));sheet.save(base/'Controles'/name.replace('lot-44',f'lot-{lot}'))
if lot==59:
 import gzip
 with gzip.open(out/'avant-integration.json.gz','rt',encoding='utf-8') as f:archive=json.load(f)
 oldtext=archive['natif'];priorcells=json.loads(oldtext[oldtext.index('{'):oldtext.rfind('}')+1])['cells']
 groups=[('brave',['32_18']),('barania',['50_9']),('pacifique',['58_17','64_14']),('carrizal',['67_31']),('maracaibo',['92_119','92_120','101_119']),('pato',['114_132','115_129','115_134']),('testa',['92_49']),('vergues',['94_69'])]
 paths=[]
 for name,keys in groups:
  cells=[diag['cells'].get(k) or priorcells[k] for k in keys];bounds=(min(c['x'] for c in cells)-110,min(c['y'] for c in cells)-110,max(c['x'] for c in cells)+110,max(c['y'] for c in cells)+110)
  filename='controle-lot-44-detail-'+name+'.png';view(bounds,3,filename);paths.append(base/'Controles'/filename.replace('lot-44','lot-59'))
 sheet=Image.new('RGB',(1800,2800),'#faf8f2');sd=ImageDraw.Draw(sheet)
 for i,path in enumerate(paths):
  im=Image.open(path);im.thumbnail((890,665));x=i%2*900;y=i//2*700;sd.text((x+5,y+5),path.stem,font=font,fill='#333333');sheet.paste(im,(x,y+30))
 sheet.save(base/'Controles/controle-lot-59.png');print('Contrôle 59 et huit détails produits.');raise SystemExit(0)
if lot==58:
 view((550,250,2050,1470),1.8,'controle-lot-44.png')
 view((1120,310,2020,630),3,'controle-lot-44-detail-ochio.png')
 view((1100,390,1570,640),4,'controle-lot-44-detail-ochio-b.png')
 view((600,700,1100,1230),3,'controle-lot-44-detail-sablomuere.png')
 view((880,1080,1200,1430),4,'controle-lot-44-detail-confluences.png')
 print('Contrôle 58 et quatre détails produits.')
 raise SystemExit(0)
if lot==57:
 view((2100,330,4140,1260),1.5,'controle-lot-44.png')
 view((2100,490,2410,720),4,'controle-lot-44-detail-marpequeue-yellow.png')
 view((2630,360,3010,840),3,'controle-lot-44-detail-nieves.png')
 view((2920,440,3350,850),3,'controle-lot-44-detail-ochlockonee-st-marks.png')
 view((3410,350,3670,890),3,'controle-lot-44-detail-spirito.png')
 view((3830,850,4110,1270),3,'controle-lot-44-detail-atlantique.png')
 print('Contrôle 57 et cinq détails produits.')
 raise SystemExit(0)
if lot==56:
 view((1690,3000,3530,3890),1.8,'controle-lot-44.png')
 view((1720,3090,2320,3360),3,'controle-lot-44-detail-dulce.png')
 view((2010,3200,2320,3520),3,'controle-lot-44-detail-pech.png')
 view((2640,3260,3520,3750),2.5,'controle-lot-44-detail-xagua-yare.png')
 view((2680,3550,3500,3890),3,'controle-lot-44-detail-segovia.png')
 view((2920,3150,3190,3530),3.5,'controle-lot-44-detail-granda-guaiapo.png')
 print('Contrôle 56 et cinq détails produits.')
 raise SystemExit(0)
if lot==55:
 view((550,1270,1320,2580),1.8,'controle-lot-44.png')
 view((550,1280,1100,1860),2.5,'controle-lot-44-detail-amont.png')
 view((965,1810,1285,2160),3.5,'controle-lot-44-detail-delta.png')
 view((680,2170,1260,2390),3,'controle-lot-44-detail-san-pedro.png')
 view((900,2370,1270,2560),4,'controle-lot-44-detail-sampoval.png')
 if integrated55:view((800,1270,1240,1700),3,'controle-lot-44-detail-brave.png')
 print('Contrôle 55 et détails produits.')
 raise SystemExit(0)
if lot==54:
 view((7620,4290,8490,5110),2,'controle-lot-44.png')
 view((7620,4300,7980,4740),3,'controle-lot-44-detail-essequebe.png')
 view((7870,4520,8190,4970),3,'controle-lot-44-detail-corretine.png')
 view((8180,4510,8460,4790),4,'controle-lot-44-detail-suriname.png')
 view((8260,4550,8490,4810),4,'controle-lot-44-detail-marrawini.png')
 print('Contrôle 54 et quatre détails produits.')
 raise SystemExit(0)
if lot==52:
 view((3700,4120,4770,4890),2,'controle-lot-44.png')
 view((3700,4130,4350,4440),3,'controle-lot-44-detail-isthme.png')
 view((3700,4370,3960,4550),4,'controle-lot-44-detail-cocle.png')
 view((4160,4400,4490,4890),3,'controle-lot-44-detail-darien.png')
 view((4440,4390,4770,4560),4,'controle-lot-44-detail-negro.png')
 print('Contrôle 52 et quatre détails produits.')
 raise SystemExit(0)
if lot==51:
 view((2450,3690,3540,4200),2,'controle-lot-44.png')
 view((2450,3700,3050,4120),3,'controle-lot-44-detail-lac.png')
 view((2980,3880,3240,4080),4,'controle-lot-44-detail-interface.png')
 view((3200,3670,3530,4040),3,'controle-lot-44-detail-delta.png')
 view((2680,4000,3420,4200),3,'controle-lot-44-detail-affluents.png')
 print('Contrôle 51 et quatre détails produits.')
 raise SystemExit(0)
if lot in (49,50):
 view((550,250,2050,1470),2,'controle-lot-44.png')
 view((1020,300,1550,630),3,'controle-lot-44-detail-mississippi-b.png')
 view((1450,300,2050,660),2.5,'controle-lot-44-detail-ochio.png')
 view((550,700,1150,1230),2.5,'controle-lot-44-detail-sablomuere.png')
 view((1000,1170,1460,1470),3,'controle-lot-44-detail-delta.png')
 print(f'Contrôle {lot} et quatre détails produits.')
 raise SystemExit(0)
if lot in (47,48):
 view((4620,3860,5700,5090),1.8,'controle-lot-44.png')
 view((4780,3860,5260,4210),3,'controle-lot-44-detail-delta.png')
 view((5200,4080,5630,4580),3,'controle-lot-44-detail-cesar.png')
 view((4780,4100,5510,4660),2.2,'controle-lot-44-detail-raccords.png')
 view((4740,4650,5640,5070),2,'controle-lot-44-detail-carare.png')
 print(f'Contrôle {lot} et quatre détails produits.')
 raise SystemExit(0)
view((5900,4180,7790,5050),2,'controle-lot-44.png')
view((5900,4350,6600,4700),2,'controle-lot-44-detail-bariquicometo-amont.png')
view((6500,4650,7200,4980),2,'controle-lot-44-detail-bariquicometo-aval.png')
view((7000,4200,7750,4470),2,'controle-lot-44-detail-delta.png')
view((7000,4350,7520,4670),2.5,'controle-lot-44-detail-raccords.png')
view((7000,4220,7230,4470),4,'controle-lot-44-detail-uracoa.png')
view((7000,4650,7240,5020),3,'controle-lot-44-detail-surfaces.png')
print(f'Contrôle {lot} et six détails produits.')
