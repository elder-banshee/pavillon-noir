// Carte de travail unique (SVG hors dépôt, CFG.SVG_PRINCIPAL) : recopie depuis les données
// du site les calques dont le site est la source. Les autres calques ne sont jamais modifiés.
// Régénère aussi tools/assets/oceanbounds-mask.svg, l'image du masque dans l'Atelier.
//   node tools/svg-reference/actualiser.js              (réécrit la référence et sa copie de secours)
//   node tools/svg-reference/actualiser.js --verifier   (dit seulement si un calque est périmé)
//
// Source = site : masque-navigable, hauts-fonds, territoires, lieux, domaines-ocean.
// Source = SVG  : reseau-fluvial, passes-pilotees, hauts-fonds-ecartes.
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');
const CFG = require('../fluvial-rails/config');
const G = require('../fluvial-rails/geometrie');
const { styleMasqueNavigable, svgMasqueNavigable } = require('../../js/masque-navigable');

const REFERENCE = CFG.SVG_PRINCIPAL;
const SECOURS = REFERENCE.replace(/\.svg$/, ' - backup.svg');
const CORRECTIONS = REFERENCE.replace(/\.svg$/, '-corrections.svg');
const IMAGE_MASQUE = path.join(CFG.RACINE, 'tools', 'assets', 'oceanbounds-mask.svg');

const DOMAINES = {
  atlantic: ['Atlantique', '#496aca'], bahamas: ['Bahamas', '#c27dcb'], caribbean: ['Caraïbes', '#54b99d'],
  florida: ['Floride', '#df6c71'], fluvial: ['Fluvial', '#91a65e'], gulf_mexico: ['Golfe du Mexique', '#e49a46'],
  pacific: ['Pacifique', '#4a95c7'],
};

function lire(fichier, noms) {
  const code = fs.readFileSync(path.join(CFG.RACINE, 'js', fichier), 'utf8');
  return vm.runInNewContext(`${code};({${noms}})`, {});
}

const xml = t => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
const chemin = anneaux => anneaux.map(a => `M ${a.map(p => p.join(',')).join(' L ')} Z`).join(' ');

// Une zone = un groupe portant son identifiant, un polygone numéroté par contour.
function groupeZone(id, nom, contours, style) {
  const polygones = contours.map((c, i) => {
    const points = Array.isArray(c) ? c : c.points;
    return `<polygon id="${id}-${i + 1}" style="${style}" points="${points.map(p => p.join(',')).join(' ')}"/>`;
  });
  return `<g id="${id}" inkscape:label="${xml(nom)}">\n${polygones.join('\n')}\n</g>`;
}

// Contour d'un domaine : arêtes d'hexagones qui ne séparent pas deux cellules du même domaine.
// Un sommet est repéré par son rang dans le réseau (pas : une demi-largeur en x, un demi-rayon
// en y), et non par ses coordonnées arrondies : deux cellules voisines le retrouvent à coup sûr.
function contourDomaine(cellules, rayon) {
  const [{ x: x0, y: y0 }] = cellules;
  const [pasX, pasY] = [rayon * Math.cos(Math.PI / 6), rayon / 2];
  const cle = ([x, y]) => `${Math.round((x - x0) / pasX)},${Math.round((y - y0) / pasY)}`;
  const aretes = new Map();
  for (const { x, y } of cellules) {
    const h = G.hexagone(x, y, rayon);
    h.forEach((a, i) => {
      const b = h[(i + 1) % 6];
      const inverse = `${cle(b)}|${cle(a)}`;
      if (!aretes.delete(inverse)) aretes.set(`${cle(a)}|${cle(b)}`, [a, b]);
    });
  }
  const departs = new Map();
  for (const [k, [a, b]] of aretes) {
    const d = cle(a);
    if (!departs.has(d)) departs.set(d, []);
    departs.get(d).push({ k, a, b });
  }
  const anneaux = [];
  while (aretes.size) {
    let e = aretes.values().next().value;
    const debut = cle(e[0]);
    const anneau = [];
    for (;;) {
      anneau.push(e[0].map(v => Number(v.toFixed(1))));
      aretes.delete(`${cle(e[0])}|${cle(e[1])}`);
      const fin = cle(e[1]);
      if (fin === debut) break;
      const suite = (departs.get(fin) || []).find(s => aretes.has(s.k));
      if (!suite) throw new Error(`Contour de domaine ouvert en ${fin}.`);
      e = [suite.a, suite.b];
    }
    anneaux.push(anneau);
  }
  return anneaux;
}

