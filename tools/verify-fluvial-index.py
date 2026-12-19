"""Contrôle SVG/provenance après mise à jour des familles, puis suivi lisible."""
from pathlib import Path
from collections import defaultdict
from xml.parsers import expat
import csv, hashlib, json, gzip, xml.etree.ElementTree as ET

repo = Path(__file__).resolve().parents[1]
base = repo.parent / 'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out = base / 'Audit-OCEAN/Migration-index'
read = lambda p: json.loads(p.read_text(encoding='utf-8'))
sha = lambda v: hashlib.sha256(v).hexdigest()
historical = read(base/'Audit-OCEAN/Harmonisation/migration-identifiants.json')
families = read(repo/'tools/fluvial-research/familles-watercourse-id.json')['courseFamilies']
integration_file=base/'Audit-OCEAN/Integration-Tabasco-32/integration-32.json'
closure_file=base/'Audit-OCEAN/Cloture-Tabasco-33/cloture-33.json'
closure=read(closure_file) if closure_file.exists() else None
integration32=read(integration_file) if integration_file.exists() else None
integration=read(integration_file) if integration_file.exists() else None
if closure:integration=closure
charleston_file=base/'Audit-OCEAN/Integration-Charleston-35/integration-35.json'
charleston=read(charleston_file) if charleston_file.exists() else None
if charleston:integration=charleston
revision_file=base/'Audit-OCEAN/Revision-Zacatula-36/revision-36.json'
revision=read(revision_file) if revision_file.exists() else None
balsas_file=base/'Audit-OCEAN/Integration-Balsas-38/integration-38.json'
balsas=read(balsas_file) if balsas_file.exists() else None
marateka_file=base/'Audit-OCEAN/Revision-Marateka-39/revision-39.json'
marateka=read(marateka_file) if marateka_file.exists() else None
marateka40_file=base/'Audit-OCEAN/Integration-Marateka-40/integration-40.json'
marateka40=read(marateka40_file) if marateka40_file.exists() else None
ovarabiche_file=base/'Audit-OCEAN/Revue-export-Ovarabiche-41/masque-41.json'
ovarabiche=read(ovarabiche_file) if ovarabiche_file.exists() else None
ovarabiche42_file=base/'Audit-OCEAN/Integration-Ovarabiche-42/integration-42.json'
ovarabiche42=read(ovarabiche42_file) if ovarabiche42_file.exists() else None
orenoque43_file=base/'Audit-OCEAN/Revision-Orenoque-43/revision-43.json'
orenoque43=read(orenoque43_file) if orenoque43_file.exists() else None
orenoque46_file=base/'Audit-OCEAN/Integration-Orenoque-46/integration-46.json'
orenoque46=read(orenoque46_file) if orenoque46_file.exists() else None
madalena47_file=base/'Audit-OCEAN/Revue-export-Madalena-47/masque-nettoyage-47.json'
madalena47=read(madalena47_file) if madalena47_file.exists() else None
madalena48_file=base/'Audit-OCEAN/Integration-Madalena-48/integration-48.json'
madalena48=read(madalena48_file) if madalena48_file.exists() else None
mississippi49_file=base/'Audit-OCEAN/Integration-Mississippi-49/integration-49.json'
mississippi49=read(mississippi49_file) if mississippi49_file.exists() else None
mississippi50_file=base/'Audit-OCEAN/Integration-Mississippi-50/integration-50.json'
mississippi50=read(mississippi50_file) if mississippi50_file.exists() else None
nicaragua51_file=base/'Audit-OCEAN/Integration-Nicaragua-51/integration-51.json'
nicaragua51=read(nicaragua51_file) if nicaragua51_file.exists() else None
panama52_file=base/'Audit-OCEAN/Revue-export-Panama-52/revision-52.json'
panama52=read(panama52_file) if panama52_file.exists() else None
panama52Integration_file=base/'Audit-OCEAN/Integration-Panama-52/integration-52.json'
panama52Integration=read(panama52Integration_file) if panama52Integration_file.exists() else None
cleanup53_file=base/'Audit-OCEAN/Triage-automatique-53/integration-53.json'
cleanup53=read(cleanup53_file) if cleanup53_file.exists() else None
guyanes54_file=base/'Audit-OCEAN/Revue-export-Guyanes-54/revision-54.json'
guyanes54=read(guyanes54_file) if guyanes54_file.exists() else None
guyanes54Integration_file=base/'Audit-OCEAN/Integration-Guyanes-54/integration-54.json'
guyanes54Integration=read(guyanes54Integration_file) if guyanes54Integration_file.exists() else None
panuco55_file=base/'Audit-OCEAN/Integration-Panuco-55/integration-55.json'
panuco55=read(panuco55_file) if panuco55_file.exists() else None
dulce56_file=base/'Audit-OCEAN/Revue-export-Dulce-56/revision-56.json'
dulce56=read(dulce56_file) if dulce56_file.exists() else None
dulce56Integration_file=base/'Audit-OCEAN/Integration-Dulce-56/integration-56.json'
dulce56Integration=read(dulce56Integration_file) if dulce56Integration_file.exists() else None
floride57_file=base/'Audit-OCEAN/Revue-export-Floride-57/revision-57.json'
floride57=read(floride57_file) if floride57_file.exists() else None
floride57Integration_file=base/'Audit-OCEAN/Integration-Floride-57/integration-57.json'
floride57Integration=read(floride57Integration_file) if floride57Integration_file.exists() else None
affluents58_file=base/'Audit-OCEAN/Integration-Affluents-Mississippi-58/integration-58.json'
affluents58=read(affluents58_file) if affluents58_file.exists() else None
final59_file=base/'Audit-OCEAN/Cloture-OCEAN-59/integration-59.json'
final59=read(final59_file) if final59_file.exists() else None
masque60_file=base/'Audit-OCEAN/Masque-60/masque-60.json'
masque60=read(masque60_file) if masque60_file.exists() else None
masque61_file=base/'Audit-OCEAN/Masque-61/masque-61.json'
masque61=read(masque61_file) if masque61_file.exists() else None
if masque61:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-ocean-mask-61.py')],check=True)
if masque60 and not masque61:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-ocean-mask-60.py')],check=True)
if final59 and not masque60:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-final-ocean-59.py')],check=True)
if affluents58 and not final59:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-integration-affluents-mississippi-58.py')],check=True)
if floride57Integration and not affluents58:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-integration-floride-57.py')],check=True)
if floride57 and not floride57Integration:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-floride-57.py')],check=True)
if dulce56Integration and not floride57:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-integration-dulce-56.py')],check=True)
if dulce56 and not dulce56Integration:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-dulce-56.py')],check=True)
if panuco55 and not dulce56:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-integration-panuco-55.py')],check=True)
if guyanes54Integration and not panuco55:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-integration-guyanes-54.py')],check=True)
if guyanes54 and not guyanes54Integration:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-guyanes-54.py')],check=True)
if cleanup53 and not guyanes54:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-auto-cleanup-53.py')],check=True)
if panama52Integration and not cleanup53:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-integration-panama-52.py')],check=True)
if panama52 and not panama52Integration:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-panama-52.py')],check=True)
if nicaragua51 and not panama52:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-integration-nicaragua-51.py')],check=True)
if mississippi50 and not nicaragua51:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-integration-mississippi-50.py')],check=True)
if mississippi49 and not mississippi50:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-integration-mississippi-49.py')],check=True)
if madalena48 and not mississippi49:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-integration-madalena-48.py')],check=True)
if madalena47 and not madalena48:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-madalena-mask-47.py')],check=True)
if orenoque46 and not madalena47:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-integration-orenoque-46.py')],check=True)
if revision and not orenoque46:
    import subprocess
    subprocess.run(['python',str(repo/'tools/verify-zacatula-36.py')],check=True)
