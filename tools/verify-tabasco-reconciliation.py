"""Vérification exhaustive avant/après et rapport des seuls arbitrages restants."""
from pathlib import Path
import json, gzip, hashlib, csv

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Reconciliation-Tabasco'
proof=json.loads((out/'repartition-20-courants.json').read_text(encoding='utf-8'))
sha=lambda b:hashlib.sha256(b).hexdigest()
assert proof['appliquee']
with gzip.open(out/'avant-repartition.json.gz','rt',encoding='utf-8') as f:before=json.load(f)
file=repo/'js/ocean-hex-grid.js';raw=file.read_bytes();s=raw.decode('utf-8');after=json.loads(s[s.index('{'):s.rfind('}')+1])
archive=base/'Audit-OCEAN/Integration-Tabasco-32/avant-integration.json.gz'
svg_for_stage=(base/'pavillon-noir-reference-fluviale.svg').read_bytes()
if archive.exists():
    # Ce test décrit l'étape 30 ; vérifier son instantané scellé, puis laisser
    # verify-integration-tabasco-32.py contrôler la grille actuelle.
    with gzip.open(archive,'rt',encoding='utf-8') as f:historical=json.load(f)
    s=historical['oceanSource'];raw=s.encode('utf-8');after=json.loads(s[s.index('{'):s.rfind('}')+1]);svg_for_stage=historical['svgSource'].encode('utf-8')
assert sha(raw)==proof['sha256OceanApres']
assert sha(svg_for_stage)==proof['svgSha256']
expected=json.loads(json.dumps(before))
for change in proof['changements']:
    current=expected['cells'][change['cellule']]['fluvialCurrents'][change['indexCourant']]
    assert current['courseId']==change['avant']
    current['courseId']=change['apres']
for mouth in expected['fluvialMouths']:
    if mouth['courseId']=='tabasco-r-main':mouth['courseId']={'66_39':'tabasco','66_40':'usumacinta','66_41':'usumacinta-c'}[mouth['cellKey']]
for cid in ['tabasco','usumacinta','usumacinta-c']:expected['fluvialCourses'][cid]['terminalPolicy']={'type':'sea','mouthMode':'single'}
expected['fluvialCourses']['tabasco-r-main']['terminalPolicy']={'type':'unresolved','reason':'Sept courants composites restent à répartir ; leurs embouchures validées sont déjà attribuées aux identités canoniques.'}
assert expected==after,'Mutation non autorisée hors identités/politiques terminales validées.'
assert sum(len(c.get('fluvialCurrents',[])) for c in after['cells'].values())==1594
assert sum(c.get('courseId')=='tabasco-r-main' for cell in after['cells'].values() for c in cell.get('fluvialCurrents',[]))==7
notes={
    '67_38':'Tabasco et Usumacinta B sont tous deux présents. Un ancien courant San Pedro, hors de son tracé actuel ici, est aussi à réconcilier ; ne pas le transférer aveuglément.',
    '67_39':'Usumacinta principal et C se séparent dans cette cellule. Une cellule partagée ne signifie pas un courant commun.',
    '68_39':'Usumacinta principal et B sont tous deux présents. L’ancien courant San Pedro de cette cellule ne suit plus son tracé actuel.',
    '69_38':'San Pedro y San Pablo possède déjà un courant (0,86 nd, 330°). Le transitoire vaut 0,857 nd, 300°. Tabasco manque l’hexagone de 0,23 px : sa proximité ne crée pas une intersection. Proposition : supprimer le transitoire redondant, à confirmer.',
    '70_36':'Tabasco et B traversent la cellule ; B possède déjà un courant. Proposition pour le transitoire : tabasco, sous réserve de validation des courants distincts.',
    '70_37':'Tabasco, B et C traversent la cellule ; B possède déjà un courant. Proposition pour le transitoire : tabasco. Le courant de C reste à définir séparément.',
    '71_36':'Tabasco et C traversent la cellule. Proposition pour le transitoire : tabasco ; un courant distinct pour C reste à définir.'
}
rows=[]
for row in proof['lignes']:
    current=row['avant']
    rows.append({'cellule':row['cellule'],'decision':row['decision'],
        'destinationAppliquee':row['destinationAutomatique'] or '',
        'candidats':'; '.join(row['candidats']),
        'vitesseNdConservee':current.get('speedKnot'),'directionDegConservee':current.get('dirToDeg'),
        'autresCourseId':'; '.join(c['courseId'] for c in row['autresCourants']),
        'note':notes.get(row['cellule'],'Intersection unique ; aucun autre courant de cette cellule modifié.')})
