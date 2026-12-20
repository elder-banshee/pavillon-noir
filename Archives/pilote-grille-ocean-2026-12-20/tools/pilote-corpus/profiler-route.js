// Profil CPU d'une route du corpus : node --cpu-prof tools/pilote-corpus/profiler-route.js <id-route>
// puis : node tools/pilote-corpus/profiler-route.js --resume <fichier.cpuprofile>
'use strict';
const fs = require('fs');
const path = require('path');

if (process.argv[2] === '--resume') {
  const prof = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
  const propre = new Map();
  const dt = prof.timeDeltas; const samples = prof.samples;
  const parId = new Map(prof.nodes.map(n => [n.id, n]));
  samples.forEach((id, i) => {
    const n = parId.get(id);
    const nom = `${n.callFrame.functionName || '(anonyme)'} ${path.basename(n.callFrame.url || '')}:${n.callFrame.lineNumber + 1}`;
    propre.set(nom, (propre.get(nom) || 0) + (dt[i] || 0));
  });
  const total = [...propre.values()].reduce((a, b) => a + b, 0);
  console.log('-- temps propre');
  [...propre.entries()].sort((a, b) => b[1] - a[1]).slice(0, 12)
    .forEach(([nom, t]) => console.log(`${(t / 1000).toFixed(0).padStart(7)} ms  ${(100 * t / total).toFixed(1).padStart(5)} %  ${nom}`));
  // Temps inclusif : chaque echantillon compte une fois pour chaque fonction distincte de sa pile.
  const parent = new Map();
  prof.nodes.forEach(n => (n.children || []).forEach(c => parent.set(c, n.id)));
  const nomDe = n => n.callFrame.functionName || '(anonyme)';
  const inclusif = new Map();
  samples.forEach((id, i) => {
    const vus = new Set();
    for (let k = id; k !== undefined; k = parent.get(k)) vus.add(nomDe(parId.get(k)));
    vus.forEach(nom => inclusif.set(nom, (inclusif.get(nom) || 0) + (dt[i] || 0)));
  });
  console.log('-- temps inclusif (fonctions du pilote)');
  ['rechercheRoute', 'voisins', 'coutSegmentGrille', 'voisinsFluviaux', 'voisinsMerVersFluvial', 'raccordMer',
    'routeLocaleFine', 'indexMer', 'cheminsDansSurface', 'grilleSurface', 'tempsChemin', 'coutArete',
    'candidatsNoeudPassage', 'candidatsNoeudArrivee', 'routeFineRegionale', 'segmentRaccourciUtilisable', 'noeudFluvialTemporaire']
    .forEach(nom => console.log(`${((inclusif.get(nom) || 0) / 1000).toFixed(0).padStart(7)} ms  ${nom}`));
  process.exit(0);
}

const { creerPilote, globale } = require('./harness');
const nav = creerPilote({ niveau: 5 });
const corpus = JSON.parse(fs.readFileSync(path.join(__dirname, 'corpus.json'), 'utf8'));
const r = corpus.routes.find(x => x.id === process.argv[2]);
const V = globale('VILLES');
const pt = id => { const v = V.find(l => l.id === id); const c = v.rade || v.coords; return { x: c[0], y: c[1] }; };
const m = nav.mesurerRoute(pt(r.depart), pt(r.arrivee));
console.log(r.id, m.succes, m.erreur || '', Math.round(m.dureeTotaleMs), 'ms', m.iterationsMacro, 'iterations');
