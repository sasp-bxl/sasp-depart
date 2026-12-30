#!/usr/bin/env python3
# SPDX-License-Identifier: EUPL-1.2
"""Compare les cas fictifs aux règles du REINE. Aide à la lecture, pas une décision."""
import csv, json, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
R = json.loads((RACINE / "reference/regles.json").read_text(encoding="utf-8"))
with open(RACINE / "reference/couverture.csv", encoding="utf-8-sig", newline="") as f:
    COUVERTURE = {l["id"]: l for l in csv.DictReader(f)}

with open(RACINE / "reference/preuves.csv", encoding="utf-8-sig", newline="") as f:
    PREUVES = {l["id"]: l["statut"] for l in csv.DictReader(f)}


def decider(c):
    """Renvoie (décision, montant à verser, raison)."""
    if c["qualite"] == "soutien":
        return "REFUSER", 0, "les soutiens ne sont jamais remboursés"
    if c["qualite"] not in ("membre", "a_charge"):
        return "INSCRIRE", 0, "admission à valider par l'AG"
    soin = COUVERTURE.get(c["soin"])
    if soin is None:
        return "REFUSER", 0, "absent de la liste du REINE"
    if soin["statut"] == "à trancher":
        return "TRANCHER", 0, soin["point_flou"]
    if not c.get("cotisation_en_ordre", True):
        return "SUSPENDRE", 0, "cotisations en retard"
    attente = R["stage_regularisation_mois" if c["soin"] == "regularisation" else "stage_medical_mois"]
    if c["mois_cotises"] < attente:
        return "ATTENDRE", 0, f"stage d'attente de {attente} mois"
    if soin["amu_d_abord"] == "oui":
        amu = c.get("amu", "non_demandee")
        if amu == "non_demandee":
            return "ACCOMPAGNER", 0, "aider à demander l'AMU au CPAS"
        if amu in ("en_attente", "refusee"):
            return "EXAMINER", 0, "AMU en attente ou refusée : conseil et comité"
    if c.get("depense_pendant_stage") and not R["depenses_pendant_stage_acceptees"]:
        return "REFUSER", 0, "dépense faite pendant le stage d'attente"
    preuve = c.get("preuve", "ticket_caisse")
    if preuve is None:
        return "COMPLETER", 0, "preuve de paiement manquante"
    if PREUVES.get(preuve) != "accepté":
        return "EXAMINER", 0, "format de preuve à examiner"
    if c["soin"] == "medicament_prescrit" and not c.get("ordonnance", True):
        return "REFUSER", 0, "médicament sans ordonnance"
    if c["soin"] == "consultation" and not c.get("conventionne", True):
        return "REFUSER", 0, "prestataire non conventionné"
    if c["soin"] == "vitamine_d" and c.get("boites_deja", 0) >= R["vitamine_d_boites_max_an"]:
        return "REFUSER", 0, "maximum annuel de boîtes atteint"
    montant = c["montant"]
    if c["soin"] == "regularisation":
        montant = round(montant * R["taux_regularisation"], 2)
    reste = max(0, R["plafond_annuel_eur"] - c.get("deja_rembourse", 0))
    if montant > reste:
        return "PLAFOND", reste, f"{montant - reste:g} € au-delà du plafond : proposition à l'AG"
    return "REMBOURSER", montant, "conditions remplies, selon les fonds disponibles"


def main():
    cas = json.loads((RACINE / "cas/cas.json").read_text(encoding="utf-8"))
    erreurs = 0
    for c in cas:
        d, m, raison = decider(c)
        ok = (d, m) == (c["attendu"], c["attendu_eur"]) and c.get("raison_contient", "") in raison
        erreurs += not ok
        print(f"{'ok ' if ok else 'NON'} {c['nom']:<34} {d:<11} {m:>6g} €  {raison}")
        if not ok:
            print(f"    attendu : {c['attendu']} {c['attendu_eur']} € {c.get('raison_contient', '')}")
    print(f"\n{len(cas) - erreurs}/{len(cas)} cas conformes")
    return bool(erreurs)


if __name__ == "__main__":
    sys.exit(main())
