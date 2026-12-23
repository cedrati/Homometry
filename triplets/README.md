# Homométrie : combien de triplets séparent deux jumeaux ?

Dossier du 23 décembre 2026. Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).

> **À lire avec prudence.** Seules les lignes `LEAN_VERIFIE` du tableau sont vérifiées en Lean, en local, pour l'énoncé exact du fichier. Le reste est écrit à la main, calculé ou ouvert. Aucune relecture humaine n'a eu lieu. Règles : [CONTRIBUTING.md](../CONTRIBUTING.md).

## Comprendre en une phrase

Deux ensembles de points « jumeaux » ont les mêmes distances sans être superposables. On demande combien de leurs triangles, au minimum, sont différents.

```mermaid
flowchart TD
    A["Deux ensembles d'entiers, mêmes distances"] --> B["Comparer leurs triplets"]
    B --> C["L'écart se factorise"]
    B --> D["Lemme de parité"]
    D --> E["1, 2 et 3 triplets différents : exclus"]
    E --> F["0 ou au moins 4 (atteint à 9 points)"]
    F -.-> G["Dès 10 points : au moins 7 ? (ouvert)"]
```

**Pourquoi c'est utile :** les distances seules laissent parfois plusieurs objets possibles. Le résultat mesure ce que les triplets apportent en plus.

**Ce que le schéma ne montre pas :** aucune application n'est établie. Les ponts avec d'autres domaines sont des analogies ou des pistes.

## Résultats et statuts

| ID | Énoncé | Statut | Où |
| --- | --- | --- | --- |
| TRI-1 | L'écart des triplets se factorise : (⟨A⟩+⟨A°⟩)−(⟨B⟩+⟨B°⟩) = (⟨P⟩−⟨P°⟩)(⟨Q⟩−⟨Q°⟩) | `LEAN_VERIFIE` pour l'identité algébrique ; `PREUVE_ECRITE` pour son lien avec les ensembles | `Factorisation.ecart`, `lean/Factorisation.lean` |
| TRI-2 | Lemme de parité sur ℤ | `LEAN_VERIFIE` | `Trois.parite_h`, `lean/Quatre.lean` |
| TRI-3 | Même taille et mêmes distances dans ℤ : mêmes triplets, ou au moins 4 triplets de A manquent dans B | `LEAN_VERIFIE` | `Trois.au_moins_quatre`, `lean/Quatre.lean` |
| TRI-4 | Une famille avec exactement 7 triplets, pour tout n ≥ 10 | `LEAN_VERIFIE` | `lean/SeptTriplets.lean` |
| TRI-5 | Le 4 est atteint à 9 points : {0,1,2,3,4,6,7,8,11} et {0,1,4,5,6,7,8,9,11} | `EXPERIMENTAL` (exemple explicite, calcul exact) | note 02 |
| TRI-6 | Mêmes triplets ⇒ ensembles superposables | `CONNU` (Rautenbach–Triesch) ; preuve à la main | note 03 |
| TRI-7 | TRI-3 vaut en toute dimension si les vecteurs de différence sont les mêmes | `PREUVE_ECRITE` | note 08 |
| TRI-8 | Au moins m(n−3)/4 quadruplets diffèrent | `PREUVE_ECRITE` | note 08 |
| TRI-9 | Lemme du diamètre | `PREUVE_ECRITE` | note 02 |
| TRI-10 | Dès 10 points, au moins 7 triplets diffèrent | `CONJECTURE` ; vérifiée jusqu'au diamètre 29 | notes 01, 02 |
| TRI-11 | Problème d'échelle | `CONJECTURE` ; aucune exception sur 26 209 paires | note 08 |
| TRI-12 | TRI-3 avec les longueurs seules, dans le plan | `REFUTE` | note 08 |
| TRI-13 | TRI-3 sur un cercle | `REFUTE` | notes 07, 08 |

## Par où commencer

