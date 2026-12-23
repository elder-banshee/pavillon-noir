"""Étape 3 de la génération du maillage : régimes, maillages et raccords.

Découpe les régimes sur le masque (mer, surfaces fluviales, lacs maritimes), maille
chacun et prépare les raccords du réseau fluvial déclarés dans FLEUVES_RAILS.
Entrées : sortie/sources.json, sortie/domaines.geojson.
Sorties : sortie/reseau-integre.json.gz, sortie/regimes.geojson.
Repris de Prompts/Pilote-Etape-4/preparer.py (seuls les chemins changent).

    python -B tools/pilote-maillage/generation/reseau.py
"""

import hashlib
import sys
from pathlib import Path
from time import perf_counter

import numpy as np
import shapely as sh
from shapely.geometry import LineString, Point, Polygon, box, shape
from shapely.ops import nearest_points, substring
from shapely.strtree import STRtree

ROOT = Path(__file__).resolve().parent
SORTIE = ROOT / "sortie"
DEPOT = ROOT.parent.parent.parent
sys.path.insert(0, str(ROOT))
from maillage import construire_graphe, trianguler, raffiner, ecrire, lire  # noqa: E402

EPS = 1e-7
JOINT_PX = 1.05
PRES_MER_PX = 2.0
LONGUEUR_RACCORD_PX = 96


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parties_polygonales(g):
    if g.geom_type == "Polygon":
        return [g] if not g.is_empty else []
    return [p for enfant in getattr(g, "geoms", []) for p in parties_polygonales(enfant)]


def polygonal(g):
    return sh.union_all(parties_polygonales(g))


def position(n):
    return n["x"], n["y"]


def coords(g):
    return [list(p) for p in g.coords]


def clip_regions():
    src = lire(SORTIE / "sources.json")["rails"]
    couches = lire(SORTIE / "domaines.geojson")["features"]
    masque = sh.union_all([shape(f["geometry"]) for f in couches if f["properties"]["couche"] == "mer"])
    autorisees = {f["properties"]["id"]: polygonal(shape(f["geometry"])) for f in couches
                  if f["properties"]["couche"] in ("surface-fluviale", "lac-maritime-existant")}
    assert set(autorisees) == {s["id"] for s in src["surfaces"]}
    # Les périmètres déclarent le régime. Les îlots retirés d’une surface
    # fluviale ne sont pas reversés à la mer.
    couches_brutes = [Polygon(s["points"]) for s in src["surfaces"]]
    emprise = sh.union_all(couches_brutes)
    regions = {"mer": polygonal(masque.difference(emprise)), **autorisees}
    for nom, geom in regions.items():
        assert geom.is_valid and not geom.is_empty, nom
        sh.prepare(geom)
    sh.prepare(masque)
    return src, masque, regions, couches_brutes


def mailler(nom, geom, regime):
    sommets, triangles, id_point = trianguler(geom)
    if nom == "mer":
        triangles = raffiner(geom, sommets, triangles, id_point)
    voisins, groupes, tailles = construire_graphe(triangles)
    polys = sh.polygons(np.asarray(sommets)[np.asarray(triangles)])
    # La découpe crée des sommets flottants. Le contrôle final compare
    # également les tracés aux polygones de chaque régime.
    assert sh.is_valid(polys).all(), nom
    assert abs(float(sh.area(polys).sum()) - geom.area) < 1e-6, nom
    assert len(tailles) == len(parties_polygonales(geom)), (nom, len(tailles), len(parties_polygonales(geom)))
    return {"id": nom, "regime": regime, "sommets": sommets, "triangles": triangles,
            "voisins": voisins, "composante": groupes, "nbComposantes": len(tailles)}


def liaison(n, region, chemin, genre, **extra):
    pts = coords(chemin) if chemin.geom_type == "LineString" else [list(chemin.coords[0])]
    return {"noeud": n["id"], "region": region, "points": pts, "genre": genre, **extra}


