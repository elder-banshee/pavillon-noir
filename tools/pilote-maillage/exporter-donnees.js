// Exporte les données du moteur à maillage vers js/pilote-maillage-data.js.
// Sources : réseau intégré et interfaces d'approche produits par la chaîne de
// génération (tools/pilote-maillage/generation/sortie : reseau-integre.json.gz,
// interfaces-approche.json).
// Contrôle : le masque (js/zones-data.js) et les rails (js/fleuves-rails.js) du dépôt
// doivent être ceux qui ont servi à générer le maillage (empreintes du réseau).
//   node tools/pilote-maillage/exporter-donnees.js            (export)
//   node tools/pilote-maillage/exporter-donnees.js --verifier (contrôle seul)
'use strict';
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');
const { createHash } = require('crypto');

const RACINE = path.resolve(__dirname, '..', '..');
const SORTIE = path.join(RACINE, 'js', 'pilote-maillage-data.js');
const GENERATION = path.join(__dirname, 'generation', 'sortie');
const sha = buf => createHash('sha256').update(buf).digest('hex');
const shaFichier = f => sha(fs.readFileSync(f));
// Fichiers du dépôt dont dépend la géométrie (clés des empreintes du réseau).
const DEPENDANCES = ['js/zones-data.js', 'js/fleuves-rails.js'];

function verifierDepot(manifeste) {
  const ecarts = [];
  for (const rel of DEPENDANCES) {
    const attendu = manifeste.sources[rel];
    const actuel = shaFichier(path.join(RACINE, rel));
    if (attendu !== actuel) ecarts.push(`${rel} : ${actuel.slice(0, 12)} (maillage généré avec ${String(attendu).slice(0, 12)})`);
  }
  return ecarts;
}

if (process.argv.includes('--verifier')) {
  const code = fs.readFileSync(SORTIE, 'utf8');
  const manifeste = JSON.parse(code.match(/\/\/ MANIFESTE (\{.*\})/)[1]);
  const ecarts = verifierDepot(manifeste);
  console.log(ecarts.length
    ? 'MAILLAGE PERIME :\n  ' + ecarts.join('\n  ') + '\n  -> node tools/pilote-maillage/generer-tout.js'
    : 'Maillage a jour : masque et rails identiques a ceux de la generation.');
  process.exit(ecarts.length ? 1 : 0);
}

const brut = fs.readFileSync(path.join(GENERATION, 'reseau-integre.json.gz'));
const reseau = JSON.parse(zlib.gunzipSync(brut));
const interfacesBrut = fs.readFileSync(path.join(GENERATION, 'interfaces-approche.json'));
const interfaces = JSON.parse(interfacesBrut);
const ecarts = verifierDepot(reseau);
if (ecarts.length) {
  console.error('Le maillage ne correspond pas aux fichiers du depot :\n  ' + ecarts.join('\n  '));
  process.exit(1);
}
if (reseau.raccordsManquants?.length) {
  console.warn(`Attention : ${reseau.raccordsManquants.length} raccord(s) manquant(s) :`, JSON.stringify(reseau.raccordsManquants));
}
const manifeste = {
  genereLe: new Date().toISOString(),
  reseauIntegreSha256: sha(brut),
  interfacesApprocheSha256: sha(interfacesBrut),
  sources: reseau.sources,
};
const donnees = { version: reseau.version, manifeste, maillages: reseau.maillages, raccords: reseau.raccords, interfacesApproche: interfaces };
const entete = '// pilote-maillage-data.js - DERIVE, ne pas editer a la main.\n'
  + '// Maillage triangulaire du domaine navigable (mer, lacs maritimes, surfaces fluviales)\n'
  + '// et raccords du reseau fluvial, pour le moteur js/pilote-maillage.js.\n'
  + '// Genere par tools/pilote-maillage/generer-tout.js (chaine tools/pilote-maillage/generation).\n'
  + `// MANIFESTE ${JSON.stringify(manifeste)}\n`;
fs.writeFileSync(SORTIE, `${entete}const PILOTE_MAILLAGE = ${JSON.stringify(donnees)};\n`);
const taille = fs.statSync(SORTIE).size;
console.log(`Ecrit js/pilote-maillage-data.js : ${(taille / 1024).toFixed(0)} Ko (gzip ~${(zlib.gzipSync(fs.readFileSync(SORTIE)).length / 1024).toFixed(0)} Ko)`);
console.log(`${reseau.maillages.length} maillages, ${reseau.raccords.length} raccords, ${interfaces.length} interfaces d'approche`);