1. [Note anglaise](notes/01_NOTE_ANGLAISE_homometric_few_triples.md), aussi en [PDF](notes/01_NOTE_ANGLAISE_homometric_few_triples.pdf) : le texte destiné à une diffusion extérieure.
2. [Au moins quatre triplets](notes/02_AU_MOINS_QUATRE_TRIPLETS.md) : la preuve en français, les certificats et la suite vers le 7.
3. [L'écart des triplets se factorise](notes/03_ECART_DES_TRIPLETS_FACTORISE.md)
4. [La famille à sept triplets](notes/04_FAMILLE_SEPT_TRIPLETS.md)
5. [Audit des propositions 1 à 3](notes/05_AUDIT_PROPOSITIONS_1_A_3.md)
6. [Complément à l'audit](notes/06_COMPLEMENT_AUDIT_SEUIL_CERTIFICAT.md)
7. [Ponts et hypothèses](notes/07_PONTS_ET_HYPOTHESES.md) : pistes, dont plusieurs négatives.
8. [Compléments](notes/08_COMPLEMENTS_DIMENSIONS_ECHELLE.md) : dimensions, contre-exemple plan, échelle.

### Notes voisines

| Note | À savoir |
| --- | --- |
| [Un seul cliché parfait](notes/09_UN_SEUL_CLICHE_PARFAIT.md) | **Pas nouveau** : découle d'un énoncé publié en 2012. Seule l'étape 4 est en Lean. |
| [Théorème du bloc plein](notes/10_THEOREME_DU_BLOC_PLEIN.md) et [version anglaise](notes/11_FULL_BLOCK_NOTE_ANGLAISE.md) | Fichiers `BlocPlein`, `Bords`, `Lecture` |
| [Produit fibré réduit](notes/12_PRODUIT_FIBRE_REDUIT.md) | `Etape3` : une étape seulement |
| [L'objet commun](notes/13_OBJET_COMMUN_MIROIR.md) | Synthèse et interprétations ; à lire comme exploratoire |
| [Théorème R](notes/14_THEOREME_R.md) | `ThR` : cœur algébrique seulement |
| [Cône symétrique](notes/15_CONE_SYMETRIQUE_NON_REDUCTION.md) | `Miroirs` : étapes algébriques. **16 suggestions de relecture restent à trancher** ; elles ne sont pas incluses ici. |

Les notes sont datées du 23 décembre 2026.

## Contenu

- `notes/` : les quinze notes.
- `lean/` : preuves et journaux. Voir [lean/README.md](lean/README.md).
- `calculs/` : programmes, sorties et certificats. Voir [calculs/README.md](calculs/README.md).
- `SHA256SUMS` : empreintes. Contrôle : `sha256sum -c SHA256SUMS`.

## Antériorité

- **Littérature :** les énoncés principaux n'ont pas été retrouvés ailleurs. **Cela ne prouve pas leur nouveauté** ; un avis de spécialiste est nécessaire. Le travail le plus proche trouvé (Zenodo 10.5281/zenodo.25269290, 16 décembre 2026) utilise des outils voisins pour une autre question.

## Limites, échecs et corrections

- La conjecture du 7 reste ouverte. Le cas m ≤ 6 n'est pas résolu.
- Les explorations m = 4 et m = 5 utilisent un test de positivité en virgule flottante : ce ne sont pas des preuves.
- L'énumération de diamètre au plus 27 regroupe par empreinte de 64 bits, sans recontrôle des distances.
- Le lemme de coprimalité proposé pour l'échelle est réfuté (note 08).
- La voie par dérivée à une variable et la voie des quadruplets modulo 9 ne concluent pas.
- Une annonce antérieure, « m = 5 à exclure », était fausse : m = 5 existe à 9 points.
- Les ressemblances avec les codons et avec l'exposant 9/4 sont traitées comme des coïncidences.

## Prochaine étape

1. Traiter l'échelle pour g = 2 avec deux classes de même taille, en utilisant les coefficients 0 ou 1.
2. Faire relire la note anglaise par un spécialiste.