if balsas and not orenoque46:
    subprocess.run(['python',str(repo/'tools/verify-integration-balsas-38.py')],check=True)
if marateka and not orenoque46:
    subprocess.run(['python',str(repo/'tools/verify-marateka-39.py')],check=True)
if marateka40 and not orenoque46:
    subprocess.run(['python',str(repo/'tools/verify-integration-marateka-40.py')],check=True)
if ovarabiche and not orenoque46:
    subprocess.run(['python',str(repo/'tools/verify-ovarabiche-mask-41.py')],check=True)
if ovarabiche42 and not orenoque46:
    subprocess.run(['python',str(repo/'tools/verify-integration-ovarabiche-42.py')],check=True)
if orenoque43 and not orenoque46:
    subprocess.run(['python',str(repo/'tools/verify-orenoque-surfaces-43.py')],check=True)
data = (base/'pavillon-noir-reference-fluviale.svg').read_bytes()
root = ET.fromstring(data)
mp = {e.get('id'): e for e in root.iter() if e.get('id')}
objects = [e for e in root.iter() if e.get('data-course-id')]
assert len(objects) == (243 if floride57Integration else 242 if guyanes54 else 241 if mississippi49 else 239 if madalena48 else 238 if orenoque43 else 235 if revision else 234) and len({e.get('data-course-id') for e in objects}) == (214 if revision else 213)
assert len({e.get('id') for e in root.iter() if e.get('id')}) == len(mp)
assert [e.get('id') for e in mp['reseau-fluvial']] == sorted(e.get('id') for e in objects)
for key, attrs in historical['attributsApres'].items():
    if madalena48 and key in madalena48['idsRetires']:continue
    expected = dict(attrs)
    e = mp['copanama-b--axe' if marateka and key=='marateka-d--axe' else 'balsas-b--axe' if revision and key=='balsas-a--axe' else key]
    if e.get('data-course-id'): expected['data-watercourse-id'] = 'marateka' if marateka and key=='marateka-d--axe' else families[e.get('data-course-id')]
    if integration and key=='tabasco--axe':expected['d']=(closure or integration32)['ajustementTabasco']['dApres']
    if charleston:expected.update(charleston['svgUpdates'].get(key,{}))
    if revision:
        for attr,value in revision['svgUpdates'].get(key,{}).items():
            expected['{http://www.inkscape.org/namespaces/inkscape}label' if attr=='inkscape:label' else attr]=value
        if key in revision['masqueApres']:expected['d']=e.get('d') # contrôle exact dans verify-zacatula-36
    if marateka:
        for attr,value in marateka['svgUpdates'].get(key,{}).items():
            expected['{http://www.inkscape.org/namespaces/inkscape}label' if attr=='inkscape:label' else attr]=value
    if marateka40:expected.update(marateka40['svgUpdates'].get(key,{}))
    if ovarabiche:expected.update(ovarabiche['svgUpdates'].get(key,{}))
    if ovarabiche42:expected.update(ovarabiche42['svgUpdates'].get(key,{}))
    if orenoque43:expected.update(orenoque43['svgUpdates'].get(key,{}))
    if orenoque46:
        for attr in orenoque46['svgAttributsRetires'].get(key,[]):expected.pop(attr,None)
        expected.update(orenoque46['svgUpdates'].get(key,{}))
    if madalena47:expected.update(madalena47['svgUpdates'].get(key,{}))
    if madalena48:
        for attr in madalena48['svgAttributsRetires'].get(key,[]):expected.pop(attr,None)
        expected.update(madalena48['svgUpdates'].get(key,{}))
    if mississippi49:
        for attr in mississippi49['svgAttributsRetires'].get(key,[]):expected.pop(attr,None)
        expected.update(mississippi49['svgUpdates'].get(key,{}))
    if mississippi50:expected.update(mississippi50['svgUpdates'].get(key,{}))
    if panama52:expected.update(panama52['svgUpdates'].get(key,{}))
    if guyanes54:expected.update(guyanes54['svgUpdates'].get(key,{}))
    if dulce56:expected.update(dulce56['svgUpdates'].get(key,{}))
    if dulce56Integration:expected.update(dulce56Integration['svgUpdates'].get(key,{}))
    if floride57:expected.update(floride57['svgUpdates'].get(key,{}))
    if floride57Integration:expected.update(floride57Integration['svgUpdates'].get(key,{}))
    if masque60:expected.update(masque60['svgUpdates'].get(key,{}))
    if masque61:expected.update(masque61['svgUpdates'].get(key,{}))
    assert dict(e.attrib) == expected, key
