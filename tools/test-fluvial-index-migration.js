'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const zlib = require('node:zlib');
const repo = path.resolve(__dirname, '..');
const base = path.resolve(repo, '../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14');
const out = path.join(base, 'Audit-OCEAN/Migration-index');
const json = file => JSON.parse(fs.readFileSync(file, 'utf8'));
const plain = value => JSON.parse(JSON.stringify(value));
const original = JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(out, 'avant-migration-ocean.json.gz'))));
const cfg = json(path.join(repo, 'tools/fluvial-research/correspondance-courseids-svg-ocean.json'));
const ctx = {window: {}};
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(repo, 'js/ocean-hex-grid.js'),'utf8')+'\nthis.grid=OCEAN_HEX_GRID;', ctx);
const grid = plain(ctx.grid);
const expected = plain(original.cells);
const remap = id => cfg.repartitionsCourseIds[id] ? id : cfg.aliases[id] || id;
const sectorFile = path.join(base,'Audit-OCEAN/Reconciliation-Tabasco/repartition-20-courants.json');
const sector = fs.existsSync(sectorFile) ? json(sectorFile) : null;
const closureDir=path.join(base,'Audit-OCEAN/Cloture-Tabasco-33');
const charlestonDir=path.join(base,'Audit-OCEAN/Integration-Charleston-35');
const charleston=fs.existsSync(path.join(charlestonDir,'integration-35.json'));
const closure=!charleston && fs.existsSync(path.join(closureDir,'cloture-33.json'));
const integrationDir=charleston ? charlestonDir : closure ? closureDir : path.join(base,'Audit-OCEAN/Integration-Tabasco-32');
const integrationFile=path.join(integrationDir,charleston ? 'integration-35.json' : closure ? 'cloture-33.json' : 'integration-32.json');
const integration=fs.existsSync(integrationFile) ? json(integrationFile) : null;
const accepted=integration ? JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(integrationDir,closure ? 'avant-cloture.json.gz' : 'avant-integration.json.gz')))) : null;
let acceptedExport=accepted ? JSON.parse(accepted.exportSource.slice(accepted.exportSource.indexOf('{'),accepted.exportSource.lastIndexOf('}')+1)) : null;
if(closure){
  acceptedExport.cells['66_43']=plain(integration.cellule66_43Retablie);
  acceptedExport.fluvialMouths=acceptedExport.fluvialMouths.filter(m=>!(m.courseId==='laguna-termina' && m.cellKey==='66_43'));
}
if(charleston)for(const [cid,metadata] of Object.entries(integration.registreMetadataDerivees))Object.assign(acceptedExport.fluvialCourses[cid],plain(metadata));
const revisionDir=path.join(base,'Audit-OCEAN/Revision-Zacatula-36');
const revision=fs.existsSync(path.join(revisionDir,'revision-36.json')) ? json(path.join(revisionDir,'revision-36.json')) : null;
if(revision){
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(revisionDir,'avant-revision.json.gz'))));
  const prior=JSON.parse(archived.oceanSource.slice(archived.oceanSource.indexOf('{'),archived.oceanSource.lastIndexOf('}')+1));
  assert.deepEqual(prior.cells,acceptedExport.cells,'Le départ du lot 36 conserve le dernier export Charleston.');
  assert.deepEqual(prior.fluvialCourses,acceptedExport.fluvialCourses);
  delete acceptedExport.fluvialCourses['balsas-a'];
  const updated=['balsas-b','balsas','atoyac','zacatula','zacatula-harbor'];
  for(const cid of updated){
    const identity=json(path.join(out,'identites-svg.json')).courses[cid];
    const oldCid=cid==='balsas-b' ? 'balsas-a' : cid;
    const item=oldCid in prior.fluvialCourses ? plain(prior.fluvialCourses[oldCid]) : {
      terminalPolicy:{type:'unresolved',reason:'Interface surfacique Pacifique et axes ; cellules à réconcilier.'},
      legacyCourseIds:[],cellReconciliation:'a-faire'};
    Object.assign(item,plain(identity),{cellReconciliation:'a-faire'});
    acceptedExport.fluvialCourses[cid]=item;
  }
}
const balsasDir=path.join(base,'Audit-OCEAN/Integration-Balsas-38');
const balsas=fs.existsSync(path.join(balsasDir,'integration-38.json')) ? json(path.join(balsasDir,'integration-38.json')) : null;
if(balsas){
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(balsasDir,'avant-integration.json.gz'))));
  const prior=JSON.parse(archived.oceanSource.slice(archived.oceanSource.indexOf('{'),archived.oceanSource.lastIndexOf('}')+1));
  assert.deepEqual(prior.cells,acceptedExport.cells,'Le départ lot 38 conserve la chaîne précédente.');
  assert.deepEqual(prior.fluvialCourses,acceptedExport.fluvialCourses);
  acceptedExport=JSON.parse(archived.exportSource.slice(archived.exportSource.indexOf('{'),archived.exportSource.lastIndexOf('}')+1));
  delete acceptedExport.cells['61_9'];
  for(const c of Object.values(acceptedExport.cells))for(const v of c.fluvialCurrents || []){
    if(['balsas','atoyac'].includes(v.courseId) && v.mouthCellKey==='62_10')delete v.mouthCellKey;
  }
  for(const cid of balsas.secteur)acceptedExport.fluvialCourses[cid].cellReconciliation='valide-utilisateur-2026-12-18';
  assert.equal(Object.keys(acceptedExport.cells).length,14743);
  assert.equal(Object.values(acceptedExport.cells).reduce((n,c)=>n+(c.fluvialCurrents || []).length,0),1611);
  assert.equal(grid.cells['53_10'].natureNav,'fluviale');
  assert.equal(grid.cells['57_7'].fluvialCurrents[0].courseId,'balsas-b');
}
const maratekaDir=path.join(base,'Audit-OCEAN/Revision-Marateka-39');
const marateka=fs.existsSync(path.join(maratekaDir,'revision-39.json')) ? json(path.join(maratekaDir,'revision-39.json')) : null;
if(marateka){
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(maratekaDir,'avant-revision.json.gz'))));
  const prior=JSON.parse(archived.oceanSource.slice(archived.oceanSource.indexOf('{'),archived.oceanSource.lastIndexOf('}')+1));
  assert.deepEqual(prior, {...acceptedExport,fluvialIdentityMigration:prior.fluvialIdentityMigration});
  const remap39=o=>Array.isArray(o) ? o.map(remap39) : o && typeof o==='object' ? Object.fromEntries(Object.entries(o).map(([k,v])=>[k==='marateka-d'?'copanama-b':k,remap39(v)])) : o==='marateka-d'?'copanama-b':o==='marateka-d--axe'?'copanama-b--axe':o;
  acceptedExport=remap39(acceptedExport);
  Object.assign(acceptedExport.fluvialCourses['copanama-b'],{watercourseId:'copanama',riverId:'Copanama',branch:'b'});
}
const marateka40Dir=path.join(base,'Audit-OCEAN/Integration-Marateka-40');
const marateka40=fs.existsSync(path.join(marateka40Dir,'integration-40.json')) ? json(path.join(marateka40Dir,'integration-40.json')) : null;
if(marateka40){
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(marateka40Dir,'avant-integration.json.gz'))));
  const prior=JSON.parse(archived.oceanSource.slice(archived.oceanSource.indexOf('{'),archived.oceanSource.lastIndexOf('}')+1));
  assert.deepEqual(prior,{...acceptedExport,fluvialIdentityMigration:prior.fluvialIdentityMigration});
  const remap40=o=>Array.isArray(o) ? o.map(remap40) : o && typeof o==='object' ? Object.fromEntries(Object.entries(o).map(([k,v])=>[k==='marateka-d'?'copanama-b':k,remap40(v)])) : o==='marateka-d'?'copanama-b':o==='marateka-d--axe'?'copanama-b--axe':o;
  acceptedExport=remap40(JSON.parse(archived.exportSource.slice(archived.exportSource.indexOf('{'),archived.exportSource.lastIndexOf('}')+1)));
  for(const key of ['106_164','106_165']){
    const c=acceptedExport.cells[key];c.fluvialCurrents=c.fluvialCurrents.filter(v=>v.courseId!=='saramacca');
    if(!c.fluvialCurrents.length)delete c.fluvialCurrents;
    if(key==='106_165'){delete c.naturesNav;c.natureNav='cotiere';}
  }
  for(const c of Object.values(acceptedExport.cells))for(const v of c.fluvialCurrents || [])if(marateka40.secteur.includes(v.courseId))delete v.mouthCellKey;
  acceptedExport.fluvialMouths=acceptedExport.fluvialMouths.filter(m=>m.courseId!=='saramacca').concat([{courseId:'saramacca',cellKey:'107_164'}]);
  acceptedExport.fluvialCourses.saramacca.terminalPolicy={type:'sea',mouthMode:'single'};
  Object.assign(acceptedExport.fluvialCourses['copanama-b'],{watercourseId:'copanama',riverId:'Copanama',branch:'b'});
  for(const cid of marateka40.secteur){
    const identity=json(path.join(out,'identites-svg.json')).courses[cid];
    Object.assign(acceptedExport.fluvialCourses[cid],{svgConnections:identity.svgConnections,cellReconciliation:'valide-utilisateur-2026-12-18'});
  }
  assert.equal(Object.values(acceptedExport.cells).reduce((n,c)=>n+(c.fluvialCurrents || []).length,0),1612);
}
const ovarabiche42Dir=path.join(base,'Audit-OCEAN/Integration-Ovarabiche-42');
const ovarabiche42=fs.existsSync(path.join(ovarabiche42Dir,'integration-42.json')) ? json(path.join(ovarabiche42Dir,'integration-42.json')) : null;
if(ovarabiche42){
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(ovarabiche42Dir,'avant-integration.json.gz'))));
  const prior=JSON.parse(archived.oceanSource.slice(archived.oceanSource.indexOf('{'),archived.oceanSource.lastIndexOf('}')+1));
  assert.deepEqual(prior,{...acceptedExport,fluvialIdentityMigration:prior.fluvialIdentityMigration});
  acceptedExport=JSON.parse(archived.exportSource.slice(archived.exportSource.indexOf('{'),archived.exportSource.lastIndexOf('}')+1));
  for(const c of Object.values(acceptedExport.cells))for(const v of c.fluvialCurrents || [])if(ovarabiche42.secteur.includes(v.courseId))delete v.mouthCellKey;
  for(const cid of ovarabiche42.secteur){
    const identity=json(path.join(out,'identites-svg.json')).courses[cid];
    Object.assign(acceptedExport.fluvialCourses[cid],{svgConnections:identity.svgConnections,cellReconciliation:'valide-utilisateur-2026-12-18'});
  }
  assert.equal(Object.values(acceptedExport.cells).reduce((n,c)=>n+(c.fluvialCurrents || []).length,0),1613);
}
const orenoque43Dir=path.join(base,'Audit-OCEAN/Revision-Orenoque-43');
const orenoque43=fs.existsSync(path.join(orenoque43Dir,'revision-43.json')) ? json(path.join(orenoque43Dir,'revision-43.json')) : null;
if(orenoque43){
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(orenoque43Dir,'avant-revision.json.gz'))));
  const prior=JSON.parse(archived.oceanSource.slice(archived.oceanSource.indexOf('{'),archived.oceanSource.lastIndexOf('}')+1));
  assert.deepEqual(prior,{...acceptedExport,fluvialIdentityMigration:prior.fluvialIdentityMigration});
  const currentIdentities=json(path.join(out,'identites-svg.json')).courses;
  for(const [cid,name] of Object.entries(orenoque43.modernNames)){
    acceptedExport.fluvialCourses[cid].modernNames=[...new Set([...(acceptedExport.fluvialCourses[cid].modernNames || []),name])].sort();
  }
  for(const cid of ['orenoque','bariquicometo'])acceptedExport.fluvialCourses[cid].svgObjects=plain(currentIdentities[cid].svgObjects);
}
const orenoque46Dir=path.join(base,'Audit-OCEAN/Integration-Orenoque-46');
const orenoque46=fs.existsSync(path.join(orenoque46Dir,'integration-46.json')) ? json(path.join(orenoque46Dir,'integration-46.json')) : null;
if(orenoque46){
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(orenoque46Dir,'avant-integration.json.gz'))));
  const prior=JSON.parse(archived.oceanSource.slice(archived.oceanSource.indexOf('{'),archived.oceanSource.lastIndexOf('}')+1));
  assert.deepEqual(prior,{...acceptedExport,fluvialIdentityMigration:prior.fluvialIdentityMigration});
  acceptedExport=JSON.parse(archived.exportSource.slice(archived.exportSource.indexOf('{'),archived.exportSource.lastIndexOf('}')+1));
  for(const row of orenoque46.ancragesNettoyes){
    const current=acceptedExport.cells[row.cellule].fluvialCurrents[row.index];
    assert.equal(current.courseId,row.courseId);assert.equal(current.mouthCellKey,row.ancienneValeur);delete current.mouthCellKey;
  }
  const identity=json(path.join(out,'identites-svg.json')).courses;
  for(const [cid,metadata] of Object.entries(orenoque46.registreMetadataDerivees)){
    assert.deepEqual(metadata.svgConnections,identity[cid].svgConnections);
    Object.assign(acceptedExport.fluvialCourses[cid],plain(metadata));
  }
  assert.equal(Object.values(acceptedExport.cells).reduce((n,c)=>n+(c.fluvialCurrents || []).length,0),1612);
}
const madalena47Dir=path.join(base,'Audit-OCEAN/Revue-export-Madalena-47');
const madalena47=fs.existsSync(path.join(madalena47Dir,'masque-nettoyage-47.json')) ? json(path.join(madalena47Dir,'masque-nettoyage-47.json')) : null;
if(madalena47){
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(madalena47Dir,'avant-synchronisation.json.gz'))));
  const prior=JSON.parse(archived.oceanSource.slice(archived.oceanSource.indexOf('{'),archived.oceanSource.lastIndexOf('}')+1));
  assert.deepEqual(prior,{...acceptedExport,fluvialIdentityMigration:prior.fluvialIdentityMigration});
  for(const [key,cell] of Object.entries(madalena47.cellulesNativesSupprimees)){
    assert.deepEqual(acceptedExport.cells[key],cell);assert.ok(!cell.fluvialCurrents && !cell.natureNav && !cell.speedKnot);delete acceptedExport.cells[key];
  }
  assert.equal(Object.keys(acceptedExport.cells).length,14736);
}
const madalena48Dir=path.join(base,'Audit-OCEAN/Integration-Madalena-48');
const madalena48=fs.existsSync(path.join(madalena48Dir,'integration-48.json')) ? json(path.join(madalena48Dir,'integration-48.json')) : null;
if(madalena48){
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(madalena48Dir,'avant-integration.json.gz'))));
  const prior=JSON.parse(archived.oceanSource.slice(archived.oceanSource.indexOf('{'),archived.oceanSource.lastIndexOf('}')+1));
  assert.deepEqual(prior,{...acceptedExport,fluvialIdentityMigration:prior.fluvialIdentityMigration});
  acceptedExport=JSON.parse(archived.exportSource.slice(archived.exportSource.indexOf('{'),archived.exportSource.lastIndexOf('}')+1));
  for(const [key,cell] of Object.entries(madalena48.cellulesSupprimees)){assert.deepEqual(acceptedExport.cells[key],cell);delete acceptedExport.cells[key];}
  for(const row of madalena48.ancragesNettoyes){const v=acceptedExport.cells[row.cellule].fluvialCurrents[row.index];assert.equal(v.mouthCellKey,row.ancienneValeur);assert.equal(v.courseId,row.courseId);delete v.mouthCellKey;}
  const identity=json(path.join(out,'identites-svg.json')).courses;
  for(const [cid,metadata] of Object.entries(madalena48.registreMetadataDerivees)){assert.deepEqual(metadata.svgConnections,identity[cid].svgConnections);Object.assign(acceptedExport.fluvialCourses[cid],plain(metadata));}
  assert.equal(Object.keys(acceptedExport.cells).length,14722);
  assert.equal(Object.values(acceptedExport.cells).reduce((n,c)=>n+(c.fluvialCurrents || []).length,0),1600);
  assert.equal(acceptedExport.cells['102_100'].fluvialCurrents[0].dirToDeg,235);
}
const mississippi49Dir=path.join(base,'Audit-OCEAN/Integration-Mississippi-49');
const mississippi49=fs.existsSync(path.join(mississippi49Dir,'integration-49.json')) ? json(path.join(mississippi49Dir,'integration-49.json')) : null;
if(mississippi49){
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(mississippi49Dir,'avant-integration.json.gz'))));
  const prior=JSON.parse(archived.oceanSource.slice(archived.oceanSource.indexOf('{'),archived.oceanSource.lastIndexOf('}')+1));
  assert.deepEqual(prior,{...acceptedExport,fluvialIdentityMigration:prior.fluvialIdentityMigration});
  acceptedExport=plain(prior);
  for(const row of mississippi49.reaffectationsAppliquees){assert.deepEqual(acceptedExport.cells[row.cellule].fluvialCurrents[row.index],row.avant);acceptedExport.cells[row.cellule].fluvialCurrents[row.index].courseId='mississippi-b';}
  for(const row of mississippi49.ancragesObsoletesNettoyes){const c=acceptedExport.cells[row.cellule].fluvialCurrents[row.index];assert.equal(c.mouthCellKey,row.ancienneValeur);assert.equal(c.courseId,row.courseId);delete c.mouthCellKey;}
  const identity=json(path.join(out,'identites-svg.json')).courses;
  for(const [cid,metadata] of Object.entries(mississippi49.registreMetadataDerivees)){if(cid!=='mississippi-b' || !fs.existsSync(path.join(base,'Audit-OCEAN/Integration-Mississippi-50/integration-50.json')))assert.deepEqual(metadata.svgConnections,identity[cid].svgConnections);Object.assign(acceptedExport.fluvialCourses[cid],plain(metadata));}
  assert.equal(acceptedExport.cells['7_23'].fluvialCurrents[0].courseId,'mississippi');
  assert.equal(Object.keys(acceptedExport.cells).length,14722);
  assert.equal(Object.values(acceptedExport.cells).reduce((n,c)=>n+(c.fluvialCurrents || []).length,0),1600);
}
const mississippi50Dir=path.join(base,'Audit-OCEAN/Integration-Mississippi-50');
if(fs.existsSync(path.join(mississippi50Dir,'integration-50.json'))){
  const proof=json(path.join(mississippi50Dir,'integration-50.json'));
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(mississippi50Dir,'avant-integration.json.gz'))));
  const parse=s=>JSON.parse(s.slice(s.indexOf('{'),s.lastIndexOf('}')+1));
  const prior=parse(archived.natif);
  assert.deepEqual(prior,{...acceptedExport,fluvialIdentityMigration:prior.fluvialIdentityMigration});
  acceptedExport=parse(archived.export);
  for(const key of proof.cellulesSupprimees)delete acceptedExport.cells[key];
  acceptedExport.cells['7_23'].fluvialCurrents[0].courseId='mississippi-b';
  acceptedExport.fluvialConnections.push(...plain(proof.connexionsAjoutees));
  acceptedExport.fluvialCourses['mississippi-b'].terminalPolicy={type:'junction'};
  Object.assign(acceptedExport.fluvialCourses['mississippi-b'],plain(proof.registreMetadataDerivees['mississippi-b']));
  assert.deepEqual(acceptedExport.fluvialCourses['mississippi-b'].svgConnections,json(path.join(out,'identites-svg.json')).courses['mississippi-b'].svgConnections);
  assert.equal(Object.keys(acceptedExport.cells).length,14716);
  assert.equal(Object.values(acceptedExport.cells).reduce((n,c)=>n+(c.fluvialCurrents || []).length,0),1596);
}
const nicaragua51Dir=path.join(base,'Audit-OCEAN/Integration-Nicaragua-51');
if(fs.existsSync(path.join(nicaragua51Dir,'integration-51.json'))){
  const proof=json(path.join(nicaragua51Dir,'integration-51.json'));
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(nicaragua51Dir,'avant-integration.json.gz'))));
  const parse=s=>JSON.parse(s.slice(s.indexOf('{'),s.lastIndexOf('}')+1));
  const prior=parse(archived.natif);
  assert.deepEqual(prior,{...acceptedExport,fluvialIdentityMigration:prior.fluvialIdentityMigration});
  acceptedExport=parse(archived.export);
  for(const key of proof.cellulesSupprimees)delete acceptedExport.cells[key];
  for(const row of proof.ancragesObsoletesNettoyes){const c=acceptedExport.cells[row.cellule].fluvialCurrents[row.index];assert.equal(c.mouthCellKey,row.ancienneValeur);delete c.mouthCellKey;}
  acceptedExport.fluvialConnections=acceptedExport.fluvialConnections.filter(c=>JSON.stringify(c)!==JSON.stringify(proof.forkRetire));
  for(const cid of proof.secteur)acceptedExport.fluvialCourses[cid].cellReconciliation='valide-utilisateur-2026-12-18';
  assert.equal(Object.keys(acceptedExport.cells).length,14713);
  assert.equal(Object.values(acceptedExport.cells).reduce((n,c)=>n+(c.fluvialCurrents || []).length,0),1592);
}
const panama52Dir=path.join(base,'Audit-OCEAN/Integration-Panama-52');
if(fs.existsSync(path.join(panama52Dir,'integration-52.json'))){
  const proof=json(path.join(panama52Dir,'integration-52.json'));
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(panama52Dir,'avant-integration.json.gz'))));
  const parse=s=>JSON.parse(s.slice(s.indexOf('{'),s.lastIndexOf('}')+1));
  const prior=parse(archived.natif);
  assert.deepEqual(prior,{...acceptedExport,fluvialIdentityMigration:prior.fluvialIdentityMigration});
  acceptedExport=parse(archived.export);
  for(const key of proof.cellulesSupprimees)delete acceptedExport.cells[key];
  for(const row of proof.ancragesObsoletesNettoyes){const c=acceptedExport.cells[row.cellule].fluvialCurrents[row.index];assert.equal(c.mouthCellKey,row.ancienneValeur);delete c.mouthCellKey;}
  for(const cid of proof.secteur)acceptedExport.fluvialCourses[cid].cellReconciliation='valide-utilisateur-2026-12-18';
  acceptedExport.fluvialIdentityMigration.svgSha256=proof.fichiersApresSha256.svgSource;
  assert.equal(Object.keys(acceptedExport.cells).length,14711);
  assert.equal(Object.values(acceptedExport.cells).reduce((n,c)=>n+(c.fluvialCurrents || []).length,0),1592);
}
const cleanup53Dir=path.join(base,'Audit-OCEAN/Triage-automatique-53');
if(fs.existsSync(path.join(cleanup53Dir,'integration-53.json'))){
  const proof=json(path.join(cleanup53Dir,'integration-53.json'));
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(cleanup53Dir,'avant-nettoyage.json.gz'))));
  const text=archived.oceanSource;
  const prior=JSON.parse(text.slice(text.indexOf('{'),text.lastIndexOf('}')+1));
  assert.deepEqual(prior,acceptedExport);
  for(const row of proof.ancragesObsoletesNettoyes){const c=acceptedExport.cells[row.cellule].fluvialCurrents[row.index];assert.equal(c.mouthCellKey,row.ancienneValeur);assert.equal(c.courseId,row.courseId);delete c.mouthCellKey;}
  assert.equal(proof.ancragesObsoletesNettoyes.length,448);
}
const guyanes54Dir=path.join(base,'Audit-OCEAN/Revue-export-Guyanes-54');
if(fs.existsSync(path.join(guyanes54Dir,'revision-54.json'))){
  const proof=json(path.join(guyanes54Dir,'revision-54.json'));
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(guyanes54Dir,'avant-revision.json.gz'))));
  const text=archived.oceanSource;
  const prior=JSON.parse(text.slice(text.indexOf('{'),text.lastIndexOf('}')+1));
  assert.deepEqual(prior,acceptedExport);
  Object.assign(acceptedExport.fluvialCourses.commewijne,plain(proof.registreMetadataDerivees.commewijne));
  acceptedExport.fluvialIdentityMigration.svgSha256=proof.fichiersApresSha256.svgSource;
}
const guyanes54IntegrationDir=path.join(base,'Audit-OCEAN/Integration-Guyanes-54');
if(fs.existsSync(path.join(guyanes54IntegrationDir,'integration-54.json'))){
  const proof=json(path.join(guyanes54IntegrationDir,'integration-54.json'));
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(guyanes54IntegrationDir,'avant-integration.json.gz'))));
  const parse=s=>JSON.parse(s.slice(s.indexOf('{'),s.lastIndexOf('}')+1));
  const prior=parse(archived.natif);
  assert.deepEqual(prior,acceptedExport);
  acceptedExport=parse(archived.export);
  for(const key of proof.cellulesSupprimees)delete acceptedExport.cells[key];
  for(const [cid,meta] of Object.entries(proof.registreMetadataDerivees))Object.assign(acceptedExport.fluvialCourses[cid],plain(meta));
  acceptedExport.fluvialIdentityMigration.svgSha256=proof.fichiersApresSha256.svgSource;
  assert.equal(Object.keys(acceptedExport.cells).length,14707);
  assert.equal(Object.values(acceptedExport.cells).reduce((n,c)=>n+(c.fluvialCurrents || []).length,0),1590);
}
const panuco55Dir=path.join(base,'Audit-OCEAN/Integration-Panuco-55');
if(fs.existsSync(path.join(panuco55Dir,'integration-55.json'))){
  const proof=json(path.join(panuco55Dir,'integration-55.json'));
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(panuco55Dir,'avant-integration.json.gz'))));
  const parse=s=>JSON.parse(s.slice(s.indexOf('{'),s.lastIndexOf('}')+1));
  assert.deepEqual(parse(archived.natif),acceptedExport);
  acceptedExport=parse(archived.export);
  for(const key of proof.cellulesSupprimees)delete acceptedExport.cells[key];
  for(const [cid,meta] of Object.entries(proof.registreMetadataDerivees))Object.assign(acceptedExport.fluvialCourses[cid],plain(meta));
  assert.equal(Object.keys(acceptedExport.cells).length,14703);
  assert.equal(Object.values(acceptedExport.cells).reduce((n,c)=>n+(c.fluvialCurrents || []).length,0),1587);
}
const dulce56Dir=path.join(base,'Audit-OCEAN/Revue-export-Dulce-56');
if(fs.existsSync(path.join(dulce56Dir,'revision-56.json'))){
  const proof=json(path.join(dulce56Dir,'revision-56.json'));
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(dulce56Dir,'avant-revision.json.gz'))));
  const text=archived.oceanSource;
  const prior=JSON.parse(text.slice(text.indexOf('{'),text.lastIndexOf('}')+1));
  assert.deepEqual(prior,acceptedExport);
  acceptedExport.fluvialIdentityMigration.svgSha256=proof.fichiersApresSha256.svgSource;
}
const dulce56IntegrationDir=path.join(base,'Audit-OCEAN/Integration-Dulce-56');
if(fs.existsSync(path.join(dulce56IntegrationDir,'integration-56.json'))){
  const proof=json(path.join(dulce56IntegrationDir,'integration-56.json'));
  const archived=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(dulce56IntegrationDir,'avant-integration.json.gz'))));
  const decode=s=>JSON.parse(s.slice(s.indexOf('{'),s.lastIndexOf('}')+1));
  assert.deepEqual(decode(archived.natif),acceptedExport);
  acceptedExport=decode(archived.export);
  for(const key of proof.cellulesSupprimees)delete acceptedExport.cells[key];
  for(const [cid,attrs] of Object.entries(proof.registreMetadataDerivees))Object.assign(acceptedExport.fluvialCourses[cid],attrs);
  acceptedExport.fluvialIdentityMigration.svgSha256=proof.fichiersApresSha256.svgSource;
}
const floride57Dir=path.join(base,'Audit-OCEAN/Revue-export-Floride-57');
if(fs.existsSync(path.join(floride57Dir,'revision-57.json'))){
 const proof=json(path.join(floride57Dir,'revision-57.json'));
 const a=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(floride57Dir,'avant-revision.json.gz'))));
 assert.deepEqual(JSON.parse(a.oceanSource.slice(a.oceanSource.indexOf('{'),a.oceanSource.lastIndexOf('}')+1)),acceptedExport);
 acceptedExport.fluvialIdentityMigration.svgSha256=proof.fichiersApresSha256.svgSource;
}
const floride57IntegrationDir=path.join(base,'Audit-OCEAN/Integration-Floride-57');
if(fs.existsSync(path.join(floride57IntegrationDir,'integration-57.json'))){
 const proof=json(path.join(floride57IntegrationDir,'integration-57.json'));
 const a=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(floride57IntegrationDir,'avant-integration.json.gz'))));
 const decode=s=>JSON.parse(s.slice(s.indexOf('{'),s.lastIndexOf('}')+1));
 assert.deepEqual(decode(a.natif),acceptedExport);acceptedExport=decode(a.export);
 for(const k of proof.cellulesSupprimees)delete acceptedExport.cells[k];
 for(const [cid,attrs] of Object.entries(proof.registreMetadataDerivees))Object.assign(acceptedExport.fluvialCourses[cid],attrs);
 acceptedExport.fluvialIdentityMigration.svgSha256=proof.fichiersApresSha256.svgSource;
}
const affluents58Dir=path.join(base,'Audit-OCEAN/Integration-Affluents-Mississippi-58');
if(fs.existsSync(path.join(affluents58Dir,'integration-58.json'))){
 const proof=json(path.join(affluents58Dir,'integration-58.json'));
 const a=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(affluents58Dir,'avant-integration.json.gz'))));
 const decode=s=>JSON.parse(s.slice(s.indexOf('{'),s.lastIndexOf('}')+1));
 assert.deepEqual(decode(a.natif),acceptedExport);acceptedExport=decode(a.export);
 for(const k of proof.cellulesSupprimees)delete acceptedExport.cells[k];
 for(const [cid,attrs] of Object.entries(proof.registreMetadataDerivees))Object.assign(acceptedExport.fluvialCourses[cid],attrs);
 acceptedExport.fluvialIdentityMigration.svgSha256=proof.fichiersApresSha256.svgSource;
}
const final59Dir=path.join(base,'Audit-OCEAN/Cloture-OCEAN-59');
if(fs.existsSync(path.join(final59Dir,'integration-59.json'))){
 const proof=json(path.join(final59Dir,'integration-59.json'));
 const a=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(final59Dir,'avant-integration.json.gz'))));
 const decode=s=>JSON.parse(s.slice(s.indexOf('{'),s.lastIndexOf('}')+1));
 assert.deepEqual(decode(a.natif),acceptedExport);acceptedExport=decode(a.export);
 for(const k of proof.cellulesSupprimees)delete acceptedExport.cells[k];
 for(const [cid,attrs] of Object.entries(proof.registreMetadataDerivees))Object.assign(acceptedExport.fluvialCourses[cid],attrs);
 acceptedExport.fluvialIdentityMigration.svgSha256=proof.fichiersApresSha256.svgSource;
}
const masque60Dir=path.join(base,'Audit-OCEAN/Masque-60');
if(fs.existsSync(path.join(masque60Dir,'masque-60.json'))){
 const proof=json(path.join(masque60Dir,'masque-60.json'));
 const a=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(masque60Dir,'avant-masque.json.gz'))));
 assert.deepEqual(JSON.parse(a.oceanSource.slice(a.oceanSource.indexOf('{'),a.oceanSource.lastIndexOf('}')+1)),acceptedExport);
 acceptedExport.fluvialIdentityMigration.svgSha256=proof.fichiersApresSha256.svgSource;
}
const masque61Dir=path.join(base,'Audit-OCEAN/Masque-61');
if(fs.existsSync(path.join(masque61Dir,'masque-61.json'))){
 const proof=json(path.join(masque61Dir,'masque-61.json'));
 const a=JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(masque61Dir,'avant-masque.json.gz'))));
 assert.deepEqual(JSON.parse(a.oceanSource.slice(a.oceanSource.indexOf('{'),a.oceanSource.lastIndexOf('}')+1)),acceptedExport);
 acceptedExport.fluvialIdentityMigration.svgSha256=proof.fichiersApresSha256.svgSource;
}
for (const cell of Object.values(expected)) {
  for (const c of cell.fluvialCurrents || []) {c.courseId = remap(c.courseId); delete c.riverId;}
}
if (sector?.appliquee) for (const change of sector.changements) expected[change.cellule].fluvialCurrents[change.indexCourant].courseId=change.apres;
assert.deepEqual(grid.cells, acceptedExport ? acceptedExport.cells : expected, 'Les cellules intégrées doivent correspondre à l’export validé, ou à la migration historique.');
const mouths=original.fluvialMouths.map(m => ({...m,courseId:remap(m.courseId)}));
if (sector?.appliquee) for (const m of mouths) {
  const replacement=sector.embouchuresActualisees.find(r=>m.courseId==='tabasco-r-main' && r.cellKey===m.cellKey);
  if(replacement)m.courseId=replacement.courseId;
}
assert.deepEqual(grid.fluvialMouths, acceptedExport ? acceptedExport.fluvialMouths : mouths);
assert.deepEqual(grid.fluvialConnections, acceptedExport ? acceptedExport.fluvialConnections : original.fluvialConnections.map(c => ({...c,fromCourseId:remap(c.fromCourseId),toCourseId:remap(c.toCourseId)})));
if(acceptedExport)assert.deepEqual(grid.fluvialCourses,acceptedExport.fluvialCourses);
for (const [key,value] of Object.entries(original)) {
  if (!['cells','fluvialSchemaVersion','fluvialCourses','fluvialMouths','fluvialConnections'].includes(key)) assert.deepEqual(grid[key], value, key);
}
const identities = json(path.join(out,'identites-svg.json')).courses;
assert.equal(Object.keys(identities).length,revision ? 214 : 213);
assert.equal(Object.keys(grid.fluvialCourses).length,revision ? 214 : integration ? 213 : 214);
let pending = 0;
for (const cell of Object.values(grid.cells)) for (const c of cell.fluvialCurrents || []) {
  assert.ok(grid.fluvialCourses[c.courseId]);
  assert.ok(!Object.hasOwn(c,'riverId'));
  if (grid.fluvialCourses[c.courseId].identityMigrationPending) pending++;
}
assert.equal(pending,integration ? 0 : sector?.appliquee ? sector.arbitrages : 20);
for (const [id, identity] of Object.entries(identities)) {
  assert.equal(grid.fluvialCourses[id].riverId, identity.riverId);
  assert.equal(grid.fluvialCourses[id].watercourseId, identity.watercourseId);
}
for (const id of ['dulce-1','dulce-5','lac-nicaragua-bras-1','lac-nicaragua-bras-5','san-juan-monagas','zacatula','st-marks']) assert.equal(grid.fluvialCourses[id].watercourseId,id);
for (const id of ['ochio-b','colorado-bras-1','colorado-bras-2','corretine-b']) assert.equal(grid.fluvialCourses[id].watercourseId, id.startsWith('colorado') ? 'colorado' : id.slice(0,-2));
vm.runInContext(fs.readFileSync(path.join(repo,'js/fleuves-data.js'),'utf8')+'\nthis.fleuves=FLEUVES_DATA;',ctx);
assert.equal(Object.keys(ctx.fleuves).length,revision ? 168 : 167);
assert.equal(Object.values(ctx.fleuves).reduce((n,f)=>n+f.branches.length,0),revision ? 214 : 213);
if(revision){
  assert.ok(!grid.fluvialCourses['balsas-a']);
  assert.equal(grid.fluvialCourses['balsas-b'].branch,'b');
  assert.ok(ctx.fleuves.zacatula.relations.some(r=>r.targetCourseId==='atoyac'));
  assert.ok(ctx.fleuves.balsas.relations.some(r=>r.sourceCourseId==='balsas-b' && r.targetCourseId==='zacatula-harbor'));
}
assert.ok(!JSON.stringify(ctx.fleuves).includes('"riverId"'));
if(ovarabiche42)assert.ok(ctx.fleuves['cano-bariquen'].relations.some(r=>r.extremite==='start' && r.targetCourseId==='ovarabiche'));
if(orenoque43){
  assert.ok(ctx.fleuves.ovarabiche.branches.some(b=>b.modernNames?.includes('Caño Guariquén')));
  assert.ok(ctx.fleuves.europa.branches.some(b=>b.modernNames?.includes('Caño Manamo')));
  assert.equal(grid.fluvialCourses.orenoque.svgObjects.filter(o=>o.geometry==='surface').length,3);
  assert.equal(grid.fluvialCourses.bariquicometo.svgObjects.filter(o=>o.geometry==='surface').length,1);
}
assert.ok((marateka ? ctx.fleuves.copanama : ctx.fleuves.marateka).relations.some(r=>r.sourceCourseId===(marateka?'copanama-b':'marateka-d') && r.targetCourseId==='marateka-b'));
assert.ok(ctx.fleuves['green-creek'].relations.some(r=>r.extremite==='start' && ['declared-origin','declared-contact'].includes(r.type) && r.targetCourseId==='stono'));