def raccorder(src, masque, regions, brutes):
    resultat, manquants = [], []
    meta = {s["id"]: s for s in src["surfaces"]}
    polygones = STRtree(brutes)
    interieurs = [g.buffer(-1e-6) for g in brutes]
    mer = regions["mer"]

    def surface_du_cours(n, p):
        # Embouchure dessinée à l'intérieur d'une surface de son cours : elle
        # rejoint par le maillage le portail mer de cette surface.
        sids = n.get("surfaceIds", [])
        surfaces = [s["id"] for s in src["surfaces"] if not s.get("maritime") and
                    s["courseId"] in n["courseIds"] and s["id"] not in sids and regions[s["id"]].covers(p)]
        return surfaces[0] if n["type"] == "embouchure" and len(surfaces) == 1 else None

    for n in src["noeuds"]:
        p = Point(position(n))
        sids = n.get("surfaceIds", [])
        for sid in sids:
            g = regions[sid]
            q = p if g.covers(p) else nearest_points(p, g)[1]
            if p.distance(q) > JOINT_PX:
                manquants.append({"noeud": n["id"], "region": sid, "motif": "joint_trop_long"}); continue
            segment = p if p.equals(q) else LineString([p, q])
            resultat.append(liaison(n, sid, segment, "joint",
                                    portLac=bool(meta[sid].get("maritime") and n["type"] == "portail-mer")))
            if not meta[sid].get("maritime"):
                continue
            lac_local = g.intersection(box(p.x - 100, p.y - 100, p.x + 100, p.y + 100))
            for r in n.get("raccordsMer", []):
                if len(r["chemin"]) < 2:
                    continue
                guide = LineString([q.coords[0], *r["chemin"][1:]])
                derniers = []
                for abs_px in dict.fromkeys(min(x, guide.length) for x in (4, 8, 12, 20, 32, 48, 64, 80, 96)):
                    if abs_px <= EPS:
                        continue
                    trace = substring(guide, 0, abs_px)
                    if trace.difference(lac_local).length > EPS:
                        break
                    derniers.append(trace)
                if derniers:
                    for trace in [derniers[0], *([derniers[-1]] if len(derniers) > 1 else [])]:
                        pts = [p.coords[0], *trace.coords] if not p.equals(q) else list(trace.coords)
                        resultat.append(liaison(n, sid, LineString(pts), "raccord_lac",
                                                dansLac=coords(trace), jointPx=p.distance(q)))

        bord_lac = any(meta[sid].get("maritime") for sid in sids)
        if bord_lac and n["type"] != "portail-mer":
            continue
        indices_ignores = {i for i, s in enumerate(src["surfaces"]) if s["id"] in sids}
        raccords = n.get("raccordsMer", [])
        if not raccords:
            if n["type"] in ("embouchure", "portail-mer") and mer.covers(p):
                resultat.append(liaison(n, "mer", p, "contact_masque"))
            elif n["type"] == "portail-mer" and sids and mer.distance(p) <= PRES_MER_PX:
                # Un portail déclaré peut atteindre l’eau extérieure par un
                # contact local court. Le trait entier doit appartenir au
                # masque et aux deux régimes qu’il raccorde.
                q = nearest_points(p, mer)[1]
                trait = LineString([p, q])
                autorise = sh.union_all([mer, *(regions[sid] for sid in sids)])
                if masque.covers(trait) and autorise.covers(trait):
                    resultat.append(liaison(n, "mer", trait, "raccord_contact", cours=n["courseIds"][0],
                        prolongementPx=0, horsMasquePx=0, avantMer=coords(trait), dansMer=[list(q.coords[0])]))
                else:
                    manquants.append({"noeud": n["id"], "region": "mer", "motif": "contact_non_navigable"})
            elif surface_du_cours(n, p):
                resultat.append(liaison(n, surface_du_cours(n, p), p, "joint", mode="contact_surface_meme_cours"))
            elif n["type"] in ("embouchure", "portail-mer"):
                manquants.append({"noeud": n["id"], "region": "mer", "motif": "aucun_raccord_declare"})
            continue

        fenetre = box(p.x - 100, p.y - 100, p.x + 100, p.y + 100)
        masque_local, mer_locale = masque.intersection(fenetre), mer.intersection(fenetre)

        def admissible(chemin, prolongement):
            hors_masque = chemin.difference(masque_local).length
            if hors_masque > prolongement + 0.11:
                return False
            if hors_masque > EPS:
                # Toute exception à la couverture du masque part de l’ouverture.
                secs = sh.get_parts(chemin.difference(masque_local))
                if any(sec.length > EPS and sec.distance(p) > 0.11 for sec in secs):
                    return False
            for ix in polygones.query(chemin):
                if ix not in indices_ignores and chemin.intersection(brutes[ix]).length > EPS:
                    # Une simple tangence à un côté reste admissible.
                    if chemin.intersection(interieurs[ix]).length > EPS:
                        return False
            # Dans le reste du raccord, la partie maritime est continue.
            eau = chemin.intersection(mer_locale)
            premiere = chemin.length
            if eau.length > EPS:
                premiere = min((chemin.project(Point(pt)) for pt in sh.get_coordinates(eau)), default=chemin.length)
                if premiere < chemin.length - EPS and substring(chemin, premiere, chemin.length).difference(mer_locale).length > 1e-5:
                    return False
            return (hors_masque, premiere)

        def racc_mer(trace, genre, prolong, analyse):
            hors_masque, entree = analyse
            avant = substring(trace, 0, entree)
            apres = substring(trace, entree, trace.length)
            positions = lambda g: coords(g) if g.geom_type == "LineString" else [list(g.coords[0])]
            return liaison(n, "mer", trace, genre, prolongementPx=prolong, cours=n["courseIds"][0],
                            horsMasquePx=hors_masque, avantMer=positions(avant), dansMer=positions(apres))

        trouves = {}
        if mer.covers(p):
            trouves[position(n)] = liaison(n, "mer", p, "contact_masque")
        for r in raccords:
            points = r["chemin"]
            if len(points) < 2:
                continue
            chemin = LineString([position(n), *points[1:]])
            prolong = r.get("prolongementPx", 0)
            fin = min(LONGUEUR_RACCORD_PX, chemin.length)
            # Une accroche proche pour la continuité et une plus au large
            # pour permettre une sortie de chenal dans le vent.
            candidats = [min(fin, v) for v in (3, 6, 9, 12, 16, 20, 25, 32, 40, 50, 64, 80, 96)]
            court, long = None, None
            for distance in dict.fromkeys(candidats):
                if distance <= EPS:
                    continue
                q = chemin.interpolate(distance)
                if not mer.covers(q):
                    continue
                trace = substring(chemin, 0, distance)
                analyse = admissible(trace, prolong)
                if not analyse:
                    break
                rec = racc_mer(trace, "raccord_mer", prolong, analyse)
                if court is None:
                    court = rec
                long = rec
            for rec in (court, long):
                if rec:
                    trouves[tuple(rec["points"][-1])] = rec
        if not trouves and mer.distance(p) <= PRES_MER_PX:
            q = nearest_points(p, mer)[1]
            trace = LineString([p, q])
            analyse = admissible(trace, 0)
            if analyse:
                trouves[tuple(q.coords[0])] = racc_mer(trace, "raccord_contact", 0, analyse)
        if not trouves:
            sid = surface_du_cours(n, p)
            if sid:
                resultat.append(liaison(n, sid, p, "joint", mode="contact_surface_meme_cours"))
            else:
                manquants.append({"noeud": n["id"], "region": "mer", "motif": "raccord_incompatible_avec_regimes"})
        resultat.extend(trouves.values())
    return resultat, manquants


