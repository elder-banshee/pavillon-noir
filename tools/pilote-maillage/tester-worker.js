// Teste js/pilote-worker.js sous Node : le script est exécuté dans un worker_thread
// avec un environnement de Web Worker minimal (self, importScripts, postMessage).
// Compare ses réponses au calcul direct du pilote (moteur maillage) sur quelques cas.
//   node tools/pilote-maillage/tester-worker.js
'use strict';
const path = require('path');
const { Worker } = require('worker_threads');
const { creerPilote, definirConditions, globale, RACINE } = require('../pilote-corpus/harness');

const amorce = `
const { parentPort } = require('worker_threads');
const fs = require('fs'), path = require('path'), vm = require('vm');
const dossier = ${JSON.stringify(path.join(RACINE, 'js'))};
const ecouteurs = [];
globalThis.self = globalThis;
globalThis.location = { search: '', protocol: 'http:' };
globalThis.importScripts = (...fichiers) => fichiers.forEach(f =>
  vm.runInThisContext(fs.readFileSync(path.join(dossier, f), 'utf8'), { filename: f }));
globalThis.postMessage = (m) => parentPort.postMessage(m);
globalThis.addEventListener = (type, fn) => { if (type === 'message') ecouteurs.push(fn); };
globalThis.dispatchEvent = () => {};
globalThis.CustomEvent = class { constructor(t, i) { this.type = t; this.detail = i?.detail; } };
parentPort.on('message', data => ecouteurs.forEach(fn => fn({ data })));
vm.runInThisContext(fs.readFileSync(path.join(dossier, 'pilote-worker.js'), 'utf8'), { filename: 'pilote-worker.js' });
`;

const worker = new Worker(amorce, { eval: true });
const attente = new Map();
let compteur = 0;
worker.on('message', m => { attente.get(m.id)?.(m); attente.delete(m.id); });
worker.on('error', e => { console.error('Erreur du worker :', e); process.exit(1); });
const demander = msg => new Promise(r => { const id = ++compteur; attente.set(id, r); worker.postMessage({ ...msg, id }); });

const nav = creerPilote({ niveau: 5, internes: ['physiqueMaillage'] });
const V = globale('VILLES');
const port = id => { const v = V.find(x => x.id === id); const c = v.rade || v.coords; return { x: c[0], y: c[1] }; };
const conditionsDe = niveau => ({ modeMJ: true, niveauNavigation: niveau, testNiveauNavActif: niveau < 5, tirantEauTest: 0, navireId: globale('CARTE_NAVIRE').navireId });

