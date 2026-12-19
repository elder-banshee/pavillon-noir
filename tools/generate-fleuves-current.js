'use strict';
// Identité/hiérarchie/topologie légère depuis le SVG courant et le registre migré.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const {execFileSync} = require('node:child_process');
const ROOT = path.resolve(__dirname, '..');
const BASE = path.resolve(ROOT, '../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14');
execFileSync('python', [path.join(ROOT, 'tools/prepare-fluvial-index.py')], {stdio: 'inherit'});
const source = JSON.parse(fs.readFileSync(path.join(BASE, 'Audit-OCEAN/Migration-index/identites-svg.json'), 'utf8'));
const ctx = {};
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(ROOT, 'js/ocean-hex-grid.js'), 'utf8')+'\nthis.grid=OCEAN_HEX_GRID;', ctx);
const grid = ctx.grid;
assert.equal(grid.fluvialSchemaVersion, 3);
const fleuves = {};
for (const [cid, identity] of Object.entries(source.courses)) {
  const registered = grid.fluvialCourses[cid];
  assert.ok(registered && !registered.identityMigrationPending, cid);
  assert.equal(registered.watercourseId, identity.watercourseId, cid);
  assert.equal(registered.riverId, identity.riverId, `Nom du registre différent du SVG : ${cid}`);
  const family = identity.watercourseId;
  fleuves[family] ||= {name: grid.fluvialCourses[family]?.riverId || registered.riverId, branches: [], cellCount: 0, outlets: [], relations: []};
  const cells = Object.values(grid.cells).filter(cell => (cell.fluvialCurrents || []).some(c => c.courseId === cid));
  fleuves[family].branches.push({courseId: cid, name: registered.riverId, branch: identity.branch,
    cellCount: cells.length, oceanTopologyPending: !String(registered.cellReconciliation || '').startsWith('valide-utilisateur-'), terminalPolicy: registered.terminalPolicy,
    geometries: [...new Set(identity.svgObjects.map(o => o.geometry))],
    objects: identity.svgObjects, ...(identity.modernNames.length ? {modernNames: identity.modernNames} : {})});
  // Ne pas substituer aux déclarations SVG les anciennes relations OCEAN,
  // connues comme fausses par endroits. Aucun calcul de passage implicite.
  for (const connection of identity.svgConnections) {
    assert.ok(source.courses[connection.targetCourseId]);
    fleuves[family].relations.push({type: connection.status.startsWith('origine-') ? 'declared-origin' : 'declared-contact', sourceCourseId: cid, ...connection});
    if (connection.extremite === 'end' && connection.targetCourseId !== cid) {
      fleuves[family].outlets.push({courseId: cid, type: 'junction', targetCourseId: connection.targetCourseId, source: 'svg-declaration'});
    }
  }
  for (const mouth of grid.fluvialMouths.filter(m => m.courseId === cid)) {
    fleuves[family].outlets.push({courseId: cid, type: 'sea', cellKey: mouth.cellKey, source: String(registered.cellReconciliation || '').startsWith('valide-utilisateur-') ? 'ocean-reconcilie' : 'ocean-a-reconcilier'});
  }
}
for (const [family, item] of Object.entries(fleuves)) {
  item.branches.sort((a,b) => a.courseId.localeCompare(b.courseId));
  item.cellCount = Object.values(grid.cells).filter(cell => (cell.fluvialCurrents || []).some(c => grid.fluvialCourses[c.courseId]?.watercourseId === family)).length;
}
const header = `// FLEUVES_DATA — identité, familles explicites et topologie déclarée du SVG.
// Généré par tools/fluvial-research/generate-fleuves-data.js ; ne pas éditer.
// Clés : watercourseId ; branches[].courseId = identité stable du cours/bras.
// Les objets nommés d'un même cours peuvent être des axes et/ou des surfaces.
// relations contient des contacts déclarés, sans inventer de continuité du seul
// partage d'identité ; la géométrie des passages reste dans le SVG et le masque.
// cellCount est indicatif : les affectations OCEAN restent à réconcilier.
// Le statut de réconciliation OCEAN est indiqué par branche et par source.
// Les courants/vitesses restent dans OCEAN. Aucune coordonnée pixel ici.
// La navigation surfacique reste à implémenter dans l'import et le routage.

const FLEUVES_DATA = `;
fs.writeFileSync(path.join(ROOT, 'js/fleuves-data.js'), header+JSON.stringify(fleuves, null, 2)+`;\n\nif (typeof window !== 'undefined') window.FLEUVES_DATA = FLEUVES_DATA;\n`);
console.log(JSON.stringify({families: Object.keys(fleuves).length, courses: Object.values(fleuves).reduce((n,f) => n+f.branches.length,0)}));