// Zone Editor : vrai code de formulaire et de sauvegarde, DOM minimal en mémoire.
ctx.customOceanGrid = plain(grid);
ctx.escapeAttr = value => String(value).replaceAll('&','&amp;').replaceAll('"','&quot;');
ctx.escapeHtmlText = ctx.escapeAttr;
ctx.cloneJSON = plain;
ctx.oceanTargetKeys = () => ['1_1'];
ctx.selectedSeaCellKey = '1_1';
ctx.selectedOceanCellKeys = new Set();
ctx.ctx = {isOcean:true};
ctx.oceanCellEditing = true;
ctx.sessionEditedOceanCellKeys = new Set();
ctx.R = {OCEAN_HEX_GRID:1,OCEAN_SELECTION:2,SEA_PANEL:4};
ctx.refresh = () => {};
ctx.pushUndo = () => {};
ctx.rememberOriginalOceanCell = () => {};
ctx.alert = message => {throw new Error(message);};
vm.runInContext(fs.readFileSync(path.join(repo,'tools/zone-editor-ocean.js'),'utf8'),ctx);
assert.equal(ctx.ensureOceanFluvialSchemaV2(ctx.customOceanGrid).fluvialSchemaVersion,3);
assert.equal(ctx.oceanFluvialCourseName({courseId:'ochio'}),'Ochio River');
const single = {q:1,r:1,natureNav:'fluviale',fluvialCurrents:[{courseId:'ochio',speedKnot:.8,dirToDeg:30,xKnot:.693,yKnot:.4,source:'manual'}]};
ctx.customOceanGrid.cells = {'1_1': single};
ctx.customOceanGrid.fluvialMouths = [{courseId:'ochio',cellKey:'1_1'}];
ctx.customOceanGrid.fluvialConnections = [];
ctx.customOceanGrid.fluvialCourses.ochio.terminalPolicy = {type:'sea',mouthMode:'single'};
const cell = ctx.customOceanGrid.cells['1_1'];
assert.equal(ctx.fluvialCurrentFormState(cell)[0].riverId,'Ochio River');
const html = ctx.formatFluvialCurrentRows(cell);
if(marateka){
  assert.match(html,/value="copanama-b"/);
  assert.doesNotMatch(html,/value="marateka-d"/);
  assert.equal(grid.fluvialCourses['copanama-b'].watercourseId,'copanama');
}
assert.match(html,/value="Ochio River"/);
assert.match(html,/value="wando"/,'Un cours sans cellules reste sélectionnable.');
if(revision){
  assert.match(html,/value="balsas-b"/);
  assert.match(html,/value="zacatula-harbor"/);
  assert.doesNotMatch(html,/value="balsas-a"/);
}
assert.deepEqual(plain(ctx.oceanFluvialCurrentRecord({courseId:'ochio',riverId:'ancien nom',speedKnot:.8})),{courseId:'ochio',speedKnot:.8});

