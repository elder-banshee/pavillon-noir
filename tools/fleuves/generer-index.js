// Index des cours d'eau : écrit Journal/Index_Fleuves.md, annexe du guide de navigation.
// Sources : registre des cours (js/ocean-hex-grid.js), tracés du SVG de référence
// fluviale (origine, fin, objets) et noms-modernes.json (noms, à corriger là).
// Usage : node tools/fleuves/generer-index.js
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');
const CFG = require('../fluvial-rails/config');
const G = require('../fluvial-rails/geometrie');

const SORTIE = path.join(CFG.RACINE, 'Journal', 'Index_Fleuves.md');
const NOMS = JSON.parse(fs.readFileSync(path.join(__dirname, 'noms-modernes.json'), 'utf8'));
const ctx = vm.createContext({});
vm.runInContext(`${fs.readFileSync(path.join(CFG.RACINE, 'js', 'ocean-hex-grid.js'), 'utf8')}\nthis.grille = OCEAN_HEX_GRID;`, ctx);
const { fluvialCourses: COURS, fluvialConnections: LIAISONS } = ctx.grille;

// ── Tracés du SVG ──
const objets = {};
for (const { balise, attrs } of G.elementsFluviaux(fs.readFileSync(CFG.SVG_PRINCIPAL, 'utf8'))) {
  const surface = /--surface/.test(attrs.id);
  const points = balise === 'path' ? G.aplatirChemin(attrs.d) : [G.pointsPolygone(attrs.points)];
  (objets[attrs['data-course-id']] ||= []).push({ id: attrs.id, surface, points });
}

const familles = new Set(Object.values(COURS).map(c => c.watercourseId));
const ecarts = [
  ...Object.keys(COURS).filter(id => !objets[id]).map(id => `absent du SVG : ${id}`),
  ...Object.keys(objets).filter(id => !COURS[id]).map(id => `absent du registre : ${id}`),
  ...[...familles].filter(id => !NOMS[id]).map(id => `absent de noms-modernes.json : ${id}`),
  ...Object.keys(NOMS).filter(id => !familles.has(id) && !COURS[id]).map(id => `inconnu dans noms-modernes.json : ${id}`),
];
if (ecarts.length) throw new Error(`Index non écrit.\n${ecarts.join('\n')}`);

// Un cours coupé par un lac a un axe « amont » et un axe « aval ».
function axe(id, bout) {
  const axes = objets[id].filter(o => !o.surface);
  return axes.find(o => o.id.includes(`--axe-${bout}`)) || axes[0];
}
const xy = p => `${Math.round(p[0])}, ${Math.round(p[1])}`;
const nom = id => COURS[id].riverId;
const liens = (id, bout) => [...new Set((COURS[id].svgConnections || [])
  .filter(l => l.extremite === bout && l.targetCourseId !== id).map(l => l.targetCourseId))];

function origine(id) {
  const a = axe(id, 'amont');
  if (!a) {
    const pts = objets[id].flatMap(o => o.points.flat());
    const milieu = k => (Math.min(...pts.map(p => p[k])) + Math.max(...pts.map(p => p[k]))) / 2;
    return `plan d'eau, centre ${xy([milieu(0), milieu(1)])}`;
  }
  const depuis = liens(id, 'start').map(nom).filter(n => n !== nom(id));
  return xy(a.points[0][0]) + (depuis.length ? ` (sort de : ${depuis.join(', ')})` : '');
}
function fin(id) {
  const a = axe(id, 'aval');
  return a ? xy(a.points.at(-1).at(-1)) : '—';
}
function destination(id) {
  const type = COURS[id].terminalPolicy.type;
  if (type === 'sea') return 'mer';
  if (type === 'unresolved') return 'hors de la carte';
  const cibles = liens(id, 'end').length ? liens(id, 'end') : [...new Set(LIAISONS.filter(l => l.fromCourseId === id).map(l => l.toCourseId))];
  return cibles.map(c => `${nom(c)} (\`${c}\`)`).join(', ') || '—';
}
function objetsDe(id) {
  const s = objets[id].filter(o => o.surface).length; const a = objets[id].length - s;
  return [a && `${a} axe${a > 1 ? 's' : ''}`, s && `${s} surface${s > 1 ? 's' : ''}`].filter(Boolean).join(' + ');
}
const MARQUE = { valide: ' ✓', fort: '', moyen: ' (?)', faible: ' (??)', convention: '' };
function moderne(f) {
  if (!('moderne' in f)) return '—';
  if (f.confiance === 'convention') return 'pas un fleuve réel';
  if (!f.moderne) return 'non identifié';
  return f.moderne.replace(/^=/, 'idem') + MARQUE[f.confiance];
}
const surCarte = f => (!('jaillot' in f) ? '—' : f.jaillot || 'sans nom');

