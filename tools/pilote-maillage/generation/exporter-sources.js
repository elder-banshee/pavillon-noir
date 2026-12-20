// Étape 1 de la génération du maillage : exporte les géométries sources du dépôt
// (masque ZONES_OCEAN_BOUNDS, terres ZONES_DATA hors hauts-fonds, rails et surfaces
// FLEUVES_RAILS) au format lu par les scripts Python, avec les fonctions de lecture
// des contours du pilote (mêmes anneaux que ceux qu'il interprète).
// Repris de Prompts/Pilote-Etape-0/exporter.cjs (partie nécessaire à la génération).
//   node tools/pilote-maillage/generation/exporter-sources.js
'use strict';
const fs = require('fs');
const path = require('path');
const { createHash } = require('crypto');
const { creerPilote, globale, RACINE } = require('../../pilote-corpus/harness');

const SORTIE = path.join(__dirname, 'sortie');
creerPilote({ niveau: 5, internes: ['zoneSeaRings', 'normaliserContour'] });
const I = globalThis.window.NavigationJaillotInternes;
const zones = globale('ZONES_DATA');
const shoals = globale('ZONES_SHOAL');
const masks = Object.entries(globale('ZONES_OCEAN_BOUNDS')).map(([id, bounds]) => ({
  id, rings: I.zoneSeaRings(bounds.zone),
}));
const lands = Object.entries(zones).filter(([id]) => !Object.hasOwn(shoals, id))
  .flatMap(([id, contours]) => Array.isArray(contours) ? contours.map((contour, index) => ({
    id: `${id}:${index}`, points: I.normaliserContour(contour),
  })).filter(c => c.points?.length >= 3) : []);
const sha = rel => createHash('sha256').update(fs.readFileSync(path.join(RACINE, rel))).digest('hex');
const sources = {
  empreintes: { 'js/zones-data.js': sha('js/zones-data.js'), 'js/fleuves-rails.js': sha('js/fleuves-rails.js') },
  masks, lands, rails: globale('FLEUVES_RAILS'),
};
fs.mkdirSync(SORTIE, { recursive: true });
fs.writeFileSync(path.join(SORTIE, 'sources.json'), JSON.stringify(sources) + '\n');
console.log(`sources.json : ${masks.length} masques, ${lands.length} terres, ${sources.rails.surfaces.length} surfaces, ${sources.rails.aretes.length} aretes de rail`);
