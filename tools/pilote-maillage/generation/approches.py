"""Étape 4 de la génération du maillage : points d'approche des interfaces fluviales.

Échantillonne les frontières communes mer / surface près des raccords déclarés, et
ajoute les repères de contrôle de constructifs.json (témoin Portobelo-Granada).
Entrées : sortie/sources.json, sortie/regimes.geojson, sortie/reseau-integre.json.gz, constructifs.json.
Sortie : sortie/interfaces-approche.json.
Repris de Prompts/Pilote-Etape-4/preparer-approches.py (seuls les chemins changent).

    python -B tools/pilote-maillage/generation/approches.py
"""
import json
import sys
from pathlib import Path

from shapely import get_parts
from shapely.geometry import Point, box, shape

ROOT = Path(__file__).resolve().parent
SORTIE = ROOT / "sortie"
sys.path.insert(0, str(ROOT))
from maillage import lire  # noqa: E402


def main():
    regions = {f["properties"]["id"]: shape(f["geometry"])
               for f in lire(SORTIE / "regimes.geojson")["features"]}
    reperes = lire(ROOT / "constructifs.json").values()
    noeuds = lire(SORTIE / "sources.json")["rails"]["noeuds"]
    sortie = []
    for cas in reperes:
        q = Point(cas["interface"])
        s = cas["surface"]
        assert all(regions[x].boundary.distance(q) < 1e-8 for x in ("mer", s))
        # Les identifiants de nœuds changent à chaque génération : portail le plus proche.
        portail = min((n for n in noeuds if n["type"] == "portail-mer" and s in n.get("surfaceIds", [])),
                      key=lambda n: q.distance(Point(n["x"], n["y"])))
        sortie.append({"noeud": portail["id"], "region": s, "xy": cas["interface"], "repereControle": True})
    raccords = lire(SORTIE / "reseau-integre.json.gz")["raccords"]
    joints = {a["noeud"]: a for a in raccords if a["genre"] == "joint"
              and a["region"] not in ("lac-nicaragua--surface", "lac-maracaibo--surface")}
    mer = {a["noeud"] for a in raccords if a["region"] == "mer"}
    for n in sorted(mer & joints.keys()):
        a = joints[n]
        x, y = a["points"][0]
        s = a["region"]
        local = regions["mer"].boundary.intersection(box(x-24,y-24,x+24,y+24))
        commun = regions[s].boundary.intersection(local)
        for l in sorted(get_parts(commun), key=lambda q: -q.length)[:2]:
            if l.length > .5:
                sortie.append({"noeud":n,"region":s,"xy":list(l.interpolate(.5, normalized=True).coords[0])})
    (SORTIE / "interfaces-approche.json").write_bytes((json.dumps(sortie,ensure_ascii=False,indent=2)+"\n").encode())
    print(f"{len(sortie)} interfaces d'approche.")


if __name__ == "__main__":
    main()
