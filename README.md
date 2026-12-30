# SASP-BXL : dépôt de départ (brouillon)

**[Ouvrir le guide « Qui paie ce soin ? »](https://sasp-bxl.github.io/sasp-depart/guide.html)** (brouillon en test)

Brouillon de travail, non adopté par l'association. Il traduit le REINE (décembre 2026) et les statuts (Moniteur belge, 16/12/2026) en un tableau consultable et en cas de test fictifs.

**Il aide à lire les règles, il n'en crée pas.** Les aides sont accordées dans la limite des ressources disponibles et ne constituent pas un droit automatique (statuts, art. 6). En cas de doute, les textes adoptés priment.

| Fichier | Contenu |
|---|---|
| `reference/couverture.csv` | Ce que le REINE prévoit de rembourser, avec conditions et points flous |
| `guide.html` | Le guide en une page : chercher un médicament ou un soin. S'ouvre sans internet |
| `donnees/medicaments.json` | Médicaments remboursables en pharmacie, tirés du fichier de l'INAMI |
| `donnees/liste-d.json` | Liste D des CPAS bruxellois, reproduite avec l'accord de Brulocalis |
| `donnees/LISEZMOI.md` | Droits sur les données |
| `reference/soins-amu.csv`, `reference/liste-d-reperes.csv` | Autres soins et repères de la liste D |
| `terrain/observations.csv` | Réponses des CPAS, commune par commune, sans données personnelles |
| `reference/medicaments.md` | Qui paie un médicament : CPAS ou SASP |
| `reference/sources.csv` | Sources officielles, édition et date de consultation |
| `reference/ticket-moderateur-2027.csv` | Part du patient fixée par l'INAMI |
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

## Mettre à jour le guide
Chaque mois, télécharger le fichier Excel de l'INAMI et, s'il a changé, celui de la liste D (liens dans `reference/sources.csv`), puis :

```
pip install openpyxl
python3 outils/importer_inami.py liste_specialites_AAAAMMJJ.xlsx
python3 outils/importer_liste_d.py CPAS-Liste-D-AAAAMMJJ.xlsx
python3 outils/construire_guide.py
```

`guide.html` est produit par ces scripts : modifier les tableaux, pas la page.

## Quand une règle change
1. L'assemblée générale adopte le changement.
2. Modifier `regles.json` et `couverture.csv`.
3. Relancer le test et relire chaque cas dont la décision change.

## Licence
Copyright © 2026 SASP-BXL et contributeur·ices. Code, textes et tableaux sous licence publique de l'Union européenne, [EUPL v. 1.2](https://eupl.eu/1.2/fr/) (texte dans `LICENSE`). Les versions publiées avant le 30 décembre 2026 l'étaient sous MPL 2.0. Les données de l'INAMI sont réutilisables gratuitement avec mention de la source, sauf images, sons et éléments de tiers. La liste D n'est pas couverte par cette licence : voir `donnees/LISEZMOI.md`.
