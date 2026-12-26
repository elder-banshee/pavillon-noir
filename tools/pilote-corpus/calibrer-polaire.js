// Calage des vitesses de voyage sur les traversées historiques (documents du projet,
// claude/CORPUS-ROUTES-HISTORIQUES.md, § 6 quater). Nav 4, carénage normal, encombrement
// 50 %, moyenne des vents d'hiver et d'été. Durées en jours.
//   node tools/pilote-corpus/calibrer-polaire.js
//   node tools/pilote-corpus/calibrer-polaire.js --essai 0.9,0.6,0.15,0.19   (répétable)
// Un essai donne : portant, largue, part de la moyenne au près, part de la fiche au près.
'use strict';
const h = require('./harness');
const nav = h.creerPilote({ niveau: 4, internes: ['pointRoutePort', 'CONFIG', 'setEtatNavire', 'etatNavireParDefaut', 'navireActif'] });
const I = globalThis.NavigationJaillotInternes;
const VILLES = h.globale('VILLES');
const NAVIRE = h.globale('CARTE_NAVIRE');

// Départ, arrivée, durée historique, poids dans la moyenne.
const TRAJETS = [
  ['basseterre', 'kingston', 7, 1],
  ['kingston', 'veracruz', 13, 1],
  ['veracruz', 'la-havane', 19, 1],
  ['cartagena', 'kingston', 10, 1],
  ['santo-domingo', 'charlotte-amalie', 13, 1], // approche Cap Mongon -> Saint-Thomas (Labat)
  ['fort-royal-martinique', 'bridgetown', 3, 1],
  ['bridgetown', 'saint-johns-antigua', 3, 1],
  ['nassau', 'la-havane', 3, 1],
  ['nassau', 'charles-town', 7, 1], // carte trop courte de 18 %, saison inconnue
  ['charles-town', 'nassau', 10, 1], // idem
  ['saint-georges-grenade', 'fort-royal-martinique', 4.5, 1],
  ['fort-royal-martinique', 'kingston', 8, 1],
  ['kingston', 'la-havane', 7, 0.25], // un seul passage (1762, siège de La Havane), port de départ inconnu
  ['kingston', 'bridgetown', null, 0], // 30 à 60 jours, non daté : pour mémoire
];
const CLES = ['pilotePortant', 'piloteLargue', 'pilotePresMoyenne', 'pilotePresFiche'];

const port = id => {
  const v = VILLES.find(x => x.id === id);
  if (!v) throw new Error('Lieu inconnu : ' + id);
  return I.pointRoutePort(v);
};

function durees() {
  const parSaison = ['hiver', 'ete'].map(saison => {
    h.definirConditions({ niveau: 4, saison });
    const n = I.navireActif(), utile = Number(n.tonnage?.utile ?? n.tonnage?.total) || 0;
    I.setEtatNavire({ ...I.etatNavireParDefaut(n), carenage: 'normal', tonnageOccupe: Math.round(utile * 50) / 100, toilage: null });
    return TRAJETS.map(([a, b]) => nav.calculerRoute(port(a), port(b)).dureeHeuresMoteur / 24);
  });
  return TRAJETS.map((_, i) => [parSaison[0][i], parSaison[1][i]]);
}

const args = process.argv.slice(2), reglages = [CLES.map(c => I.CONFIG[c])];
args.forEach((a, i) => { if (a === '--essai') reglages.push(args[i + 1].split(',').map(Number)); });
if (reglages.some(r => r.length !== 4 || !r.every(Number.isFinite))) throw new Error('--essai : quatre nombres attendus.');

NAVIRE.navireId = 'brigantin';
for (const [k, reglage] of reglages.entries()) {
  CLES.forEach((c, i) => { I.CONFIG[c] = reglage[i]; });
  console.log(`\n== ${k ? 'Essai' : 'Réglage du site'} : ${CLES.map((c, i) => `${c.replace('pilote', '')} ${reglage[i]}`).join(', ')}`);
  console.log(`${'Trajet'.padEnd(46)}histoire  hiver    été  poids`);
  let poids = 0, ecart = 0, biais = 0, pire = 1;
  durees().forEach(([hiver, ete], i) => {
    const [a, b, cible, p] = TRAJETS[i];
    console.log(`${`${a} > ${b}`.padEnd(46)}${String(cible ?? '30-60').padStart(8)}${hiver.toFixed(1).padStart(7)}${ete.toFixed(1).padStart(7)}${String(p).padStart(7)}`);
    if (!cible) return;
    const l = Math.log((hiver + ete) / 2 / cible);
    poids += p; ecart += p * Math.abs(l); biais += p * l; pire = Math.max(pire, Math.exp(Math.abs(l)));
  });
  console.log(`Écart moyen : facteur ${Math.exp(ecart / poids).toFixed(3)} (pire ${pire.toFixed(2)}) ; biais ${((Math.exp(biais / poids) - 1) * 100).toFixed(1)} %`);
}
