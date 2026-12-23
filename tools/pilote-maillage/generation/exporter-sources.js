// Étape 1 de la génération du maillage : exporte les géométries sources du dépôt
// (masque ZONES_OCEAN_BOUNDS, rails et surfaces FLEUVES_RAILS) au format lu par les
// scripts Python, avec la fonction de lecture des contours du pilote (mêmes anneaux que
// ceux qu'il interprète). Le masque contient déjà les îles et îlots : les territoires de
// ZONES_DATA n'interviennent pas (décision de Ronan, 23/12/2026).
// Repris de Prompts/Pilote-Etape-0/exporter.cjs (partie nécessaire à la génération).
//   node tools/pilote-maillage/generation/exporter-sources.js
'use strict';
const fs = require('fs');
const path = require('path');
const { creerPilote, globale } = require('../../pilote-corpus/harness');
const { empreintesMaillage } = require('../empreintes');

const SORTIE = path.join(__dirname, 'sortie');
creerPilote({ niveau: 5, internes: ['zoneSeaRings'] });
const I = globalThis.window.NavigationJaillotInternes;
const masks = Object.entries(globale('ZONES_OCEAN_BOUNDS')).map(([id, bounds]) => ({
  id, rings: I.zoneSeaRings(bounds.zone),
}));
const sources = {
  empreintes: empreintesMaillage(),
  masks, rails: globale('FLEUVES_RAILS'),
};
fs.mkdirSync(SORTIE, { recursive: true });
fs.writeFileSync(path.join(SORTIE, 'sources.json'), JSON.stringify(sources) + '\n');
console.log(`sources.json : ${masks.length} masques, ${sources.rails.surfaces.length} surfaces, ${sources.rails.aretes.length} aretes de rail`);
