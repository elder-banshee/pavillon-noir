// fleuves-acces.js — Catégorie de taille maximale admise sur les cours d'eau, d'après OCEAN.
// Source unique : le champ catMax d'un courant fluvial (cells[...].fluvialCurrents[]), réglé
// dans Zone Editor. Un réglage vaut pour sa cellule et toutes celles en amont du même cours,
// jusqu'au réglage suivant. Seules les cellules où la limite change portent donc catMax :
// les autres héritent de l'aval. Sans réglage à son embouchure ou à sa jonction, un cours
// d'eau (affluents et bras compris) est ouvert jusqu'à la catégorie 2. Quand plusieurs bras
// se rejoignent, la limite la plus large l'emporte.
// Utilisé par le pilote (navigation-jaillot.js, page et worker) et par Zone Editor.
'use strict';

(function () {
  const DEFAUT = 2;
  const LIBRE = 5; // catégorie la plus haute : aucun navire n'est arrêté

  const estCategorie = v => Number.isInteger(v) && v >= 1 && v <= LIBRE;

  function voisines(cle) {
    const [r, q] = cle.split('_').map(Number);
    const d = r & 1;
    return [`${r}_${q - 1}`, `${r}_${q + 1}`, `${r - 1}_${q - 1 + d}`, `${r - 1}_${q + d}`,
      `${r + 1}_${q - 1 + d}`, `${r + 1}_${q + d}`];
  }

  // Renvoie Map(courseId => { cellules: Map(cle => { max, herite, regle }), min, max }) :
  // max est la limite effective, herite celle que donnerait l'aval, regle vrai si catMax est posé.
  function calculer(grille) {
    const cours = new Map();
    for (const [cle, cellule] of Object.entries(grille?.cells || {})) {
      for (const courant of cellule.fluvialCurrents || []) {
        if (!courant?.courseId) continue;
        if (!cours.has(courant.courseId)) cours.set(courant.courseId, new Map());
        cours.get(courant.courseId).set(cle, { cellule, courant });
      }
    }
    const debuts = new Map();
    const debut = (id, cle) => {
      if (!cours.get(id)?.has(cle)) return;
      if (!debuts.has(id)) debuts.set(id, new Set());
      debuts.get(id).add(cle);
    };
    for (const m of grille?.fluvialMouths || []) debut(m.courseId, m.cellKey);
    for (const c of grille?.fluvialConnections || []) if (c.type === 'junction') debut(c.fromCourseId, c.fromCellKey);

    const resultat = new Map();
    for (const [id, cellules] of cours) resultat.set(id, limitesDuCours(cellules, debuts.get(id) || new Set()));
    return resultat;
  }

  function limitesDuCours(cellules, debuts) {
    // Rang : nombre de cellules depuis l'embouchure ou la jonction la plus proche.
    const rang = new Map([...debuts].map(cle => [cle, 0]));
    const file = [...debuts];
    for (let i = 0; i < file.length; i++) {
      for (const v of voisines(file[i])) {
        if (cellules.has(v) && !rang.has(v)) { rang.set(v, rang.get(file[i]) + 1); file.push(v); }
      }
    }
    // Une voisine est en amont si elle est plus loin de la mer ; avec plusieurs embouchures,
    // aussi quand son courant porte vers la cellule (bras plus long que l'autre).
    const enAmont = (aval, amont) => {
      if (rang.get(amont) > rang.get(aval)) return true;
      if (debuts.size < 2 || debuts.has(amont)) return false;
      const a = cellules.get(amont), b = cellules.get(aval).cellule;
      const dx = b.x - a.cellule.x, dy = b.y - a.cellule.y;
      const vx = Number(a.courant.xKnot) || 0, vy = Number(a.courant.yKnot) || 0;
      return vx * dx + vy * dy > 0.5 * Math.hypot(vx, vy) * Math.hypot(dx, dy);
    };
    const regle = cle => {
      const v = Number(cellules.get(cle).courant.catMax);
      return estCategorie(v) ? v : null;
    };
    // Depuis chaque embouchure, de proche en proche vers l'amont. Sur un même chemin, une
    // cellule reprend la limite la plus basse de ses voisines d'aval : régler une seule case
    // suffit là où le fleuve en fait deux de large. Entre embouchures, la plus large l'emporte.
    const herite = new Map();
    for (const depart of debuts) {
      const recu = new Map([[depart, DEFAUT]]);
      let vague = [depart];
      while (vague.length) {
        const suivante = new Map();
        for (const cle of vague) {
          const valeur = regle(cle) ?? recu.get(cle);
          for (const v of voisines(cle)) {
            if (!cellules.has(v) || recu.has(v) || debuts.has(v) || !enAmont(cle, v)) continue;
            suivante.set(v, Math.min(suivante.get(v) ?? LIBRE, valeur));
          }
        }
        for (const [cle, valeur] of suivante) recu.set(cle, valeur);
        vague = [...suivante.keys()];
      }
      for (const [cle, valeur] of recu) herite.set(cle, Math.max(herite.get(cle) ?? 0, valeur));
    }
    const sortie = { cellules: new Map(), min: LIBRE, max: 1 };
    for (const cle of cellules.keys()) {
      const h = herite.get(cle) ?? DEFAUT, max = regle(cle) ?? h;
      sortie.cellules.set(cle, { max, herite: h, regle: regle(cle) !== null });
      sortie.min = Math.min(sortie.min, max);
      sortie.max = Math.max(sortie.max, max);
    }
    return sortie;
  }

  const libelle = max => (max >= LIBRE ? 'Libre' : `Cat ${max}`);

  window.FleuvesAcces = { DEFAUT, LIBRE, calculer, libelle };
})();
