// Audit des points de route des lieux (rade, sinon coordonnées) face au maillage :
// un lieu utilisable par le pilote doit tomber dans un triangle du maillage (mer, lac
// maritime, surface fluviale) ou à 12 px au plus d'un rail. Liste les lieux hors
// réseau, et le régime d'ancrage de chacun (--tous).
// Remplace l'ancien audit des rades sur la grille OCEAN (archivé le 20/12/2026).
//   node tools/pilote-maillage/audit-lieux.js [--tous] [--json fichier]
'use strict';
const fs = require('fs');
const { creerPilote, globale } = require('../pilote-corpus/harness');

creerPilote({ niveau: 5, internes: ['getReseauMaillage', 'portsDisponibles', 'pointRoutePort'] });
const I = globalThis.window.NavigationJaillotInternes;
const reseau = I.getReseauMaillage();
const args = process.argv.slice(2);
const tous = args.includes('--tous');
const sortieJson = args.includes('--json') ? args[args.indexOf('--json') + 1] : null;

const lieux = globale('VILLES').filter(v => v.type === 'port' || Array.isArray(v.rade));
const lignes = lieux.map(v => {
  const p = I.pointRoutePort(v);
  const a = reseau.ancrages(p, 'sonde');
  const regimes = [...new Set(a.points.map(n => n.region.regime.type + (n.region.regime.cours ? `:${n.region.regime.cours}` : '')))];
  if (a.trajetRail) regimes.push(`rail:${a.trajetRail.ar.courseId} (${a.trajetRail.pr.ecart.toFixed(1)} px)`);
  return { id: v.id, nom: v.nom, type: v.type, point: [p.x, p.y], rade: Array.isArray(v.rade), regimes, horsReseau: !regimes.length };
});
const hors = lignes.filter(l => l.horsReseau);
for (const l of (tous ? lignes : hors)) {
  console.log(`${l.horsReseau ? 'HORS RESEAU' : 'ok         '}  ${l.id.padEnd(28)} [${l.point.map(Math.round).join(', ')}]${l.rade ? ' rade' : ' coords'}  ${l.regimes.join(' | ')}`);
}
console.log(`${lignes.length} lieux audites, ${hors.length} hors reseau.`);
if (sortieJson) fs.writeFileSync(sortieJson, JSON.stringify(lignes, null, 1) + '\n');
