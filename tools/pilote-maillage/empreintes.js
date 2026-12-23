// Empreintes des seules données dont dépend le maillage du pilote :
// - le masque ZONES_OCEAN_BOUNDS (son contenu, pas le reste de js/zones-data.js) ;
// - les rails et surfaces fluviales (js/fleuves-rails.js).
// Une retouche de territoire, de haut-fond ou de commentaire ne périme pas le maillage.
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');
const { createHash } = require('crypto');

const RACINE = path.resolve(__dirname, '..', '..');
const sha = contenu => createHash('sha256').update(contenu).digest('hex');

function empreintesMaillage() {
  const code = fs.readFileSync(path.join(RACINE, 'js', 'zones-data.js'), 'utf8');
  const masque = vm.runInNewContext(`${code}\n;ZONES_OCEAN_BOUNDS`, {});
  return {
    ZONES_OCEAN_BOUNDS: sha(JSON.stringify(Object.entries(masque).map(([id, b]) => [id, b.zone]))),
    'js/fleuves-rails.js': sha(fs.readFileSync(path.join(RACINE, 'js', 'fleuves-rails.js'))),
  };
}

module.exports = { empreintesMaillage };
