// Audit des bassins de navigation : liste des bassins secondaires (hors les deux plus
// grands, Atlantique-Caraibes et Pacifique), avec pour chaque cellule ses coordonnees,
// son etiquette domain, et pour chaque voisine existante la raison du refus de passage.
//   node tools/pilote-corpus/audit-bassins.js [--niveau 5]
'use strict';
const { creerPilote, globale } = require('./harness');
const iNiv = process.argv.indexOf('--niveau');
creerPilote({
  niveau: iNiv > 0 ? Number(process.argv[iNiv + 1]) : 5,
  internes: ['getBassins', 'getGrille', 'clesVoisinesOcean', 'segmentDansZonesNavigation', 'segmentTraverseHautFond',
    'segmentRestrictionInterdite', 'getTerresSegment', 'pointDansPolygone', 'segmentNavigable'],
});
const I = globalThis.window.NavigationJaillotInternes;
const g = I.getGrille(); const b = I.getBassins();
const cells = globale('OCEAN_HEX_GRID').cells;
const villes = globale('VILLES');

const parBassin = new Map();
g.nodes.forEach(n => { const r = b.racine(n.key); if (!parBassin.has(r)) parBassin.set(r, []); parBassin.get(r).push(n); });
const tries = [...parBassin.values()].sort((x, y) => y.length - x.length);
console.log(`${tries.length} bassins : ${tries.slice(0, 2).map(l => l.length).join(' + ')} noeuds pour les deux principaux.\n`);

function raison(a, c) {
  if (!I.segmentDansZonesNavigation(a, c, {})) return 'hors masque';
  if (I.segmentTraverseHautFond(a, c)) return 'haut-fond';
  if (I.segmentRestrictionInterdite(a, c)) return 'restriction';
  return 'terre';
}
function lieuxProches(p) {
  return villes.map(v => { const q = v.rade || v.coords; return [Math.hypot(q[0] - p.x, q[1] - p.y), v.nom]; })
    .filter(([d]) => d < 200).sort((x, y) => x[0] - y[0]).slice(0, 2).map(([d, nom]) => `${nom} (${Math.round(d)} px)`).join(', ') || '-';
}
tries.slice(2).forEach((liste, i) => {
  const cx = Math.round(liste.reduce((s, n) => s + n.x, 0) / liste.length);
  const cy = Math.round(liste.reduce((s, n) => s + n.y, 0) / liste.length);
  console.log(`B${i + 1} - ${liste.length} cellule(s), centre [${cx}, ${cy}] - lieux proches : ${lieuxProches({ x: cx, y: cy })}`);
  liste.forEach(n => {
    const refus = I.clesVoisinesOcean(n).map(k => g.nodes.get(k)).filter(v => v && b.racine(v.key) !== b.racine(n.key))
      .map(v => `${v.key} (${raison(n, v)})`);
    console.log(`   ${n.key} [${Math.round(n.x)}, ${Math.round(n.y)}] domain=${cells[n.key]?.domain || '-'}`
      + ` ; voisines navigables d'autres bassins refusees : ${refus.join(', ') || 'aucune (cellule entouree de cellules absentes de la grille)'}`);
  });
});