const field = (value, initial=value) => ({value, dataset:{initial:String(initial)}, focus(){}});
const check = value => ({checked:value,dataset:{initial:String(value)}});
const fields = {
  enabled:check(true),riverId:field('Ochio — nom modifié','Ochio River'),speed:field('0.8'),direction:field('30'),
  attachmentCourseId:field('ochio'),courseId:field('ochio'),renameCourseId:check(false),
  watercourseId:field('ochio'),branch:field('main'),source:field('manual'),
  terminalType:field('sea'),mouthMode:field('single'),terminalReason:field(''),mouth:check(true),multipleMouth:check(false),
};
const row = {dataset:{originalCourseId:'ochio'},querySelector:selector => fields[selector.match(/="(.*?)"/)[1]] || null};
const inputs = {'ocean-main-speed':field('0'),'ocean-main-dir':field('0'),'ocean-main-calm':check(false),
  'ocean-has-coastal':check(false),'ocean-coastal-speed':field('0'),'ocean-coastal-dir':field('0'),
  'ocean-nature-nav':field('fluviale'),'ocean-domain':field(''),
  'ocean-fluvial-currents':{dataset:{initial:JSON.stringify(ctx.fluvialCurrentFormState(cell))}}};
ctx.document = {getElementById:id=>inputs[id] || null,querySelectorAll:selector=>selector==='.ocean-fluvial-current'?[row]:[]};
ctx.oceanEditTargets = () => [cell];
const vectorBefore = plain(cell.fluvialCurrents[0]);
ctx.applyOceanCellEdit();
assert.equal(ctx.customOceanGrid.fluvialCourses.ochio.riverId,'Ochio — nom modifié');
assert.equal(ctx.customOceanGrid.fluvialCourses['ochio-b'].riverId,'Ochio River','Un nom de cours ne renomme pas silencieusement les autres bras.');
assert.equal(ctx.oceanFluvialCourseName(cell.fluvialCurrents[0]),'Ochio — nom modifié');
assert.deepEqual(plain(cell.fluvialCurrents[0]),vectorBefore,'Un renommage ne réécrit pas le vecteur.');
assert.ok(ctx.customOceanGrid.fluvialCourses.wando,'L’élagage ne supprime pas les identités SVG sans courant.');
if(revision){
  assert.ok(ctx.customOceanGrid.fluvialCourses['zacatula-harbor'],'La sauvegarde garde la baie sans courant.');
  assert.ok(ctx.customOceanGrid.fluvialCourses['balsas-b'],'La sauvegarde garde le bras renommé sans courant.');
}
assert.ok(!Object.hasOwn(cell.fluvialCurrents[0],'riverId'));

