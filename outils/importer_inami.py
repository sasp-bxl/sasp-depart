#!/usr/bin/env python3
# SPDX-License-Identifier: EUPL-1.2
"""Réduit le fichier Excel mensuel de l'INAMI aux conditionnements vendus en pharmacie.

Usage : python3 outils/importer_inami.py liste_specialites_AAAAMMJJ.xlsx
Écrit donnees/medicaments.json. Nécessite openpyxl. Le fichier Excel n'est pas à déposer ici.
"""
import json, re, sys
from pathlib import Path
import openpyxl

RACINE = Path(__file__).resolve().parent.parent
PHARMACIE = 1  # mode de délivrance « officine ouverte au public »
ORDRE_CHAPITRES = ["I", "II", "III", "IV", "IVbis", "V"]  # chapitre VIII laissé de côté


def lignes(classeur, feuille):
    it = classeur[feuille].iter_rows(values_only=True)
    entetes = next(it)
    return [dict(zip(entetes, l)) for l in it if any(v not in (None, "") for v in l)]


def propre(t):
    return re.sub(r"\s+", " ", str(t or "")).strip()


def importer(chemin):
    wb = openpyxl.load_workbook(chemin, read_only=True)
    chapitres, categories = {}, {}
    for l in lignes(wb, "REFUND CONDITION"):
        if l["SRC_DEL_ID"] == PHARMACIE and l["LVL1_LBL"] in ORDRE_CHAPITRES:
            chapitres.setdefault(l["SRCH_S_COD"], set()).add(l["LVL1_LBL"])
            categories.setdefault(l["SRCH_S_COD"], set()).add(l["CAT_LBL"])
    noms = {l["S_COD"]: l for l in lignes(wb, "SPECIALITY")}
    boites = {l["RPT_PCK_S_COD"]: l for l in lignes(wb, "PACKING") if l["RPT_PCK_DEL_ID"] == PHARMACIE}
    prix = {}
    for l in lignes(wb, "PRICES"):
        if l["SPB_DEL_ID"] == PHARMACIE:
            ancien = prix.get(l["SPBH_S_COD"])
            if ancien is None or l["SPBH_DAT_BEG"] > ancien["SPBH_DAT_BEG"]:
                prix[l["SPBH_S_COD"]] = l
    compar, edition = {}, ""
    for l in lignes(wb, "SSP PRICE_COMPARISON"):
        if not l["S_COD"]:
            continue
        compar[l["S_COD"]] = l
        edition = max(edition, str(l["APPLICATION_DATE"]))
    substances = sorted({propre(c["B_LBL_FR"]) for c in compar.values()})
    rang = {s: i for i, s in enumerate(substances)}
    sortie = []
    for code in chapitres:
        n, c = noms[code], compar.get(code, {})
        sortie.append([
            propre(n["S_NAM"]), propre(n["S_NAM_SPECIF"]), propre(boites[code]["RPT_PCK_LBL_FR"]),
            rang.get(propre(c.get("B_LBL_FR")), -1), propre(n["APB_CNK_PUB"]),
            sorted(categories[code]), sorted(chapitres[code], key=ORDRE_CHAPITRES.index),
            round(prix[code]["SPB_PUBLIC"], 2), int(bool(c.get("UNAVAILABLE"))),
        ])
    sortie.sort(key=lambda m: (m[0], m[7], m[4]))
    return {
        "source": "INAMI, fichier de référence des spécialités pharmaceutiques remboursables",
        "edition": f"{edition[:4]}-{edition[4:6]}-{edition[6:]}",
        "colonnes": ["nom", "precision", "boite", "substance", "cnk", "categories", "chapitres", "prix_public_eur", "indisponible"],
        "substances": substances, "medicaments": sortie,
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    d = importer(sys.argv[1])
    cible = RACINE / "donnees/medicaments.json"
    cible.parent.mkdir(exist_ok=True)
    entete = {k: v for k, v in d.items() if k != "medicaments"}
    texte = json.dumps(entete, ensure_ascii=False)[:-1] + ', "medicaments": [\n'
    texte += ",\n".join(json.dumps(m, ensure_ascii=False, separators=(",", ":")) for m in d["medicaments"]) + "\n]}\n"
    cible.write_text(texte, encoding="utf-8")
    print(f"{len(d['medicaments'])} conditionnements, édition {d['edition']}, {cible.stat().st_size // 1024} Ko")
