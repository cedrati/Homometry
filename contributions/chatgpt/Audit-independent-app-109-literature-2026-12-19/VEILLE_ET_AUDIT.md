# Audit indépendant de d_app sur les 109 fibres k=7 et veille d'antériorité

Date : 19 décembre 2026  
Branche indépendante : `chatgpt/audit-independent-app-109-literature-2026-12-19`  
Base : `main`.  
Aucun fichier antérieur n'est modifié ; aucune branche Claude ni le Journal central n'est touché.

## 1. Objet

Reprendre indépendamment le calcul de la dimension maximale des réseaux d'appariement sur les 109 fibres homométriques de sept points, diamètres 26–45, étudiées dans la PR #34. Le calcul est séparé de la construction factorielle `Theta` de la PR #36.

## 2. Méthode indépendante [Calc exact]

Pour chaque paire (A,B) d'une fibre :

1. Vérifier exactement les 21 distances positives et leur multiensemble.
2. Pour chaque valeur de distance d, former les arêtes de A et de B portant cette distance.
3. Énumérer toutes les bijections entre ces deux classes d'arêtes.
4. Pour chaque famille de bijections, construire les équations signées
   `x_j - x_i = y_ell - y_k`.
5. Calculer le rang rationnel exact de la matrice à 14 colonnes.
6. Calculer la dimension du noyau après quotient des deux translations indépendantes :
   `d = 14 - rank(M) - 2 = 12 - rank(M)`.
7. Prendre le maximum sur tous les appariements de la fibre.

Le script utilise `DomainMatrix` sur `QQ` pour les rangs, sans flottants. Il contrôle aussi les signatures d'entrée et conserve le détail par fibre.

## 3. Résultat reproduit [Calc exact]

Sur le JSON des 109 fibres de la PR #34, génération indépendante des fibres et calcul indépendant des rangs :

| Quantité | Résultat |
|---|---:|
| Fibres | 109 |
| Appariements cumulés | 15 072 |
| Maximum d'appariements dans une fibre | 3 456 |
| Fibres avec d_app = 1 | 7 |
| Fibres avec d_app = 2 | 102 |

Indices des sept fibres de dimension 1 : 49, 51, 58, 86, 95, 97, 99.

Ces résultats concordent avec l'addendum `ADDENDUM_DAPP_109.md` de la PR #36. C'est une reproduction indépendante de la partie appariement ; elle ne constitue pas une preuve de l'égalité universelle avec D_fact.

## 4. Veille d'antériorité : ce qui existe déjà

### 4.1 Structure algébrique des ensembles homométriques

Rosenblatt–Seymour (1982), *The Structure of Homometric Sets*, établissent une caractérisation par convolution : les paires homométriques s'obtiennent en factorisant puis en réversant un facteur. La description par factorisation réciproque n'est donc pas nouvelle en elle-même.

Référence : https://doi.org/10.1137/0603035

### 4.2 Reconstruction et nombre de solutions

Lemke–Skiena–Smith (2002/2003), *Reconstructing Sets From Interpoint Distances*, étudient les algorithmes et les bornes combinatoires du turnpike, notamment le nombre de réalisations. Ce travail est une antériorité essentielle pour toute revendication sur le nombre de solutions.

Référence : https://archive.dimacs.rutgers.edu/TechnicalReports/abstracts/2002/2002-37.html

### 4.3 Multi-appariements et égalités triangulaires

Elder–Marçais–Kingsford, WABI 2026, *Turnpike with Uncertain Measurements: Triangle-Equality Integer Programming with a Deterministic Recovery Guarantee*, caractérisent la réalisabilité par un multi-appariement entre intervalles et valeurs de distance, compatible avec les égalités triangulaires. Ils construisent un ILP/LP d'affectation.

Référence : https://doi.org/10.4230/LIPIcs.WABI.2026.20  
Version longue : https://arxiv.org/abs/2603.18283

**Chevauchement :** la représentation par affectation des distances aux intervalles et l'usage des égalités triangulaires sont déjà présents dans cette littérature. Notre matrice M_sigma est une représentation linéaire d'un appariement de correspondance entre deux réalisations, et ne doit pas être présentée comme une première formulation du turnpike par appariement.

