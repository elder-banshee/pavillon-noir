#!/usr/bin/env python3
"""Réduit les seuils bathymétriques Jaillot à quelques bancs simples à dessiner.

Entrée : gebco-2026-jaillot-classes.u8 (process_gebco_global.py). Les cellules sont projetées
une à une sur Jaillot : projeter des contours, comme bathymetrie-08, en perd de grands quand
un seul de leurs sommets sort du maillage (Keys de Floride).
Une seule couche : les fonds de 6 m ou moins, qui arrêtent un navire calant 5 m. Les fonds de
3,6 m ou moins s'y superposent presque partout ; --deux-couches les ajoute pour contrôle.
Tout se règle en pixels de la carte (1 px = 0,31 mille nautique) :
  1. fermeture : les amas voisins fusionnent ;
  2. ouverture : franges côtières et filaments disparaissent ;
  3. petites taches et petits trous supprimés ;
  4. contours réduits à quelques points ; formes surtout posées sur la terre supprimées.
Les bancs déjà dessinés à la main (--garder) sont exclus et repris en calque de référence.

Usage : python tools/bathymetrie/simplifier_bancs.py
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path

import contourpy
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
from shapely.geometry import Polygon

from audit_warp_copernicus import DEFAULT_SOURCE, DEFAULT_TARGET
from generate_bathymetry_threshold_maps import build_warp, downsample_classes, ocean_connected_mask, warp_point

TOOL_DIR = Path(__file__).resolve().parent
REPO = TOOL_DIR.parents[1]
LARGEUR, HAUTEUR = 8500, 5320
ECHELLE = 2  # travail à demi-résolution
# (rang du seuil dans safeDepthThresholdsM, tirant d'eau maximal du jeu, nom, couleur)
COUCHES = [
    (3, 3.5, 'Bancs (fonds de 6 m ou moins)', '#d1495b'),
    (2, 2.5, 'Controle : fonds de 3,6 m ou moins', '#f2c14e'),
]


def arguments():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--fermeture', type=float, default=10, help='px')
    p.add_argument('--ouverture', type=float, default=8, help='px')
    p.add_argument('--surface-min', type=float, default=3500, help='px²')
    p.add_argument('--trou-min', type=float, default=2500, help='px²')
    p.add_argument('--simplification', type=float, default=6, help='px')
    p.add_argument('--mer-min', type=float, default=0.4, help='part minimale en mer')
    p.add_argument('--deux-couches', action='store_true')
    p.add_argument('--garder', nargs='*', default=['banc-des-bahamas', 'banc-de-caicos'])
    return p.parse_args()


def disque_ferme(masque, rayon):
    plein = np.pad(masque, int(rayon) + 2)
    dilate = ndimage.distance_transform_edt(~plein) <= rayon
    ferme = ndimage.distance_transform_edt(dilate) > rayon
    m = int(rayon) + 2
    return ferme[m:-m, m:-m]


def disque_ouvert(masque, rayon):
    coeur = ndimage.distance_transform_edt(masque) > rayon
    return ndimage.distance_transform_edt(~coeur) <= rayon


def projeter(config, rangs):
    """Masques Jaillot des fonds plus faibles que chaque seuil, eaux intérieures exclues."""
    acq = config['acquisition']
    classes = np.memmap(Path(config['generatedDirectory']) / 'gebco-2026-jaillot-classes.u8', dtype=np.uint8,
                        mode='r', shape=(acq['expectedHeight'], acq['expectedWidth']))
    mer, masques = downsample_classes(classes, config['safeDepthThresholdsM'], ECHELLE)
    ocean, _ = ocean_connected_mask(mer)
    chemins = argparse.Namespace(source_svg=DEFAULT_SOURCE, target_svg=DEFAULT_TARGET)
    index, secours, _ = build_warp(chemins)
    sorties = {rang: np.zeros((HAUTEUR // ECHELLE, LARGEUR // ECHELLE), dtype=bool) for rang in rangs}
    h, l = mer.shape
    lignes, colonnes = np.nonzero(masques[max(rangs) - 1] & ocean)
    lon = acq['west'] + (colonnes + .5) / l * (acq['east'] - acq['west'])
    lat = acq['north'] - (lignes + .5) / h * (acq['north'] - acq['south'])
    points = np.c_[lon, lat]
    pacifique = secours['pacific']['tree'].query(points)[0] < secours['atlantic']['tree'].query(points)[0]
    for i, (x, y) in enumerate(points):
        p, _ = warp_point(x, y, 'pacific' if pacifique[i] else 'atlantic', index, secours)
        if p is None:
            continue
        u, v = int(p[0] / ECHELLE), int(p[1] / ECHELLE)
        if 0 <= u < LARGEUR // ECHELLE and 0 <= v < HAUTEUR // ECHELLE:
            for rang in rangs:
                sorties[rang][v, u] |= masques[rang - 1][lignes[i], colonnes[i]]
    return {rang: ndimage.binary_dilation(m, iterations=1) for rang, m in sorties.items()}


def dessiner(polygones, marge=0):
    image = Image.new('1', (LARGEUR // ECHELLE, HAUTEUR // ECHELLE))
    for p in polygones:
        ImageDraw.Draw(image).polygon([(x / ECHELLE, y / ECHELLE) for x, y in p], fill=1)
    masque = np.array(image)
    return ndimage.distance_transform_edt(~masque) <= marge / ECHELLE if marge else masque


def simplifier(masque, a):
    e = ECHELLE
    masque = disque_ouvert(disque_ferme(masque, a.fermeture / e), a.ouverture / e)
    trous, n = ndimage.label(~masque)
    tailles = np.bincount(trous.ravel())
    petits = tailles < a.trou_min / e ** 2
    petits[0] = False
    masque = masque | petits[trous]
    amas, n = ndimage.label(masque)
    bancs = []
    for i, tranche in enumerate(ndimage.find_objects(amas), 1):
        zone = amas[tranche] == i
        if zone.sum() < a.surface_min / e ** 2:
            continue
        doux = ndimage.gaussian_filter(np.pad(zone, 6).astype(float), 1.5)
        dy, dx = tranche[0].start - 6, tranche[1].start - 6
        anneaux = []
        for ligne in contourpy.contour_generator(z=doux).lines(0.5):
            p = Polygon((ligne + (dx + .5, dy + .5)) * e) if len(ligne) > 3 else None
            if p is None or p.area < (a.surface_min if not anneaux else a.trou_min) / 2:
                continue
            s = p.simplify(a.simplification)
            anneaux.append([(round(x), round(y)) for x, y in s.exterior.coords[:-1]])
        if anneaux:
            anneaux.sort(key=lambda r: -Polygon(r).area)
            bancs.append(anneaux)
    return sorted(bancs, key=lambda b: -Polygon(b[0]).area)


def main():
    a = arguments()
    config = json.loads((TOOL_DIR / 'bathymetrie-globale.json').read_text(encoding='utf-8'))
    sortie = Path(config['generatedDirectory']) / 'bathymetrie-09-bancs-simples'
    sortie.mkdir(exist_ok=True)
    code = ("const fs=require('fs');const lire=(f,n)=>new Function(fs.readFileSync(f,'utf8').replace(/if \\(typeof module[\\s\\S]*$/,'')+';return '+n)();"
            f"const z=lire({json.dumps(str(REPO / 'js' / 'zones-data.js'))},'({{ZONES_DATA,ZONES_OCEAN_BOUNDS}})');"
            f"const v=lire({json.dumps(str(REPO / 'js' / 'villes-data.js'))},'VILLES');"
            f"console.log(JSON.stringify({{gardes:{json.dumps(a.garder)}.flatMap(k=>z.ZONES_DATA[k]||[]),"
            "mer:Object.values(z.ZONES_OCEAN_BOUNDS).map(m=>m.zone),"
            "villes:v.map(c=>[c.nom,...(c.rade||c.coords||[])]).filter(c=>c.length===3)}))")
    donnees = json.loads(subprocess.run(['node', '-e', code], capture_output=True, text=True, encoding='utf-8', check=True).stdout)
    gardes, villes = donnees['gardes'], donnees['villes']
    mer = np.zeros((HAUTEUR // ECHELLE, LARGEUR // ECHELLE), dtype=bool)
    for m in donnees['mer']:
        mer |= dessiner([m['exterior']]) & ~dessiner(m.get('holes') or [])
    exclu = dessiner(gardes, 45)

    choisies = COUCHES[:2 if a.deux_couches else 1]
    fonds = projeter(config, [c[0] for c in choisies])
    couches = []
    for seuil, tirant, nom, couleur in choisies:
        bancs = [b for b in simplifier(fonds[seuil] & ~exclu, a) if mer[dessiner(b[:1])].mean() >= a.mer_min]
        couches.append((seuil, tirant, nom, couleur, bancs))
        print(f'{nom} : {len(bancs)} bancs, {sum(len(r) for b in bancs for r in b)} points')

    chemin = lambda anneaux: ' '.join('M ' + ' L '.join(f'{x} {y}' for x, y in r) + ' Z' for r in anneaux)
    calque = lambda ident, nom, contenu: f'<g id="{ident}" inkscape:groupmode="layer" inkscape:label="{nom}">{contenu}</g>'
    corps = [calque('jaillot', 'Carte Jaillot 1708', f'<image x="0" y="0" width="{LARGEUR}" height="{HAUTEUR}" xlink:href="jaillot-reference.jpg"/>'),
             calque('bancs_actuels', 'Bancs dessines a la main (reference)', ''.join(f'<path d="{chemin([p])}" fill="none" stroke="#2f6f8f" stroke-width="4"/>' for p in gardes))]
    for seuil, tirant, nom, couleur, bancs in couches:
        corps.append(calque(f'tirant_{str(tirant).replace(".", "_")}', nom, ''.join(
            f'<path id="banc-{str(tirant).replace(".", "_")}-{i:02d}" d="{chemin(b)}" fill="{couleur}" fill-opacity="0.45" stroke="{couleur}" stroke-width="3" fill-rule="evenodd"/>'
            for i, b in enumerate(bancs, 1))))
    (sortie / 'bathymetrie-09-bancs-simples-jaillot.svg').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" version="1.1" width="{LARGEUR}px" height="{HAUTEUR}px" viewBox="0 0 {LARGEUR} {HAUTEUR}">\n'
        + '\n'.join(corps) + '\n</svg>\n', encoding='utf-8', newline='\n')
    shutil.copyfile(REPO / 'medias' / 'cartes' / 'jaillot-1708.jpg', sortie / 'jaillot-reference.jpg')

    k = 0.4
    fond = Image.open(sortie / 'jaillot-reference.jpg').convert('RGBA').resize((int(LARGEUR * k), int(HAUTEUR * k)))
    voile = Image.new('RGBA', fond.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(voile)
    for _, _, _, couleur, bancs in couches:
        rvb = tuple(int(couleur[i:i + 2], 16) for i in (1, 3, 5))
        for b in bancs:
            pts = [[(x * k, y * k) for x, y in r] for r in b]
            d.polygon(pts[0], fill=(*rvb, 120))
            for r in pts:
                d.line(r + r[:1], fill=(*rvb, 255), width=2)
        for i, b in enumerate(bancs, 1):
            c = Polygon(b[0]).representative_point()
            d.text((c.x * k, c.y * k), str(i), fill=(0, 0, 0, 255), font=ImageFont.truetype('arialbd.ttf', 22), anchor='mm', stroke_width=3, stroke_fill=(255, 255, 255, 255))
    for p in gardes:
        r = [(x * k, y * k) for x, y in p]
        d.line(r + r[:1], fill=(47, 111, 143, 255), width=2)
    Image.alpha_composite(fond, voile).convert('RGB').save(sortie / 'bathymetrie-09-apercu.jpg', quality=88)
    (sortie / 'bathymetrie-09-bancs-simples.json').write_text(json.dumps(
        {'parametres': vars(a), 'couches': [{'tirantMax': t, 'bancs': b} for _, t, _, _, b in couches]}, ensure_ascii=False) + '\n', encoding='utf-8')
    for i, b in enumerate(couches[0][4], 1):
        c = Polygon(b[0]).representative_point()
        nom, x, y = min(villes, key=lambda v: (v[1] - c.x) ** 2 + (v[2] - c.y) ** 2)
        print(f'{i:02d} | {round(c.x)}, {round(c.y)} | {round(Polygon(b[0]).area)} px2 | {len(b[0])} points | pres de {nom} ({round(((x - c.x) ** 2 + (y - c.y) ** 2) ** .5)} px)')
    print(sortie)


if __name__ == '__main__':
    main()
