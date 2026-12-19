// Diagnostic : depuis un point fluvial, parcours du graphe fluvial (voisins réels du
// pilote, coûts inclus) jusqu'aux ouvertures sur la mer. Indique où la propagation s'arrête.
//   node tools/pilote-corpus/diagnostic-fluvial.js x y
'use strict';
const { creerPilote } = require('./harness');
creerPilote({ niveau: 5, internes: ['getReseauFluvial', 'voisinsFluviaux', 'noeudFluvialTemporaire', 'indexMer'] });
const I = globalThis.window.NavigationJaillotInternes;
const r = I.getReseauFluvial(); I.indexMer();
const p = { x: Number(process.argv[2]), y: Number(process.argv[3]) };
const t = I.noeudFluvialTemporaire(p, 'depart');
console.log('départ', t && { rail: t.arete && t.arete.id, surfaces: t.surfaceIds });
const graines = [];
for (const n of r.noeuds.values()) if (n.surfaceIds?.some(s => t.surfaceIds.includes(s))) graines.push(n);
if (t.arete) { graines.push(r.noeuds.get(t.arete.de)); graines.push(r.noeuds.get(t.arete.a)); }
const vus = new Set(); const file = graines.filter(Boolean); file.forEach(n => vus.add(n.id));
let mer = 0;
while (file.length) {
  const n = file.shift();
  for (const v of I.voisinsFluviaux(n)) {
    if (!v.node.fluvial) { mer++; if (mer <= 3) console.log(`  accès mer via ${n.id} (${n.type}) -> ${v.node.key}`); continue; }
    if (!vus.has(v.node.id)) { vus.add(v.node.id); file.push(v.node); }
  }
}
console.log(`nœuds atteints : ${vus.size}, raccords mer : ${mer}`);
const types = {}; [...vus].forEach(id => { const n = r.noeuds.get(id); if (n) types[n.type] = (types[n.type] || 0) + 1; });
console.log(types);
[...vus].map(id => r.noeuds.get(id)).filter(n => n && (n.type === 'embouchure' || n.type === 'portail-mer'))
  .forEach(n => console.log(`  ouverture ${n.id} ${n.type} [${Math.round(n.x)}, ${Math.round(n.y)}] raccords=${(n.raccords || []).length}/${(n.raccordsMer || []).length}`));

if (process.argv[4] === '--detail') {
  [...vus].map(id => r.noeuds.get(id)).filter(Boolean).forEach(n => {
    const inc = (r.incidents.get(n.id) || []).map(a => a.id).join(',');
    const vs = I.voisinsFluviaux(n).map(v => v.node.id || v.node.key).join(',');
    console.log(`${n.id}\t${n.type}\t[${Math.round(n.x)},${Math.round(n.y)}]\tsurf=${(n.surfaceIds || []).join('|')}\taretes=${inc}\tvoisins=${vs}`);
  });
}
