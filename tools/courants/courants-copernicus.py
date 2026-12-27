"""Courants marins de la grille OCEAN, tirés de la climatologie Copernicus (GLORYS12, 1/12 de
degré, moyenne des 12 mois), projetés sur la carte de Jaillot sans retouche de vitesse.

Chaque point Copernicus est placé sur la carte par tools/calage/calage_jaillot.py, et son
vecteur tourné selon l'orientation locale de la carte. Une cellule reçoit la moyenne des points
proches (gaussienne), du même côté de l'isthme de Panama. Une eau de Jaillot qui n'existe pas
en vrai reçoit les points de mer les plus proches.

Restent inchangés : fleuves, lacs, embouchures calmes, cellules hors de la couverture Copernicus
(à l'ouest du 100e méridien) et cellules de GARDER.

Écrit tools/courants/courants-copernicus.json, { cellule: [xKnot, yKnot] }, à appliquer avec
    node tools/courants/appliquer-courants.js --ecrire
Usage : python tools/courants/courants-copernicus.py [fichier.nc]
"""
import json
import sys
from pathlib import Path

import netCDF4
import numpy as np
from scipy import ndimage
from scipy.spatial import cKDTree

RACINE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE / 'tools' / 'calage'))
from calage_jaillot import ajuster, lire_js, points_de_calage  # noqa: E402

SOURCES = RACINE.parent / 'Accessoires site pavillon noir' / 'Outils generation' / 'Sources'
NC = Path(sys.argv[1]) if len(sys.argv) > 1 else next(SOURCES.glob('cmems_mod_glo_phy_my_*climatology*.nc'))
LISSAGE = 0.5          # spline proche des repères : le trait de côte réel suit celui de Jaillot
SIGMA_PX = 18.0        # portée de la moyenne : une cellule fait 50 px de large
RAYON_PX = 40.0
RAYON_SECOURS_PX = 130.0  # eau de Jaillot qui est une terre en vrai
COUVERTURE_PX = 45.0   # au-delà du dernier point Copernicus, terre comprise : hors couverture
MS_EN_NOEUDS = 3600 / 1852

# Golfe du Venezuela et goulet de Maracaibo : déjà tirés de Copernicus le 26/12/2026, avec un
# calage et un tri des rives plus fins (REPRISE_95, § 14).
GARDER = set('''88_116 88_117 88_118 89_115 89_116 89_117 89_118 90_116 90_117 90_118 90_119 91_116
91_117 91_118 91_119 92_117 92_118 92_119 92_120 92_121 92_122 90_121 91_120 93_119 93_120'''.split())

_, geo, px = points_de_calage()
carte = ajuster(geo, px, LISSAGE)

nc = netCDF4.Dataset(NC)
lat, lon = np.array(nc['latitude'][:], float), np.array(nc['longitude'][:], float)
u, v = (np.ma.filled(nc[k][:].astype(float), np.nan)[:, 0].mean(axis=0) * MS_EN_NOEUDS for k in ('uo', 'vo'))
mer = ~np.isnan(u)

# Bassins : le Pacifique et l'Atlantique ne se touchent pas dans la fenêtre.
bassins, _ = ndimage.label(mer)


def bassin(la, lo):
    return bassins[abs(lat - la).argmin(), abs(lon - lo).argmin()]


ATLANTIQUE, PACIFIQUE = bassin(15, -75), bassin(6, -85)
assert ATLANTIQUE and PACIFIQUE and ATLANTIQUE != PACIFIQUE

LAT, LON = np.meshgrid(lat, lon, indexing='ij')


def projeter(dlon=0.0, dlat=0.0):
    return carte(np.c_[LON.ravel() + dlon, LAT.ravel() + dlat]).reshape(*LAT.shape, 2)