// Création manuelle : le nom entre au registre et jamais dans le courant.
row.dataset.originalCourseId = '';
Object.assign(fields, {
  enabled:{checked:true,dataset:{initial:'false'}},riverId:field('Affluent expérimental',''),
  attachmentCourseId:field(''),courseId:field(''),watercourseId:field(''),branch:field('main'),
  terminalType:field('unresolved'),terminalReason:field('Cours manuel à vérifier'),mouth:check(false),
});
ctx.applyOceanCellEdit();
assert.equal(cell.fluvialCurrents.length,2);
assert.equal(cell.fluvialCurrents[1].courseId,'affluent-experimental');
assert.equal(ctx.customOceanGrid.fluvialCourses['affluent-experimental'].riverId,'Affluent expérimental');
assert.ok(!Object.hasOwn(cell.fluvialCurrents[1],'riverId'));

// Renommage technique global : courant et registre suivent la même clé.
row.dataset.originalCourseId = 'affluent-experimental';
Object.assign(fields, {
  enabled:check(true),riverId:field('Affluent expérimental'),
  attachmentCourseId:field('affluent-experimental'),courseId:field('affluent-test','affluent-experimental'),
  renameCourseId:{checked:true,dataset:{initial:'false'}},watercourseId:field('affluent-experimental'),
});
ctx.applyOceanCellEdit();
assert.ok(!ctx.customOceanGrid.fluvialCourses['affluent-experimental']);
assert.ok(ctx.customOceanGrid.fluvialCourses['affluent-test']);
assert.equal(cell.fluvialCurrents[1].courseId,'affluent-test');
assert.ok(cell.fluvialCurrents.every(c=>!Object.hasOwn(c,'riverId')));
console.log(`OK : migration exhaustive, ${Object.keys(identities).length} identités/${Object.keys(ctx.fleuves).length} familles ; lecture, édition, création et renommage technique dans Zone Editor.`);
