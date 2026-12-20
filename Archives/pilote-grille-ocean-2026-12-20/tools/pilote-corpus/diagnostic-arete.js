// Diagnostic : coût d'une arête de rail dans les deux sens, et premier segment bloquant.
//   node tools/pilote-corpus/diagnostic-arete.js <areteId>[,<areteId>...]
'use strict';
const { creerPilote } = require('./harness');
creerPilote({ niveau: 5, internes: ['getReseauFluvial', 'coutArete', 'avecCours', 'tempsSegmentHeures', 'vecteurCourantNoeuds', 'vitesseEffectiveSegmentNoeuds'] });
const I = globalThis.window.NavigationJaillotInternes;
const r = I.getReseauFluvial();
for (const id of process.argv[2].split(',')) {
  const ar = r.aretes.get(id);
  for (const sens of ['+', '-']) {
    const pts = sens === '+' ? ar.pts : ar.pts.slice().reverse();
    const cout = I.coutArete(ar, sens === '+' ? ar.de : ar.a);
    let bloque = null, nb = 0;
    I.avecCours(ar.courseId, () => {
      for (let i = 1; i < pts.length; i++) {
        const h = I.tempsSegmentHeures(pts[i - 1], pts[i]);
        if (!Number.isFinite(h)) {
          nb++;
          if (!bloque) {
            const a = pts[i - 1], b = pts[i];
            const cap = (Math.atan2(b.x - a.x, -(b.y - a.y)) * 180 / Math.PI + 360) % 360;
            const c = I.vecteurCourantNoeuds({ x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 });
            bloque = `seg ${i} [${Math.round(a.x)},${Math.round(a.y)}] cap ${cap.toFixed(0)}° courant (${c.x.toFixed(2)},${c.y.toFixed(2)}) v=${I.vitesseEffectiveSegmentNoeuds(a, b, a).toFixed(2)}`;
          }
        }
      }
    });
    console.log(`${id} ${sens} (${ar.courseId}) coût=${cout} segments bloqués=${nb}/${pts.length - 1} ${bloque || ''}`);
  }
}