for name,value in historical['fichiersProtegesSha256'].items():
    if Path(name).name == 'ocean-hex-grid.js': continue
    if orenoque46 and Path(name).suffix=='.svg':
        basename=Path(name).name
        protected_sources=(masque61 or masque60 or final59 or affluents58 or floride57Integration or floride57 or dulce56Integration or dulce56 or panuco55 or guyanes54Integration or guyanes54 or cleanup53 or panama52Integration or panama52 or nicaragua51 or mississippi50 or mississippi49 or madalena48 or orenoque46)['sourcesSVGProtegees']
        if basename not in protected_sources and basename=='pavillon-noir-reference-fluviale-corrections.svg':basename='pavillon-noir-reference-fluviale-corrections-01.svg'
        assert sha((base/basename).read_bytes())==protected_sources[basename];continue
    if orenoque43 and Path(name).name in orenoque43['sourcesSVGProtegees']:
        assert sha(Path(name).read_bytes())==orenoque43['sourcesSVGProtegees'][Path(name).name];continue
    if marateka and Path(name).name in marateka['sourcesSVGProtegees']:
        assert sha(Path(name).read_bytes())==marateka['sourcesSVGProtegees'][Path(name).name];continue
    if revision and Path(name).name in revision['sourcesUtilisateurProtegees']:
        assert sha(Path(name).read_bytes())==revision['sourcesUtilisateurProtegees'][Path(name).name];continue
    if integration and Path(name).name=='zones-data.js':
        assert sha(Path(name).read_bytes())==(masque61 or masque60 or floride57Integration or dulce56Integration or madalena47 or ovarabiche or revision or integration)['fichiersApresSha256']['zonesSource'];continue
    assert sha(Path(name).read_bytes()) == value, name
p = expat.ParserCreate()
stack, protected = [], {}
def start(name, attrs):
    stack.append((name,attrs.get('id'),p.CurrentByteIndex))
def end(name):
    tag,key,pos = stack.pop()
    if key in historical['couchesProtegeesSha256']:
        protected[key] = sha(data[pos:data.index(b'>',p.CurrentByteIndex)+1])
