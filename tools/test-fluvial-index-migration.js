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
const integrationDir=path.join(base,'Audit-OCEAN/Integration-Tabasco-32');
const integration=fs.existsSync(path.join(integrationDir,'integration-32.json')) ? json(path.join(integrationDir,'integration-32.json')) : null;
const accepted=integration ? JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(integrationDir,'avant-integration.json.gz')))) : null;
const acceptedExport=accepted ? JSON.parse(accepted.exportSource.slice(accepted.exportSource.indexOf('{'),accepted.exportSource.lastIndexOf('}')+1)) : null;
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
assert.equal(Object.keys(identities).length,213);
assert.equal(Object.keys(grid.fluvialCourses).length,integration ? 213 : 214);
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
assert.equal(Object.keys(ctx.fleuves).length,167);
assert.equal(Object.values(ctx.fleuves).reduce((n,f)=>n+f.branches.length,0),213);
assert.ok(!JSON.stringify(ctx.fleuves).includes('"riverId"'));
assert.ok(ctx.fleuves.marateka.relations.some(r=>r.sourceCourseId==='marateka-d' && r.targetCourseId==='marateka-b'));
assert.ok(ctx.fleuves['green-creek'].relations.some(r=>r.type==='declared-origin' && r.targetCourseId==='stono'));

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
assert.match(html,/value="Ochio River"/);
assert.match(html,/value="wando"/,'Un cours sans cellules reste sélectionnable.');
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
console.log('OK : migration exhaustive, 213 identités/167 familles, géographie préservée ; lecture, édition, création et renommage technique dans Zone Editor sans noms dupliqués.');