P = projeter()
est = (projeter(dlon=0.05) - P) / np.cos(np.radians(LAT))[..., None]
nord = projeter(dlat=0.05) - P
# Direction sur la carte, vitesse réelle : seule l'orientation de la carte compte, pas son étirement.
w = est * np.nan_to_num(u)[..., None] + nord * np.nan_to_num(v)[..., None]
w *= (np.hypot(np.nan_to_num(u), np.nan_to_num(v)) / np.maximum(np.hypot(w[..., 0], w[..., 1]), 1e-12))[..., None]

tous = cKDTree(P.reshape(-1, 2))
arbres = {}
for nom, b in (('atlantique', ATLANTIQUE), ('pacifique', PACIFIQUE)):
    m = bassins == b
    arbres[nom] = (cKDTree(P[m]), P[m], w[m])

cellules = lire_js('ocean-hex-grid.js', "Object.fromEntries(Object.entries(OCEAN_HEX_GRID.cells).map(([k,c])=>"
                   "[k,[c.x,c.y,(c.naturesNav||[c.natureNav]).join('+'),c.domain,c.xKnot||0,c.yKnot||0,!!c.calme]]))")
sortie = {}
bilan = {'fleuve, lac ou embouchure calme': 0, 'gardée': 0, 'hors couverture': 0, 'sans mer proche': 0, 'secours': 0, 'normale': 0}
for cle, (x, y, natures, domaine, _, _, calme) in cellules.items():
    if natures == 'fluviale' or domaine == 'fluvial' or ('fluviale' in natures and calme):
        bilan['fleuve, lac ou embouchure calme'] += 1
        continue
    if cle in GARDER:
        bilan['gardée'] += 1
        continue
    if tous.query([x, y])[0] > COUVERTURE_PX:
        bilan['hors couverture'] += 1
        continue
    arbre, pts, vec = arbres['pacifique' if domaine == 'pacific' else 'atlantique']
    ids, genre = arbre.query_ball_point([x, y], RAYON_PX), 'normale'
    if len(ids) < 3:
        d0 = arbre.query([x, y])[0]
        if d0 > RAYON_SECOURS_PX:
            bilan['sans mer proche'] += 1
            continue
        ids, genre = arbre.query_ball_point([x, y], d0 + SIGMA_PX), 'secours'
    d2 = ((pts[ids] - [x, y]) ** 2).sum(axis=1)
    p = np.exp(-(d2 - d2.min()) / (2 * SIGMA_PX ** 2))
    sortie[cle] = [round(float(c), 3) for c in (vec[ids] * p[:, None]).sum(axis=0) / p.sum()]
    bilan[genre] += 1

(Path(__file__).parent / 'courants-copernicus.json').write_text(json.dumps(sortie, separators=(',', ':')) + '\n', encoding='utf-8', newline='\n')
print(f'{len(sortie)} cellules calculées :', ', '.join(f'{k} {n}' for k, n in bilan.items()))

avant = np.array([cellules[k][4:6] for k in sortie], float)
apres = np.array(list(sortie.values()))
noms = np.array([cellules[k][3] or '-' for k in sortie])
va, vb = np.hypot(*avant.T), np.hypot(*apres.T)
ang = np.degrees(np.arccos(np.clip((avant * apres).sum(axis=1) / np.maximum(va * vb, 1e-9), -1, 1)))
print('Domaine, cellules ; vitesse moyenne / maximale avant puis après ; écart de sens (courants de plus de 0,15 nœud)')
for d in sorted(set(noms)) + ['tout']:
    m = noms == d if d != 'tout' else np.ones(len(noms), bool)
    f = m & (va > .15) & (vb > .15)
    if not f.any():
        continue
    print(f'  {d:12} {m.sum():6} ; {va[m].mean():.2f} / {va[m].max():.2f} puis {vb[m].mean():.2f} / {vb[m].max():.2f} ; '
          f'médiane {np.median(ang[f]):.0f}°, opposés {100 * (ang[f] > 120).mean():.0f} %')
