// Passes pilotées : lit les chemins passe-<port> du SVG de référence fluviale (calque
// « 06 — Passes pilotées ») et écrit js/passes-data.js.
// Chaque chemin part du port et va vers le large, au-delà du bord du haut-fond.
// Usage : node tools/fluvial-rails/generer-passes.js
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');
const CFG = require('./config');
const G = require('./geometrie');

const SORTIE = path.join(CFG.RACINE, 'js', 'passes-data.js');
const ECART_PORT_PX = 5;

const svg = fs.readFileSync(CFG.SVG_PRINCIPAL, 'utf8');
const contexte = {};
vm.createContext(contexte);
vm.runInContext(fs.readFileSync(path.join(CFG.RACINE, 'js', 'villes-data.js'), 'utf8') + ';this.V = VILLES;', contexte);
const villes = contexte.V;

const passes = [];
const re = /<path\s[^>]*?id="passe-[^"]*"[^>]*?\/?>/g;
let m;
while ((m = re.exec(svg))) {
  const attrs = G.attributs(m[0]);
  const port = attrs.id.slice('passe-'.length);
  const ville = villes.find(v => v.id === port);
  if (!ville) throw new Error(`${attrs.id} : aucun port « ${port} » dans villes-data.js.`);
  const chemins = G.aplatirChemin(attrs.d, CFG.PAS_APLATISSEMENT_PX);
  if (chemins.length !== 1) throw new Error(`${attrs.id} : un seul trait attendu, ${chemins.length} trouvés.`);
  let pts = chemins[0].map(([x, y]) => [Math.round(x * 10) / 10, Math.round(y * 10) / 10]);
  const [px, py] = Array.isArray(ville.rade) && ville.rade.length === 2 ? ville.rade : ville.coords;
  const ecart = (q) => Math.hypot(q[0] - px, q[1] - py);
  // Le trait peut avoir été dessiné du large vers le port.
  if (ecart(pts.at(-1)) < ecart(pts[0])) pts.reverse();
  const e = ecart(pts[0]);
  if (e > ECART_PORT_PX) console.warn(`Attention : ${attrs.id} commence à ${e.toFixed(1)} px du port ; le Pilote relie le port au début du trait en ligne droite.`);
  // Le port lui-même est ajouté par le Pilote (pointRoutePort) : on retire le point de départ.
  if (e <= ECART_PORT_PX) pts = pts.slice(1);
  passes.push({ id: attrs.id, port, points: pts });
  console.log(`${attrs.id} : ${pts.length} points, fin au large ${pts.at(-1).join(', ')}`);
}
passes.sort((a, b) => a.id.localeCompare(b.id));

const texte = `// passes-data.js — Passes pilotées, généré par tools/fluvial-rails/generer-passes.js
// depuis ${path.basename(CFG.SVG_PRINCIPAL)} (calque « 06 — Passes pilotées »). Ne pas modifier à la main.
// Seul accès des navires interdits sur un haut-fond au port qui s'y trouve. Points du port
// (exclu) vers le large.
const PASSES_PILOTE = ${JSON.stringify(passes)};
if (typeof module !== 'undefined' && module.exports) module.exports = PASSES_PILOTE;
`;
fs.writeFileSync(SORTIE, texte);
console.log(`${passes.length} passes écrites dans ${path.relative(CFG.RACINE, SORTIE)}`);
