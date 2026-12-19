// Audit des points de route des ports (rade, sinon coordonnees) face au masque courant.
// Un point de route doit etre dans l'eau navigable et raccordable a la grille OCEAN
// par l'approche fine ; sinon le pilote ne peut pas le relier sans traverser la terre.
//   node tools/pilote-corpus/audit-rades.js [--json fichier]
'use strict';
const fs = require('fs');
const { creerPilote, globale } = require('./harness');
const nav = creerPilote({
  niveau: 5,
  internes: ['CONFIG', 'portsDisponibles', 'pointRoutePort', 'pointNavigable', 'pointDansZoneNavigation',
    'coutSegmentApproche', 'routeLocaleFine', 'getGrille', 'distance'],
});
const I = globalThis.NavigationJaillotInternes;
const C = I.CONFIG;
const args = process.argv.slice(2);
const sortieJson = args.includes('--json') ? args[args.indexOf('--json') + 1] : null;

function causes(p) {
  const c = [];
  if (!I.pointDansZoneNavigation(p)) c.push('hors-masque');
  else if (!I.pointNavigable(p, { margePx: 0 })) c.push('terre-ou-haut-fond-interdit');
  return c;
}

// Un point est raccorde s'il existe une approche fine valide vers au moins un noeud OCEAN proche.
function raccorde(p) {
  const g = I.getGrille();
  const proches = [];
  g.nodes.forEach(n => { const d = I.distance(p, n); if (d <= C.rayonApprochePx) proches.push([d, n]); });
  proches.sort((a, b) => a[0] - b[0]);
  return proches.slice(0, 6).some(([, n]) => Boolean(I.routeLocaleFine(p, n, p)));
}

// Proposition : point navigable de la grille fine (8 px) le plus proche, raccorde a la grille.
function proposition(p) {
  // D'abord au pixel pres dans un rayon de 24 px, puis sur la grille fine jusqu'a 160 px.
  return chercherProposition(p, 1, 24) || chercherProposition(p, C.grilleApprochePx, 160);
}

function chercherProposition(p, step, rayon) {
  const candidats = [];
  for (let dy = -rayon; dy <= rayon; dy += step) {
    for (let dx = -rayon; dx <= rayon; dx += step) {
      const q = { x: Math.round((p.x + dx) / step) * step, y: Math.round((p.y + dy) / step) * step };
      // Le point propose doit lui-meme etre dans le masque et hors terre (pas d'exemption de foyer).
      // Marge de 2 px : un point colle au contour deviendrait invalide a la moindre retouche du masque.
      const m = 2;
      const voisins = [q, { x: q.x + m, y: q.y }, { x: q.x - m, y: q.y }, { x: q.x, y: q.y + m }, { x: q.x, y: q.y - m }];
      if (voisins.every(s => I.pointDansZoneNavigation(s)) && I.pointNavigable(q, { margePx: m })) candidats.push([I.distance(p, q), q]);
    }
  }
  candidats.sort((a, b) => a[0] - b[0]);
  for (const [d, q] of candidats.slice(0, 40)) if (raccorde(q)) return { x: q.x, y: q.y, distancePx: Math.round(d) };
  return null;
}

// --lieux id1,id2 : audite aussi des lieux hors calculateur (sans rade, a l'interieur des terres).
const lieuxSupp = args.includes('--lieux') ? args[args.indexOf('--lieux') + 1].split(',') : [];
const VILLES = globale('VILLES');
const ports = I.portsDisponibles().concat(lieuxSupp.map(id => VILLES.find(v => v.id === id)).filter(Boolean));
const rapport = [];
for (const v of ports) {
  const c0 = Array.isArray(v.rade) && v.rade.length >= 2 ? v.rade : v.coords;
  const p = { x: c0[0], y: c0[1] };
  const c = causes(p);
  const ok = !c.length && raccorde(p);
  const ligne = { id: v.id, nom: v.nom, type: v.type || null, rade: Array.isArray(v.rade), point: [p.x, p.y], valide: ok, causes: c };
  if (!ok) { if (!c.length) ligne.causes.push('non-raccorde'); ligne.proposition = proposition(p); }
  rapport.push(ligne);
}
const invalides = rapport.filter(l => !l.valide);
console.log(`${ports.length} ports du calculateur ; ${invalides.length} points de route invalides.`);
for (const l of invalides) {
  const prop = l.proposition ? `-> proposition (${l.proposition.x},${l.proposition.y}) a ${l.proposition.distancePx}px` : '-> aucune proposition a moins de 160px';
  console.log(`  ${l.id.padEnd(28)} ${l.rade ? 'rade ' : 'coord'} (${l.point.join(',')}) ${l.causes.join('+').padEnd(22)} ${prop}`);
}
if (sortieJson) fs.writeFileSync(sortieJson, JSON.stringify(rapport, null, 1) + '\n');
