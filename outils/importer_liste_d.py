#!/usr/bin/env python3
# SPDX-License-Identifier: EUPL-1.2
"""Importe la liste D des CPAS bruxellois (feuille « Actif » du fichier Excel de Brulocalis).

Usage : python3 outils/importer_liste_d.py CPAS-Liste-D-AAAAMMJJ.xlsx
Écrit donnees/liste-d.json. Nécessite openpyxl.
Réutilisation autorisée par Brulocalis pour ce guide : voir donnees/LISEZMOI.md.
"""
import json, re, sys
from pathlib import Path
import openpyxl

RACINE = Path(__file__).resolve().parent.parent


def propre(t):
    return re.sub(r"\s+", " ", str(t or "")).strip()


def importer(chemin):
    date = re.search(r"(\d{4})(\d{2})(\d{2})", Path(chemin).stem)
    if not date:
        sys.exit("La date (AAAAMMJJ) doit figurer dans le nom du fichier.")
    it = openpyxl.load_workbook(chemin, read_only=True, data_only=True)["Actif"].iter_rows(values_only=True)
    entetes = next(it)
    vus, sortie, lignes = set(), [], 0
    for valeurs in it:
        l = dict(zip(entetes, valeurs))
        nom = propre(l["DescriptionFr"])
        if not nom:
            continue
        lignes += 1
        cnk = re.sub(r"\D", "", str(l["Cnk"] or "")).lstrip("0")
        if cnk and cnk in vus:
            continue
        vus.add(cnk)
        remarque = propre(l["RemarqueFr"])
        retire = int(remarque.lower().startswith("retiré du marché"))
        # Sans code CNK : préparation du pharmacien. La molécule n'y est pas fiable, la remarque est utile.
        note = remarque if retire or not cnk else ""
        sortie.append([nom, propre(l["MoleculeFr"]) if cnk else "", cnk, propre(l["ATC"]).upper(), note, retire])
    sortie.sort(key=lambda m: (m[0], m[2]))
    return "-".join(date.groups()), lignes, sortie


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    edition, lignes, produits = importer(sys.argv[1])
    texte = json.dumps({
        "source": "Fédération des CPAS bruxellois (Brulocalis), liste D, médicaments délivrés en ambulatoire",
        "edition": edition, "colonnes": ["nom", "molecule", "cnk", "atc", "note", "retire"],
    }, ensure_ascii=False)[:-1] + ', "produits": [\n'
    texte += ",\n".join(json.dumps(p, ensure_ascii=False, separators=(",", ":")) for p in produits) + "\n]}\n"
    (RACINE / "donnees/liste-d.json").write_text(texte, encoding="utf-8")
    print(f"{lignes} lignes lues, {len(produits)} produits distincts, édition {edition}")