const ids = Object.keys(COURS).sort((a, b) => COURS[a].watercourseId.localeCompare(COURS[b].watercourseId)
  || (a === COURS[a].watercourseId ? -1 : b === COURS[b].watercourseId ? 1 : a.localeCompare(b)));
const lignes = ids.map((id) => {
  // Un bras peut avoir sa propre entrée (balsas-b), sinon il prend celle de son fleuve.
  const f = NOMS[id] || NOMS[COURS[id].watercourseId];
  return `| \`${id}\` | ${nom(id)} | ${surCarte(f)} | ${moderne(f)} | ${origine(id)} | ${fin(id)} | ${destination(id)} | ${objetsDe(id)} |`;
});
const notes = Object.keys(NOMS).sort().filter(k => NOMS[k].note).map(k => `- **${COURS[k].riverId}** (\`${k}\`) : ${NOMS[k].note}`);
const nbObjets = ids.reduce((n, id) => n + objets[id].length, 0);

fs.writeFileSync(SORTIE, `# Index des cours d'eau de la carte

*Annexe du [Guide du Pilote Automatique](Guide_Utilisateur_Navigation.md), § 1.5. Généré par
\`tools/fleuves/generer-index.js\` : ne pas corriger ici. Les noms modernes se corrigent dans
\`tools/fleuves/noms-modernes.json\`, les tracés dans le SVG de référence.*

**${familles.size} fleuves, ${ids.length} cours ou bras, ${nbObjets} objets dessinés.** Les bras suivent leur cours principal.

## Lire le tableau

- **Identifiant** : le \`courseId\`, commun au SVG, à la grille et au Pilote.
- **Nom courant** : celui qu'emploie le projet.
- **Sur Jaillot** : l'étiquette relevée sur la carte de 1708. « Sans nom » : le cours y est dessiné sans
  étiquette. « — » : non relevé, le cours ayant été ajouté ou séparé d'un autre après l'inventaire.
- **Nom moderne** : « idem » quand c'est le nom courant, aux accents près. **(?)** : identification
  plausible ; **(??)** : simple piste ; sans marque : quasi certaine d'après les recherches de juillet
  2026 ; **✓** : retenue par Ronan en décembre 2026, elle prime sur juillet. « — » : pas encore recherché.
  Il vaut pour le fleuve entier, sauf pour les bras identifiés à part (\`balsas-b\`).
- **Origine** et **Fin** : coordonnées x, y en pixels de la carte (8500 × 5320), dans le sens du
  courant. L'origine est le début du tracé, pas forcément la source réelle ; la fin est l'embouchure ou
  la confluence.
- **Objets** : tracés du SVG, axes (lignes) et surfaces (lacs, baies, estuaires).

## Tableau

| Identifiant | Nom courant | Sur Jaillot | Nom moderne | Origine | Fin | Se jette dans | Objets |
|---|---|---|---|---|---|---|---|
${lignes.join('\n')}

## Notes sur les noms

${notes.join('\n')}
`);
console.log(`${familles.size} fleuves, ${ids.length} cours, ${nbObjets} objets → ${path.relative(CFG.RACINE, SORTIE)}`);
