// Décompose une route du pilote : temps et distance par allure, part du courant,
// vitesse effective, pour comprendre le calibrage (vent, allures, courants).
//   node tools/pilote-maillage/analyser-route.js <depart> <arrivee> [--nav 4] [--navire id]
'use strict';
const { creerPilote, definirConditions, globale } = require('../pilote-corpus/harness');

const args = process.argv.slice(2);
const opt = (nom, defaut) => (args.includes(nom) ? args[args.indexOf(nom) + 1] : defaut);
const [depart, arrivee] = args.filter((a, i) => !a.startsWith('--') && !args[i - 1]?.startsWith('--'));
const niveau = Number(opt('--nav', 4));
const nav = creerPilote({ niveau, internes: ['getReseauMaillage', 'physiqueMaillage', 'pointRoutePort',
  'allureDepuisAngleVent', 'vitesseNavireAllureNoeuds'] });
definirConditions({ niveau });
const I = globalThis.window.NavigationJaillotInternes;
const navireId = opt('--navire', null);
if (navireId) globale('CARTE_NAVIRE').navireId = navireId;
const villes = globale('VILLES');
const port = id => I.pointRoutePort(villes.find(v => v.id === id));
const phys = I.physiqueMaillage();
const route = nav.calculerRoute(port(depart), port(arrivee));
const RAD = 180 / Math.PI;
const parAllure = {};
let tot = { h: 0, nm: 0, gainCourantH: 0 };
for (let i = 1; i < route.length; i++) {
  const a = route[i - 1], b = route[i];
  const nm = nav.distanceNm(a, b);
  if (nm < 1e-9) continue;
  const fluvial = !!b.coursFluvial;
  let allure = 'fluvial';
  if (!fluvial && phys.amont) {
    const dx = b.x - a.x, dy = b.y - a.y, l = Math.hypot(dx, dy);
    const angle = Math.acos(Math.max(-1, Math.min(1, (dx * phys.amont[0] + dy * phys.amont[1]) / l))) * RAD;
    allure = `${I.allureDepuisAngleVent(angle)}`;
  }
  const h = fluvial ? null : phys.cout(a, b);
  // Même segment sans courant : écart attribuable au courant.
  const actif = phys.courantActif; phys.courantActif = false;
  const hSans = fluvial ? null : phys.cout(a, b);
  phys.courantActif = actif;
  const e = parAllure[allure] ||= { nm: 0, h: 0, hSansCourant: 0, segments: 0 };
  e.nm += nm; e.segments++;
  // Segment infini : manœuvre d'approche assistée (le moteur le compte à la vitesse moyenne).
  if (h != null && Number.isFinite(h) && Number.isFinite(hSans)) { e.h += h; e.hSansCourant += hSans; tot.gainCourantH += hSans - h; }
  else if (h != null) e.assiste = (e.assiste || 0) + nm;
}
const navire = nav.navireActif();
console.log(`${depart} -> ${arrivee} | Nav ${niveau} | ${navire.nom} (${navire.id})`);
console.log(`allures du navire (noeuds, modifies) : ${['pres', 'largue', 'grand_largue', 'vent_arriere'].map(a => `${a} ${I.vitesseNavireAllureNoeuds(a).toFixed(2)}`).join(', ')} ; vitesse moyenne ${phys.moyenne.toFixed(2)}`);
console.log(`vent : ${phys.amont ? 'actif, provenance ' + (Math.atan2(phys.amont[0], -phys.amont[1]) * RAD + 360) % 360 + ' deg (0 = nord)' : 'inactif'} ; courants ${phys.courantActif ? 'actifs' : 'inactifs'}`);
console.log(`total : ${route.distanceNmMoteur.toFixed(1)} nm en ${route.dureeHeuresMoteur.toFixed(1)} h (${(route.dureeHeuresMoteur / 24).toFixed(1)} j), vitesse moyenne sur route ${(route.distanceNmMoteur / route.dureeHeuresMoteur).toFixed(2)} nd`);
console.log(`distance a vol d'oiseau : ${nav.distanceNm(port(depart), port(arrivee)).toFixed(1)} nm`);
for (const [allure, e] of Object.entries(parAllure)) {
  console.log(`  ${allure.padEnd(13)} ${e.nm.toFixed(1).padStart(7)} nm  ${e.h.toFixed(1).padStart(6)} h  vitesse ${e.h ? (e.nm / e.h).toFixed(2) : '-'} nd  (sans courant ${e.hSansCourant ? (e.nm / e.hSansCourant).toFixed(2) : '-'} nd)  ${e.segments} segments${e.assiste ? `, dont ${e.assiste.toFixed(1)} nm de manoeuvre assistee` : ''}`);
}
console.log(`effet total du courant : ${tot.gainCourantH >= 0 ? 'gain' : 'perte'} de ${Math.abs(tot.gainCourantH).toFixed(1)} h`);
