# Qui paie un médicament ?

Brouillon du 29 décembre 2026, à faire relire par Medimmigrant ou un CPAS. Les identifiants entre parenthèses renvoient à `sources.csv`.

## En bref
Le fichier de l'INAMI montre ce que l'assurance rembourse. Pour une personne avec l'AMU, il faut aussi regarder ce que paie le CPAS. **La SASP intervient surtout pour ce qui n'est sur aucune des deux listes.**

| Situation, avec AMU et sans revenus | Qui paie en principe | Rôle de la SASP |
|---|---|---|
| Prescrit, catégorie A, B ou C | L'État rembourse au CPAS le prix entier (`spp_is_2026`, p. 61 à 63) | Rien, sauf une éventuelle contribution par boîte |
| Prescrit, catégorie D, sur la liste bruxelloise | Le CPAS, sur fonds propres (`liste_d`) | Orienter vers le CPAS |
| Prescrit, catégorie D, hors liste | Personne, sauf dérogation du CPAS | **Rembourser selon le REINE** |
| Cs (antiallergiques) et Cx (surtout l'acidité de l'estomac : oméprazole, pantoprazole…) | À vérifier | Question 14 |
| Sans ordonnance | La personne | Seulement les cas prévus par le REINE |

Catégorie D : médicament non remboursé par l'INAMI. Un médicament absent du fichier de l'INAMI est donc à vérifier sur la liste D, pas à refuser.

## À la permanence
1. La personne a-t-elle l'AMU ? Sinon, l'accompagner.
2. Y a-t-il une ordonnance ?
3. Le médicament est-il dans le fichier de l'INAMI ? Si oui, demander pourquoi la personne a payé : pharmacie non agréée, carte médicale expirée, ordonnance absente ?
4. Sinon, est-il sur la liste D bruxelloise ? Si oui, orienter vers le CPAS.
5. Sinon, appliquer le REINE. Pour un traitement long, proposer aussi une demande de dérogation. À Saint-Gilles, elle passe par une justification écrite du médecin (`cpas_1060`).

Une personne ne doit pas attendre un traitement urgent à cause de ces vérifications.

## Les chapitres de l'INAMI

| Chapitre | Contenu | Condition |
|---|---|---|
| I | Cas général | Ordonnance |
| II | Classes avec bonnes pratiques reconnues | Ordonnance, contrôle après coup |
| III | Liquides de perfusion | Ordonnance, selon la notice |
| IV | Remboursement sous conditions | Accord préalable du médecin-conseil, sauf exceptions |
| IVbis | Médicaments importés | Accord préalable |
| V | Inscrits sans demande de la firme | Règles du chapitre I ou IV |

Le chapitre VIII (médicaments liés à un biomarqueur) est laissé de côté.

## Limites
- La liste D (1er décembre 2026) est reproduite avec l'accord de Brulocalis : voir `donnees/LISEZMOI.md`. Un nouveau conditionnement n'est pris en charge qu'une fois inscrit sur la liste.
- Le cadre général (mars 2025) cite des produits absents de la liste. Seuls les produits de la liste sont pris en charge.
- La liste pour les hôpitaux, sur le même site, contient des lignes de 2012 et une ligne de test. Ne pas s'y fier.
- La contribution par boîte vient d'un seul CPAS (0,50 € à Saint-Gilles). Les autres peuvent faire autrement.
- Les montants de `ticket-moderateur-2027.csv` concernent les personnes assurées.
