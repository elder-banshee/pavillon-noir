// Chemins et parametres du generateur de rails fluviaux.
'use strict';
const path = require('path');

const RACINE = path.resolve(__dirname, '..', '..');

module.exports = {
  RACINE,
  // Carte de travail unique, un calque par sujet (hors depot ; voir tools/svg-reference/).
  // Surcharge possible par la variable d'environnement PN_SVG_FLUVIAL.
  SVG_PRINCIPAL: process.env.PN_SVG_FLUVIAL || path.resolve(RACINE, '..',
    'Accessoires site pavillon noir', 'Sources SVG', 'Carte-de-travail', 'pavillon-noir-carte.svg'),
  SORTIE_JS: path.join(RACINE, 'js', 'fleuves-rails.js'),
  DOSSIER_RAPPORT: path.join(__dirname, 'rapport'),
  // Pas d'aplatissement des courbes de Bezier (px).
  PAS_APLATISSEMENT_PX: 2,
  // Cours declares inaccessibles et non navigables par Ronan (masque 60).
  EXCLUSIONS: ['barania', 'barania-b', 'barania-c', 'lac-de-mexico'],
  // Golfes dessines pour l'index seulement : deja dans le masque, ils se naviguent en mer,
  // vent compris (24/12/2026). Une surface fluviale y imposerait la vitesse d'un fleuve.
  GOLFES_MARITIMES: ['baie-de-san-miguel', 'golfe-uraba'],
  // Lacs navigues comme la mer (vent compris) et non comme un cours d'eau
  // (decision de Ronan du 20/12/2026) : leurs surfaces sont marquees maritimes et
  // chaque noeud de leur bord recoit aussi des amorces de trajet dans le lac.
  LACS_MARITIMES: ['lac-nicaragua', 'lac-maracaibo'],
};
