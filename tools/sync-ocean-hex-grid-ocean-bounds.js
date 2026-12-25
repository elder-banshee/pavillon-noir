#!/usr/bin/env node
// Accorde la grille OCEAN avec le masque navigable (ZONES_OCEAN_BOUNDS).
//   node tools/sync-ocean-hex-grid-ocean-bounds.js            (simulation)
//   node tools/sync-ocean-hex-grid-ocean-bounds.js --write    (écrit js/ocean-hex-grid.js)
//
// Le critère est la part d'eau du masque dans l'hexagone, mesurée pixel par pixel :
// - une cellule marine sans un seul pixel d'eau est retirée ;
// - une cellule est créée si elle contient assez d'eau et touche une cellule marine
//   (EAU_MIN, ou EAU_MIN_COTE quand toutes ses voisines sont marines et qu'elle en a au moins deux).
//   Courant, vents et domaine viennent de ses voisines marines directes ;
// - si la moitié au moins de ses voisines sont fluviales, son eau est sans doute celle du fleuve : elle est signalée, pas créée.
// Les cellules des fleuves ne sont jamais touchées : elles suivent les cours d'eau, pas le masque.
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const RACINE = path.resolve(__dirname, '..');
const GRILLE = path.join(RACINE, 'js', 'ocean-hex-grid.js');
const [LARGEUR, HAUTEUR] = [8500, 5320];
const EAU_MIN = 0.01;
const EAU_MIN_COTE = 0.001;
const CHAMPS_VENT = ['vent', 'ventHiver', 'ventEte'];

const arrondi = (v, n) => Number(v.toFixed(n));
const degres = rad => arrondi(((rad * 180 / Math.PI) + 360) % 360, 1);
const lire = (fichier, nom) => vm.runInNewContext(`${fs.readFileSync(fichier, 'utf8')};${nom}`, {});

// Image du masque : 1 = eau. Règle pair-impair par ligne de pixels, îles comprises.
function imageDuMasque(zones) {
  const eau = new Uint8Array(LARGEUR * HAUTEUR);
  for (const { zone } of Object.values(zones)) {
    const croisements = Array.from({ length: HAUTEUR }, () => []);
    for (const anneau of [zone.exterior, ...(zone.holes || [])]) {
      anneau.forEach(([x1, y1], i) => {
        const [x2, y2] = anneau[(i + 1) % anneau.length];
        const debut = Math.max(0, Math.ceil(Math.min(y1, y2) - 0.5));
        const fin = Math.min(HAUTEUR - 1, Math.ceil(Math.max(y1, y2) - 0.5) - 1);
        for (let l = debut; l <= fin; l++) croisements[l].push(x1 + (x2 - x1) * (l + 0.5 - y1) / (y2 - y1));
      });
    }
    croisements.forEach((xs, l) => {
      xs.sort((a, b) => a - b);
      for (let i = 0; i + 1 < xs.length; i += 2) {
        const debut = Math.max(0, Math.ceil(xs[i] - 0.5));
        const fin = Math.min(LARGEUR, Math.ceil(xs[i + 1] - 0.5));
        if (fin > debut) eau.fill(1, l * LARGEUR + debut, l * LARGEUR + fin);
      }
    });
  }
  return eau;
}

function partEau(eau, x, y, rayon) {
  let total = 0;
  let mouilles = 0;
  const demiLargeur = rayon * Math.cos(Math.PI / 6);
  for (let l = Math.floor(y - rayon); l <= y + rayon; l++) {
    for (let c = Math.floor(x - demiLargeur); c <= x + demiLargeur; c++) {
      const dx = Math.abs(c + 0.5 - x);
      if (dx > demiLargeur || Math.abs(l + 0.5 - y) > rayon - dx * Math.tan(Math.PI / 6)) continue;
      total++;
      if (l >= 0 && l < HAUTEUR && c >= 0 && c < LARGEUR) mouilles += eau[l * LARGEUR + c];
    }
  }
  return mouilles / total;
}

// Voisines directes : hexagones pointe en haut, rangées impaires décalées d'une demi-largeur.
function clesVoisines(r, q) {
  const d = r & 1;
  return [[r, q - 1], [r, q + 1], [r - 1, q - 1 + d], [r - 1, q + d], [r + 1, q - 1 + d], [r + 1, q + d]]
    .map(([a, b]) => `${a}_${b}`);
}

const moyenne = (liste, champ) => liste.reduce((s, v) => s + (Number(v[champ]) || 0), 0) / liste.length;

