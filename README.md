# SASP-BXL : dépôt de départ (brouillon)

Brouillon de travail, non adopté par l'association. Il traduit le REINE (décembre 2026) et les statuts (Moniteur belge, 16/12/2026) en un tableau consultable et en cas de test fictifs.

**Il aide à lire les règles, il n'en crée pas.** Les aides sont accordées dans la limite des ressources disponibles et ne constituent pas un droit automatique (statuts, art. 6). En cas de doute, les textes adoptés priment.

| Fichier | Contenu |
|---|---|
| `reference/couverture.csv` | Ce que le REINE prévoit de rembourser, avec conditions et points flous |
| `reference/regles.json` | Montants et délais, à un seul endroit |
| `reference/preuves.csv` | Formats de preuve de paiement, à compléter au fil des permanences |
| `cas/cas.json` | Situations fictives issues des simulations, avec la décision attendue |
| `outils/verifier.py` | Compare les cas aux règles |
| `permanence/premieres-seances.md` | Préparation des premières séances |
| `reine/propositions.md` | Formulations proposées pour corriger le REINE |
| `QUESTIONS.md` | Ce que les textes ne tranchent pas |
| `CONFIDENTIALITE.md` | Ce qui ne doit jamais entrer dans ce dépôt |

## Tester
`python3 outils/verifier.py` (Python 3, rien à installer).

## Quand une règle change
1. L'assemblée générale adopte le changement.
2. Modifier `regles.json` et `couverture.csv`.
3. Relancer le test et relire chaque cas dont la décision change.

## Licence
Mozilla Public License 2.0 (voir `LICENSE`). Les données de l'INAMI gardent leurs propres conditions.
