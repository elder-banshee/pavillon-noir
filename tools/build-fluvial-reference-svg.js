/* Exporte le masque de calcul actuel et conserve les axes SVG sans les fusionner.
 * Usage : node tools/build-fluvial-reference-svg.js
 * Sortie hors dépôt, dans Sources SVG/Reference-fluviale-2026-12-14.
 */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const crypto = require('node:crypto');

const repo = path.resolve(__dirname, '..');
const sources = path.resolve(repo, '../Accessoires site pavillon noir/Sources SVG');
const destination = path.join(sources, 'Reference-fluviale-2026-12-14');
const output = path.join(destination, 'pavillon-noir-reference-fluviale.svg');
if (fs.existsSync(output)) throw new Error('Sortie déjà présente : préserver les éditions manuelles et choisir un nouveau dossier avant régénération.');
const dataPath = path.join(repo, 'js/zones-data.js');
const axesPath = path.join(sources, 'jaillot-1708 - Fleuves-centerlines.svg');
const imagePath = path.join(repo, 'medias/cartes/jaillot-1708.jpg');
const data = fs.readFileSync(dataPath, 'utf8');
const axes = fs.readFileSync(axesPath, 'utf8');
const context = {};
vm.createContext(context);
vm.runInContext(data + '\nthis.bounds = ZONES_OCEAN_BOUNDS;', context);
const escape = s => String(s).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
const hash = p => crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const root = axes.match(/<svg\b[^>]*>/)?.[0];
if (!root || !/viewBox="0 0 8500 5320"/.test(root)) throw new Error('Repère SVG inattendu');
let body = axes.replace(/^[\s\S]*?<svg\b[^>]*>/, '').replace(/<\/svg>\s*$/, '').replace(/<title\b[^>]*>[\s\S]*?<\/title>/g, '');
let count = 0;
body = body.replace(/<path\b([^>]*?)\/>/g, (_, attrs) => {
  if (/\bid\s*=/.test(attrs)) throw new Error('Identifiant source déjà présent : vérifier avant traitement');
  const id = 'axe-a-identifier-' + String(++count).padStart(3, '0');
  return `<path id="${id}" inkscape:label="${id}" data-status="a-identifier"${attrs.replace(/stroke="#000"/g, 'stroke="#e55816"')} stroke-width="2.5"/>`;
});
if (count !== 241) throw new Error(`Inventaire source modifié : ${count} axes`);
const ringPath = ring => {
  if (!Array.isArray(ring) || ring.length < 3) throw new Error('Contour invalide');
  return ring.map((p, i) => {
    if (p.length !== 2 || !p.every(Number.isFinite)) throw new Error('Coordonnée invalide');
    return `${i ? 'L' : 'M'}${p[0]},${p[1]}`;
  }).join(' ') + ' Z';
};
const inventory = [];
const masks = Object.entries(context.bounds).map(([id, entry]) => {
  const zone = entry.zone;
  const holes = zone.holes || [];
  inventory.push({ id, exteriorPoints: zone.exterior.length, holes: holes.length, holePoints: holes.reduce((n, r) => n + r.length, 0) });
  return `<path id="${escape(id)}" inkscape:label="${escape(id)}" fill-rule="evenodd" d="${[zone.exterior, ...holes].map(ringPath).join(' ')}"/>`;
}).join('\n');
const svg = `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" xmlns:sodipodi="http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd" width="8500" height="5320" viewBox="0 0 8500 5320">
<title>Pavillon Noir — référence fluviale de travail — 14 décembre 2026</title>
<desc>Masque exact de ZONES_OCEAN_BOUNDS. Axes du prototype conservés sans identification hydrologique, fusion, inversion ou connexion automatique. Orange : tracés à qualifier. Les identifiants axe-a-identifier-NNN sont graphiques, pas des courseId. Le verrouillage des calques est une convention Inkscape ; vérifier les verrous dans Illustrator.</desc>
<g id="fond-jaillot" inkscape:groupmode="layer" inkscape:label="01 — Fond Jaillot (verrouillé)" sodipodi:insensitive="true">
<image x="0" y="0" width="8500" height="5320" xlink:href="data:image/jpeg;base64,${fs.readFileSync(imagePath).toString('base64')}"/>
</g>
<g id="masque-navigable" inkscape:groupmode="layer" inkscape:label="02 — Masque navigable actuel (verrouillé)" sodipodi:insensitive="true" fill="#148ac7" fill-opacity="0.16" stroke="#0878b3" stroke-width="1">
${masks}
</g>
<g id="axes-a-qualifier" inkscape:groupmode="layer" inkscape:label="03 — Axes du prototype — À IDENTIFIER">
${body}
</g>
<g id="connexions-a-declarer" inkscape:groupmode="layer" inkscape:label="04 — Connexions à déclarer"/>
</svg>
`;
fs.mkdirSync(destination, { recursive: true });
fs.writeFileSync(output, svg, 'utf8');
const report = { sources: { zones: { path: dataPath, sha256: hash(dataPath) }, axes: { path: axesPath, sha256: hash(axesPath) }, image: { path: imagePath, sha256: hash(imagePath) } }, viewBox: [0, 0, 8500, 5320], masks: inventory, prototypePaths: count, output };
fs.writeFileSync(path.join(destination, 'provenance.json'), JSON.stringify(report, null, 2) + '\n');
fs.writeFileSync(path.join(destination, 'LIRE-MOI.txt'), `Pavillon Noir — SVG de travail, 14 décembre 2026\n\nOuvrir pavillon-noir-reference-fluviale.svg dans le logiciel vectoriel.\nLe fond Jaillot est incorporé : aucune image liée à retrouver.\nCalque 02 : masque de calcul actuel, îles/exclusions conservées.\nCalque 03 : 241 chemins du prototype inchangés, orange, à qualifier.\nLes identifiants axe-a-identifier-NNN ne sont PAS des courseId.\nLes groupes géographiques source sont conservés.\nCalque 04 : vide, réservé aux connexions après définition de leur convention.\nVérifier et verrouiller les calques 01 et 02 dans Illustrator si nécessaire.\nNe pas fusionner ni renommer massivement avant validation d’un secteur.\nLe SVG ne définit encore aucune connexion ni nouvelle navigabilité.\nNe pas le réimporter directement sur zones-data.js.\n\nprovenance.json contient les empreintes des trois sources et les décomptes.\nLe script tools/build-fluvial-reference-svg.js régénère ce fichier : conserver\nles éditions manuelles sous un autre nom avant de le relancer.\n`, 'utf8');
console.log(JSON.stringify({ output, masks: inventory, prototypePaths: count, bytes: Buffer.byteLength(svg) }, null, 2));
