// Charge le pilote automatique hors navigateur (Node), avec les donnees du site.
// Usage : const { creerPilote } = require('./harness'); const nav = creerPilote({ niveau: 5 });
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const RACINE = path.resolve(__dirname, '..', '..');
const SCRIPTS = [
  'js/zones-data.js',
  'js/carte-data.js',
  'js/villes-data.js',
  'js/ships-data.js',
  'js/recherche-commune.js',
  'js/ocean-hex-grid.js',
  'js/fleuves-acces.js',
  'js/fleuves-rails.js',
  'js/pilote-maillage-data.js',
  'js/pilote-maillage.js',
  'js/passes-data.js',
  'js/navigation-jaillot.js',
];

// Conditions de reference : mode MJ sans test (tous modificateurs actifs),
// ou niveau Nav simule (mode test MJ) si niveau < 5.
// Les scripts sont executes dans le contexte principal de Node (runInThisContext) :
// un contexte vm separe ralentit le calcul d'un facteur ~10. Un seul pilote par
// processus ; le niveau peut ensuite etre change avec definirConditions().
let piloteCharge = null;

function definirConditions({ niveau = 5, tirantTest = 0, saison = null, cotiere = false } = {}) {
  globalThis.modeMJ = true;
  globalThis.saisonVents = saison; // 'hiver', 'ete' ou null (CARTE_SAISON)
  globalThis.routeCotiere = cotiere; // route « par les côtes »
  globalThis.niveauNavigation = niveau;
  globalThis.tirantEauTest = tirantTest;
  globalThis.testNiveauNavActif = niveau < 5 || tirantTest > 0;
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
    let code = fs.readFileSync(path.join(RACINE, rel), 'utf8');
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
