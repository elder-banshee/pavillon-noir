"""Apercu des rails fluviaux sur le fond Jaillot (controle visuel du generateur).

    python tools/fluvial-rails/rendre-apercu.py

Lit js/fleuves-rails.js et ecrit dans tools/fluvial-rails/rapport/ :
apercu-ensemble.png et un detail par bassin (apercu-<bassin>.png).
Legende : surfaces en bleu, rails en vert, bascules en rouge, entrees de surface
en orange, embouchures en bleu fonce, sources en blanc, portails mer en cyan.
"""
import json
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

Image.MAX_IMAGE_PIXELS = None
RACINE = Path(__file__).resolve().parents[2]
SORTIE = Path(__file__).resolve().parent / 'rapport'
COULEURS = {
    'bascule': (220, 30, 30), 'entree-surface': (245, 140, 0),
    'embouchure': (20, 40, 160), 'source': (255, 255, 255),
    'portail-mer': (0, 220, 230),
}
BASSINS = {
    'orenoque': ('orenoque', 'bariquicometo', 'caslipa', 'varacoyari', 'coyrama', 'maryowapaneko', 'europa', 'uracoa', 'zuata', 'capuri', 'caturi'),
    'madalena': ('grande-de-la-madalena', 'cesar', 'grande-de-santa-martha', 'de-carare', 'san-jorge', 'auyamas'),
    'nicaragua': ('lac-nicaragua', 'nicaragua', 'yayrepo', 'boccades', 'trigu', 'serapique', 'costaricha'),
    'mississippi': ('mississippi', 'belle-riviere', 'sablomuere', 'ouachita'),
    'panuco': ('panuco', 'tamesi', 'san-pedro', 'sampoval'),
    'dulce': ('dulce', 'pech', 'xagua', 'granda', 'guaiapo', 'yare'),
    'panama': ('chagre', 'indio', 'coqueto', 'chepo', 'tuira', 'chucunaque', 'balsas', 'sambu', 'negro'),
    'maracaibo': ('lac-maracaibo', 'chama', 'meracaybo', 'catatumbo'),
    'guyanes': ('essequebe', 'berbice', 'corretine', 'suriname', 'commewijne', 'marrawini', 'marateka', 'copanama', 'saramacca'),
}


def charger():
    texte = (RACINE / 'js' / 'fleuves-rails.js').read_text(encoding='utf-8')
    m = re.search(r'const FLEUVES_RAILS = (\{.*\});\s*$', texte, re.S)
    return json.loads(m.group(1))


def dessiner(fond, donnees, boite, echelle, cours_filtre=None):
    x0, y0, x1, y1 = boite
    img = fond.crop(boite).convert('RGBA')
    img = img.resize((int((x1 - x0) * echelle), int((y1 - y0) * echelle)), Image.LANCZOS)
    calque = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(calque)
    pt = lambda p: ((p[0] - x0) * echelle, (p[1] - y0) * echelle)
    garder = (lambda c: any(c.startswith(f) for f in cours_filtre)) if cours_filtre else (lambda c: True)
    for s in donnees['surfaces']:
        if garder(s['courseId']):
            d.polygon([pt(p) for p in s['points']], fill=(40, 120, 255, 70), outline=(30, 90, 220, 230))
    largeur = max(2, int(3 * echelle))
    for a in donnees['aretes']:
        if garder(a['courseId']):
            d.line([pt(p) for p in a['points']], fill=(0, 170, 60, 255), width=largeur)
    r = max(3, int(5 * echelle))
    for n in donnees['noeuds']:
        if cours_filtre and not any(garder(c) for c in n['courseIds']):
            continue
        x, y = pt((n['x'], n['y']))
        d.ellipse([x - r, y - r, x + r, y + r], fill=COULEURS.get(n['type'], (128, 128, 128)), outline=(0, 0, 0, 255))
    return Image.alpha_composite(img, calque).convert('RGB')


def main():
    donnees = charger()
    fond = Image.open(RACINE / 'medias' / 'cartes' / 'jaillot-1708.jpg')
    SORTIE.mkdir(parents=True, exist_ok=True)
    dessiner(fond, donnees, (0, 0, fond.width, fond.height), 0.25).save(SORTIE / 'apercu-ensemble.png')
    for nom, prefixes in BASSINS.items():
        pts = [p for a in donnees['aretes'] if a['courseId'].startswith(prefixes) for p in a['points']]
        pts += [p for s in donnees['surfaces'] if s['courseId'].startswith(prefixes) for p in s['points']]
        if not pts:
            print(f'{nom} : aucun objet')
            continue
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        boite = (int(max(0, min(xs) - 40)), int(max(0, min(ys) - 40)), int(min(fond.width, max(xs) + 40)), int(min(fond.height, max(ys) + 40)))
        echelle = min(3.0, 1600 / max(1, boite[2] - boite[0]), 1200 / max(1, boite[3] - boite[1]))
        dessiner(fond, donnees, boite, echelle, prefixes).save(SORTIE / f'apercu-{nom}.png')
        print(f'{nom} : boite {boite}, echelle {echelle:.2f}')


if __name__ == '__main__':
    main()
