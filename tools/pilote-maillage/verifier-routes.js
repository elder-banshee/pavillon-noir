// Routes témoins du pilote (tools/pilote-corpus/corpus.json, profils Nav 5, route rapide,
// et Nav 0, par les côtes) :
// contrôle que les routes possibles aboutissent, que les impossibles échouent, que le
// témoin Portobelo-Granada respecte sa borne, et compare durées et distances à la
// référence enregistrée (reference-routes.json).
//   node tools/pilote-maillage/verifier-routes.js              (contrôle)
//   node tools/pilote-maillage/verifier-routes.js --referencer (enregistre la référence)
'use strict';
const fs = require('fs');
const path = require('path');
const { creerPilote, definirConditions, globale, RACINE } = require('../pilote-corpus/harness');

const REFERENCE = path.join(__dirname, 'reference-routes.json');
const corpus = JSON.parse(fs.readFileSync(path.join(RACINE, 'tools', 'pilote-corpus', 'corpus.json'), 'utf8'));
const constructifs = JSON.parse(fs.readFileSync(path.join(__dirname, 'generation', 'constructifs.json'), 'utf8'));
const nav = creerPilote({ niveau: 5, internes: ['physiqueMaillage'] });
const villes = globale('VILLES');
// Lieu de VILLES, ou point [x, y] de la carte.
const port = id => {
  if (Array.isArray(id)) return { x: id[0], y: id[1] };
  const v = villes.find(x => x.id === id);
  if (!v) throw new Error(`Lieu inconnu : ${id}`);
  const c = v.rade || v.coords;
  return { x: c[0], y: c[1] };
};
const routes = corpus.routes || corpus;
const resultats = {};
let erreurs = 0;
for (const [profil, niveau] of [['complet', 5], ['geometrie', 0]]) {
  definirConditions({ niveau });
  for (const r of routes) {
    const debut = performance.now();
    let res;
    try {
      const route = nav.calculerRoute(port(r.depart), port(r.arrivee));
      res = { succes: true, heures: +nav.dureeRouteHeures(route).toFixed(6), nm: +nav.distanceRouteNm(route).toFixed(6) };
    } catch (err) {
      res = { succes: false, erreur: err.message };
    }
    res.ms = Math.round(performance.now() - debut);
    resultats[`${profil}/${r.id}`] = res;
    const conforme = res.succes === (r.attendu !== 'impossible');
    if (!conforme) erreurs++;
    console.log(`${profil.padEnd(9)} ${r.id.padEnd(6)} ${res.succes ? `${res.nm.toFixed(2)} nm  ${res.heures.toFixed(2)} h` : `ECHEC ${res.erreur}`}  [${res.ms} ms]${conforme ? '' : '  <<< NON CONFORME'}`);
  }
}
for (const [id, c] of Object.entries(constructifs)) {
  // Borne recalculee avec la physique courante : trace maritime impose jusqu'a l'interface,
  // puis meilleure route au-dela. La route libre ne doit jamais etre plus lente.
  const r = resultats[`${c.profil}/${id}`];
  definirConditions({ niveau: c.niveau });
  const physique = globalThis.NavigationJaillotInternes.physiqueMaillage();
  const pt = ([x, y]) => ({ x, y });
  let borne = nav.dureeRouteHeures(nav.calculerRoute(pt(c.interface), pt(c.arrivee)));
  for (let i = 1; i < c.traceMaritime.length; i++) borne += physique.cout(pt(c.traceMaritime[i - 1]), pt(c.traceMaritime[i]));
  const ok = r?.succes && Number.isFinite(borne) && r.heures <= borne + c.toleranceHeures;
  if (!ok) erreurs++;
  console.log(`Temoin ${id} : ${r?.heures} h (borne ${borne.toFixed(2)} h) ${ok ? 'respectee' : '<<< DEPASSEE'}`);
}
if (process.argv.includes('--referencer')) {
  const sortie = Object.fromEntries(Object.entries(resultats).map(([k, { ms, ...v }]) => [k, v]));
  fs.writeFileSync(REFERENCE, JSON.stringify(sortie, null, 1) + '\n');
  console.log('Reference enregistree :', path.relative(RACINE, REFERENCE));
} else if (fs.existsSync(REFERENCE)) {
  const ref = JSON.parse(fs.readFileSync(REFERENCE, 'utf8'));
  const ecarts = Object.entries(resultats).filter(([k, v]) => {
    const e = ref[k];
    return !e || e.succes !== v.succes || (v.succes && (Math.abs(e.heures - v.heures) > 1e-4 || Math.abs(e.nm - v.nm) > 1e-4));
  });
  console.log(`Comparaison a la reference : ${ecarts.length} route(s) differente(s).`);
  ecarts.forEach(([k, v]) => console.log(`  ${k} : ${JSON.stringify(ref[k])} -> ${JSON.stringify(v)}`));
}
console.log(erreurs ? `${erreurs} non-conformite(s).` : 'Toutes les routes sont conformes.');
process.exit(erreurs ? 1 : 0);
