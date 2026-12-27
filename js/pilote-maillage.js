// pilote-maillage.js - Moteur du pilote automatique sur maillage triangulaire.
// Porté le 20/12/2026 depuis le prototype validé (Prompts/Pilote-Etape-3 et 4 :
// physique.cjs, routeur.cjs, routeur-integre.cjs), code repris à l'identique.
// - Physique : coûts orientés (vent, allures, courant OCEAN intégré cellule par
//   cellule, physique fluviale sans vent avec plancher de 1 noeud).
// - Reseau : maillage d'un régime (mer, lac maritime, surface fluviale), portails
//   sur les côtés communs des triangles, contrôle exact des bords.
// - Regimes / routeIntegree : recherche commune mer, lacs, surfaces et rails.
// Données : PILOTE_MAILLAGE (js/pilote-maillage-data.js) et FLEUVES_RAILS.
// Fonctionne dans le navigateur (window.PiloteMaillage) et sous Node (module.exports).
(function (racine) {
  'use strict';

  const modulePhysique = (function () {
    // Coûts orientés, indépendants du graphe utilisé pour chercher un chemin.
    const EPS = 1e-10;
    const RAD = 180 / Math.PI;

    // options.plancherNoeuds : progression minimale en mer et sur les fleuves, quand le vent ou le courant ferment
    // presque le passage (attente d'une saute de vent, brise de terre, touage).
    // options.malusHauteMer : poids du temps passé dans les cellules de haute mer (route « par les
    // côtes » ; 1 sinon). Les coûts le comprennent ; detail.surcoutHeures permet de l'ôter de la durée.
    class Physique {
      constructor(nav, I, ocean, options = {}) {
        this.plancher = Number(options.plancherNoeuds) > 0 ? Number(options.plancherNoeuds) : 0;
        this.malusHauteMer = Number(options.malusHauteMer) > 1 ? Number(options.malusHauteMer) : 1;
        this.nav = nav;
        this.I = I;
        this.ocean = ocean;
        this.largeur = ocean.widthPx / 2;
        this.hauteur = ocean.centerSpacingPx.y / 3;
        this.origineY = ocean.radiusPx - 2 * this.hauteur;
        this.nmPx = nav.distanceNm({ x: 0, y: 0 }, { x: 1, y: 0 });
        this.courantActif = I.modificateurActif(2);
        this.ventActif = I.modificateurActif(2);
        this.moyenne = I.vitesseNavireMoyenneNoeuds();
        this.acces = new Map();
        this.crues = new Map();
        this.fluviale = Math.max(this.plancher, I.vitesseFluvialePiloteNoeuds());
        this.allures = Object.fromEntries(['calme', 'boutAuVent', 'pres', 'petit_largue', 'largue', 'grand_largue', 'vent_arriere']
          .map(nom => [nom, I.vitesseNavireAllureNoeuds(nom)]));
        // Une polaire par provenance du vent rencontrée dans la grille (cell.vent, saisi en
        // ANÉMOLOGIE dans Zone Editor). Force 0 : calme.
        this.polaires = new Map();
        if (this.ventActif) for (const c of Object.values(ocean.cells)) this.polaireCellule(c);
        this.majorants = this.majorantsVitesse();
        this.restrictions = Object.values(nav.navireActif()?.restrictionNav || {}).includes('interdit');
      }

      // Courants marins d'une cellule : le principal et, s'il existe, le côtier (cell.coastal).
      // Les deux coulent en même temps, à des distances différentes de la côte : le navire
      // suit celui qui l'avantage le plus dans sa direction.
      courantsCellule(cellule) {
        if (!this.courantActif || !cellule) return [[0, 0]];
        const vecteur = c => [c.xKnot || 0, c.yKnot || 0];
        return cellule.coastal ? [vecteur(cellule), vecteur(cellule.coastal)] : [vecteur(cellule)];
      }

      // Marée (champ maree d'une cellule de mer ou d'un courant fluvial) : le navire avance sans
      // s'en occuper, car elle s'annule sur la durée, ou n'avance que lorsqu'elle le porte et
      // mouille le reste du temps, la moitié des heures. La plus rapide des deux façons est
      // retenue, à l'aller comme au retour. sol : vitesse sur le fond sans la marée.
      avecMaree(sol, maree) {
        return this.courantActif && maree ? Math.max(sol, (sol + maree) / 2) : sol;
      }

      // Vitesse sur le fond maximale dans 24 directions : navire (toutes allures), plus le
      // courant le plus favorable de la carte dans cette direction. Couvre aussi les fleuves,
      // les approches assistées et la progression minimale.
      majorantsVitesse() {
        const courants = [], fluviaux = [0];
        let maree = 0;
        if (this.courantActif) {
          for (const c of Object.values(this.ocean.cells)) {
            courants.push(...this.courantsCellule(c));
            maree = Math.max(maree, c.maree || 0);
            for (const f of c.fluvialCurrents || []) {
              const courant = this.crueCours(f.courseId) * Math.hypot(f.xKnot || 0, f.yKnot || 0);
              fluviaux.push(Math.max(courant, (courant + (f.maree || 0)) / 2));
            }
          }
        }
        const fluvial = fluviaux.reduce((m, v) => Math.max(m, v));
        return Array.from({ length: 24 }, (_, i) => {
          const nx = Math.cos(i * Math.PI / 12), ny = Math.sin(i * Math.PI / 12);
          const porte = vecteurs => vecteurs.reduce((m, [x, y]) => Math.max(m, nx * x + ny * y), 0);
          const courant = porte(courants);
          const navire = this.ventActif
            ? Math.max(...[...this.polaires.values()].map(p => p.sommets ? porte(p.sommets) : p.rayon))
            : this.moyenne;
          const k = Math.max(navire + courant, maree, this.moyenne, this.plancher, this.fluviale + Math.max(courant, fluvial));
          return [nx / k, ny / k];
        });
      }

      // Durée qu'aucune route de a à b ne peut battre, quels que soient ses détours : chaque
      // direction borne la progression dans son sens. Guide la recherche sans exclure l'optimum.
      dureeMinimale(a, b) {
        const x = (b.x - a.x) * this.nmPx, y = (b.y - a.y) * this.nmPx;
        let h = 0;
        for (const [mx, my] of this.majorants) h = Math.max(h, mx * x + my * y);
        return h;
      }

      // Réseau hexagonal nominal, dans le repère utilisé par l’audit d’OCEAN.
      cellule(x, y) {
        const u = x / this.largeur, v = (y - this.origineY) / this.hauteur;
        const r0 = Math.round((v - 2) / 3);
        for (let r = r0 - 1; r <= r0 + 1; r++) {
          const parite = r & 1;
          const q = Math.round((u - 1 - parite) / 2);
          const du = Math.abs(u - (1 + parite + 2 * q));
          const dv = Math.abs(v - (2 + 3 * r));
          if (du <= 1 + EPS && dv + du <= 2 + EPS) return this.ocean.cells[r + '_' + q] || null;
        }
        return null;
      }

      // Lignes support des trois familles de côtés des hexagones. Les coupures
      // supplémentaires sont fusionnées si les deux intervalles ont la même cellule.
      intervalles(a, b, avecCellules = this.courantActif || this.ventActif || this.malusHauteMer > 1) {
        if (!avecCellules) return [{ debut: 0, fin: 1, cellule: null }];
        const u = a.x / this.largeur, v = (a.y - this.origineY) / this.hauteur;
        const du = (b.x - a.x) / this.largeur, dv = (b.y - a.y) / this.hauteur;
        const ts = [0, 1];
        for (const [origine, delta, pas, decalage] of [[u, du, 1, 0], [u + v, du + dv, 2, 1], [u - v, du - dv, 2, 1]]) {
          if (Math.abs(delta) < EPS) continue;
          const fin = origine + delta;
          for (let i = Math.ceil((Math.min(origine, fin) - decalage) / pas);
            i * pas + decalage < Math.max(origine, fin); i++) {
            const t = (i * pas + decalage - origine) / delta;
            if (t > EPS && t < 1 - EPS) ts.push(t);
          }
        }
        ts.sort((x, y) => x - y);
        const out = [];
        for (let i = 1; i < ts.length; i++) {
          if (ts[i] - ts[i - 1] < EPS) continue;
          const t = (ts[i - 1] + ts[i]) / 2;
          const cellule = this.cellule(a.x + (b.x - a.x) * t, a.y + (b.y - a.y) * t);
          if (out.at(-1)?.cellule === cellule) out.at(-1).fin = ts[i];
          else out.push({ debut: ts[i - 1], fin: ts[i], cellule });
        }
        return out;
      }

      // Vitesses praticables dans l'eau, en moyenne sur la durée : l'enveloppe convexe de la
      // polaire. Alterner deux caps donne toute vitesse intermédiaire ; louvoyer face au vent
      // en est le cas courant. Chaque côté du polygone est un demi-plan nx*x + ny*y <= k.
      // Polaire du vent de la cellule ; null sans vent actif. Seules des cellules purement
      // fluviales n'ont pas de vent : une route en mer qui en toucherait une y compte un calme.
      polaireCellule(cellule) {
        if (!this.ventActif) return null;
        const v = this.I.ventCelluleSaison(cellule);
        const dir = Number(v?.dirFromDeg), force = v && Number.isFinite(dir) ? Number(v.speedKnot) : 0;
        const cle = force > 0 ? String(dir) : 'calme';
        if (!this.polaires.has(cle)) {
          // Calme : avirons seuls, dans toutes les directions (0 : progression minimale).
          this.polaires.set(cle, force > 0
            ? this.enveloppePolaire([Math.sin(dir / RAD), -Math.cos(dir / RAD)])
            : { rayon: this.allures.calme });
        }
        return this.polaires.get(cle);
      }

      enveloppePolaire(amont) {
        const [ax, ay] = amont;
        const vitesse = angle => this.allures[this.I.allureDepuisAngleVent(angle)];
        const sommets = [];
        for (let angle = 0; angle <= 180; angle += 1) {
          // Aux limites d'allure (45, 67, 90, 135 degrés), la plus rapide des deux est praticable.
          const v = Math.max(vitesse(angle), vitesse(Math.max(0, angle - 1e-6)));
          const c = v * Math.cos(angle / RAD), s = v * Math.sin(angle / RAD);
          sommets.push([c * ax - s * ay, c * ay + s * ax], [c * ax + s * ay, c * ay - s * ax]);
        }
        const sommetsBruts = sommets.slice();
        sommets.sort((p, q) => p[0] - q[0] || p[1] - q[1]);
        const tourne = (o, p, q) => (p[0] - o[0]) * (q[1] - o[1]) - (p[1] - o[1]) * (q[0] - o[0]);
        const chaine = liste => {
          const h = [];
          for (const p of liste) {
            while (h.length > 1 && tourne(h.at(-2), h.at(-1), p) <= EPS) h.pop();
            h.push(p);
          }
          h.pop();
          return h;
        };
        const contour = [...chaine(sommets), ...chaine([...sommets].reverse())];
        // Côtés à la suite (nx, ny, k) dans un tableau plat : vitesseFond le parcourt sans arrêt.
        const cotes = Float64Array.from(contour.flatMap((p, i) => {
          const q = contour[(i + 1) % contour.length];
          const nx = q[1] - p[1], ny = p[0] - q[0], l = Math.hypot(nx, ny);
          return [nx / l, ny / l, (nx * p[0] + ny * p[1]) / l];
        }));
        return { cotes, sommets: sommetsBruts };
      }

      // Vitesse sur le fond la plus rapide dans la direction (x, y), dans un courant (cx, cy).
      // Sans vent actif : vitesse moyenne, dérive latérale compensée. Avec vent : la vitesse
      // dans l'eau (route moins courant) doit rester dans l'enveloppe de la polaire ; le
      // navire peut donc louvoyer dans une eau qui le porte. 0 si la route est intenable.
      // polaire : celle du vent de la cellule ; sans vent actif, la vitesse moyenne dans toutes
      // les directions ; par calme, la vitesse aux avirons.
      vitesseFond(x, y, cx, cy, polaire) {
        if (!polaire?.cotes) {
          const v = polaire ? polaire.rayon : this.moyenne;
          if (!(v > 0)) return 0;
          const lateral = -y * cx + x * cy;
          return Math.abs(lateral) >= v - EPS ? 0
            : Math.sqrt(Math.max(0, v ** 2 - lateral ** 2)) + x * cx + y * cy;
        }
        let max = Infinity, min = 0;
        const cotes = polaire.cotes;
        for (let i = 0; i < cotes.length; i += 3) {
          const nx = cotes[i], ny = cotes[i + 1], k = cotes[i + 2];
          const pente = nx * x + ny * y, reste = k + nx * cx + ny * cy;
          if (pente > EPS) { if (reste / pente < max) max = reste / pente; }
          else if (pente < -EPS) { if (reste / pente > min) min = reste / pente; }
          else if (reste < 0) return 0;
        }
        return max >= min ? max : 0;
      }

      // Facteur de saison du courant d'un cours d'eau (crue ou basses eaux).
      crueCours(cours) {
        if (!this.crues.has(cours)) this.crues.set(cours, this.I.facteurCrueCours(cours));
        return this.crues.get(cours);
      }

      // Accès du navire à un cours d'eau : 'ouvert', 'ferme' ou 'mixte' (limite variable d'une
      // cellule OCEAN à l'autre).
      accesCours(cours) {
        if (!this.acces.has(cours)) this.acces.set(cours, this.I.accesCours(cours));
        return this.acces.get(cours);
      }

      fleuveAccessible(cours, a, b) {
        const { etat, cellule } = this.accesCours(cours);
        if (etat !== 'mixte') return etat === 'ouvert';
        return this.intervalles(a, b, true).every(({ cellule: c }) => !c || cellule(c.r + '_' + c.q));
      }

      autorise(a, b) {
        return !this.I.segmentTraverseHautFond(a, b)
          && !(this.restrictions && this.I.segmentRestrictionInterdite(a, b));
      }

      // Le navire est-il interdit sur le haut-fond où se trouve ce point ? Il n'en sort
      // alors que par une passe.
      enHautFondInterdit(q) {
        return this.I.segmentTraverseHautFond(q, q);
      }

      // passe : segment d'une passe pilotée, où le haut-fond ne s'applique pas.
      cout(a, b, detail = null, passe = false) {
        const dx = b.x - a.x, dy = b.y - a.y;
        const longueur = Math.hypot(dx, dy);
        if (longueur < EPS) return 0;
        if (passe ? this.restrictions && this.I.segmentRestrictionInterdite(a, b) : !this.autorise(a, b)) return Infinity;
        const x = dx / longueur, y = dy / longueur;
        let h = 0, surcout = 0;
        let sansOCEAN = 0;
        for (const { debut, fin, cellule } of this.intervalles(a, b)) {
          const nm = longueur * this.nmPx * (fin - debut);
          // En l’absence de cellule, pas de courant extrapolé ; la distance
          // reste signalée dans le résultat pour pouvoir discuter cette politique.
          const polaire = this.polaireCellule(cellule);
          let sol = 0;
          for (const [cx, cy] of this.courantsCellule(cellule)) sol = Math.max(sol, this.vitesseFond(x, y, cx, cy, polaire));
          sol = this.avecMaree(sol, cellule?.maree);
          const auPlancher = sol < this.plancher || sol <= EPS;
          if (auPlancher) {
            if (!this.plancher) return Infinity;
            if (detail) detail.distancePlancherNm = (detail.distancePlancherNm || 0) + nm;
            sol = this.plancher;
          } else if (detail && this.courantActif && !cellule) sansOCEAN += nm;
          h += nm / sol;
          if (this.malusHauteMer > 1 && cellule && this.I.celluleHauteMer(cellule)) surcout += (this.malusHauteMer - 1) * nm / sol;
        }
        if (detail) {
          detail.distanceSansCelluleNm += sansOCEAN;
          detail.surcoutHeures = (detail.surcoutHeures || 0) + surcout;
        }
        return h + surcout;
      }
    }
    return { Physique };
  })();

  const moduleRouteur = (function () {
    // Routeur de recherche expérimental sur portails, sans accès à la grille des centres.
    const EPS = 1e-8;
    const PAS_INDEX = 128;
    const LIMITE = 180000;
    const APPROCHE_PX = 96;
    const CROISE = (x, y, u, v) => x * v - y * u;
    const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
    function entre(a, b, t) { return { x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t }; }

    class Index {
      constructor() { this.cases = new Map(); }
      *cles(x0, y0, x1, y1) {
        for (let y = Math.floor(y0 / PAS_INDEX); y <= Math.floor(y1 / PAS_INDEX); y++) {
          for (let x = Math.floor(x0 / PAS_INDEX); x <= Math.floor(x1 / PAS_INDEX); x++) yield x + ',' + y;
        }
      }
      ajouter(id, pts) {
        const xs = pts.map(p => p.x), ys = pts.map(p => p.y);
        for (const k of this.cles(Math.min(...xs) - EPS, Math.min(...ys) - EPS,
          Math.max(...xs) + EPS, Math.max(...ys) + EPS)) {
          if (!this.cases.has(k)) this.cases.set(k, []);
          this.cases.get(k).push(id);
        }
      }
      pourPoint(p) { return this.cases.get(Math.floor(p.x / PAS_INDEX) + ',' + Math.floor(p.y / PAS_INDEX)) || []; }
      pourSegment(a, b) {
        const candidats = new Set();
        for (const k of this.cles(Math.min(a.x, b.x) - EPS, Math.min(a.y, b.y) - EPS,
          Math.max(a.x, b.x) + EPS, Math.max(a.y, b.y) + EPS)) {
          for (const i of this.cases.get(k) || []) candidats.add(i);
        }
        return candidats;
      }
    }

    class Tas {
      constructor() { this.a = []; }
      ajouter(e) {
        let i = this.a.length;
        this.a.push(e);
        while (i > 0) {
          const p = (i - 1) >> 1;
          if (this.a[p].priorite <= e.priorite) break;
          this.a[i] = this.a[p]; i = p;
        }
        this.a[i] = e;
      }
      retirer() {
        const r = this.a[0], e = this.a.pop();
        if (this.a.length) {
          let i = 0;
          while (i * 2 + 1 < this.a.length) {
            let f = i * 2 + 1;
            if (f + 1 < this.a.length && this.a[f + 1].priorite < this.a[f].priorite) f++;
            if (this.a[f].priorite >= e.priorite) break;
            this.a[i] = this.a[f]; i = f;
          }
          this.a[i] = e;
        }
        return r;
      }
    }

    function cote(a, b, p) {
      return CROISE(b.x - a.x, b.y - a.y, p.x - a.x, p.y - a.y);
    }

    function intersectionParametres(a, b, c, d, resultat) {
      const x = b.x - a.x, y = b.y - a.y, u = d.x - c.x, v = d.y - c.y;
      const det = CROISE(x, y, u, v);
      const cx = c.x - a.x, cy = c.y - a.y;
      if (Math.abs(det) > EPS) {
        const t = CROISE(cx, cy, u, v) / det;
        const s = CROISE(cx, cy, x, y) / det;
        if (t > EPS && t < 1 - EPS && s >= -EPS && s <= 1 + EPS) resultat.push(t);
      } else if (Math.abs(CROISE(cx, cy, x, y)) <= EPS) {
        const n = x * x + y * y;
        for (const p of [c, d]) {
          const t = ((p.x - a.x) * x + (p.y - a.y) * y) / n;
          if (t > EPS && t < 1 - EPS) resultat.push(t);
        }
      }
    }

    class Reseau {
      constructor(json) {
        this.sommets = json.sommets.map(([x, y]) => ({ x, y }));
        this.faces = json.triangles.map(t => t.map(i => this.sommets[i]));
        this.groupes = json.composante;
        this.indexFaces = new Index();
        this.indexBords = new Index();
        this.indexNoeuds = new Index();
        this.points = [];
        this.parFace = this.faces.map(() => []);
        this.bords = [];

        this.faces.forEach((face, i) => {
          this.indexFaces.ajouter(i, face);
          for (let k = 0; k < 3; k++) {
            const j = json.voisins[i][k], a = face[k], b = face[(k + 1) % 3];
            if (j === -1) {
              this.indexBords.ajouter(this.bords.length, [a, b]);
              this.bords.push([a, b]);
            } else if (i < j) {
              const ts = dist(a, b) >= 55 ? [0.2, 0.5, 0.8] : [0.5];
              for (const t of ts) this.ajouter(entre(a, b, t), [i, j]);
            }
          }
          const [a, b, c] = face;
          if (Math.max(dist(a, b), dist(b, c), dist(c, a)) >= 15) {
            this.ajouter({ x: (a.x + b.x + c.x) / 3, y: (a.y + b.y + c.y) / 3 }, [i]);
          }
        });
      }

      ajouter(p, faces) {
        const id = this.points.length;
        this.points.push({ ...p, faces });
        this.indexNoeuds.ajouter(id, [p]);
        for (const i of faces) this.parFace[i].push(id);
      }

      dedans(p, i) {
        const [a, b, c] = this.faces[i];
        return cote(a, b, p) >= -EPS && cote(b, c, p) >= -EPS && cote(c, a, p) >= -EPS;
      }

      chercherFaces(p) { return this.indexFaces.pourPoint(p).filter(i => this.dedans(p, i)); }

      approches(p) {
        const r = APPROCHE_PX;
        const proches = this.indexNoeuds.pourSegment({ x: p.x - r, y: p.y - r }, { x: p.x + r, y: p.y + r });
        const secteurs = new Map();
        for (const id of proches) {
          const q = this.points[id], d = dist(p, q);
          if (d > r || d < EPS) continue;
          const secteur = Math.floor((Math.atan2(q.y - p.y, q.x - p.x) + Math.PI) * 12 / (2 * Math.PI));
          const anneau = Math.min(2, Math.floor(d / (r / 3)));
          const k = secteur * 3 + anneau;
          if (!secteurs.has(k)) secteurs.set(k, []);
          secteurs.get(k).push([id, d]);
        }
        const result = [];
        for (const ar of secteurs.values()) {
          ar.sort((a, b) => a[1] - b[1] || a[0] - b[0]);
          const accroche = ar.find(([i]) => this.navigable(p, this.points[i]));
          if (accroche) result.push(accroche[0]);
        }
        return result;
      }

      navigable(a, b) {
        if (dist(a, b) < EPS) return this.chercherFaces(a).length > 0;
        const ta = this.chercherFaces(a), tb = this.chercherFaces(b);
        if (!ta.some(i => tb.some(j => this.groupes[i] === this.groupes[j]))) return false;
        if (ta.some(i => tb.includes(i))) return true;
        const ts = [0, 1];
        for (const i of this.indexBords.pourSegment(a, b)) {
          const [c, d] = this.bords[i];
          intersectionParametres(a, b, c, d, ts);
        }
        ts.sort((x, y) => x - y);
        return ts.every((t, i) => i === 0 || t - ts[i - 1] < EPS ||
          this.chercherFaces(entre(a, b, (t + ts[i - 1]) / 2)).length > 0);
      }
    }

    function route(reseau, physique, a, b, terminaux = false, fenetre = null, poids = 1.65) {
      const visites = { visites: 0, liaisonsEvaluees: 0 };
      const dansFenetre = p => !fenetre || (p.x >= fenetre[0] && p.y >= fenetre[1]
        && p.x <= fenetre[2] && p.y <= fenetre[3]);
      if (!dansFenetre(a) || !dansFenetre(b)) throw new Error('Ancrage hors fenêtre de contrôle.');
      const fa = reseau.chercherFaces(a), fb = reseau.chercherFaces(b);
      if (!fa.length || !fb.length) return { statut: 'ancrage_hors_masque', departDansEau: !!fa.length, arriveeDansEau: !!fb.length, ...visites };
      if (!fa.some(i => fb.some(j => reseau.groupes[i] === reseau.groupes[j]))) return { statut: 'bassins_distincts', ...visites };

      const sup = reseau.points.length;
      const objectifs = new Set(fb);
      const arriver = sup + 1;
      const terminauxActifs = terminaux && physique.ventActif;
      // Liens d'approche du départ et de l'arrivée, à tous les niveaux : sans eux, un port
      // dont la vue directe vers le maillage traverse une zone interdite au navire reste
      // inaccessible. Seule l'assistance (aide) dépend du vent.
      const departLiens = reseau.approches(a);
      const arriveeLiens = new Set(reseau.approches(b));
      const aide = (p, q) => terminauxActifs && dist(p, q) <= APPROCHE_PX && physique.autorise(p, q)
        && ((p.x === a.x && p.y === a.y) || (q.x === b.x && q.y === b.y));
      const coutAvecApproche = (p, q, detail) => {
        const duree = physique.cout(p, q, detail);
        if (Number.isFinite(duree) || !aide(p, q)) return duree;
        const nm = dist(p, q) * physique.nmPx;
        if (detail) detail.distanceAssisteeNm += nm;
        return nm / physique.moyenne;
      };
      const points = id => id === sup ? { ...a, faces: fa } : id === arriver ? { ...b, faces: fb } : reseau.points[id];
      const tas = new Tas();
      const g = new Float64Array(sup + 2).fill(Infinity);
      const precedent = new Int32Array(sup + 2).fill(-1);
      const heur = p => poids * physique.dureeMinimale(p, b);
      let incumbent = Infinity, resultat = null;
      if (reseau.navigable(a, b)) {
        const direct = coutAvecApproche(a, b);
        if (Number.isFinite(direct)) { incumbent = direct; resultat = [a, b]; }
      }
      g[sup] = 0;
      tas.ajouter({ id: sup, g: 0, priorite: heur(a) });
      while (tas.a.length && visites.visites < LIMITE) {
        const courant = tas.retirer();
        const id = courant.id;
        if (courant.g !== g[id]) continue;
        if (courant.priorite >= incumbent) break;
        visites.visites++;
        if (id === arriver) {
          incumbent = g[id];
          resultat = [];
          for (let j = id; j >= 0; j = precedent[j]) {
            resultat.push(points(j));
          }
          resultat.reverse();
          break;
        }
        const p = points(id);
        const relaxer = (j, f) => {
            if (j === id) return;
            const q = points(j);
            if (!dansFenetre(q)) return;
            if (courant.g + physique.dureeMinimale(p, q) >= g[j]) return;
            visites.liaisonsEvaluees++;
            let prix = physique.cout(p, q);
            if (!Number.isFinite(prix) && aide(p, q)) prix = dist(p, q) * physique.nmPx / physique.moyenne;
            const total = courant.g + prix;
            if (total >= g[j] || total >= incumbent) return;
            g[j] = total;
            precedent[j] = id;
            tas.ajouter({ id: j, g: total, priorite: total + heur(q) });
        };
        for (const f of p.faces) {
          for (const j of reseau.parFace[f]) relaxer(j, f);
          if (objectifs.has(f)) relaxer(arriver, f);
        }
        if (id === sup) for (const j of departLiens) relaxer(j, null);
        if (arriveeLiens.has(id)) relaxer(arriver, null);
      }
      if (!resultat) return { statut: visites.visites >= LIMITE ? 'limite_recherche' : 'aucun_chemin_avec_physique', ...visites };

      // Raccourcis orientés. Un segment doit être entièrement dans l’eau et
      // apporter un gain de temps. La fenêtre borne le coût de cette passe.
      const simplifie = [resultat[0]];
      let i = 0;
      while (i < resultat.length - 1) {
        const p = resultat[i];
        let gagne = i + 1, cumul = 0;
        for (let j = i + 1; j < Math.min(resultat.length, i + 20); j++) {
          cumul += coutAvecApproche(resultat[j - 1], resultat[j]);
          if (j > i + 1 && coutAvecApproche(p, resultat[j]) <= cumul + EPS && reseau.navigable(p, resultat[j])) gagne = j;
        }
        simplifie.push(resultat[gagne]);
        i = gagne;
      }
      const detail = { distanceSansCelluleNm: 0, distanceAssisteeNm: 0 };
      let heures = 0, distanceNm = 0;
      for (let k = 1; k < simplifie.length; k++) {
        heures += coutAvecApproche(simplifie[k - 1], simplifie[k], detail);
        distanceNm += dist(simplifie[k - 1], simplifie[k]) * physique.nmPx;
      }
      if (!Number.isFinite(heures)) throw new Error('Une liaison finale n’a pas de coût navigable.');
      return { statut: 'route', parcours: simplifie.map(p => [p.x, p.y]), heures, distanceNm, ...detail, ...visites, limiteAtteinte: visites.visites >= LIMITE, heuresAvantSimplification: resultat.slice(1).reduce((s,q,i)=>s+coutAvecApproche(resultat[i],q),0) };
    }
    return { Reseau, route, Tas };
  })();

  const moduleIntegre = (function () {
    const { Reseau, Tas, route } = moduleRouteur;
    // Changement de régime et recherche commune sur les rails et les maillages.

    const EPS = 1e-7;
    const MAX_VISITES = 200000;
    const d = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
    const p = ([x, y]) => ({ x, y });
    const chemin = points => points.map(p);
    const nomSurface = r => r.regime.type === 'surface';
    const bassinMer = r => r.regime.type !== 'surface';
    const cle = n => n.id;
    const plat = (points) => points.map(q => [q.x, q.y]);

    function tempsCourantFluvial(physique, a, b, cours, detail) {
      const dist = d(a, b);
      if (dist < EPS) return 0;
      let duree = 0;
      const dx = (b.x - a.x) / dist, dy = (b.y - a.y) / dist;
      for (const { debut, fin, cellule } of physique.intervalles(a, b)) {
        const nm = (fin - debut) * dist * physique.nmPx;
        const fluvial = cellule?.fluvialCurrents?.find(x => x.courseId === cours);
        const crue = fluvial ? physique.crueCours(cours) : 1;
        const long = crue * Math.max(...physique.courantsCellule(fluvial || cellule).map(([x, y]) => dx * x + dy * y));
        duree += nm / Math.max(physique.plancher, physique.avecMaree(physique.fluviale + long, fluvial?.maree));
        if (detail && physique.courantActif && !cellule) detail.distanceSansCelluleNm += nm;
      }
      return duree;
    }

    function projeter(q, pts) {
      let res = null;
      let cumul = 0;
      for (let i = 1; i < pts.length; i++) {
        const a = pts[i - 1], b = pts[i], ab = d(a, b);
        if (ab < EPS) continue;
        const t = Math.max(0, Math.min(1, ((q.x-a.x)*(b.x-a.x)+(q.y-a.y)*(b.y-a.y)) / ab**2));
        const pos = { x: a.x + t*(b.x-a.x), y: a.y + t*(b.y-a.y) };
        const ecart = d(q, pos);
        if (!res || ecart < res.ecart) res = { pos, i, abs: cumul + t*ab, ecart };
        cumul += ab;
      }
      return res;
    }

    function troncon(ar, a, b) {
      if (a.abs > b.abs) return troncon(ar, b, a).reverse();
      return [a.pos, ...ar.pts.slice(a.i, b.i), b.pos];
    }

    function morceau(type, pts, extra = {}) {
      return { type, pts, ...extra };
    }
    function inverse(morceaux) {
      return morceaux.slice().reverse().map(m => ({ ...m, pts: m.pts.slice().reverse() }));
    }

    class Regimes {
      constructor(donnees, fluvial) {
        this.regions = new Map(donnees.maillages.map(spec => [spec.id,
          { id: spec.id, regime: spec.regime, r: new Reseau(spec), nodes: [] }]));
        this.noeuds = new Map(fluvial.noeuds.map(n => [n.id, { ...n, region: null }]));
        this.liens = new Map();
        this.accrochesRefusees = [];
        this.rails = new Map();
        for (const a of fluvial.aretes) {
          const origine = this.noeuds.get(a.de), fin = this.noeuds.get(a.a), pts = chemin(a.points);
          const ar = { ...a, pts, borneA: { pos: pts[0], abs: 0, i: 1 },
            borneB: { pos: pts.at(-1), abs: Infinity, i: pts.length - 1 } };
          this.rails.set(ar.id, ar);
          this.ajouterLien(origine, fin, [morceau('rail', [origine, ...pts, fin], { rail: ar.id, cours: ar.courseId })]);
        }
        for (const a of donnees.raccords) {
          const n = this.noeuds.get(a.noeud), reg = this.regions.get(a.region), trace = chemin(a.points);
          const dest = this.ancrerFixe(reg, trace.at(-1));
          if (!dest) {
            this.accrochesRefusees.push({ noeud: a.noeud, region: a.region, points: a.points });
            continue;
          }
          const id = a.noeud + '>' + a.region;
          const arcs = a.genre === 'joint'
            ? [morceau('joint', trace, { id, region: reg.id, cours: reg.regime.cours, portLac: a.portLac })]
            : a.genre === 'raccord_lac'
              ? [morceau('joint', [n, p(a.dansLac[0])], { id, region: reg.id, cours: reg.regime.cours }),
                 morceau('raccord_lac', chemin(a.dansLac), { id, region: reg.id })]
              : a.avantMer
              ? [morceau('prolongement', chemin(a.avantMer), { id, cours: a.cours, noeud: n.id,
                    limiteSecPx: a.prolongementPx }),
                 morceau('raccord_mer', chemin(a.dansMer), { id, region: 'mer' })]
              : [morceau('raccord_mer', trace, { id, region: 'mer' })];
          this.ajouterLien(n, dest, arcs);
        }
        for (const reg of this.regions.values()) {
          // Même objet local avant et après ajout des attaches du réseau.
          reg.nodes = reg.r.points.map((q, i) => ({ id: reg.id + '#' + i, region: reg, local: i, ...q }));
        }
        this.groupes = new Map();
        for (const n of this.noeuds.values()) this.groupes.set(n.id, n.id);
        for (const liens of this.liens.values()) for (const e of liens) {
          this.unir(this.groupe(e.a), this.groupe(e.b));
        }
      }

      racine(id) {
        if (!this.groupes.has(id)) this.groupes.set(id, id);
        while (this.groupes.get(id) !== id) {
          this.groupes.set(id, this.groupes.get(this.groupes.get(id)));
          id = this.groupes.get(id);
        }
        return id;
      }
      unir(a, b) {
        const ra = this.racine(a), rb = this.racine(b);
        if (ra !== rb) this.groupes.set(ra, rb);
      }
      groupe(n) {
        return n.region ? n.region.id + ':' + n.region.r.groupes[n.faces[0]] : n.id;
      }

      ancrerFixe(reg, q) {
        const faces = reg.r.chercherFaces(q);
        if (!faces.length || new Set(faces.map(i => reg.r.groupes[i])).size > 1) return null;
        const local = reg.r.points.length;
        reg.r.ajouter(q, faces);
        return { ...q, id: reg.id + '#' + local, region: reg, local, faces };
      }

      ajouterLien(a, b, morceaux) {
        for (const [x, y, arcs] of [[a, b, morceaux], [b, a, inverse(morceaux)]]) {
          if (!this.liens.has(cle(x))) this.liens.set(cle(x), []);
          this.liens.get(cle(x)).push({ a: x, b: y, arcs });
        }
      }

      ancrages(q, role) {
        const zones = [...this.regions.values()].flatMap(r => {
          const faces = r.r.chercherFaces(q);
          return faces.length ? [{ ...q, region: r, faces, id: role + ':' + r.id }] : [];
        });
        const lacs = zones.filter(n => n.region.regime.type === 'lac');
        // La surface du lac a autorité, y compris au contact d’un rail d’affluent.
        if (lacs.length) return { points: lacs, trajetRail: null, maritime: true };
        const surfaces = zones.filter(n => nomSurface(n.region));
        const rail = this.procheRail(q, surfaces);
        if (!surfaces.length && !rail) return { points: zones, trajetRail: null, maritime: true };
        return { points: surfaces, trajetRail: rail, maritime: false };
      }

      procheRail(q, surfaces) {
        const cours = new Set(surfaces.map(n => n.region.regime.cours));
        let meilleur = null;
        for (const ar of this.rails.values()) {
          if (ar.pts.length < 2 || (cours.size && !cours.has(ar.courseId))) continue;
          const pr = projeter(q, ar.pts);
          if (pr && pr.ecart <= 12 && (!meilleur || pr.ecart < meilleur.pr.ecart)) meilleur = { ar, pr };
        }
        return meilleur;
      }
    }

    function arcsRailDepuis(noeud, reseau, trajet) {
      const { ar, pr } = trajet;
      return [[ar.de, ar.borneA], [ar.a, ar.borneB]].map(([id, borne]) => {
        const dest = reseau.noeuds.get(id);
        return { a: noeud, b: dest, arcs: [
          morceau('terminal_rail', [noeud, pr.pos], { rail: ar.id, cours: ar.courseId }),
          morceau('rail', [...troncon(ar, pr, borne), dest], { rail: ar.id, cours: ar.courseId }),
        ] };
      });
    }

    // Un parcours enchaîne librement fleuves, lacs et mers, dans les deux sens. Seule
    // interdiction : revenir dans un compartiment maritime (mer ou lac) déjà quitté, pour
    // qu'un fleuve ne serve jamais de raccourci entre deux points d'une même mer.
    function politique(etat, dest) {
      if (!dest.region || !bassinMer(dest.region)) return etat;
      const mer = dest.region.id;
      if (etat.enMer === mer) return etat;
      if (etat.visites.includes(mer)) return null;
      return { enMer: mer, visites: [...etat.visites, mer].sort() };
    }

    const FLUVIAUX = new Set(['surface','rail','terminal_rail','prolongement','joint']);
    const accessible = (physique, m) => !FLUVIAUX.has(m.type)
      || m.pts.every((q, i) => !i || physique.fleuveAccessible(m.cours, m.pts[i - 1], q));

    // Départ et arrivée restent-ils reliés par des cours d'eau ouverts à ce navire ? Même
    // principe que les bassins, sur les seules liaisons accessibles : évite d'explorer toute
    // la mer pour un port que la taille du navire rend inaccessible.
    function accesPossible(reseau, physique, depart, sortiesA, arrivee, sortiesB) {
      const parents = new Map();
      const racine = id => {
        while (parents.has(id)) id = parents.get(id);
        return id;
      };
      const unir = (a, b) => {
        const x = racine(a), y = racine(b);
        if (x !== y) parents.set(x, y);
      };
      // Une surface d'accès mixte peut être coupée en deux : elle est suivie nœud par nœud.
      const mixte = reg => reg && !bassinMer(reg) && physique.accesCours(reg.regime.cours).etat === 'mixte';
      const id = n => mixte(n.region) ? n.id : reseau.groupe(n);
      const passe = (reg, a, b) => physique.fleuveAccessible(reg.regime.cours, a, b);
      for (const reg of reseau.regions.values()) if (mixte(reg)) {
        for (const ids of reg.r.parFace) for (let i = 1; i < ids.length; i++) for (let j = 0; j < i; j++) {
          const a = reg.nodes[ids[i]], b = reg.nodes[ids[j]];
          if (passe(reg, a, b)) unir(a.id, b.id);
        }
      }
      for (const liens of reseau.liens.values()) for (const e of liens) {
        if (e.arcs.every(m => accessible(physique, m))) unir(id(e.a), id(e.b));
      }
      const attaches = (choix, sorties) => new Set([
        ...choix.points.flatMap(n => mixte(n.region)
          ? n.faces.flatMap(f => n.region.r.parFace[f]).map(i => n.region.nodes[i])
            .filter(q => passe(n.region, n, q)).map(q => racine(q.id))
          : bassinMer(n.region) || physique.accesCours(n.region.regime.cours).etat === 'ouvert'
            ? n.faces.map(i => racine(n.region.id + ':' + n.region.r.groupes[i])) : []),
        ...sorties.filter(e => e.arcs.every(m => accessible(physique, m))).map(e => racine(id(e.b))),
      ]);
      const deA = attaches(depart, sortiesA), deB = attaches(arrivee, sortiesB);
      return deA.has('rail-B') || [...deA].some(k => deB.has(k));
    }

    function coutMorceau(physique, m, detail) {
      let h = 0;
      const flu = FLUVIAUX.has(m.type);
      if (!accessible(physique, m)) return Infinity;
      for (let i = 1; i < m.pts.length; i++) {
        const a = m.pts[i - 1], b = m.pts[i], nm = d(a,b)*physique.nmPx;
        if (nm < EPS) continue;
        let t = flu ? tempsCourantFluvial(physique, a, b, m.cours, detail) : physique.cout(a, b, detail);
        if (!Number.isFinite(t) && ['raccord_mer','raccord_lac'].includes(m.type) && physique.autorise(a,b)) {
          t = nm / physique.moyenne;
          if (detail) detail.distanceAssisteeNm += nm;
        }
        if (!Number.isFinite(t)) return Infinity;
        h += t;
      }
      return h;
    }

    function concatener(morceaux) {
      const pts = [];
      for (const m of morceaux) {
        for (const q of m.pts) if (!pts.length || d(pts.at(-1),q) > EPS) pts.push(q);
      }
      return pts;
    }

    function optimiser(morceaux, reseau, physique) {
      const res=[];
      for (let i=0;i<morceaux.length;) {
        const m=morceaux[i];
        if (!['mer','lac','surface'].includes(m.type)) { res.push(m); i++; continue; }
        let j=i+1;
        while (j<morceaux.length && morceaux[j].type===m.type && morceaux[j].region===m.region) j++;
        const pts=concatener(morceaux.slice(i,j));
        const reg=reseau.regions.get(m.region);
        const s=[0];
        for(let k=1;k<pts.length;k++) s.push(s[k-1]+coutMorceau(physique,{...m,pts:[pts[k-1],pts[k]]}));
        const out=[pts[0]];
        for(let a=0;a<pts.length-1;) {
          let b=Math.min(pts.length-1,a+20);
          for(;b>a+1;b--) {
            const court=coutMorceau(physique,{...m,pts:[pts[a],pts[b]]});
            if(court<=s[b]-s[a]+EPS && reg.r.navigable(pts[a],pts[b])) break;
          }
          out.push(pts[b]); a=b;
        }
        res.push({...m,pts:out}); i=j;
      }
      return res;
    }

    const COULOIR = 100;               // demi-largeur explorée autour d'une route, en px
    const ECART_CANDIDATE = 60;        // px : en deçà, une seconde route est tenue pour la même
    const SURCOUT_CANDIDATE = 1.08;    // pousse la seconde recherche ailleurs
    const VISITES_CANDIDATE = 30000;   // au-delà, la seconde recherche serait trop longue
    function ecartSegment(q, a, b) {
      const x = b.x - a.x, y = b.y - a.y, l = x * x + y * y;
      const s = l ? Math.max(0, Math.min(1, ((q.x - a.x) * x + (q.y - a.y) * y) / l)) : 0;
      return Math.hypot(q.x - a.x - s * x, q.y - a.y - s * y);
    }

    // Affine un parcours dans une même eau : nouvelle recherche, limitée à un couloir autour
    // de lui, où chaque point peut être atteint tout droit depuis le point précédent. Elle
    // compare ainsi de vraies routes, pas des zigzags du maillage. Rend null sans gain.
    function affiner(pts, reg, physique, coutSegment) {
      const r = reg.r, a = pts[0], b = pts.at(-1);
      const fa = r.chercherFaces(a), fb = new Set(r.chercherFaces(b));
      if (!fa.length || !fb.size) return null;
      let borne = 0;
      for (let i = 1; i < pts.length; i++) borne += coutSegment(pts[i - 1], pts[i]);
      if (!Number.isFinite(borne)) return null;
      const depart = r.points.length, fin = depart + 1;
      const point = id => id === depart ? { ...a, faces: fa } : id === fin ? { ...b, faces: [...fb] } : r.points[id];
      const proche = new Map();
      const dansCouloir = id => {
        if (id >= depart) return true;
        if (!proche.has(id)) {
          const q = r.points[id];
          proche.set(id, pts.some((p, i) => i > 0 && ecartSegment(q, pts[i - 1], p) <= COULOIR));
        }
        return proche.get(id);
      };
      const g = new Map([[depart, 0]]), avant = new Map(), faits = new Set(), tas = new Tas();
      const versFin = new Set(r.approches(b)), depuisDepart = r.approches(a);
      tas.ajouter({ id: depart, g: 0, priorite: physique.dureeMinimale(a, b) });
      while (tas.a.length) {
        const cur = tas.retirer();
        if (cur.g !== g.get(cur.id) || faits.has(cur.id)) continue;
        if (cur.id === fin) {
          const res = [];
          for (let k = fin; k !== undefined; k = avant.get(k)) { const q = point(k); res.push({ x: q.x, y: q.y }); }
          return res.reverse();
        }
        faits.add(cur.id);
        const p = point(cur.id), am = avant.get(cur.id), pa = am === undefined ? null : point(am);
        const relier = j => {
          if (faits.has(j) || !dansCouloir(j)) return;
          const q = point(j);
          let total = Math.min(g.get(j) ?? Infinity, borne - EPS), origine;
          const essayer = (depuis, o) => {
            const base = g.get(depuis);
            if (base + physique.dureeMinimale(o, q) >= total) return;
            const h = base + coutSegment(o, q);
            if (h < total && (depuis === cur.id && j !== fin && depuis !== depart || r.navigable(o, q))) { total = h; origine = depuis; }
          };
          if (pa) essayer(am, pa);
          essayer(cur.id, p);
          if (origine === undefined) return;
          g.set(j, total); avant.set(j, origine);
          tas.ajouter({ id: j, g: total, priorite: total + physique.dureeMinimale(q, b) });
        };
        for (const f of p.faces) {
          for (const j of r.parFace[f]) relier(j);
          if (fb.has(f)) relier(fin);
        }
        if (cur.id === depart) depuisDepart.forEach(relier);
        if (versFin.has(cur.id)) relier(fin);
      }
      return null;
    }

    // Déplace, ajoute ou retire les points de passage tant que la durée baisse : ils ne sont
    // plus tenus de rester sur les points du maillage.
    function assouplir(pts, reg, coutSegment) {
      const r = reg.r, h = coutSegment;
      const res = pts.slice(), durees = res.slice(1).map((q, i) => h(res[i], q));
      const eau = q => r.chercherFaces(q).length > 0;
      const placer = (i, q) => {
        const avant = durees[i - 1] + durees[i];
        if (!eau(q)) return false;
        const x = h(res[i - 1], q); if (x >= avant) return false;
        const y = h(q, res[i + 1]); if (x + y >= avant - 1e-4) return false;
        if (!r.navigable(res[i - 1], q) || !r.navigable(q, res[i + 1])) return false;
        res[i] = q; durees[i - 1] = x; durees[i] = y; return true;
      };
      for (const pas of [32, 16, 8, 4]) for (let tour = 0; tour < 6; tour++) {
        let bouge = false;
        for (let i = res.length - 1; i > 0; i--) if (pas >= 16 && d(res[i - 1], res[i]) > 4 * pas) {
          const o = res[i - 1], q = res[i], mi = { x: (o.x + q.x) / 2, y: (o.y + q.y) / 2 }, l = d(o, q), u = -(q.y - o.y) / l, v = (q.x - o.x) / l;
          for (const s of [pas, -pas]) {
            const n = { x: mi.x + s * u, y: mi.y + s * v };
            if (!eau(n)) continue;
            const x = h(o, n); if (x >= durees[i - 1]) continue;
            const y = h(n, q); if (x + y >= durees[i - 1] - 1e-3 || !r.navigable(o, n) || !r.navigable(n, q)) continue;
            res.splice(i, 0, n); durees.splice(i - 1, 1, x, y); bouge = true; break;
          }
        }
        for (let i = res.length - 2; i > 0; i--) {
          const x = h(res[i - 1], res[i + 1]);
          if (x <= durees[i - 1] + durees[i] + EPS && r.navigable(res[i - 1], res[i + 1])) { res.splice(i, 1); durees.splice(i - 1, 2, x); bouge = true; continue; }
          for (let k = 0; k < 8; k++) {
            const q = { x: res[i].x + pas * Math.cos(k * Math.PI / 4), y: res[i].y + pas * Math.sin(k * Math.PI / 4) };
            if (placer(i, q)) { bouge = true; k--; }
          }
        }
        if (!bouge) break;
      }
      return res;
    }

    // Affine chaque traversée de mer, de lac ou de fleuve large d'une route trouvée.
    function affinerRoute(res, reseau, physique) {
      if (res.statut !== 'route') return res;
      const eaux = ['mer', 'lac', 'surface'], morceaux = [];
      for (const m of res.morceaux) {
        const n = { ...m, pts: m.pts.map(p) }, dernier = morceaux.at(-1);
        if (dernier && eaux.includes(n.type) && dernier.type === n.type && dernier.region === n.region) {
          dernier.pts = concatener([dernier, n]);
        } else morceaux.push(n);
      }
      for (const m of morceaux) {
        if (!eaux.includes(m.type)) continue;
        const reg = reseau.regions.get(m.region), h = (o, q) => coutMorceau(physique, { ...m, pts: [o, q] });
        for (let tour = 0; tour < 2; tour++) {
          const mieux = affiner(m.pts, reg, physique, h);
          if (!mieux && tour) break;
          m.pts = assouplir(mieux || m.pts, reg, h);
        }
      }
      return { ...res, ...synthetiser(morceaux, physique, res.visites) };
    }

    // La meilleure route du maillage n'est pas toujours la meilleure une fois affinée : quand
    // la recherche est courte, une seconde, écartée de la première, est affinée elle aussi.
    function meilleureRoute(reseau, physique, ...args) {
      const premiere = affinerRoute(routeIntegree(reseau, physique, ...args), reseau, physique);
      if (premiere.statut !== 'route' || premiere.visites > VISITES_CANDIDATE) return premiere;
      const trace = premiere.parcours.map(([x, y]) => ({ x, y }));
      const ailleurs = Object.create(physique);
      ailleurs.cout = (a, b, ...suite) => {
        const milieu = { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
        const deja = trace.some((q, i) => i > 0 && ecartSegment(milieu, trace[i - 1], q) < ECART_CANDIDATE);
        return physique.cout(a, b, ...suite) * (deja ? SURCOUT_CANDIDATE : 1);
      };
      const seconde = affinerRoute(routeIntegree(reseau, ailleurs, ...args), reseau, physique);
      return seconde.statut === 'route' && seconde.heures < premiere.heures ? seconde : premiere;
    }

    function synthetiser(morceaux, physique, visites) {
      const detail = { distanceAssisteeNm: 0, distanceSansCelluleNm: 0, surcoutHeures: 0 };
      let heures = 0, distanceNm = 0, distanceFluvialeNm = 0;
      for (const m of morceaux) {
        const h = coutMorceau(physique,m,detail);
        if (!Number.isFinite(h)) throw new Error('Coût final infini sur '+m.type);
        heures += h;
        const nm = m.pts.slice(1).reduce((s,q,i)=>s+d(m.pts[i],q)*physique.nmPx,0);
        distanceNm += nm;
        if (['surface','rail','terminal_rail','prolongement','joint'].includes(m.type)) distanceFluvialeNm += nm;
      }
      return { statut:'route', heures, distanceNm, distanceFluvialeNm, ...detail, visites,
        parcours: plat(concatener(morceaux)), morceaux: morceaux.map(m => ({ ...m, pts: plat(m.pts) })) };
    }

    function routeGraphe(reseau, physique, a, b, vraisPorts = true, poids = 1.65, force = {}) {
      const depart = reseau.ancrages(a, 'A'), arrivee = reseau.ancrages(b, 'B');
      for (const [region, q, role, choix] of [[force.depart,a,'A',depart],[force.arrivee,b,'B',arrivee]]) {
        if (!region) continue;
        const r=reseau.regions.get(region), faces=r.r.chercherFaces(q);
        choix.points=faces.length?[{...q,id:role+':'+region,region:r,faces}]:[];
        choix.trajetRail=null;
        choix.maritime=false;
      }
      if ((!depart.points.length && !depart.trajetRail) || (!arrivee.points.length && !arrivee.trajetRail)) {
        return { statut:'ancrage_hors_reseau', depart: depart.points.length > 0 || !!depart.trajetRail,
          arrivee: arrivee.points.length > 0 || !!arrivee.trajetRail };
      }
      if (depart.maritime && arrivee.maritime) {
        const choix = [];
        for (const x of depart.points) for (const y of arrivee.points) {
          if (x.region !== y.region) continue;
          const r = route(x.region.r, physique, a, b, vraisPorts, null, poids);
          if (r.statut === 'route') choix.push({ ...r, distanceFluvialeNm: 0,
            morceaux:[{type:x.region.regime.type,region:x.region.id,pts:r.parcours}] });
          else choix.push(r);
        }
        if (choix.length) return choix.sort((x,y)=>(x.heures??Infinity)-(y.heures??Infinity))[0];
      }

      const temporaireA = { ...a, id: 'rail-A', region:null };
      const temporaireB = { ...b, id: 'rail-B', region:null };
      const sortiesA = depart.trajetRail ? arcsRailDepuis(temporaireA,reseau,depart.trajetRail) : [];
      const sortiesB = arrivee.trajetRail ? arcsRailDepuis(temporaireB,reseau,arrivee.trajetRail) : [];
      const sortieVersB = sortiesB.map(e => ({ a:e.b, b:e.a, arcs:inverse(e.arcs) }));
      if (depart.trajetRail && depart.trajetRail.ar === arrivee.trajetRail?.ar) {
        const A = depart.trajetRail, B = arrivee.trajetRail, tag = { rail:A.ar.id,cours:A.ar.courseId };
        sortiesA.push({ a:temporaireA,b:temporaireB, arcs:[
          morceau('terminal_rail',[a,A.pr.pos],tag),
          morceau('rail',troncon(A.ar,A.pr,B.pr),tag),
          morceau('terminal_rail',[B.pr.pos,b],tag)] });
      }

      const roots = (c, l) => new Set([...c.points,...l.map(e=>e.b)].filter(n=>n.region || reseau.noeuds.has(n.id))
        .flatMap(n => n.region ? n.faces.map(i=>reseau.racine(n.region.id+':'+n.region.r.groupes[i]))
                              : [reseau.racine(n.id)]));
      const ca = roots(depart, sortiesA), cb = roots(arrivee, sortiesB);
      if (![...ca].some(k=>cb.has(k))) return { statut:'bassins_distincts' };
      if (!accesPossible(reseau, physique, depart, sortiesA, arrivee, sortiesB)) return { statut:'acces_interdit' };

      const finaux = new Set(arrivee.points.map(cle));
      if (sortiesB.length) finaux.add(temporaireB.id);
      const origineMer = new Map(), versPort = new Map();
      {
        for (const n of depart.points) if (bassinMer(n.region)) {
          origineMer.set(n.id, n.region.r.approches(n).map(i => n.region.nodes[i]));
        }
        for (const n of arrivee.points) if (bassinMer(n.region)) {
          for (const i of n.region.r.approches(n)) {
            const k = n.region.nodes[i].id;
            if (!versPort.has(k)) versPort.set(k, []);
            versPort.get(k).push(n);
          }
        }
      }
      const ouverts = new Tas(), scores = new Map(), parents = new Map(), coutsFixes = new Map();
      const estimation = n => poids*physique.dureeMinimale(n,b);
      const key = (n,e)=>[n.id,e.visites.join('+')||'-',e.enMer||'-'].join('|');
      const mise = (n,e,g,parent,arcs) => {
        const k=key(n,e);
        if (g >= (scores.get(k)??Infinity)-EPS) return;
        scores.set(k,g);
        parents.set(k,{ parent, arcs });
        ouverts.ajouter({ n,e,g,k,priorite:g+estimation(n) });
      };
      for (const n of [...depart.points,...(sortiesA.length?[temporaireA]:[])]) {
        const maritime = n.region && bassinMer(n.region);
        mise(n,{ enMer: maritime?n.region.id:null, visites: maritime?[n.region.id]:[] },0,null,[]);
      }
      let visites=0;
      while (ouverts.a.length && visites++<MAX_VISITES) {
        const cur=ouverts.retirer();
        if (scores.get(cur.k)!==cur.g) continue;
        const { n } = cur;
        if (finaux.has(cle(n))) {
          const pile=[];
          for(let k=cur.k;k;k=parents.get(k).parent) pile.push(parents.get(k).arcs);
          const initial = pile.reverse().flat();
          return { ...synthetiser(optimiser(initial,reseau,physique),physique,visites),
            heuresAvantSimplification: initial.reduce((s,m)=>s+coutMorceau(physique,m),0) };
        }
        const examiner = (dest,arcs,prix=null) => {
          if (force.interdireMer && dest.region?.id==='mer') return;
          let etat=politique(cur.e,dest);
          if (!etat) return;
          if (!dest.region || !bassinMer(dest.region)) etat={ ...etat,enMer:null };
          const cout=prix??arcs.reduce((s,m)=>s+coutMorceau(physique,m),0);
          if (Number.isFinite(cout)) mise(dest,etat,cur.g+cout,cur.k,arcs);
        };
        for (const e of reseau.liens.get(cle(n))||[]) {
          if (!coutsFixes.has(e)) coutsFixes.set(e,e.arcs.reduce((s,m)=>s+coutMorceau(physique,m),0));
          examiner(e.b,e.arcs,coutsFixes.get(e));
        }
        if (n===temporaireA) for(const e of sortiesA) examiner(e.b,e.arcs);
        for(const e of sortieVersB) if(e.a===n) examiner(e.b,e.arcs);
        if (!n.region) continue;
        const reg=n.region, flu=nomSurface(reg);
        const genre=flu?'surface':reg.regime.type;
        const tag={ region:reg.id, ...(flu?{cours:reg.regime.cours}:{}) };
        const fixer = (dest,f) => {
          if (dest===n || d(n,dest)<EPS && dest.id===n.id) return;
          const m=morceau(genre,[n,dest],tag);
          let cout=coutMorceau(physique,m);
          if (!flu && !Number.isFinite(cout) && vraisPorts && (n.id.startsWith('A:') || finaux.has(dest.id))
            && d(n,dest)<=96 && physique.autorise(n,dest)) {
            m.type='raccord_mer'; cout=coutMorceau(physique,m);
          }
          examiner(dest,[m],cout);
        };
        for(const f of n.faces) {
          for(const i of reg.r.parFace[f]) fixer(reg.nodes[i],f);
          for(const fin of arrivee.points) if(fin.region===reg && fin.faces.includes(f)) fixer(fin,f);
        }
        for(const prochain of origineMer.get(n.id)||[]) fixer(prochain,null);
        for(const fin of versPort.get(n.id)||[]) fixer(fin,null);
      }
      return { statut:visites>=MAX_VISITES?'limite_recherche':'aucun_chemin_avec_physique',visites };
    }

    function routeIntegree(reseau, physique, a, b, vraisPorts=true, poids=1.65) {
      let best=routeGraphe(reseau,physique,a,b,vraisPorts,poids);
      if (!vraisPorts || !reseau.interfacesApproche?.length || ['bassins_distincts','ancrage_hors_reseau','acces_interdit'].includes(best.statut)) return best;
      const mer=reseau.regions.get('mer').r;
      const aMer=reseau.ancrages(a,'A').points.some(n=>n.region.id==='mer');
      const bMer=reseau.ancrages(b,'B').points.some(n=>n.region.id==='mer');
      if(aMer===bMer) return best;
      const candidats=reseau.interfacesApproche.map(i=>({...i,q:p(i.xy)}))
        .map(i=>({...i,detour:d(a,i.q)+d(i.q,b)})).filter(i=>i.detour<=1.65*d(a,b)+30)
        .sort((i,j)=>i.detour-j.detour);
      const choisis=new Set([...candidats.slice(0,3),...candidats.filter(i=>i.repereControle)]);
      let visites=best.visites||0, limite=best.statut==='limite_recherche'||!!best.limiteAtteinte;
      for(const i of choisis) {
        if(physique.dureeMinimale(a,i.q)+physique.dureeMinimale(i.q,b)>=(best.heures??Infinity)) continue;
        // L’approche est calculée par le même routeur que pour une destination
        // maritime. La sous-route commence du côté fluvial du point commun.
        const m=route(mer,physique,aMer?a:i.q,aMer?i.q:b,physique.ventActif,null,poids);
        visites+=m.visites||0; limite ||= m.statut==='limite_recherche'||!!m.limiteAtteinte;
        if(m.statut!=='route') continue;
        const f=aMer?routeGraphe(reseau,physique,i.q,b,true,poids,{depart:i.region,interdireMer:true})
          :routeGraphe(reseau,physique,a,i.q,true,poids,{arrivee:i.region,interdireMer:true});
        visites+=f.visites||0; limite ||= f.statut==='limite_recherche'||!!f.limiteAtteinte;
        if(f.statut!=='route'||f.heures+m.heures>=(best.heures??Infinity)) continue;
        const xm=[{type:'mer',region:'mer',pts:m.parcours}], [x,y]=aMer?[m,f]:[f,m];
        best={ statut:'route',heures:f.heures+m.heures,distanceNm:f.distanceNm+m.distanceNm,
          heuresAvantSimplification:f.heuresAvantSimplification+m.heuresAvantSimplification,
          distanceFluvialeNm:f.distanceFluvialeNm,distanceAssisteeNm:f.distanceAssisteeNm+m.distanceAssisteeNm,
          distanceSansCelluleNm:f.distanceSansCelluleNm+m.distanceSansCelluleNm,
          parcours:[...x.parcours,...y.parcours.slice(1)],morceaux:aMer?[...xm,...f.morceaux]:[...f.morceaux,...xm],
          interfaceApproche:{noeud:i.noeud,region:i.region,xy:i.xy} };
      }
      return {...best,visites,limiteAtteinte:limite};
    }

    // Passes : chenaux pilotés vers un port situé dans un haut-fond interdit au navire
    // (passes = [{ id, port: {x, y}, pts: [{x, y}, ...] }], du port vers le large). Seuls les
    // navires interdits sur ce haut-fond les empruntent, et seulement pour quitter ou
    // rejoindre ce port : port → passe → large, ou l'inverse. Vitesse de la mer, vent compris.
    function routeAvecPasses(reseau, physique, a, b, passes = [], vraisPorts = true, poids = 1.65) {
      const passeDe = q => (physique.enHautFondInterdit(q) && passes.find(s => d(q, s.port) < 1)) || null;
      const pa = passeDe(a), pb = passeDe(b);
      if ((!pa && !pb) || pa === pb) return meilleureRoute(reseau, physique, a, b, vraisPorts, poids);
      const passe = (s, sortie) => {
        const pts = [s.port, ...s.pts];
        return morceau('passe', sortie ? pts : pts.reverse(), { passe: s.id });
      };
      const debut = pa && passe(pa, true), fin = pb && passe(pb, false);
      const x = debut ? debut.pts.at(-1) : a, y = fin ? fin.pts[0] : b;
      const milieu = d(x, y) < EPS
        ? { statut: 'route', heures: 0, distanceNm: 0, distanceFluvialeNm: 0, distanceAssisteeNm: 0,
          distanceSansCelluleNm: 0, surcoutHeures: 0, heuresAvantSimplification: 0, morceaux: [], visites: 0 }
        : meilleureRoute(reseau, physique, x, y, vraisPorts, poids);
      if (milieu.statut !== 'route') return milieu;
      const detail = { distanceSansCelluleNm: milieu.distanceSansCelluleNm || 0, surcoutHeures: milieu.surcoutHeures };
      let heures = 0, distanceNm = 0;
      for (const m of [debut, fin].filter(Boolean)) {
        for (let i = 1; i < m.pts.length; i++) {
          heures += physique.cout(m.pts[i - 1], m.pts[i], detail, true);
          distanceNm += d(m.pts[i - 1], m.pts[i]) * physique.nmPx;
        }
      }
      if (!Number.isFinite(heures)) return { statut: 'aucun_chemin_avec_physique', visites: milieu.visites };
      const morceaux = [...(debut ? [{ ...debut, pts: plat(debut.pts) }] : []), ...milieu.morceaux,
        ...(fin ? [{ ...fin, pts: plat(fin.pts) }] : [])];
      const parcours = [];
      for (const m of morceaux) for (const q of m.pts) {
        if (!parcours.length || Math.hypot(parcours.at(-1)[0] - q[0], parcours.at(-1)[1] - q[1]) > EPS) parcours.push(q);
      }
      return { ...milieu, heures: milieu.heures + heures, distanceNm: milieu.distanceNm + distanceNm,
        heuresAvantSimplification: milieu.heuresAvantSimplification + heures,
        distanceSansCelluleNm: detail.distanceSansCelluleNm, surcoutHeures: detail.surcoutHeures, parcours, morceaux,
        passes: [pa, pb].filter(Boolean).map(s => s.id) };
    }
    return { Regimes, routeIntegree, routeGraphe, routeAvecPasses };
  })();

  // Bassins auxquels un point peut se rattacher (mêmes ancrages que la recherche).
  function bassinsDuPoint(reseau, point) {
    const a = reseau.ancrages(point, 'sonde');
    const g = new Set(a.points.flatMap(n => n.faces.map(f => reseau.racine(n.region.id + ':' + n.region.r.groupes[f]))));
    if (a.trajetRail) {
      for (const n of [a.trajetRail.ar.de, a.trajetRail.ar.a]) g.add(reseau.racine(n));
    }
    return g;
  }

  const api = {
    Physique: modulePhysique.Physique,
    Reseau: moduleRouteur.Reseau,
    route: moduleRouteur.route,
    Regimes: moduleIntegre.Regimes,
    routeIntegree: moduleIntegre.routeIntegree,
    routeGraphe: moduleIntegre.routeGraphe,
    routeAvecPasses: moduleIntegre.routeAvecPasses,
    bassinsDuPoint,
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  racine.PiloteMaillage = api;
})(typeof window !== 'undefined' ? window : globalThis);