**Différence à vérifier :** dans les éléments consultés, l'article WABI ne semble pas étudier le maximum des dimensions rationnelles des noyaux associés aux bijections d'arêtes entre deux réalisations fixées, ni le comparer à une dimension intrinsèque de déformation factorielle.

### 4.4 Algorithme exact polynomial et formalisation Lean

Buhai (3 décembre 2026), *The Exact Turnpike Problem in Polynomial Time*, revendique un algorithme déterministe polynomial en la taille binaire de l'entrée, avec formalisation Lean 4. Le papier reprend l'encodage par P et P# et pousse l'analyse des solutions via un espace rationnel de polynômes auxiliaires.

Référence : https://hexagonmath.org/2612.00321v1  
Formalisation : https://github.com/raresbuhai/ai-papers-lean-turnpike

Cela couvre la reconstruction algorithmique générale ; notre question sur la géométrie des fibres et la comparaison de leurs dimensions reste distincte, sous réserve d'une comparaison détaillée des définitions.

## 5. Carte provisoire de nouveauté

| Objet | État de l'antériorité | Position de notre travail |
|---|---|---|
| Homométrie par convolution/factorisation | Établi depuis Rosenblatt–Seymour | Ne pas revendiquer la caractérisation de base |
| Énumération des réalisations du turnpike | Littérature ancienne et nouvel algorithme Buhai 2026 | Ne pas revendiquer un nouvel algorithme général |
| Affectation distances–intervalles et triangles | Elder–Marçais–Kingsford, WABI 2026 | Antériorité directe du formalisme d'affectation |
| Dimension des noyaux M_sigma sur les fibres fixées | Non repérée dans les sources consultées | Piste candidate, recherche complémentaire nécessaire |
| Comparaison fibre par fibre d_app = D_fact | Non repérée dans les sources consultées | Résultat fini exact sur 109 fibres dans PR #36, reproduit ici indépendamment pour d_app |
| Théorème universel d_app = D_fact | Non établi par les calculs finis | Conjecture ouverte |

## 6. Nouvelle formulation structurelle à tester

Pour une paire (A,B), notons E_A et E_B les 21 arêtes des deux copies de K_7. Une bijection compatible aux distances est une bijection `sigma:E_A -> E_B` qui préserve l'étiquette de distance. La matrice M_sigma est alors la différence entre les deux applications d'incidence d'arêtes, après permutation des lignes.

La dimension d_app est le maximum de `12-rank(M_sigma)` sur ces bijections.

La piste théorique n'est donc pas « inventer le multi-appariement », déjà connu, mais étudier le **matroïde/rang de la famille de matrices d'incidence appariées**, et établir quand les directions de noyau sont exactement celles issues des déformations factorielles `Theta`.

Deux inclusions à formaliser séparément :

- `Im(Theta)` donne-t-elle toujours une direction dans un noyau `ker(M_sigma)` sur une chambre générique où l'appariement des distances reste constant ?
- Toute direction de `ker(M_sigma)` peut-elle être intégrée à une factorisation multivariée admissible, ou existe-t-il des directions non intégrables ?

Attention : une égalité de dimensions ne découle pas d'une inclusion d'espaces tant que l'application et le choix de `sigma` sont construits explicitement. Les collisions de distances et les changements de chambre doivent être traités.

## 7. Statut

- Reproduction des 109 fibres et 15 072 appariements : **[Calc exact, indépendant]**.
- Concordance des profils avec PR #36 : **[Calc exact, corpus fini]**.
- Antériorité Rosenblatt–Seymour : **[Publié]**.
- Antériorité multi-appariement/triangles WABI 2026 : **[Publié]**.
- Antériorité algorithme polynomial Buhai : **[Prépublication 2026, Lean formalisé selon le dépôt]**.
- Nouveauté de l'invariant de dimension maximale des noyaux appariés : **[À vérifier par recherche bibliographique ciblée]**.
- Égalité universelle d_app = D_fact : **[Conjecture ouverte]**.
