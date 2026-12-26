// Vitesses du courant des fleuves de la grille OCEAN (conception :
// Journal/CONCEPTION-COURANTS-FLEUVES.md). Chaque cours d'eau reçoit la vitesse annuelle de son
// type, modulée d'aval en amont, et le régime de crue que le pilote combine à la saison.
// Source : tools/fleuves/types-cours.json (type et régime de chaque cours, à corriger là).
// Marée (nœuds, force moyenne pendant un flot ou un jusant) : champ `maree` pour tout le cours,
// `mareeEmbouchure` pour ses seules cellules d'embouchure. Un golfe navigué comme la mer n'a pas de
// cellules à lui : `cellulesMer` désigne les cellules marines qui portent sa `maree`. Sources : claude/MAREES-ESTUAIRES.md.
// Ne touche ni aux directions, ni aux accès (tirantMax), ni aux embouchures et jonctions.
// Une vitesse saisie à la main dans Zone Editor est écrasée à la prochaine écriture.
// Usage : node tools/fleuves/generer-courants.js            (aperçu, rien n'est écrit)
//         node tools/fleuves/generer-courants.js --detail   (aperçu, un cours par ligne)
//         node tools/fleuves/generer-courants.js --ecrire   (réécrit js/ocean-hex-grid.js)
'use strict';
const fs = require('fs');
const path = require('path');

const FICHIER = path.resolve(__dirname, '..', '..', 'js', 'ocean-hex-grid.js');
const TYPES_COURS = path.join(__dirname, 'types-cours.json');

// Vitesse moyenne de l'année au milieu du cours, en nœuds.
const VITESSES = { 'grand-fleuve': 2.5, 'fleuve-moyen': 1.85, riviere: 1.25, estuaire: 0, lac: 0 };
const REGIMES = ['ete', 'hiver', 'egal']; // saison des hautes eaux (facteurs : navigation-jaillot.js)

// Facteur le long du cours, t = 0 à la sortie et 1 tout en amont.
const DELTA = 0.6, FIN_DELTA = 0.15, DEBUT_AMONT = 0.6, AMONT = 1.3;
const CELLULES_MIN_PROFIL = 5; // en dessous, le cours est trop court pour un profil

function profil(t) {
  if (t < FIN_DELTA) return DELTA + (1 - DELTA) * t / FIN_DELTA;
  if (t <= DEBUT_AMONT) return 1;
  return 1 + (AMONT - 1) * (t - DEBUT_AMONT) / (1 - DEBUT_AMONT);
}

function voisines(cle) {
  const [r, q] = cle.split('_').map(Number);
  const d = r & 1;
  return [`${r}_${q - 1}`, `${r}_${q + 1}`, `${r - 1}_${q - 1 + d}`, `${r - 1}_${q + d}`,
    `${r + 1}_${q - 1 + d}`, `${r + 1}_${q + d}`];
}

const texte = fs.readFileSync(FICHIER, 'utf8');
const marque = 'const OCEAN_HEX_GRID = ';
const debut = texte.indexOf(marque) + marque.length;
const fin = texte.indexOf(";\nif (typeof window !== 'undefined')", debut);
if (debut < marque.length || fin < 0) throw new Error('Format de js/ocean-hex-grid.js inattendu.');
const grille = JSON.parse(texte.slice(debut, fin));
const types = JSON.parse(fs.readFileSync(TYPES_COURS, 'utf8'));

// La liste et le registre doivent désigner exactement les mêmes cours d'eau.
const famille = id => grille.fluvialCourses[id].watercourseId || id;
const familles = new Set(Object.keys(grille.fluvialCourses).map(famille));
const absents = [...familles].filter(f => !types[f]);
const inconnus = Object.keys(types).filter(f => !familles.has(f));
if (absents.length || inconnus.length) {
  throw new Error(`types-cours.json : absents [${absents.join(', ')}], inconnus [${inconnus.join(', ')}].`);
}
for (const [f, { type, regime, maree = 0, mareeEmbouchure = 0 }] of Object.entries(types)) {
  if (!(maree >= 0 && mareeEmbouchure >= 0)) throw new Error(`${f} : marée invalide.`);
  if (!(type in VITESSES)) throw new Error(`${f} : type inconnu « ${type} ».`);
  if (!REGIMES.includes(regime)) throw new Error(`${f} : régime inconnu « ${regime} ».`);
}

