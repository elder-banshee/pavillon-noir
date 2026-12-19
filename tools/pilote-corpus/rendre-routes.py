"""Rendu des routes d'un resultat de corpus sur le fond Jaillot (controle visuel).

    python tools/pilote-corpus/rendre-routes.py <resultats.json> <id-route>[,<id>...] [profil]

Ecrit tools/pilote-corpus/resultats/route-<id>-<profil>.png. Segments maritimes en
bleu, segments fluviaux (rail ou surface) en vert, rails et surfaces du reseau en fond.
"""
import json
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw

Image.MAX_IMAGE_PIXELS = None
RACINE = Path(__file__).resolve().parents[2]


def rails():
    texte = (RACINE / 'js' / 'fleuves-rails.js').read_text(encoding='utf-8')
    return json.loads(re.search(r'const FLEUVES_RAILS = (\{.*\});\s*$', texte, re.S).group(1))


def main():
    resultats = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    ids = sys.argv[2].split(',')
    profil = sys.argv[3] if len(sys.argv) > 3 else 'complet'
    fond = Image.open(RACINE / 'medias' / 'cartes' / 'jaillot-1708.jpg')
    reseau = rails()
    for l in resultats['resultats']:
        if l['id'] not in ids or l['profil'] != profil or not l['succes']:
            continue
        pts = l['route']
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        boite = (int(max(0, min(xs) - 60)), int(max(0, min(ys) - 60)), int(min(fond.width, max(xs) + 60)), int(min(fond.height, max(ys) + 60)))
        e = min(3.0, 1600 / max(1, boite[2] - boite[0]), 1200 / max(1, boite[3] - boite[1]))
        img = fond.crop(boite).resize((int((boite[2] - boite[0]) * e), int((boite[3] - boite[1]) * e))).convert('RGBA')
        calque = Image.new('RGBA', img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(calque)
        t = lambda p: ((p[0] - boite[0]) * e, (p[1] - boite[1]) * e)
        for s in reseau['surfaces']:
            d.polygon([t(p) for p in s['points']], fill=(40, 120, 255, 45), outline=(30, 90, 220, 120))
        for a in reseau['aretes']:
            d.line([t(p) for p in a['points']], fill=(0, 140, 60, 110), width=max(1, int(e)))
        w = max(2, int(2.5 * e))
        for k in range(1, len(pts)):
            couleur = (0, 200, 70, 255) if len(pts[k]) > 2 else (20, 90, 255, 255)
            d.line([t(pts[k - 1]), t(pts[k])], fill=couleur, width=w)
        for p in (pts[0], pts[-1]):
            x, y = t(p); r = 3 * w
            d.ellipse([x - r, y - r, x + r, y + r], fill=(220, 30, 30, 255), outline=(0, 0, 0, 255))
        sortie = Path(sys.argv[1]).parent / f"route-{l['id']}-{profil}.png"
        Image.alpha_composite(img, calque).convert('RGB').save(sortie)
        print(f"{l['id']} : {sortie}")


if __name__ == '__main__':
    main()
