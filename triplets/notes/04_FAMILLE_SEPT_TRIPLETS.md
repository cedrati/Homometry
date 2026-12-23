# Paires homométriques séparées par sept triplets

Dec 22, 2026 · @Olivier Cedrati

Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).

**Résultat.** Il existe des paires d’ensembles d’entiers aussi grandes qu’on veut, avec les mêmes distances, et dont tous les triplets coïncident sauf sept.

**Statut.** Démontré à la main et vérifié en Lean pour toute taille n ≥ 10, hors de la CI du dépôt. Non relu par un humain. Une recherche du 22 décembre 2026, limitée à des extraits, n’a trouvé aucun énoncé équivalent.

## Énoncé

Pour n ≥ 10, on note C l’ensemble formé de 0, des entiers de 3 à n−4, et de n−1, n, n+5. On pose :

- A = C augmenté de 1 et n+1 ;
- B = C augmenté de n−2 et n+4.

Un triplet est décrit par ses deux écarts successifs {p, q}, sans ordre.

**Théorème.** A et B ont n points et le même multiensemble de distances. Leurs multiensembles de triplets ne diffèrent que par les sept triplets suivants de chaque côté.

| Propres à A | Propres à B |
| --- | --- |
| {1, 7} | {2, 2} |
| {1, 7} | {4, 4} |
| {2, n−4} | {1, n−2} |
| {2, n+2} | {1, n+1} |
| {4, n−5} | {7, n−5} |
| {4, n−2} | {7, n−2} |
| {4, n+1} | {8, n−4} |

**Conséquence.** Avec toutes les distances, et n(n−1)(n−2)/6 − 7 triplets de A mal choisis, on ne peut pas exclure B. À l’inverse, le seul triplet {2, n+2} suffit à l’exclure : dans B, les seuls points à distance n+4 sont 0 et n+4, et ni 2 ni n+2 n’appartiennent à B. Le triplet {1, 7}, lui, apparaît aussi dans B dès n = 11, mais deux fois de moins. Cette conséquence n’est pas formalisée en Lean.

## Preuve

Les deux ensembles ne diffèrent que par deux points. Les distances et triplets internes à C se simplifient.

### Distances

Après simplification des termes communs, il reste :

- pour A : n−1, n, n+1 et les entiers de 5 à n−2 ;
- pour B : 5, 6, 7 et les entiers de 8 à n+1.

Les deux listes donnent chacune les entiers de 5 à n+1, une fois chacun.

### Triplets

On compare les triplets contenant au moins un des points ajoutés, selon le nombre de points pris dans le bloc central, de 3 à n−4.

1. **Deux points du bloc.** Ceux qui contiennent 1 (côté A) et n−2 (côté B) se correspondent par le retournement du bloc. Ceux qui contiennent n+1 et n+4 forment deux triangles d’indices décalés de trois crans. Leur différence se réduit à trois lignes et trois diagonales.
2. **Un point du bloc.** Ces triplets forment des lignes {k, x} ou des diagonales {x, s−x}, où x parcourt un intervalle. Les lignes et diagonales de même type ne diffèrent que par un décalage, donc par leurs extrémités.
3. **Aucun point du bloc.** Il reste un nombre fini de triplets, indépendant de n.

En réunissant les extrémités et les termes du point 3, tout se simplifie sauf les sept triplets de chaque colonne. Pour n ≥ 10, aucun triplet d’une colonne ne figure dans l’autre, donc la différence est exactement sept.

## Vérification

- **Lean 4.37.0, Mathlib b19a33db** : le théorème `sept_triplets` du fichier SeptTriplets.lean établit l’énoncé pour tout m = n − 6 ≥ 4. Il n’y a aucun `sorry`, et les seuls axiomes sont propext, Classical.choice et Quot.sound.
- **Calcul indépendant en Python** : égalité des distances et compte de sept, pour chaque n de 10 à 60. Pour n = 9, certains triplets coïncident et il n’en reste que quatre.

## Limites

- Sept n’est pas prouvé minimal. Le cas n = 9 descend déjà à quatre.
- Le théorème porte sur les ensembles d’entiers et les triplets non orientés.
- Radcliffe et Scott (1999) ont montré que la totalité des triplets, à translation près et donc avec leur orientation, détermine un ensemble de la droite. Pour les triplets non orientés utilisés ici, c’est un théorème de Rautenbach et Triesch (Reconstruction up to isometries, Discrete Mathematics 259, 2002, 331–336) : tout ensemble fini de la droite d’au moins 3 points est déterminé à isométrie près. Ici, on mesure à quel point l’écart peut être petit.

## Coût pour distinguer A et B par la lumière

**Modèle.** Chaque point émet une lumière désordonnée, indépendante des autres (amplitude gaussienne complexe). Un cliché est l’image lointaine d’une émission. On détecte en moyenne μ photons par point et par cliché, sans autre bruit.

**Faible lumière : aucune méthode ne fait mieux que n³/μ³** (preuve à la main, non relue, n fixé et μ tendant vers 0).

1. Les probabilités de détecter 0, 1 ou 2 photons à des places données sont exactement les mêmes pour A et B, car elles ne dépendent que des distances. La première différence vient des triplets de photons.
2. Pour trois photons, la densité normalisée g₃ est le permanent d’une matrice hermitienne positive de diagonale 1. Un théorème classique donne donc g₃ ≥ 1.
3. La différence Δg₃ est une somme de modes, un groupe par triplet différent. Pour n ≥ 13, l’égalité de Parseval donne la moyenne de (Δg₃)², égale à 216/n⁶.
4. L’information par cliché (distance du χ²) vaut donc au plus (μn)³/6 · 216/n⁶ = **36 μ³/n³** à l’ordre dominant.

Il faut donc un nombre de clichés d’ordre n³/μ³ au moins. Pour environ 2 % d’erreur, l’approximation gaussienne donne **0,44 n³/μ³**. La méthode des triplets, même sans optimisation, demande environ 0,56 à 0,59 n³/μ³ à μ = 0,1 dans la simulation.

**Forte lumière : le coût n’est plus en n³.** Sans bruit de détection, une somme brute des triplets demande environ 0,2 n³ clichés. Une somme pondérée par le bruit de chaque triplet n’en demande qu’environ 4n :

| Points | Somme brute | Somme pondérée |
| --- | --- | --- |
| 12 | 111 | 33 |
| 40 | 12 500 | 158 |
| 80 | 107 000 | 322 |
| 320 | 6,7 millions | 1 320 |

Ces valeurs sont numériques. L’explication est que des triplets comme {2, n+2} utilisent de grandes distances, présentes très peu de fois, donc peu bruitées. Un cliché parfait analysé en entier suffit même presque toujours (voir la note « Un seul cliché parfait sépare les jumeaux »).

## Antériorité

- **Principe du coût** : connu. Pour des signaux noyés dans le bruit, le premier moment qui distingue deux signaux fixe le nombre d’observations (Perry, Weed, Bandeira, Rigollet, Singer, *The sample complexity of multi-reference alignment*, arXiv 1707.00943).
- **Sept triplets et constante 36** : les recherches des 22 et 23 décembre 2026 n’ont trouvé ni famille infinie équivalente ni ce calcul. Elles portent sur des extraits et ne prouvent pas la nouveauté.