(async () => {
  let ok = 0, ko = 0;
  const t0 = performance.now();
  const pre = await demander({ type: 'prechauffer', conditions: conditionsDe(5) });
  console.log('prechauffage', pre.ok, Math.round(performance.now() - t0), 'ms');
  for (const [a, b, niveau] of [['nassau', 'charles-town', 5], ['cartagena', 'mopox', 5], ['puerto-espana', 'st-thomas-guayana', 0],
    ['portobelo', 'granada-nicaragua', 5], ['nassau', 'acapulco', 5]]) {
    const t = performance.now();
    const m = await demander({ type: 'route', depart: port(a), arrivee: port(b), conditions: conditionsDe(niveau) });
    const ms = Math.round(performance.now() - t);
    definirConditions({ niveau });
    let attendu;
    try { const r = nav.calculerRoute(port(a), port(b)); attendu = { ok: true, heures: nav.dureeRouteHeures(r), nm: nav.distanceRouteNm(r), n: r.length }; }
    catch (e) { attendu = { ok: false, message: e.message }; }
    const pareil = m.ok === attendu.ok && (m.ok
      ? Math.abs(m.resultat.heures - attendu.heures) < 1e-9 && Math.abs(m.resultat.distanceNm - attendu.nm) < 1e-9 && m.resultat.points.length === attendu.n
      : m.message === attendu.message);
    pareil ? ok++ : ko++;
    console.log(`${a} -> ${b} (Nav ${niveau}) : ${m.ok ? m.resultat.heures.toFixed(2) + ' h' : m.message} [${ms} ms] ${pareil ? 'identique' : 'ECART ' + JSON.stringify(attendu)}`);
  }
  // État du navire réglé dans la fiche : le worker doit le suivre, et la durée en dépendre.
  definirConditions({ niveau: 5 });
  const etat = { id: globale('CARTE_NAVIRE').navireId, equipage: 30, tonnageOccupe: 25, toilage: null, deriveLevee: false };
  const durees = [];
  for (const carenage of ['recent', 'normal', 'ancien']) {
    const etatNavire = { ...etat, carenage };
    const m = await demander({ type: 'route', depart: port('nassau'), arrivee: port('la-havane'), conditions: { ...conditionsDe(5), etatNavire } });
    nav.setEtatNavire(etatNavire);
    const heures = nav.dureeRouteHeures(nav.calculerRoute(port('nassau'), port('la-havane')));
    const pareil = m.ok && Math.abs(m.resultat.heures - heures) < 1e-9 && (!durees.length || heures > durees.at(-1));
    durees.push(heures);
    pareil ? ok++ : ko++;
    console.log(`carenage ${carenage} : ${m.ok ? m.resultat.heures.toFixed(2) + ' h' : m.message} ${pareil ? 'identique' : 'ECART ' + heures}`);
  }
  // Bonus de niveau 5 : le worker rend la durée du moteur, la page la réduit une seule fois,
  // pour un joueur de niveau 5 mais ni au niveau 4 ni en mode MJ.
  for (const [modeMJ, niveau, facteur] of [[false, 4, 1], [false, 5, 0.9], [true, 5, 1]]) {
    const m = await demander({ type: 'route', depart: port('nassau'), arrivee: port('la-havane'),
      conditions: { ...conditionsDe(niveau), modeMJ, testNiveauNavActif: false } });
    globalThis.modeMJ = modeMJ;
    globalThis.niveauNavigation = niveau;
    const annonce = nav.dureeRouteHeures({ dureeHeuresMoteur: m.resultat?.heures });
    const pareil = m.ok && Math.abs(m.resultat.heures - durees.at(-1)) < 1e-9 && Math.abs(annonce - facteur * durees.at(-1)) < 1e-9;
    pareil ? ok++ : ko++;
    console.log(`bonus ${modeMJ ? 'MJ' : 'joueur'} Nav ${niveau} : ${annonce.toFixed(2)} h ${pareil ? 'conforme' : 'ECART'}`);
  }
  // Route « par les côtes » : le worker suit le réglage, et la durée annoncée n'a pas le surcoût
  // de la haute mer. Elle ne peut donc pas être plus courte que la route rapide.
  const heuresRoute = {};
  for (const cotiere of [false, true]) {
    definirConditions({ niveau: 5, cotiere });
    const m = await demander({ type: 'route', depart: port('nassau'), arrivee: port('puerto-espana'),
      conditions: { ...conditionsDe(5), routeCotiere: cotiere } });
    const r = nav.calculerRoute(port('nassau'), port('puerto-espana'));
    heuresRoute[cotiere] = m.resultat?.heures;
    const recalcul = globalThis.NavigationJaillotInternes.physiqueMaillage();
    let nue = 0;
    recalcul.malusHauteMer = 1;
    for (let i = 1; i < r.length; i++) nue += recalcul.cout(r[i - 1], r[i]);
    const pareil = m.ok && Math.abs(m.resultat.heures - r.dureeHeuresMoteur) < 1e-9 && Math.abs(nue - m.resultat.heures) < 1e-6
      && (!cotiere || heuresRoute[true] > heuresRoute[false] - 1e-6);
    pareil ? ok++ : ko++;
    console.log(`route ${cotiere ? 'par les cotes' : 'rapide'} : ${m.ok ? m.resultat.heures.toFixed(2) + ' h, ' + m.resultat.distanceNm.toFixed(0) + ' nm' : m.message} ${pareil ? 'identique' : 'ECART ' + r.dureeHeuresMoteur + ' / ' + nue}`);
  }
  // Navire interdit de haute mer : le réglage de route est sans objet.
  const cotier = [];
  for (const cotiere of [false, true]) {
    const m = await demander({ type: 'route', depart: port('nassau'), arrivee: port('puerto-espana'),
      conditions: { ...conditionsDe(5), navireId: 'pirogue', routeCotiere: cotiere } });
    cotier.push(m.ok ? m.resultat.heures : NaN);
  }
  const unique = cotier[0] === cotier[1];
  unique ? ok++ : ko++;
  console.log(`pirogue, rapide ou par les cotes : ${cotier.map(h => h.toFixed(2)).join(' / ')} h ${unique ? 'identique' : 'ECART'}`);
  // Sous le niveau 4, la route longe toujours les côtes, quel que soit le réglage ; à 4, on choisit.
  for (const niveau of [3, 4]) {
    const h = [];
    for (const cotiere of [false, true]) {
      const m = await demander({ type: 'route', depart: port('nassau'), arrivee: port('puerto-espana'),
        conditions: { ...conditionsDe(niveau), routeCotiere: cotiere } });
      h.push(m.ok ? m.resultat.heures : NaN);
    }
    const bon = Number.isFinite(h[0]) && (niveau < 4 ? h[0] === h[1] : h[0] < h[1]);
    bon ? ok++ : ko++;
    console.log(`choix de route, Nav ${niveau} : ${h.map(x => x.toFixed(2)).join(' / ')} h ${bon ? 'conforme' : 'ECART'}`);
  }
  // De même pour la saison : celle de la campagne sous le niveau 4, au choix ensuite.
  for (const niveau of [3, 4]) {
    const h = [];
    for (const saisonVents of ['hiver', 'ete']) {
      const m = await demander({ type: 'route', depart: port('nassau'), arrivee: port('puerto-espana'),
        conditions: { ...conditionsDe(niveau), saisonVents } });
      h.push(m.ok ? m.resultat.heures : NaN);
    }
    const bon = h.every(Number.isFinite) && (h[0] === h[1]) === (niveau < 4);
    bon ? ok++ : ko++;
    console.log(`choix de saison, Nav ${niveau} : ${h.map(x => x.toFixed(2)).join(' / ')} h ${bon ? 'conforme' : 'ECART'}`);
  }
  definirConditions({ niveau: 5 });
  const b = await demander({ type: 'bassins', points: ['cartagena', 'nassau', 'acapulco'].map(port), conditions: conditionsDe(5) });
  const bOk = b.ok && b.resultat === 2; bOk ? ok++ : ko++;
  console.log('bassins Cartagena/Nassau/Acapulco ->', b.resultat, bOk ? 'identique' : 'ECART');
  console.log(`${ok} identiques, ${ko} ecarts`);
  await worker.terminate();
  process.exit(ko ? 1 : 0);
})();