function calquesDuSite() {
  const z = lire('zones-data.js', 'ZONES_DATA, ZONES_SHOAL, ZONES_OCEAN_BOUNDS');
  const { VILLES } = lire('villes-data.js', 'VILLES');
  const { OCEAN_HEX_GRID: grille } = lire('ocean-hex-grid.js', 'OCEAN_HEX_GRID');
  const bancs = Object.entries(z.ZONES_SHOAL);
  const terres = Object.entries(z.ZONES_DATA).filter(([id]) => !z.ZONES_SHOAL[id]);
  const cellules = Object.values(grille.cells);
  const marques = (champ, prefixe, forme) => VILLES.filter(v => Array.isArray(v[champ]) && v[champ].length === 2)
    .map(v => forme(`id="${prefixe}-${v.id}" inkscape:label="${xml(v.nom)}"`, ...v[champ])).join('\n');
  return {
    'masque-navigable': Object.entries(z.ZONES_OCEAN_BOUNDS).map(([id, m]) =>
      `<path id="${id}" style="${styleMasqueNavigable()}" d="${chemin([m.zone.exterior, ...(m.zone.holes || [])])}"/>`).join('\n'),
    'hauts-fonds': bancs.map(([id, b]) =>
      groupeZone(id, b.label, z.ZONES_DATA[id], 'fill:#df873b;fill-opacity:0.35;stroke:#9b3d19;stroke-width:3')).join('\n'),
    territoires: terres.map(([id, contours]) =>
      groupeZone(`territoire-${id}`, id, contours, 'fill:#c8a24a;fill-opacity:0.15;stroke:#6b4a12;stroke-width:2')).join('\n'),
    lieux: `<g id="lieux-positions">\n${marques('coords', 'lieu', (a, x, y) => `<circle ${a} style="fill:#7b1fa2" cx="${x}" cy="${y}" r="5"/>`)}\n</g>\n`
      + `<g id="lieux-rades">\n${marques('rade', 'rade', (a, x, y) => `<circle ${a} style="fill:none;stroke:#d81b60;stroke-width:2" cx="${x}" cy="${y}" r="5"/>`)}\n</g>`,
    'domaines-ocean': Object.entries(DOMAINES).map(([id, [nom, couleur]]) =>
      `<path id="domaine-${id}" inkscape:label="${nom}" style="fill:${couleur};fill-opacity:0.32;fill-rule:evenodd;stroke:${couleur};stroke-width:3" d="${chemin(contourDomaine(cellules.filter(c => c.domain === id), grille.radiusPx))}"/>`).join('\n'),
  };
}

// Position du contenu d'un calque : entre sa balise ouvrante et la balise fermante appariée.
function bornesCalque(svg, id) {
  const debut = svg.indexOf(`<g id="${id}"`);
  if (debut < 0) throw new Error(`Calque « ${id} » absent de ${REFERENCE}.`);
  const re = /<g[\s>]|<\/g>/g;
  re.lastIndex = debut;
  let profondeur = 0;
  for (let m = re.exec(svg); m; m = re.exec(svg)) {
    profondeur += m[0] === '</g>' ? -1 : 1;
    if (profondeur === 0) return [svg.indexOf('>', debut) + 1, m.index];
  }
  throw new Error(`Calque « ${id} » non refermé.`);
}

const avant = fs.readFileSync(REFERENCE, 'utf8');
let apres = avant;
const perimes = [];
for (const [id, contenu] of Object.entries(calquesDuSite())) {
  const [a, b] = bornesCalque(apres, id);
  const nouveau = `\n${contenu}\n`;
  if (apres.slice(a, b) === nouveau) continue;
  perimes.push(id);
  apres = apres.slice(0, a) + nouveau + apres.slice(b);
}
const { ZONES_OCEAN_BOUNDS: masque } = lire('zones-data.js', 'ZONES_OCEAN_BOUNDS');
const image = svgMasqueNavigable(Object.fromEntries(Object.entries(masque)
  .map(([id, { zone }]) => [id, [zone.exterior, ...(zone.holes || [])]])), 8500, 5320, 'fill:#55c3ec;fill-rule:evenodd'); // opaque : la vignette est assombrie par le CSS
if (fs.readFileSync(IMAGE_MASQUE, 'utf8') !== image) perimes.push('image du masque (Atelier)');
console.log(perimes.length ? `Calques périmés : ${perimes.join(', ')}.` : 'Tous les calques du site sont à jour.');

if (process.argv.includes('--verifier')) {
  process.exitCode = perimes.length ? 1 : 0;
} else {
  // Le fichier de corrections n'est remplacé que s'il ne contient aucun travail de Ronan.
  const libre = !fs.existsSync(CORRECTIONS) || fs.readFileSync(CORRECTIONS, 'utf8') === avant;
  for (const f of [REFERENCE, SECOURS, ...(libre ? [CORRECTIONS] : [])]) fs.writeFileSync(f, apres);
  fs.writeFileSync(IMAGE_MASQUE, image);
  console.log(`Référence et copie de secours écrites. ${libre
    ? 'Fichier de corrections remis à neuf.'
    : 'Fichier de corrections conservé : il contient des modifications.'}`);
}