with (out/'repartition-cellules.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
lines=['# Réconciliation Tabasco–Usumacinta — lot 30','',
    '## Résultat appliqué','',
    'Treize des vingt courants transitoires ont une correspondance géométrique unique avec les sept axes du secteur : neuf affectés à tabasco, deux à usumacinta et deux à usumacinta-c. Les trois embouchures validées 66_39/66_40/66_41 portent ces mêmes identités, avec politique sea/single. Sept courants restent sous l’identité transitoire tabasco-r-main ; sa politique terminale est désormais unresolved avec motif explicite.','',
    '**Aucune vitesse, direction, composante de vecteur, position, nature de navigation, autre courant ou géométrie SVG n’a changé. Aucun courant créé, copié ou supprimé.** Les connexions héritées et leurs ancrages restent conservés : leur réconciliation dépend des cellules encore ambiguës. Les anciens mouthCellKey restent une provenance héritée, pas un critère d’attribution.','',
    '## Automatisation employée','',
    'Le script croise les hexagones OCEAN réels avec les axes Tabasco, B, C, Usumacinta, B, C et San Pedro y San Pablo. Les courbes sont densifiées à un pas maximal de 0,1 px. Un courant est réattribué uniquement si un seul axe coupe son hexagone, et si ce cours ne possède pas déjà un courant dans la cellule. Aucun choix selon le cours le plus long, la seule proximité, un sens de courant supposé ou une ancienne cellule d’embouchure.','',
    'Certaines intersections uniques sont courtes (dont 66_41, 68_40, 71_33) : elles restent visibles et quantifiées dans le JSON. Aucun axe n’a été prolongé pour augmenter ce recouvrement. Le dessin SVG validé reste prioritaire et inchangé.','',
    'Une cellule peut contenir plusieurs cours et donc plusieurs courants distincts. La géométrie révèle cette coexistence, mais ne donne pas les vitesses de chaque bras. Les anciennes vitesses/directions ne sont donc pas dupliquées automatiquement. Les contacts et identités ne transmettent pas les conditions OCEAN.','',
    '## Arbitrages restants','',
    '| Cellule | Axes présents | Point à décider |','| --- | --- | --- |']
lines+=['| '+r['cellule']+' | '+r['candidats']+' | '+r['note']+' |' for r in rows if not r['destinationAppliquee']]
lines+=['','Les suggestions pour 69_38 et 70_36/70_37/71_36 restent des propositions : elles ne sont pas appliquées. Il n’est pas nécessaire de modifier ces cellules manuellement dans Zone Editor. Une réponse sur les affectations et, si nécessaire, les vitesses/directions des courants distincts suffit pour appliquer un second passage scripté et refaire le contrôle visuel.','',
    'Les autres erreurs d’affectation du secteur (anciens courants San Pedro hors de son nouveau tracé, couverture de Tabasco C, origine/arrivée de Usumacinta B, ancrages historiques) restent visibles dans l’audit. Ce lot traite les vingt courants transitoires ; il ne certifie pas encore tous les courants de l’ensemble du secteur.','',
    '## Contrôle et reproduction','',
    '- [PNG principal](../../Controles/controle-lot-30.png) et [détail](../../Controles/controle-lot-30-detail.png), ouverts et inspectés. Fond Jaillot, contours exacts des cellules OCEAN, axes verts identifiés, cas en ocre, extrémités et flèches des vecteurs existants ; les flèches ne sont pas recalculées depuis les axes.',
    '- [Table des vingt cellules](repartition-cellules.csv), [décisions et mesures](repartition-20-courants.json), [archive avant répartition](avant-repartition.json.gz).',
    '- Préparation/application : tools/reconcile-tabasco-currents.py --apply. Garde contre le rejeu ; ne pas écraser le suivi existant.',
    '- Rendu : python tools/render-fluvial-review.py --lot30. Aucun SVG modifié.',
    '- Vérification exhaustive : python tools/verify-tabasco-reconciliation.py ; toutes les données après opération sont comparées à l’archive, en n’autorisant que les treize courseId et les embouchures/politiques déclarées.',
    '- Les tests de migration et le vérificateur de l’index tiennent désormais compte de cette étape sectorielle via son manifeste, sans effacer le point de départ historique.',
    '- Index léger et audit régénérés. Navigation surfacique toujours à implémenter dans l’import et le routage. Aucun commit, déploiement ou envoi à Claude.','']
if archive.exists():lines[2:2]=['> Instantané historique du lot 30, vérifié contre son archive. Les sept arbitrages cités ci-dessous ont été traités dans l’export intégré au [lot 32](../Integration-Tabasco-32/INTEGRATION-TABASCO.md) ; aucun courant transitoire ne reste dans la grille actuelle.','']
(out/'RECONCILIATION-TABASCO.md').write_text('\n'.join(lines),encoding='utf-8',newline='\n')
print('OK : instantané historique lot 30 vérifié contre son archive ; état courant traité par le contrôle lot 32.' if archive.exists() else 'OK : 13 affectations et 3 embouchures validées ; 7 arbitrages ; toutes les autres données et le SVG inchangés.')
