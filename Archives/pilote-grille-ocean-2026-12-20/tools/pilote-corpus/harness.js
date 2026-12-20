// ARCHIVE (20/12/2026) - Harnais du pilote historique sur grille OCEAN.
// Charge les donnees du site (dossier js/ du depot) et le moteur archive
// (../../js/navigation-jaillot.js de cette archive), qui contient encore la grille
// OCEAN, le reseau fluvial a rails et surfaces, et les approches fines.
// Sert de reference et de secours, et au generateur de rails (raccords mer).
// Usage : const { creerPilote } = require('./harness'); const nav = creerPilote({ niveau: 5 });
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ARCHIVE = path.resolve(__dirname, '..', '..');
const RACINE = path.resolve(ARCHIVE, '..', '..');
const SCRIPTS = [
  'js/zones-data.js',
  'js/carte-data.js',
  'js/villes-data.js',
  'js/ships-data.js',
  'js/recherche-commune.js',
  'js/ocean-hex-grid.js',
  'js/fleuves-rails.js',
  'js/pilote-maillage-data.js',
  'js/pilote-maillage.js',
  'js/navigation-jaillot.js',
];

// Conditions de reference : mode MJ sans test (tous modificateurs actifs),
// ou niveau Nav simule (mode test MJ) si niveau < 5.
// Les scripts sont executes dans le contexte principal de Node (runInThisContext) :
// un contexte vm separe ralentit le calcul d'un facteur ~10. Un seul pilote par
// processus ; le niveau peut ensuite etre change avec definirConditions().
let piloteCharge = null;

function definirConditions({ niveau = 5, categorieTest = 0 } = {}) {
  globalThis.modeMJ = true;
  globalThis.niveauNavigation = niveau;
  globalThis.categorieTailleTest = categorieTest;
  globalThis.testNiveauNavActif = niveau < 5 || categorieTest > 0;
  if (piloteCharge && typeof globalThis.invaliderCacheHautsFonds === 'function') {
    globalThis.invaliderCacheHautsFonds();
  }
}

function creerPilote(conditions = {}) {
  if (piloteCharge) {
    definirConditions(conditions);
    return piloteCharge;
  }
  const ctx = globalThis;
  ctx.CustomEvent = class { constructor(type, init) { this.type = type; this.detail = init?.detail; } };
  ctx.window = ctx;
  ctx.self = ctx;
  ctx.addEventListener = () => {};
  ctx.dispatchEvent = () => {};
  ctx.document = {
    addEventListener() {}, getElementById() { return null; }, querySelector() { return null; },
    querySelectorAll() { return []; }, createElement() { return { style: {}, classList: { add() {}, remove() {} } }; },
  };
  definirConditions(conditions);
  for (const rel of SCRIPTS) {
    // Le moteur vient de l'archive ; les donnees, du depot.
    const base = rel === 'js/navigation-jaillot.js' ? ARCHIVE : RACINE;
    let code = fs.readFileSync(path.join(base, rel), 'utf8');
    // Diagnostic uniquement : expose des fonctions internes du pilote, sans modifier le fichier.
    if (rel === 'js/navigation-jaillot.js' && Array.isArray(conditions.internes) && conditions.internes.length) {
      code = code.replace('window.NavigationJaillot = {',
        `window.NavigationJaillotInternes = { ${conditions.internes.join(', ')} };\n  window.NavigationJaillot = {`);
    }
    vm.runInThisContext(code, { filename: rel });
  }
  if (!ctx.NavigationJaillot) throw new Error('NavigationJaillot non expose apres chargement.');
  piloteCharge = ctx.NavigationJaillot;
  return piloteCharge;
}

// Les `const` de premier niveau des scripts (VILLES, OCEAN_HEX_GRID...) vivent dans
// la portee lexicale globale, pas sur globalThis : les lire par evaluation.
function globale(nom) {
  return vm.runInThisContext(`typeof ${nom} === 'undefined' ? undefined : ${nom}`);
}

module.exports = { creerPilote, definirConditions, globale, RACINE };