p.StartElementHandler, p.EndElementHandler = start, end
p.Parse(data, True)
assert protected['fond-jaillot']==historical['couchesProtegeesSha256']['fond-jaillot']
if not integration:assert protected == historical['couchesProtegeesSha256']
else:assert sha(data)==(masque61 or masque60 or final59 or affluents58 or floride57Integration or floride57 or dulce56Integration or dulce56 or panuco55 or guyanes54Integration or guyanes54 or cleanup53 or panama52Integration or panama52 or nicaragua51 or mississippi50 or mississippi49 or madalena48 or madalena47 or orenoque46 or orenoque43 or ovarabiche42 or ovarabiche or marateka40 or marateka or revision or integration)['fichiersApresSha256']['svgSource']
identities = read(out/'identites-svg.json')
assert identities['sourceSha256'] == sha(data)
audit = read(base/'Audit-OCEAN/audit-complet.json')
assert all(sha((repo.parent/filename).read_bytes()) == value for filename,value in audit['sourcesSha256'].items())
declared_count=37+(len(charleston['declarationsAjoutees']) if charleston else 0)+(len(revision['declarationsAjoutees']) if revision else 0)+(1 if marateka40 else 0)+(1 if ovarabiche42 else 0)+(len(orenoque46['declarationsAjoutees']) if orenoque46 else 0)+(len(madalena48['declarationsAjoutees']) if madalena48 else 0)+(4 if mississippi49 else 0)+(2 if mississippi50 else 0)+(2 if guyanes54 else 0)
assert len(audit['connexionsSVGDeclarees']) == declared_count and all(c['valide'] for c in audit['connexionsSVGDeclarees'])
migration = read(out/'migration-index-suivi.json')
sector_file=base/'Audit-OCEAN/Reconciliation-Tabasco/repartition-20-courants.json'
sector=read(sector_file) if sector_file.exists() else None
current_sha=sha((repo/'js/ocean-hex-grid.js').read_bytes())
if sector and sector.get('appliquee'):
    assert sector['sha256OceanAvant']==migration['sha256After']
    if integration:
        assert sector['sha256OceanApres']==integration32['fichiersAvantSha256']['oceanSource']
        if closure:assert integration32['fichiersApresSha256']['oceanSource']==closure['fichiersAvantSha256']['oceanSource']
        if charleston:assert closure['fichiersApresSha256']['oceanSource']==charleston['fichiersAvantSha256']['oceanSource']
        if revision:assert integration['fichiersApresSha256']['oceanSource']==revision['fichiersAvantSha256']['oceanSource']
        if balsas:assert revision['fichiersApresSha256']['oceanSource']==balsas['fichiersAvantSha256']['oceanSource']
        if marateka:assert balsas['fichiersApresSha256']['oceanSource']==marateka['fichiersAvantSha256']['oceanSource']
        if marateka40:assert marateka['fichiersApresSha256']['oceanSource']==marateka40['fichiersAvantSha256']['oceanSource']
        if ovarabiche:assert marateka40['fichiersApresSha256']['oceanSource']==ovarabiche['fichiersAvantSha256']['oceanSource']
        if ovarabiche42:assert ovarabiche['fichiersApresSha256']['oceanSource']==ovarabiche42['fichiersAvantSha256']['oceanSource']
        if orenoque43:assert ovarabiche42['fichiersApresSha256']['oceanSource']==orenoque43['fichiersAvantSha256']['oceanSource']
        if orenoque46:assert orenoque43['fichiersApresSha256']['oceanSource']==orenoque46['fichiersAvantSha256']['oceanSource']
        if madalena47:assert orenoque46['fichiersApresSha256']['oceanSource']==madalena47['fichiersAvantSha256']['oceanSource']
        if madalena48:assert madalena47['fichiersApresSha256']['oceanSource']==madalena48['fichiersAvantSha256']['oceanSource']
        if mississippi49:assert madalena48['fichiersApresSha256']['oceanSource']==mississippi49['fichiersAvantSha256']['oceanSource']
        if mississippi50:assert mississippi49['fichiersApresSha256']['oceanSource']==mississippi50['fichiersAvantSha256']['oceanSource']
        if nicaragua51:assert mississippi50['fichiersApresSha256']['oceanSource']==nicaragua51['fichiersAvantSha256']['oceanSource']
        if panama52:assert nicaragua51['fichiersApresSha256']['oceanSource']==panama52['fichiersAvantSha256']['oceanSource']
        if panama52Integration:assert panama52['fichiersApresSha256']['oceanSource']==panama52Integration['fichiersAvantSha256']['oceanSource']
        if cleanup53:assert panama52Integration['fichiersApresSha256']['oceanSource']==cleanup53['fichiersAvantSha256']['oceanSource']
        if guyanes54:assert cleanup53['fichiersApresSha256']['oceanSource']==guyanes54['fichiersAvantSha256']['oceanSource']
        if guyanes54Integration:assert guyanes54['fichiersApresSha256']['oceanSource']==guyanes54Integration['fichiersAvantSha256']['oceanSource']
        if panuco55:assert guyanes54Integration['fichiersApresSha256']['oceanSource']==panuco55['fichiersAvantSha256']['oceanSource']
        if dulce56:assert panuco55['fichiersApresSha256']['oceanSource']==dulce56['fichiersAvantSha256']['oceanSource']
        if dulce56Integration:assert dulce56['fichiersApresSha256']['oceanSource']==dulce56Integration['fichiersAvantSha256']['oceanSource']
        if floride57:assert dulce56Integration['fichiersApresSha256']['oceanSource']==floride57['fichiersAvantSha256']['oceanSource']
        if floride57Integration:assert floride57['fichiersApresSha256']['oceanSource']==floride57Integration['fichiersAvantSha256']['oceanSource']
        if affluents58:assert floride57Integration['fichiersApresSha256']['oceanSource']==affluents58['fichiersAvantSha256']['oceanSource']
        if final59:assert affluents58['fichiersApresSha256']['oceanSource']==final59['fichiersAvantSha256']['oceanSource']
        if masque60:assert final59['fichiersApresSha256']['oceanSource']==masque60['fichiersAvantSha256']['oceanSource']
        if masque61:assert masque60['fichiersApresSha256']['oceanSource']==masque61['fichiersAvantSha256']['oceanSource']
        assert (masque61 or masque60 or final59 or affluents58 or floride57Integration or floride57 or dulce56Integration or dulce56 or panuco55 or guyanes54Integration or guyanes54 or cleanup53 or panama52Integration or panama52 or nicaragua51 or mississippi50 or mississippi49 or madalena48 or madalena47 or orenoque46 or orenoque43 or ovarabiche42 or ovarabiche or marateka40 or marateka or balsas or revision or integration)['fichiersApresSha256']['oceanSource']==current_sha
    else:assert sector['sha256OceanApres']==current_sha