def main():
    debut = perf_counter()
    src, masque, geoms, brutes = clip_regions()
    regimes = {"mer": {"type": "mer"}}
    regimes.update({s["id"]: {"type": "lac" if s.get("maritime") else "surface",
                              "cours": s["courseId"]} for s in src["surfaces"]})
    # Le maillage de base reste l'autorité géométrique pour les cas de marge.
    # Les 33 maillages ci-dessous isolent les politiques des surfaces et lacs.
    maillages = [mailler(nom, geom, regimes[nom]) for nom, geom in geoms.items()]
    raccords, manquants = raccorder(src, masque, geoms, brutes)
    donnees = {"version": 1, "sources": {f: sha(DEPOT / f) for f in ("js/fleuves-rails.js", "js/zones-data.js")},
        "maillages": maillages, "raccords": raccords, "raccordsManquants": manquants}
    ecrire(SORTIE / "reseau-integre.json.gz", donnees)
    ecrire(SORTIE / "regimes.geojson", {"type": "FeatureCollection", "features": [
        {"type": "Feature", "properties": {"id": k, **regimes[k]}, "geometry": sh.geometry.mapping(g)}
        for k, g in geoms.items()]})
    print(f"{len(maillages)} domaines, {sum(len(m['triangles']) for m in maillages)} triangles, "
          f"{len(raccords)} accroches. Préparation {perf_counter()-debut:.2f} s.")


if __name__ == "__main__":
    main()
