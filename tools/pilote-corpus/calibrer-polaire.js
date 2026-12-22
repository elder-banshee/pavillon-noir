// Calibrage sur les trajets historiques (claude/CORPUS-ROUTES-HISTORIQUES.md, § 6 ter) : polaire (avec ou sans petit largue) x vent (unique ENE ou grille), Nav 4,
// carénage normal, encombrement 50 %.
const h = require('./harness');
const nav = h.creerPilote({ niveau: 4, internes: ['pointRoutePort', 'CONFIG', 'setEtatNavire', 'etatNavireParDefaut', 'navireActif'] });
const I = globalThis.NavigationJaillotInternes;
const V = h.globale('VILLES'); const N = h.globale('CARTE_NAVIRE'); const G = h.globale('OCEAN_HEX_GRID');
const P = id => { const v = V.find(v => v.id === id); if (!v) throw new Error('port ' + id); return I.pointRoutePort(v); };
// Usage : node tools/pilote-corpus/calibrer-polaire.js [port de depart pour Cap Mongon]
// Cap Mongon (Labat) n'est pas un port de la carte : santo-domingo par defaut, approximation.
const args = process.argv.slice(2);
const iSaison = args.indexOf('--saison');
const SAISON = iSaison >= 0 ? args.splice(iSaison, 2)[1] : null; // 'hiver', 'ete' ou rien (année)
const MONGON = args[0] || 'santo-domingo';
console.log('Saison des vents :', SAISON || 'année');
const T = [
  ['basseterre', 'kingston', 7, 'cal'], ['kingston', 'veracruz', 13, 'cal'], ['veracruz', 'la-havane', 19, 'cal'],
  ['cartagena', 'kingston', 10, 'cal'], [MONGON, 'charlotte-amalie', 13, 'cal'], ['fort-royal-martinique', 'bridgetown', 3, 'cal'],
  ['bridgetown', 'saint-johns-antigua', 3, 'ver'], ['nassau', 'la-havane', 3, 'ver'], ['nassau', 'charles-town', 7, 'ver'],
  ['charles-town', 'nassau', 10, 'ver'], ['saint-georges-grenade', 'fort-royal-martinique', 4.5, 'ver'],
  ['fort-royal-martinique', 'kingston', 8, 'ver'], ['kingston', 'la-havane', 7, 'ver'],
  ['kingston', 'bridgetown', null, 'pred'],
];
const CHAMPS = ['vent', 'ventHiver', 'ventEte'];
const vents = new Map(Object.entries(G.cells).map(([k, c]) => [k, Object.fromEntries(CHAMPS.filter(ch => c[ch]).map(ch => [ch, c[ch]]))]));
const configs = [['A unique, 4 allures', false, 90], ['B grille, 4 allures', true, 90], ['C unique, petit largue', false, 67], ['D grille, petit largue', true, 67]];
const res = {};
for (const navire of ['brigantin', 'navire-pj']) {
  N.navireId = navire; h.definirConditions({ niveau: 4, saison: SAISON });
  for (const [nom, grille, angle] of configs) {
    for (const [k, v] of vents) for (const ch of CHAMPS) { if (grille && v[ch]) G.cells[k][ch] = v[ch]; else delete G.cells[k][ch]; }
    I.CONFIG.piloteAnglePetitLargue = angle;
    h.definirConditions({ niveau: 4, saison: SAISON });
    const n = I.navireActif(); const e = I.etatNavireParDefaut(n);
    const utile = Number(n.tonnage?.utile ?? n.tonnage?.total) || 0;
    I.setEtatNavire({ ...e, carenage: 'normal', tonnageOccupe: Math.round(utile * 50) / 100, toilage: null });
    for (const [a, b] of T) {
      try { res[`${navire}|${nom}|${a}>${b}`] = nav.calculerRoute(P(a), P(b)).dureeHeuresMoteur / 24; }
      catch (err) { res[`${navire}|${nom}|${a}>${b}`] = NaN; console.error(a, b, err.message); }
    }
  }
}
for (const [k, v] of vents) Object.assign(G.cells[k], v);
for (const navire of ['brigantin', 'navire-pj']) {
  console.log(`\n== ${navire}`);
  console.log('Trajet'.padEnd(42) + 'cible  ' + configs.map(c => c[0].slice(0, 1).padStart(6)).join(''));
  const fac = Object.fromEntries(configs.map(c => [c[0], { cal: [], ver: [] }]));
  for (const [a, b, cible, role] of T) {
    const vals = configs.map(([nom]) => res[`${navire}|${nom}|${a}>${b}`]);
    console.log(`${(a + ' > ' + b).padEnd(42)}${String(cible ?? '30-60').padEnd(7)}${vals.map(v => v.toFixed(1).padStart(6)).join('')}  ${role}`);
    if (cible) configs.forEach(([nom], i) => fac[nom][role].push(Math.max(vals[i] / cible, cible / vals[i])));
  }
  const g = a => Math.exp(a.reduce((s, x) => s + Math.log(x), 0) / a.length);
  for (const [nom] of configs) console.log(`${nom.padEnd(26)} facteur moyen calibrage ${g(fac[nom].cal).toFixed(2)} (pire ${Math.max(...fac[nom].cal).toFixed(2)}), vérification ${g(fac[nom].ver).toFixed(2)} (pire ${Math.max(...fac[nom].ver).toFixed(2)})`);
}