const cours = new Map(); // courseId -> Map(cellule -> courant)
for (const [cle, cellule] of Object.entries(grille.cells)) {
  for (const courant of cellule.fluvialCurrents || []) {
    if (!grille.fluvialCourses[courant.courseId]) throw new Error(`${cle} : cours ${courant.courseId} hors registre.`);
    if (!Number.isFinite(courant.dirToDeg)) throw new Error(`${cle} : ${courant.courseId} sans direction.`);
    if (!cours.has(courant.courseId)) cours.set(courant.courseId, new Map());
    cours.get(courant.courseId).set(cle, courant);
  }
}
const sorties = new Map(); // courseId -> cellules de sortie
const finitEnMer = new Set();
const sortie = (id, cle) => sorties.set(id, [...(sorties.get(id) || []), cle]);
for (const m of grille.fluvialMouths) { sortie(m.courseId, m.cellKey); finitEnMer.add(m.courseId); }
for (const c of grille.fluvialConnections) if (c.type === 'junction') sortie(c.fromCourseId, c.fromCellKey);

const arrondi = v => Math.round(v * 1000) / 1000 + 0; // + 0 : jamais de -0
const resume = {};
for (const [id, cellules] of cours) {
  const { type, maree = 0, mareeEmbouchure = 0 } = types[famille(id)];
  const embouchures = new Set(grille.fluvialMouths.filter(m => m.courseId === id).map(m => m.cellKey));
  // Rang : nombre de cellules depuis la sortie la plus proche.
  const file = (sorties.get(id) || []).filter(cle => cellules.has(cle));
  const rang = new Map(file.map(cle => [cle, 0]));
  for (let i = 0; i < file.length; i++) {
    for (const v of voisines(file[i])) {
      if (cellules.has(v) && !rang.has(v)) { rang.set(v, rang.get(file[i]) + 1); file.push(v); }
    }
  }
  const rangMax = Math.max(1, ...rang.values());
  const avecProfil = cellules.size >= CELLULES_MIN_PROFIL;
  const bras = (grille.fluvialCourses[id].branch || 'main') !== 'main';
  const vitesses = [];
  for (const [cle, courant] of cellules) {
    let facteur = avecProfil && rang.has(cle) ? profil(rang.get(cle) / rangMax) : 1;
    if (!finitEnMer.has(id)) facteur = Math.max(1, facteur); // pas de delta à une jonction
    if (bras) facteur = Math.min(1, facteur);
    const v = VITESSES[type] * facteur, a = courant.dirToDeg * Math.PI / 180;
    courant.xKnot = arrondi(v * Math.cos(a));
    courant.yKnot = arrondi(v * Math.sin(a));
    courant.speedKnot = arrondi(v);
    const force = Math.max(maree, embouchures.has(cle) ? mareeEmbouchure : 0);
    if (force) courant.maree = force; else delete courant.maree;
    vitesses.push(courant.speedKnot);
  }
  const r = resume[type] ||= { cours: 0, cellules: 0, min: Infinity, max: 0 };
  r.cours++; r.cellules += cellules.size;
  r.min = Math.min(r.min, ...vitesses); r.max = Math.max(r.max, ...vitesses);
  if (process.argv.includes('--detail')) {
    console.log(`${id} : ${type}, crue ${types[famille(id)].regime}, ${cellules.size} cellules, `
      + `${Math.min(...vitesses).toFixed(2)} à ${Math.max(...vitesses).toFixed(2)} nd`);
  }
}
for (const cellule of Object.values(grille.cells)) delete cellule.maree;
for (const [f, { maree, cellulesMer = [] }] of Object.entries(types)) {
  for (const cle of cellulesMer) {
    const cellule = grille.cells[cle];
    if (!cellule || cellule.domain === 'fluvial' || !maree) throw new Error(`${f} : marée en mer impossible en ${cle}.`);
    cellule.maree = maree;
  }
}
for (const id of Object.keys(grille.fluvialCourses)) grille.fluvialCourses[id].regime = types[famille(id)].regime;

for (const [type, r] of Object.entries(resume)) {
  console.log(`${type} : ${r.cours} cours et bras, ${r.cellules} cellules, ${r.min.toFixed(2)} à ${r.max.toFixed(2)} nd (moyenne annuelle)`);
}
if (process.argv.includes('--ecrire')) {
  fs.writeFileSync(FICHIER, texte.slice(0, debut) + JSON.stringify(grille) + texte.slice(fin));
  console.log('Écrit :', path.relative(process.cwd(), FICHIER));
}
