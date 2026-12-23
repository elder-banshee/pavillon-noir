// Régénère le maillage du pilote automatique après une modification du masque
// (ZONES_OCEAN_BOUNDS) ou des rails fluviaux (js/fleuves-rails.js), puis l'exporte
// vers js/pilote-maillage-data.js et rejoue les contrôles. Les rails partent aussi du
// masque : s'il a changé, lancer d'abord tools/fluvial-rails/generer-rails.js.
// Prérequis : Node 20, Python 3.10+ avec shapely 2.1 (GEOS 3.13) et numpy.
//   node tools/pilote-maillage/generer-tout.js
// Étapes (tools/pilote-maillage/generation, sorties intermédiaires dans sortie/) :
//   1. exporter-sources.js : géométries du dépôt -> sources.json
//   2. domaines.py         : eau maritime et emprises des surfaces -> domaines.geojson
//   3. reseau.py           : régimes, maillages, raccords -> reseau-integre.json.gz
//   4. approches.py        : interfaces d'approche mer / fleuve -> interfaces-approche.json
//   5. exporter-donnees.js : -> js/pilote-maillage-data.js
//   6. verifier-routes.js  : routes témoins avec le nouveau maillage
'use strict';
const path = require('path');
const { spawnSync } = require('child_process');

const RACINE = path.resolve(__dirname, '..', '..');
const G = path.join(__dirname, 'generation');
const PYTHON = process.env.PN_PYTHON || 'python';
const etapes = [
  ['node', [path.join(G, 'exporter-sources.js')]],
  [PYTHON, ['-B', path.join(G, 'domaines.py')]],
  [PYTHON, ['-B', path.join(G, 'reseau.py')]],
  [PYTHON, ['-B', path.join(G, 'approches.py')]],
  ['node', [path.join(__dirname, 'exporter-donnees.js')]],
  ['node', [path.join(__dirname, 'verifier-routes.js')]],
];
for (const [cmd, args] of etapes) {
  console.log(`\n> ${path.basename(args[args.length - 1])}`);
  const r = spawnSync(cmd, args, { cwd: RACINE, stdio: 'inherit' });
  if (r.status !== 0) {
    console.error(`Echec de ${path.basename(args[args.length - 1])} (code ${r.status}).`);
    process.exit(r.status || 1);
  }
}
console.log('\nMaillage regenere. Penser a committer js/pilote-maillage-data.js.');
