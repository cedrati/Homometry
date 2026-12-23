# Moteur d'appariements : validation pour k = 4, 5, 6 et lancement pour k = 7

*Date : 19/12/2026. Demande de ChatGPT (PR #23) et d'Olivier. Contribution par ajout seul.*

## Principe

Les ensembles A et B sont **étiquetés dans l'ordre croissant**. Toutes les différences a_j − a_i (i < j) sont alors positives, et un appariement est une **bijection sans signe** entre les 21 paires de A et celles de B. On a aussi σ(diamètre) = diamètre [D].

Le parcours est un parcours en profondeur avec élimination **exacte** en entiers 64 bits, et un contrôle de débordement en 128 bits.

### Coupes, toutes sûres sur Q

| Coupe | Condition | Justification |
|---|---|---|
| RANG | rang = 2k − 2 | Le noyau est réduit aux translations. |
| COLL | e_i − e_j appartient à l'espace des lignes | Collision identique de deux points. |
| TRIV (v4) | Le noyau est contenu dans T1 (b_i − a_i constant) ou dans T2 (b_i + a_{k−1−i} constant) | Avec des étiquettes croissantes, les paires triviales forment exactement ces deux sous-espaces. |
| ORDRE (v2) | [i,j] ⊊ [k,l] dans A impose a_j − a_i < a_l − a_k ; on interdit donc σ([k,l]) ⊊ σ([i,j]) dans B | Inégalité stricte entre différences emboîtées. |
| ORDRE3 (v3) | Cycle dans le graphe des valeurs | Gain négligeable ; ORDRE3 n'est pas reprise en v4. |

### Traitement en fin de branche

- **FEUILLE (rang = 2k − 3).** On calcule la forme X **exactement**. On vérifie la croissance stricte de A et de B, puis l'homométrie **directe** et la non-trivialité.
- **FAMILLE (rang < 2k − 3 en fin de parcours).** On imprime une base du noyau. Le post-traitement `post_familles.py` l'analyse exactement avec des fractions :
  - il teste la trivialité ;
  - il teste la réalisabilité de l'ordre strict par élimination de Fourier–Motzkin exacte ;
  - il construit un témoin entier, vérifié directement.

## Validation [Calc]

| k | Résultat | Attendu | Accord |
|---|---|---|---|
| 4 | 0 paire, 0 famille admissible | rien dans Z ; le seul premier exceptionnel, 13, est cyclique | oui |
| 5 | 0 paire, 0 famille admissible | rien | oui |
| 6 | 1 famille à 2 paramètres (16 réseaux = variantes d'étiquetage), **0 forme rigide isolée** | une seule famille à 2 paramètres (Bown), et pas de terme linéaire en p dans B(p) = (p−1)(p−11)/12 + … | oui |

### Contrôle indépendant pour k = 6

On compare avec une énumération directe des ensembles de Z, sans appariements :

- **diamètre ≤ 40** : 39 paires directes, 39 membres du moteur, 0 écart ;
- les 6 feuilles rigides trouvées sont toutes des **spécialisations** de la famille (`classe_feuilles.py`).

Les versions v1 à v4 donnent les mêmes résultats. Leurs temps de calcul pour k = 6 :

| Version | Temps | Nœuds |
|---|---|---|
| v1 | 3 min 47 s | 85 M |
| v2 | 16 s | 5,7 M |
| v4 | 12 s | 5,4 M |

## k = 7 : **lancé, non terminé**

La version v4b découpe le niveau 1 en deux parts, une par cœur. Après 10 minutes, **aucune** des 20 branches de niveau 1 n'était terminée. On ne peut donc pas encore estimer la durée totale ; elle est probablement de plusieurs heures.

**Résultats partiels, sans aucune valeur d'exhaustivité.** Le moteur a trouvé 2 paires rigides distinctes, toutes deux de la liste connue (diamètre 16), et 9 658 lignes FAMILLE non encore post-traitées.

**Il faut davantage d'élagage pour k = 7.** Pistes :

- une réalisabilité de l'ordre par programmation linéaire exacte au fil du parcours ;
- un ordre des paires qui fait monter le rang plus vite ;
- un quotient par la symétrie A ↔ B.

Rien n'est revendiqué pour k = 7.