function creerCellule(q, r, x, y, voisines) {
  const [vx, vy] = [moyenne(voisines, 'xKnot'), moyenne(voisines, 'yKnot')];
  const vitesse = arrondi(Math.hypot(vx, vy), 3);
  const votes = {};
  voisines.forEach(v => { votes[v.domain] = (votes[v.domain] || 0) + 1; });
  const cellule = {
    q, r, x: arrondi(x, 2), y: arrondi(y, 2),
    xKnot: arrondi(vx, 3), yKnot: arrondi(vy, 3), speedKnot: vitesse,
    dirToDeg: vitesse ? degres(Math.atan2(vy, vx)) : null,
    domain: Object.keys(votes).sort((a, b) => votes[b] - votes[a] || b.localeCompare(a))[0],
    source: 'voisines', calme: vitesse === 0,
    natureNav: 'cotiere', natureNavSource: 'voisines',
  };
  for (const champ of CHAMPS_VENT) {
    const vents = voisines.map(v => v[champ]).filter(Boolean);
    if (!vents.length) continue;
    // Direction : moyenne des vecteurs ; force : moyenne des forces.
    const [x0, y0] = [moyenne(vents, 'xKnot'), moyenne(vents, 'yKnot')];
    const force = arrondi(moyenne(vents, 'speedKnot'), 2);
    const provenance = degres(Math.atan2(-x0, y0));
    const vers = (provenance + 180) * Math.PI / 180;
    cellule[champ] = {
      dirFromDeg: provenance, speedKnot: force,
      xKnot: arrondi(Math.sin(vers) * force, 3), yKnot: arrondi(-Math.cos(vers) * force, 3),
    };
  }
  return cellule;
}

const grille = lire(GRILLE, 'OCEAN_HEX_GRID');
const eau = imageDuMasque(lire(path.join(RACINE, 'js', 'zones-data.js'), 'ZONES_OCEAN_BOUNDS'));
const { widthPx: largeurHex, radiusPx: rayon } = grille;
const marine = c => c && c.domain !== 'fluvial';

const retirees = Object.entries(grille.cells)
  .filter(([, c]) => marine(c) && partEau(eau, c.x, c.y, rayon) === 0).map(([cle]) => cle);
retirees.forEach(cle => { delete grille.cells[cle]; });

const creees = {};
for (let r = 0; r * grille.centerSpacingPx.y < HAUTEUR; r++) {
  for (let q = 0; q * largeurHex < LARGEUR; q++) {
    if (grille.cells[`${r}_${q}`]) continue;
    const voisines = clesVoisines(r, q).map(cle => grille.cells[cle]).filter(Boolean);
    const marines = voisines.filter(marine);
    if (!marines.length) continue;
    const x = largeurHex / 2 + (r & 1 ? largeurHex / 2 : 0) + q * largeurHex;
    const y = rayon + r * grille.centerSpacingPx.y;
    const part = partEau(eau, x, y, rayon);
    const seuil = marines.length > 1 && marines.length === voisines.length ? EAU_MIN_COTE : EAU_MIN;
    if (part < seuil) continue;
    if (voisines.length >= 2 * marines.length) {
      console.log(`? ${r}_${q} (${Math.round(x)} ; ${Math.round(y)}) voisines surtout fluviales : à renseigner à la main`);
      continue;
    }
    creees[`${r}_${q}`] = creerCellule(q, r, x, y, marines);
    const c = creees[`${r}_${q}`];
    console.log(`+ ${r}_${q} (${Math.round(x)} ; ${Math.round(y)}) eau ${(part * 100).toFixed(1)} %, ${c.domain}, ${c.speedKnot} nd, vent de ${c.vent?.dirFromDeg ?? '?'}°, ${marines.length} voisine(s)`);
  }
}
Object.assign(grille.cells, creees);
console.log(`Retirées (${retirees.length}) : ${retirees.join(' ') || 'aucune'}`);
console.log(`Créées (${Object.keys(creees).length})`);

if (process.argv.includes('--write')) {
  delete grille.oceanBoundsSync;
  const texte = fs.readFileSync(GRILLE, 'utf8');
  const debut = texte.indexOf('const OCEAN_HEX_GRID = ') + 'const OCEAN_HEX_GRID = '.length;
  const fin = texte.lastIndexOf('};') + 1;
  fs.writeFileSync(GRILLE, texte.slice(0, debut) + JSON.stringify(grille) + texte.slice(fin));
  console.log('Écrit : js/ocean-hex-grid.js');
} else {
  console.log('Simulation : relancer avec --write pour écrire.');
}