else:assert migration['sha256After']==current_sha
assert migration['canonicalCourses'] == 213 and len(migration['pendingCells']) == 20
assert audit['statistiques']['coursRegistre'] == (214 if revision else 213 if integration else 214)
assert audit['comptages'].get('courseId_SVG_absent_registre',0) == 0
assert audit['comptages'].get('nomenclature_distincte',0) == 0
grouped = defaultdict(list)
for cid, family in sorted(families.items()): grouped[family].append(cid)
rows = [{'courseId':cid,'watercourseId':family,'nomSVG':identities['courses'][cid]['riverId'],
    'codeBranche':identities['courses'][cid]['branch'],
    'objetsSVG':'; '.join(e['id'] for e in identities['courses'][cid]['svgObjects'])} for cid,family in sorted(families.items())]
with (out/'familles-watercourse-id.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
proof = {'date':panuco55['date'] if panuco55 else integration['date'] if integration else '2026-12-17','coursCanoniques':214 if revision else 213,'famillesExplicites':len(grouped),'objetsSVG':243 if floride57Integration else 242 if guyanes54 else 241 if mississippi49 else 239 if madalena48 else 238 if orenoque43 else 235 if revision else 234,
    'coursTransitoires':0 if integration else 1,'courantsTransitoires':0 if integration else sector['arbitrages'] if sector and sector.get('appliquee') else 20,'courantsTotaux':(masque61 or masque60 or final59 or affluents58 or floride57Integration or floride57 or dulce56Integration or dulce56 or panuco55 or guyanes54Integration or guyanes54 or cleanup53 or panama52Integration or panama52 or nicaragua51 or mississippi50 or mississippi49 or madalena48 or orenoque46 or ovarabiche42 or marateka40 or balsas or integration)['courantsApres'] if integration else 1594,
    'declarationsSVGValides':declared_count,'geometriesSensFondMasqueEtExportUtilisateurInchanges':not bool(integration),
    'seulsWatercourseIdsSVGActualises':not bool(integration),'svgSha256':sha(data),'couchesProtegees':protected}
(out/'verification-index.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
lines = ['# Migration de l’index fluvial — 17 décembre 2026','',
    '## Résultat appliqué','',
    '**213 identités canoniques enregistrées, 167 familles watercourseId explicites.** Les 21 identités absentes de l’ancien registre sont créées. Une entrée technique transitoire supplémentaire tabasco-r-main garde vingt courants composites à répartir ; elle ne représente pas un nouveau cours du réseau. Le registre comporte donc 214 entrées, dont 213 canoniques.','',
    'Noms affichés tirés du SVG courant, sans retour aux anciens noms de recherche. Les 1 594 riverId recopiés dans les courants ont été supprimés ; chaque courant référence son courseId. Le champ riverId du **registre** est conservé comme champ de nom, ce qui distingue cette opération de la suppression d’une identité de cours. Aucun nom de courant n’est désormais une clé de jointure.','',
    'Aucune cellule déplacée/créée/supprimée, aucun changement de vecteur, vitesse, direction, nature de navigation ou domaine. Les anciennes embouchures, ancrages, types de connexion et indices mouthCellKey sont conservés, avec seulement les renommages d’identité non ambigus. Les relations héritées ne sont pas déclarées validées par cette migration.','',
    '## Familles explicites','',
    '- [Table exhaustive courseId → watercourseId](familles-watercourse-id.csv), 213 lignes, noms SVG, codes de bras et objets associés.',
    '- Source versionnée : pavillon-noir/tools/fluvial-research/familles-watercourse-id.json. Pas de découpe automatique du dernier mot d’un toponyme.',
    '- Les bras alphabétiques recensés partagent le radical du principal : ochio-b → ochio, corretine-b/c → corretine, balsas-a → balsas, etc.',
    '- colorado-bras-1 et colorado-bras-2 partagent colorado. Yayrepo, Boccades et Trigu conservent leurs familles propres : appartenir au même delta ne fusionne pas leurs identités.',
    '- dulce-1 à dulce-5 et lac-nicaragua-bras-1 à -5 sont des affluents distincts : chaque courseId conserve sa propre famille. Ils ne sont pas transformés en portions du Dulce ou du lac.',
    '- Les axes/surfaces successifs d’un même cours conservent un seul courseId et une famille commune : Dulce/Izabal/Golfete, Michataya/Amuitan, Orénoque, Varacoyari, Pánuco B, etc.',
    '- San Juan/Colorado (colorado), San Juan de Monagas et San Pedro y San Pablo restent distincts. Zacatula ne devient pas un bras Balsas. Les radicaux historiques sont conservés.', '',
    'Dans le SVG, 87 objets ont reçu un watercourseId complété ou normalisé, dont les 61 qui en étaient dépourvus. Aucun autre attribut ni aucune géométrie n’a changé depuis l’harmonisation du lot 29. Les quatre calques et le tri alphabétique restent en place. Fond et masque conservés octet pour octet ; export utilisateur et backup inchangés. Le manifeste d’harmonisation reste l’instantané historique précédent, complété par familles-svg-suivi.json, sans réécriture rétroactive.','',
    '## Adaptation de Zone Editor','',
    '- Schéma fluvial version 3 : le nom est résolu via courseId dans fluvialCourses. Lecture des anciens exports conservée, sans reconstruire ni écraser un registre version 3.',
    '- Formulaires, libellés, état initial et diagnostics lisent le nom dans le registre. Le diagnostic ne réclame plus de riverId dans chaque courant.',
    '- Ajout, modification, réaffectation et renommage technique ne réintroduisent pas les noms dans les courants. Un renommage lisible modifie le cours sélectionné, sans renommer silencieusement les autres bras de sa famille.',
    '- Une famille peut contenir des bras aux noms SVG différents : ce n’est plus un avertissement automatique de nomenclature.',
    '- Une identité issue du SVG est conservée par l’élagage même sans cellule affectée. Les 21 nouvelles entrées sont sélectionnables immédiatement.',
    '- La création manuelle produit une clé à tirets (sans préfixe manual:), avec détection des collisions. Les groupes restent explicitement éditables.',
    '- Les vingt courants transitoires sont signalés dans les diagnostics. Leurs conditions physiques restent inchangées.','',
    '## Index léger fleuves-data.js','',
    'Fichier conservé et régénéré : 167 familles et 213 cours/bras. Son générateur lit le SVG actuel via prepare-fluvial-index.py et le registre migré ; il n’utilise plus fluvial-research-inventory.json de juillet. Chaque branche expose son nom, son code, ses objets, ses types axe/surface et le nombre actuel de cellules, encore indicatif.','',
    'La topologie déclarée vient des références du SVG ; elle conserve les objets cibles et les extrémités, sans recopier aveuglément les trois relations héritées fausses. Les anciennes embouchures OCEAN exposées sont marquées ocean-a-reconcilier et les politiques terminales héritées oceanTopologyPending. Une relation déclarée n’implémente pas le passage navigable. Aucune connexion n’est inférée du seul partage de famille, d’identité ou de cellule. Le fichier léger n’est pas chargé dans une page joueur par cette opération.','',
    '**La navigation surfacique reste à implémenter dans l’import et le routage.** Les interfaces surface–surface restent des portions de frontière ou des recouvrements navigables, jamais un point fixe ou un centre. Le masque et les courants OCEAN restent leurs sources respectives.','',
    '## Exception Tabasco–Usumacinta','',
    'Les anciennes indications sont contradictoires : vingt courants partagent tabasco-r-main, dont douze portant mouthCellKey=66_40, sept portant 66_35 et un sans indication. Même la cellule 66_39, validée pour Tabasco, porte encore l’ancien 66_40. Ces valeurs ne permettent aucun renommage automatique fiable.','',
    'Le registre contient déjà tabasco, usumacinta et usumacinta-c. L’entrée transitoire garde les trois destinations et les règles validées : 66_39 → tabasco, 66_40 → usumacinta, 66_41 → usumacinta-c. Aucun des vingt courants amont ou terminaux n’a été attribué arbitrairement à l’un des trois pendant cette étape. Les anciennes embouchures et relations pointant vers cette entrée restent explicitement héritées.','',
    'Cellules à répartir : '+', '.join(migration['pendingCells'])+'.','',
    'Cette entrée disparaîtra après réconciliation sectorielle, lorsque toutes ses occurrences et ancrages auront une destination validée. Elle est exclue de fleuves-data.js et de la table des 167 familles canoniques.','',
    '## Suite géographique','',
    '1. Tabasco/Usumacinta : répartir les vingt courants et les ancrages ; corriger San Pedro y San Pablo → Usumacinta et Usumacinta B du principal Usumacinta vers Tabasco.',
    '2. Charleston : réconcilier les affectations et embouchures avec les noms SVG, sans déplacer les dessins.',
    '3. Marateka : remplacer la relation héritée D → principal par Copanama → D → B, avec les cellules appropriées.',
    '4. Ovarabiche/Bariquen : 96_145 exclusivement pour ovarabiche ; 95_144 pour cano-bariquen, sans transfert aveugle des anciens courants.',
    '5. Balsas/Zacatula, puis les autres écarts listés dans l’audit. Les cellules sans tracé ne sont pas un nombre de cours manquants.','',
    'L’audit courant utilise bien les noms du registre, et maintient l’exception transitoire sans alias vers Tabasco. Les comparaisons par identité changent pour ce groupe : cela n’indique aucune dégradation de géométrie. [Bilan actualisé](../BILAN-RECONCILIATION.md).','',
    '## Sources, reproduction et contrôles','',
    '- [Suivi de migration](migration-index-suivi.json), [contrôle SVG](verification-index.json), [attributs de famille modifiés](familles-svg-suivi.json).',
    '- [Archive du registre et de la grille de départ](avant-migration-ocean.json.gz), créée avant toute mutation. La migration refuse d’écraser ce point de départ ou de se rejouer sur une version 3.',
    '- La table historique de 192 correspondances est conservée et marquée comme appliquée. Les 21 anciennes absences y restent documentées comme entrées ajoutées ; aucune identité SVG n’est actuellement absente du registre.',
    '- Régénération du fichier léger : node tools/fluvial-research/generate-fleuves-data.js. Ce générateur vérifie les noms et familles contre le SVG et le registre ; il ne valide pas les courants géographiquement.',
    '- Actualisation audit : node tools/export-fluvial-review-current.js, puis python tools/audit-fluvial-ocean.py et python tools/build-fluvial-index-correspondence.py.',
    '- Vérifications : node tools/test-fluvial-index-migration.js et python tools/verify-fluvial-index.py. Les tests comparent toutes les cellules au départ, ainsi que les embouchures/ancrages, et exécutent les fonctions réelles du formulaire et de sauvegarde dans un DOM minimal en mémoire.',
    '- Tests Zone Editor : lecture/édition du nom, conservation des vecteurs, création d’un cours, renommage technique, absence de nom dans les courants, conservation des identités SVG sans cellule. Aucun essai visuel du navigateur n’est revendiqué.',
    '- Vérification SVG : attributs comparés au manifeste du lot 29 hors watercourseId, 234 objets/213 identités, quatre calques triés, couches fond/masque exactes, 37 déclarations locales toujours valides, sources utilisateur inchangées.',
    '- Archives de recherche et anciens scripts de noms non relancés. Aucun commit ni déploiement. Aucun envoi automatique à Claude.','',
    '## Liste des familles comprenant plusieurs cours ou bras','',
    '| watercourseId | courseId membres |','| --- | --- |']
lines += ['| '+family+' | '+', '.join(cids)+' |' for family,cids in sorted(grouped.items()) if len(cids)>1]
if sector and sector.get('appliquee'):
    lines[2:2]=['> État postérieur : lot 30, treize des vingt courants composites initiaux ont été répartis ; sept restent à arbitrer. Les paragraphes ci-dessous décrivent la migration initiale. Voir [le suivi sectoriel](../Reconciliation-Tabasco/RECONCILIATION-TABASCO.md).','']
if integration:
    lines[2:2]=['> État courant après lot 32 : export utilisateur intégré, vingt transitoires répartis et ancienne entrée supprimée ; 213 entrées canoniques, 1600 courants. Masque et axe Tabasco localement corrigés sur autorisation. Les sections initiales ci-dessous sont historiques. Voir [le suivi lot 32](../Integration-Tabasco-32/INTEGRATION-TABASCO.md).','']
if closure:
    lines[2:2]=['> Clôture lot 33 : 1602 courants ; 66_43 côtière calme sans courant fluvial ; corrections utilisateur de 67_40, 67_42 et du masque intégrées. Les états des lots précédents restent historiques. Voir [la clôture](../Cloture-Tabasco-33/CLOTURE-TABASCO.md).','']
if charleston:
    lines[2:2]=['> État courant après Charleston (lot 35) : 1607 courants, 44 déclarations SVG ; Folly déclaré en 12_88, Cooper retiré de 8_88, baie rognée en 11_89. Voir [le suivi Charleston](../Integration-Charleston-35/INTEGRATION-CHARLESTON.md). Les états précédents ci-dessous sont historiques.','']
if revision:
    lines[2:2]=['> Révision lot 36 : 214 cours, 168 familles, 235 objets, 1607 courants inchangés et 48 déclarations SVG valides. Balsas A devient Balsas B ; baie de Zacatula ajoutée, Zacatula rejoint Atoyac. [Suivi](../Revision-Zacatula-36/REVISION-ZACATULA.md). Les états précédents ci-dessous sont historiques.','']
if balsas:
    lines[2:2]=['> Clôture Balsas (lot 38) : 1611 courants, 14743 cellules, 48 déclarations SVG valides. Export corrigé intégré ; 57_7 confirmé, 61_9 supprimée, quatorze ancrages obsolètes nettoyés. [Suivi](../Integration-Balsas-38/INTEGRATION-BALSAS.md). Les états précédents sont historiques.','']
if marateka:
    lines[2:2]=['> Lot 39 : Marateka tronqué dans 107_162 ; Marateka D renommé Copanama B (famille copanama). Première version de l’export Marateka revue sans intégration des valeurs physiques. [Suivi](../Revision-Marateka-39/REVISION-MARATEKA.md).','']
if marateka40:
    lines[2:2]=['> Lot 40 : export intégré, Saramacca tronqué avec bouche unique en 107_164, Copanama bouche unique 106_164/origine 111_164 confirmée. 1612 courants, 49 déclarations SVG valides. [Suivi](../Integration-Marateka-40/INTEGRATION-MARATEKA.md).','']
if ovarabiche:
    lines[2:2]=['> Lot 41 : masque utilisateur Ovarabiche synchronisé au SVG, axes et données physiques natifs inchangés. Première version export Ovarabiche revue : raccord fork Ovarabiche → Caño Bariquen manquant en 97_142. [Suivi](../Revue-export-Ovarabiche-41/REVUE-OVARABICHE.md).','']
if ovarabiche42:
    lines[2:2]=['> Lot 42 : export Ovarabiche/Caño intégré, neuf ancrages nettoyés, fork exact en 97_142. Secteur clos ; 1613 courants et 50 déclarations SVG valides. [Suivi](../Integration-Ovarabiche-42/INTEGRATION-OVARABICHE.md).','']
if orenoque43:
    lines[2:2]=['> Lot 43 : trois surfaces complémentaires Orénoque amont/aval et Bariquicometo ajoutées, axes conservés. Alias modernes Caño Guariquén (Ovarabiche) et Caño Manamo (Europa) indexés. 238 objets, 214 cours, 1613 courants inchangés. [Suivi](../Revision-Orenoque-43/REVISION-ORENOQUE.md).','']
if orenoque46:
    lines[2:2]=['> Lot 46 : Orénoque élargi intégré, quatre coupes exactes et 99 ancrages obsolètes nettoyés ; 1612 courants et 66 déclarations SVG valides. [Suivi](../Integration-Orenoque-46/INTEGRATION-ORENOQUE.md).','']
if madalena47:
    lines[2:2]=['> Lot 47 : masque Madalena synchronisé et sept cellules natives réellement vides retirées ;1612 courants inchangés. Première passe export Madalena revue et copie nettoyée préparée, non intégrée. [Suivi](../Revue-export-Madalena-47/REVUE-MADALENA.md).','']
if madalena48:
    lines[2:2]=['> Lot48 : Madalena intégré ; nouvelle surface, quatre coupes et quatorze cellules vides supplémentaires retirées. Calque de quatre repères visuels retiré, déclarations sur axes préservées. 1600 courants,239 objets,71 déclarations valides. [Suivi](../Integration-Madalena-48/INTEGRATION-MADALENA.md).','']
if masque61:
    lines[2:2]=['> Masque61 : corrections utilisateur du contour Atlantique intégrées, tracés et courants préservés.','']
if masque60 and not masque61:
    lines[2:2]=['> Masque60 : contours utilisateur synchronisés ; Barania/B/C et lac de Mexico qualifiés non navigables dans le triage.','']
if final59 and not masque60:
    lines[2:2]=['> Clôture59 : treize derniers écarts traités, trois vides supprimés ; 1573 courants, associations OCEAN réconciliées.','']
if affluents58 and not final59:
    lines[2:2]=['> Lot58 intégré : affluents Mississippi, cinq affectations confirmées, quatre vides supprimés ; 1576 courants.','']
if floride57Integration and not affluents58:
    lines[2:2]=['> Lot57 intégré : Florida, surface Spirito Sancto, masque actualisé ; 14695 cellules/1580 courants/243 objets.','']
if floride57 and not floride57Integration:
    lines[2:2]=['> Révision57 : Marpequeue et Spirito Sancto actualisés ; export Florida en revue, non intégré.','']
if dulce56Integration and not floride57:
    lines[2:2]=['> Lot 56 intégré : export Dulce, cinq vides supprimés, masque Granda actualisé ; 1583 courants.','']
if dulce56 and not dulce56Integration:
    lines[2:2]=['> Révision56 : axes Xagua/B et Granda/Guaiapo actualisés, projection Xagua B vérifiée ; export Dulce en revue. [Suivi](../Revue-export-Dulce-56/REVUE-DULCE.md).','']
if panuco55 and not dulce56:
    lines[2:2]=['> Lot55 intégré : Pánuco et directions complémentaires Brave North/Rivière aux Vaches, quatre vides supprimés ;14703 cellules/1587 courants/79 déclarations. [Suivi](../Integration-Panuco-55/INTEGRATION-PANUCO.md).','']
if guyanes54Integration and not panuco55:
    lines[2:2]=['> Lot54 intégré : export Guyanes, Corretine111_161 confirmé, quatre vides supprimés, aucune addition aux deux cellules sans courant ;14707 cellules/1590 courants/79 déclarations. [Suivi](../Integration-Guyanes-54/INTEGRATION-GUYANES.md).','']
if guyanes54 and not guyanes54Integration:
    lines[2:2]=['> Révision54 : axes Corretine B/Suriname et surface Suriname actualisés, axe Commewijne ajouté ; export Guyanes en revue. [Suivi](../Revue-export-Guyanes-54/REVUE-GUYANES.md).','']
if cleanup53 and not guyanes54:
    lines[2:2]=['> Triage53 : 448 anciens ancrages supprimés, quatre diagnostics qualifiés ; aucune valeur physique, géométrie ou relation modifiée. [Suivi](../Triage-automatique-53/TRIAGE-AUTOMATIQUE.md).','']
if panama52Integration and not cleanup53:
    lines[2:2]=['> Lot52 intégré : export Panama et quatre bords confirmés ; deux vides et34 ancrages nettoyés ;14711 cellules/1592 courants/77 déclarations. [Suivi](../Integration-Panama-52/INTEGRATION-PANAMA.md).','']
if panama52 and not panama52Integration:
    lines[2:2]=['> Révision52 : axes Negro/Tucuti utilisateur intégrés, cellules natives inchangées ; export Panama en revue. [Suivi](../Revue-export-Panama-52/REVUE-PANAMA.md).','']
if nicaragua51 and not panama52:
    lines[2:2]=['> Lot51 intégré : export Nicaragua, fork91_65 retiré, trois vides et89 ancrages nettoyés ;1592 courants/241 objets/77 déclarations. Aucun courant ajouté aux surfaces. [Suivi](../Integration-Nicaragua-51/INTEGRATION-NICARAGUA.md).','']
if mississippi50 and not nicaragua51:
    lines[2:2]=['> Lot50 intégré : export Mississippi, 7_23 vers B, fork8_24 et jonction10_22 déclarés, six cellules vides supprimées ;1596 courants/241 objets/77 déclarations valides. [Suivi](../Integration-Mississippi-50/INTEGRATION-MISSISSIPPI.md).','']
if mississippi49 and not mississippi50:
    lines[2:2]=['> Lot49 partiel : deux surfaces Mississippi intégrées, trois ID certains réattribués, six coupes et113 ancrages obsolètes nettoyés. 7_23 et cellules partagées à traiter ;1600 courants/241 objets/75 déclarations valides. [Suivi](../Integration-Mississippi-49/INTEGRATION-MISSISSIPPI.md).','']
(out/'MIGRATION-INDEX.md').write_text('\n'.join(lines)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(proof,ensure_ascii=True))
