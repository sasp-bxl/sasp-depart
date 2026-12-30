#!/usr/bin/env python3
# SPDX-License-Identifier: EUPL-1.2
"""Produit guide.html, une page unique qui fonctionne sans internet, à partir des tableaux du dépôt."""
import csv, json
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent


def table(chemin):
    with open(RACINE / chemin, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


d = json.loads((RACINE / "donnees/medicaments.json").read_text(encoding="utf-8"))
liste_d = json.loads((RACINE / "donnees/liste-d.json").read_text(encoding="utf-8"))
regles = json.loads((RACINE / "reference/regles.json").read_text(encoding="utf-8"))
donnees = {
    "edition": d["edition"], "substances": d["substances"], "medicaments": d["medicaments"],
    "liste_d_edition": liste_d["edition"], "liste_d_produits": liste_d["produits"],
    "soins": table("reference/soins-amu.csv"), "liste_d": table("reference/liste-d-reperes.csv"),
    "couverture": table("reference/couverture.csv"), "sources": table("reference/sources.csv"),
}
texte = json.dumps(donnees, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
page = (RACINE / "outils/guide_modele.html").read_text(encoding="utf-8")
page = page.replace("__PLAFOND__", str(regles["plafond_annuel_eur"])).replace("__DONNEES__", texte)
(RACINE / "guide.html").write_text(page, encoding="utf-8")
print(f"guide.html : {len(page.encode()) // 1024} Ko, {len(d['medicaments'])} médicaments INAMI, {len(liste_d['produits'])} produits de la liste D")
