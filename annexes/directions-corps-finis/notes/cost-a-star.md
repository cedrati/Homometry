# PR-16 — Mesures de coût A*

**Statut : [Calc].** Résultats numériques rapportés ; sources et calculs bruts non rejoués lors de l'initialisation.

Moteur annoncé : `astar_cout.cpp`, incluant `evaluate_ref.inc` sans modification. Corps \(p\in\{17,19,23,29\}\), supports de tailles 3, 4 et 5. 1 249 692 suppressions de droites actives libres auraient été testées sans différence de coût ou de spectre.

## Coûts moyens
Chaque cellule : avec actives libres / sans actives libres (rapport).

| p | s=3 | s=4 | s=5 |
|---|---:|---:|---:|
| 17 | 48,3 / 26,6 (1,8) | 25,4 / 14,9 (1,7) | 16,3 / 9,8 (1,7) |
| 19 | 93,7 / 35,5 (2,6) | 46,5 / 21,9 (2,1) | 29,6 / 15,5 (1,9) |
| 23 | 208,5 / 83,5 (2,5) | 113,7 / 54,7 (2,1) | 75,0 / 41,1 (1,8) |
| 29 | 371,9 / 190,0 (2,0) | 246,2 / 141,2 (1,7) | 194,9 / 118,1 (1,6) |

Association observée : coût moyen avec actives libres environ 1,6 à 2,6 fois supérieur ; aucune causalité n'en découle.

## Maxima rapportés

| p | s=3 | s=4 | s=5 |
|---|---:|---:|---:|
| 17 | 286 | 286 | 680 |
| 19 | 298 | 311 | 969 |
| 23 | 538 | 500 | 1771 |
| 29 | 1026 | 1179 | 1793 |

Pour \(s=5\), \(p=17,19,23\), le maximum égale \(\binom p3\), atteint dans un cas de concurrence totale \(|T|=1\) où toutes les actives sont libres de rang 1. Pour \(s=3\), le maximum observé n'a jamais d'active libre.

## Profils d'arcs
Condition nécessaire rapportée comme démontrée : pour atteindre \(C=\binom{p-|T|+1}{3}\), chaque \(V_I\) doit être contenu, pour chaque vitesse active \(w_i\), dans une progression arithmétique de pas \(w_i\) et de \(|T|\) termes. Réciproque et expression via les faisceaux à établir.

Sources à importer : `astar_cout.cpp`, `evaluate_ref.inc`, `astar_cout.txt`.
