'use strict';
// Migration d'identité seulement. Les vingt courants Tabasco ambigus restent
// explicitement transitoires jusqu'à leur réconciliation géographique.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const zlib = require('node:zlib');
const crypto = require('node:crypto');
const assert = require('node:assert/strict');
const repo = path.resolve(__dirname, '..');
const base = path.resolve(repo, '../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14');
const output = path.join(base, 'Audit-OCEAN/Migration-index');
const file = path.join(repo, 'js/ocean-hex-grid.js');
const source = fs.readFileSync(file, 'utf8');
const ctx = {};
vm.createContext(ctx);
vm.runInContext(source + '\nthis.grid=OCEAN_HEX_GRID;', ctx);
const original = JSON.parse(JSON.stringify(ctx.grid));
assert.notEqual(original.fluvialSchemaVersion, 3, 'Migration déjà appliquée.');
const grid = JSON.parse(JSON.stringify(original));
const identities = JSON.parse(fs.readFileSync(path.join(output, 'identites-svg.json'), 'utf8'));
const config = JSON.parse(fs.readFileSync(path.join(repo, 'tools/fluvial-research/correspondance-courseids-svg-ocean.json'), 'utf8'));
const splits = config.repartitionsCourseIds;
const mapId = id => Object.hasOwn(splits, id) ? id : (config.aliases[id] || id);
const records = {};
for (const [id, identity] of Object.entries(identities.courses)) {
  const predecessors = Object.entries(original.fluvialCourses).filter(([old]) => (config.aliases[old] || old) === id);
  const inherited = predecessors[0]?.[1] || {};
  records[id] = {
    ...inherited,
    ...identity,
    terminalPolicy: inherited.terminalPolicy || {type: 'unresolved', reason: 'Terminaison SVG à réconcilier avec les cellules OCEAN.'},
    legacyCourseIds: predecessors.map(([old]) => old),
    cellReconciliation: 'a-faire',
  };
}
const pending = [];
for (const [old, split] of Object.entries(splits)) {
  records[old] = {
    ...original.fluvialCourses[old],
    riverId: 'Rio Tabasco / Rio Usumacinta — attribution à réconcilier',
    watercourseId: 'migration-tabasco-usumacinta',
    identityMigrationPending: true,
    migrationCandidates: split.destinations,
    migrationMouthRules: split.embouchures,
  };
  pending.push(old);
}
grid.fluvialCourses = records;
let currents = 0;
const pendingCells = [];
for (const [key, cell] of Object.entries(grid.cells)) {
  for (const current of cell.fluvialCurrents || []) {
    const old = current.courseId;
    current.courseId = mapId(old);
    delete current.riverId;
    assert.ok(records[current.courseId], `${key}: ${current.courseId}`);
    if (pending.includes(current.courseId)) pendingCells.push(key);
    currents++;
  }
}
for (const mouth of grid.fluvialMouths) mouth.courseId = mapId(mouth.courseId);
for (const connection of grid.fluvialConnections) {
  connection.fromCourseId = mapId(connection.fromCourseId);
  connection.toCourseId = mapId(connection.toCourseId);
}
grid.fluvialSchemaVersion = 3;
grid.fluvialIdentityMigration = {
  date: '2026-12-17', status: 'index-migre-cellules-a-reconcilier',
  svgSha256: identities.sourceSha256,
  pendingCourseIds: pending,
  note: 'Les identités canoniques viennent du SVG. Les affectations, embouchures, ancrages et vecteurs hérités restent à réconcilier secteur par secteur. tabasco-r-main est exclusivement une entrée de migration, pas un cours canonique.',
};
// Vérification exhaustive des cellules : seuls courseId et riverId peuvent changer.
for (const [key, oldCell] of Object.entries(original.cells)) {
  const expected = JSON.parse(JSON.stringify(oldCell));
  for (const c of expected.fluvialCurrents || []) {c.courseId = mapId(c.courseId); delete c.riverId;}
  assert.deepEqual(grid.cells[key], expected, key);
}
assert.equal(Object.keys(grid.cells).length, Object.keys(original.cells).length);
const expectedMouths = original.fluvialMouths.map(m => ({...m, courseId: mapId(m.courseId)}));
assert.deepEqual(grid.fluvialMouths, expectedMouths);
assert.deepEqual(grid.fluvialConnections, original.fluvialConnections.map(c => ({...c, fromCourseId: mapId(c.fromCourseId), toCourseId: mapId(c.toCourseId)})));
assert.equal(currents, 1594);
assert.equal(pendingCells.length, 20);
const snapshot = path.join(output, 'avant-migration-ocean.json.gz');
assert.ok(!fs.existsSync(snapshot), 'Archive de départ déjà présente.');
fs.writeFileSync(snapshot, zlib.gzipSync(Buffer.from(JSON.stringify(original))));
const start = source.indexOf('{');
const end = source.lastIndexOf('}');
const result = source.slice(0, start) + JSON.stringify(grid) + source.slice(end + 1);
fs.writeFileSync(file, result, 'utf8');
const proof = {
  date: '2026-12-17', canonicalCourses: Object.keys(identities.courses).length,
  transitionalCourses: pending, pendingCells, currents, removedCurrentNames: currents,
  geographyAndVectorsUnchanged: true, mouthsAndAnchorsUnchanged: true,
  sha256Before: crypto.createHash('sha256').update(source).digest('hex'),
  sha256After: crypto.createHash('sha256').update(result).digest('hex'),
};
fs.writeFileSync(path.join(output, 'migration-index-suivi.json'), JSON.stringify(proof, null, 2)+'\n');
console.log(JSON.stringify(proof));
