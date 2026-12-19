"""Compte les écarts d'affectation sans rouvrir les précisions utilisateur acceptées."""
from pathlib import Path
from collections import Counter
import json,hashlib,sys
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
audit=json.loads((base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'))
assert all(hashlib.sha256((repo.parent/name).read_bytes()).hexdigest()==v for name,v in audit['sourcesSha256'].items())
types={'cellule_du_cours_sans_geometrie_correspondante','geometrie_dans_cellule_sans_courant_du_cours'}
accepted={('balsas-b','57_7'):'Confirmation utilisateur lot 38, axe à 0,374 px.',
 ('candelaria','67_42'):'Confirmation utilisateur lot 33, chenal du masque recoupant la cellule, axe à ~0,29 px.',
 ('copanama','111_164'):'Origine sud confirmée lot 40, axe à 0,795 px.'}
lot46='--lot46' in sys.argv or (base/'Audit-OCEAN/Integration-Orenoque-46/integration-46.json').exists()
if lot46:
 accepted.update({('bariquicometo','110_132'):'Cellule de bord explicitement confirmée par utilisateur.',
  ('capuri','110_141'):'Cellule de bord explicitement confirmée par utilisateur.',
  ('capuri','111_140'):'Cellule de bord explicitement confirmée par utilisateur.',
  ('maryowapaneko','104_150'):'Cellule de bord explicitement confirmée par utilisateur.',
  ('orenoque-b','102_147'):'Terminal avant entrée de surface après coupe autorisée, 0,166 px ; export sans courant approuvé.',
  ('maryowapaneko','101_149'):'Terminal avant entrée de surface après coupe autorisée, 0,681 px ; export sans courant approuvé.',
  ('uracoa','101_144'):'Terminal de 0,375 px dans la cellule réceptrice Europa, raccord intercellulaire approuvé.'})
 surface_cells=['101_146','101_153','102_150','98_149','98_150','98_151','99_148','99_149','99_150','99_151','99_152','99_153','99_154','99_155']
 for cell in surface_cells:
  hit=[o for o in audit['objets'] if o['courseId']=='orenoque' and cell in o['cellulesGeometriques']]
  assert hit and all(o['geometrie']=='surface' for o in hit),cell
  accepted[('orenoque',cell)]='Recouvrement purement surfacique de largeur/delta ; absence de courant conservée dans l’export approuvé, aucune vitesse imposée.'
lot48=(base/'Audit-OCEAN/Integration-Madalena-48/integration-48.json').exists()
if lot48:
 accepted.update({('grande-de-la-madalena-b','93_101'):'Export et intégration validés utilisateur ; écart de bord axial0,162 px conservé sans redessin.',
  ('grande-de-la-madalena-c','113_103'):'Export et intégration validés utilisateur ; écart de bord axial0,045 px conservé sans redessin.'})
 for cell in ['91_99','91_100','99_98']:
  hit=[o for o in audit['objets'] if o['courseId']=='grande-de-la-madalena' and cell in o['cellulesGeometriques']]
  assert hit and all(o['geometrie']=='surface' for o in hit),cell
  accepted[('grande-de-la-madalena',cell)]='Surface de largeur/delta utilisateur ; absence de courant conservée dans l’export approuvé, aucune valeur inventée.'
lot51=(base/'Audit-OCEAN/Integration-Nicaragua-51/integration-51.json').exists()
if lot51:
 accepted.update({('trigu','89_68'):'Confirmation explicite utilisateur lot51 ; axe à0,881 px, courant conservé.',
  ('yayrepo','89_65'):'Confirmation explicite utilisateur lot51 ; axe à0,680 px, courant conservé.',
  ('colorado-bras-1','91_67'):'Amorce axiale3,869 px ; fork intercellulaire91_67→91_68 de l’export approuvé, pas de courant ajouté.',
  ('lac-nicaragua-bras-4','90_58'):'Terminal3,654 px ; jonction intercellulaire89_57→90_58 de l’export approuvé, pas de courant ajouté.'})
 for cid,cell in [('colorado','90_66'),('colorado','92_62'),('colorado','93_61'),('lac-nicaragua','89_57'),('lac-nicaragua','93_57')]:
  hit=[o for o in audit['objets'] if o['courseId']==cid and cell in o['cellulesGeometriques']]
  assert hit and all(o['geometrie']=='surface' for o in hit),(cid,cell)
  accepted[(cid,cell)]='Export approuvé lot51 ; consigne explicite de ne pas ajouter de courants aux surfaces.'
panama52Integration=(base/'Audit-OCEAN/Integration-Panama-52/integration-52.json').exists()
if panama52Integration:
 for cid,cell in [('grande-de-cocle','103_76'),('negro','103_91'),('tuira','108_87'),('tuira','109_86')]:
  accepted[(cid,cell)]='Affectation explicitement confirmée par utilisateur au lot52 ; masque navigable recoupant la cellule, tracé conservé.'
 accepted[('tuquesa','106_87')]='Terminal3,536 px dans la cellule réceptrice ; raccord intercellulaire105_87→106_87 approuvé, sans courant ajouté.'
cleanup53=(base/'Audit-OCEAN/Triage-automatique-53/integration-53.json').exists()
if cleanup53:
 accepted[('coyuquilla','61_14')]='Faux positif d’échantillonnage : traversée Bézier exacte0,002240557 px, témoin strictement intérieur vérifié sans tolérance, preuve lot53.'
 for cell in ['30_26','31_25','32_24']:
  hit=[o for o in audit['objets'] if o['courseId']=='mississippi' and cell in o['cellulesGeometriques']]
  assert hit and all(o['geometrie']=='surface' for o in hit),cell
  accepted[('mississippi',cell)]='Delta purement surfacique ; absence de courant déjà présente dans l’export Mississippi50 approuvé, aucune valeur à inventer.'
guyanes54Integration=(base/'Audit-OCEAN/Integration-Guyanes-54/integration-54.json').exists()
if guyanes54Integration:
 accepted[('corretine','111_161')]='Affectation de bord explicitement confirmée par utilisateur au lot54, écart axial0,679 px ; aucun déplacement de tracé.'
 hit=[o for o in audit['objets'] if o['courseId']=='essequebe' and '105_157' in o['cellulesGeometriques']]
 assert hit and all(o['geometrie']=='surface' for o in hit)
 accepted[('essequebe','105_157')]='Absence de courant explicitement confirmée lot54 ; recouvrement purement surfacique0,438 px².'
 accepted[('commewijne','107_165')]='Absence de courant explicitement confirmée lot54 ; recouvrement surfacique et terminal axial1,358 px dans la surface réceptrice Suriname.'
panuco55=(base/'Audit-OCEAN/Integration-Panuco-55/integration-55.json').exists()
if panuco55:
 for cid,cell in [('panuco','36_15'),('panuco','39_15'),('san-pedro','53_16')]:
  accepted[(cid,cell)]='Affectation de bord conservée dans l’export final dont l’intégration est autorisée au lot55 ; aucun déplacement d’axe.'
 for cell in ['45_23','47_23']:
  hit=[o for o in audit['objets'] if o['courseId']=='panuco' and cell in o['cellulesGeometriques']]
  assert hit and all(o['geometrie']=='surface' for o in hit)
  accepted[('panuco',cell)]='Surface sans courant principal conservée dans l’export final autorisé lot55 ; courant B47_23 et interface préservés.'
rows=[r for r in audit['conflits'] if r['type'] in types]
dulce56Integration=(base/'Audit-OCEAN/Integration-Dulce-56/integration-56.json').exists()
if dulce56Integration:
 for cid,cell in [('dulce-2','74_38'),('dulce-5','75_41'),('n-segovia-b','86_62')]:accepted[(cid,cell)]='Affectation de bord explicitement confirmée par utilisateur au lot56, sans redessin.'
affluents58=(base/'Audit-OCEAN/Integration-Affluents-Mississippi-58/integration-58.json').exists()
if affluents58:
 for cid,cell in [('ochio','9_36'),('ochio','9_39'),('ochio-b','12_28'),('ochio-b','12_29'),('sablomuere','20_16')]:accepted[(cid,cell)]='Affectation de bord explicitement confirmée par utilisateur au lot58, tracé conservé.'
final59=(base/'Audit-OCEAN/Cloture-OCEAN-59/integration-59.json').exists()
if final59:
 for cid,cell in [('barania','50_9'),('brave-north','32_18'),('coyuquilla','64_14'),('meracaybo','101_119'),('pato','114_132'),('pato','115_129'),('testa','92_49')]:accepted[(cid,cell)]='Affectation de bord explicitement confirmée par utilisateur à la clôture59 ; tracé et masque conservés.'
 for cell in ['92_119','92_120']:accepted[('lac-maracaibo',cell)]='Surface sans courant explicitement confirmée par utilisateur à la clôture59 ; aucune vitesse inventée.'
 accepted[('vergues','94_69')]='Absence de courant explicitement confirmée sur le faible passage axial à la clôture59 ; courant Auzuelos préservé.'
confirmed=[{**r,'decisionUtilisateur':accepted[(r['courseId'],r['cellule'])]} for r in rows if (r['courseId'],r['cellule']) in accepted]
pending=[r for r in rows if (r['courseId'],r['cellule']) not in accepted]
counts=Counter(r['type'] for r in pending)
result={'auditSourceSha256':hashlib.sha256((base/'Audit-OCEAN/audit-complet.json').read_bytes()).hexdigest(),
 'diagnosticsBruts':len(audit['conflits']),'comptagesBruts':audit['comptages'],'ecartsAffectationBruts':len(rows),
 'precisionsDejaValidees':confirmed,'ecartsAffectationRestantAExaminer':len(pending),'repartitionRestante':dict(counts),
 'coursOuBrasConcernes':len({r['courseId'] for r in pending}),'cellulesDistinctesConcernees':len({r['cellule'] for r in pending}),
 'embouchuresEnConflit':sum(v for k,v in audit['comptages'].items() if k.startswith('embouchure_')),
 'connexionsSansContact':audit['comptages'].get('connexion_sans_contact',0),
 'note':'Un écart représente une association cours/cellule, pas un fleuve ni une décision indépendante. Les diagnostics de géométrie/masque et cellules sans tracé se recouvrent ; ne pas sommer les catégories comme des arbitrages.',
 'ecartsRestants':pending}
mask47=base/'Audit-OCEAN/Revue-export-Madalena-47/masque-nettoyage-47.json'
lot49=(base/'Audit-OCEAN/Integration-Mississippi-49/integration-49.json').exists()
lot50=(base/'Audit-OCEAN/Integration-Mississippi-50/integration-50.json').exists()
lot52=(base/'Audit-OCEAN/Revue-export-Panama-52/revision-52.json').exists()
lot54=(base/'Audit-OCEAN/Revue-export-Guyanes-54/revision-54.json').exists()
lot56=(base/'Audit-OCEAN/Revue-export-Dulce-56/revision-56.json').exists()
floride57=(base/'Audit-OCEAN/Revue-export-Floride-57/revision-57.json').exists()
floride57Integration=(base/'Audit-OCEAN/Integration-Floride-57/integration-57.json').exists()
masque60=(base/'Audit-OCEAN/Masque-60/masque-60.json').exists()
masque61=(base/'Audit-OCEAN/Masque-61/masque-61.json').exists()
out=base/('Audit-OCEAN/Masque-61' if masque61 else 'Audit-OCEAN/Masque-60' if masque60 else 'Audit-OCEAN/Cloture-OCEAN-59' if final59 else 'Audit-OCEAN/Integration-Affluents-Mississippi-58' if affluents58 else 'Audit-OCEAN/Integration-Floride-57' if floride57Integration else 'Audit-OCEAN/Revue-export-Floride-57' if floride57 else 'Audit-OCEAN/Integration-Dulce-56' if dulce56Integration else 'Audit-OCEAN/Revue-export-Dulce-56' if lot56 else 'Audit-OCEAN/Integration-Panuco-55' if panuco55 else 'Audit-OCEAN/Integration-Guyanes-54' if guyanes54Integration else 'Audit-OCEAN/Revue-export-Guyanes-54' if lot54 else 'Audit-OCEAN/Triage-automatique-53' if cleanup53 else 'Audit-OCEAN/Integration-Panama-52' if panama52Integration else 'Audit-OCEAN/Revue-export-Panama-52' if lot52 else 'Audit-OCEAN/Integration-Nicaragua-51' if lot51 else 'Audit-OCEAN/Integration-Mississippi-50' if lot50 else 'Audit-OCEAN/Integration-Mississippi-49' if lot49 else 'Audit-OCEAN/Integration-Madalena-48' if lot48 else 'Audit-OCEAN/Revue-export-Madalena-47' if mask47.exists() else 'Audit-OCEAN/Integration-Orenoque-46' if lot46 else 'Audit-OCEAN/Integration-Ovarabiche-42');assert out.exists()
if lot46:
 sector=json.loads((base/'Audit-OCEAN/Integration-Orenoque-46/integration-46.json').read_text(encoding='utf-8'))['secteur']
 assert len(confirmed)==(73 if final59 else 63 if affluents58 else 58 if dulce56Integration else 55 if panuco55 else 50 if guyanes54Integration else 47 if cleanup53 else 43 if panama52Integration else 38 if lot51 else 29 if lot48 else 24)
 if lot48:sector+=json.loads((base/'Audit-OCEAN/Integration-Madalena-48/integration-48.json').read_text(encoding='utf-8'))['secteur']
 if lot51:sector+=json.loads((base/'Audit-OCEAN/Integration-Nicaragua-51/integration-51.json').read_text(encoding='utf-8'))['secteur']
 if panama52Integration:sector+=json.loads((base/'Audit-OCEAN/Integration-Panama-52/integration-52.json').read_text(encoding='utf-8'))['secteur']
 if guyanes54Integration:sector+=json.loads((base/'Audit-OCEAN/Integration-Guyanes-54/integration-54.json').read_text(encoding='utf-8'))['secteur']
 if panuco55:sector+=json.loads((base/'Audit-OCEAN/Integration-Panuco-55/integration-55.json').read_text(encoding='utf-8'))['secteur']
 if dulce56Integration:sector+=json.loads((base/'Audit-OCEAN/Integration-Dulce-56/integration-56.json').read_text(encoding='utf-8'))['secteur']
 if floride57Integration:sector+=json.loads((base/'Audit-OCEAN/Integration-Floride-57/integration-57.json').read_text(encoding='utf-8'))['secteur']
 if affluents58:sector+=json.loads((base/'Audit-OCEAN/Integration-Affluents-Mississippi-58/integration-58.json').read_text(encoding='utf-8'))['secteur']
 if final59:sector+=json.loads((base/'Audit-OCEAN/Cloture-OCEAN-59/integration-59.json').read_text(encoding='utf-8'))['secteur']
 assert not any(r['courseId'] in sector for r in pending),'Écart sectoriel non qualifié.'
 result['classificationDiagnosticsValides']={'precisionsUtilisateurHistoriquesEtDeBord':34 if final59 else 27 if affluents58 else 22 if dulce56Integration else 19 if panuco55 else 16 if guyanes54Integration else 15 if panama52Integration else 11 if lot51 else 9 if lot48 else 7,'terminauxInterfaces':7 if guyanes54Integration else 6 if panama52Integration else 5 if lot51 else 3,'recouvrementsPurementSurfaciques':30 if final59 else 28 if panuco55 else 26 if guyanes54Integration else 25 if cleanup53 else 22 if lot51 else 17 if lot48 else 14}
if final59:result['classificationDiagnosticsValides']['passagesAxiauxSansCourantConfirmes']=1
if cleanup53:result['classificationDiagnosticsValides']['traverseeGeometriqueExacte']=1
(out/'bilan-restant.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['ecartsRestants','precisionsDejaValidees','comptagesBruts','note']},ensure_ascii=False))
