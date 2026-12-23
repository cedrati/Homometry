# Au moins quatre triplets séparent deux jumeaux

Olivier Cedrati, avec Claude (Anthropic) et ChatGPT (OpenAI). 23 décembre 2026. Version à auditer.

**Théorème.** Si A et B sont deux ensembles finis d’entiers homométriques et non congruents, alors m(A, B) ≥ 4. La valeur 4 est atteinte à 9 points.

**Statut.** Toute la preuve est vérifiée en Lean, sauf un résultat déjà connu : deux ensembles ayant les mêmes triplets sont congruents. Aucun humain indépendant ne l’a relue.

## 1. Notations

On écrit `A = PQ` et `B = PQ°`, avec P et Q à coefficients entiers et `P°(x) = P(1/x)`. On pose `⟨f⟩ = f(x) f(y) f(z)` avec `xyz = 1`. L’écart des triplets est un produit, et non une somme :

`D = (⟨A⟩ + ⟨A°⟩) − (⟨B⟩ + ⟨B°⟩) = (⟨P⟩ − ⟨P°⟩)(⟨Q⟩ − ⟨Q°⟩)`.

C’est le théorème 1 de la note principale, vérifié en Lean. Un triplet d’écarts p et q est noté {p, q}. Après suppression des triplets communs, il reste m triplets dans A et m dans B. Aucun type ne figure des deux côtés.

## 2. Le lemme de parité

**Lemme.** Parmi les 6m nombres 2p + q, p + 2q et |p − q|, pris sur les 2m triplets restants {p, q} de A et de B, chaque valeur non nulle apparaît un nombre pair de fois.

**Preuve.**

1. On pose x = y = w et z = 1/w². Alors ⟨P⟩ devient P(w)² P(w⁻²), et ⟨P°⟩ devient P(w⁻¹)² P(w²).
2. Pour tout polynôme à coefficients entiers, P(w)² ≡ P(w²) modulo 2. Donc ⟨P⟩ − ⟨P°⟩ ≡ P(w²) P(w⁻²) − P(w⁻²) P(w²) = 0 modulo 2. Il en va de même pour Q.
3. Le produit D est donc nul modulo 4 en ce point.
4. On calcule D autrement. Les termes de ⟨A⟩ et de ⟨B⟩ qui utilisent un point répété ne dépendent que des distances, donc ils s’annulent. Un triplet de points a, b, c donne w^(a + b − 2c) pour chaque choix de c, et chacun est compté deux fois. En ajoutant le miroir, le triplet {p, q} contribue `2 Σ (w^v + w^(−v))`, où v parcourt 2p + q, p + 2q et |p − q|.
5. On divise par 2. La somme de ces termes, avec le signe + pour A et − pour B, est nulle modulo 2. Les signes ne comptent plus. Le coefficient de w^v, pour v > 0, est le nombre d’apparitions de v. Il est donc pair. ∎

## 3. Réduction à un nombre fini de systèmes

Le lemme s’ajoute à la condition déjà connue : les 3m côtés des triplets restants de A et les 3m côtés de ceux de B forment le même multiensemble.

Prenons m = 3. Les inconnues sont les six écarts des triplets de A, tous strictement positifs.

1. **Les côtés.** Les neuf côtés de A se répartissent en trois triplets pour B. Dans chacun, un côté est la somme des deux autres. Il y a 280 répartitions et 27 choix du grand côté, soit 7 560 systèmes linéaires. Tous les cas y sont, quelle que soit la taille.
2. **La parité.** On choisit une valeur qui apparaît un nombre impair de fois. D’après le lemme, elle est nulle ou égale, au signe près, à une autre valeur de la liste. Chaque choix ajoute une équation indépendante, donc la dimension baisse d’une unité. L’arbre des cas est fini.
3. **La fin d’une branche.** Une branche s’arrête dans l’un de ces cas : la parité est impossible, A et B ont un type commun, ou une longueur est forcée à être négative ou nulle. Toute autre fin serait une solution.

| m | Systèmes | Classes à symétrie près | Solutions |
| --- | --- | --- | --- |
| 2 | 90 | 18 | 0 |
| 3 | 7 560 | 219 | 0 |

Le calcul utilise des fractions exactes. Il n’y a donc pas de solution pour m = 3. Les cas m = 0, 1 et 2 sont exclus dans la note principale.

**La valeur 4 est atteinte** par {0, 1, 2, 3, 4, 6, 7, 8, 11} et {0, 1, 4, 5, 6, 7, 8, 9, 11}. Les triplets restants sont {1,5}, {1,9}, {2,4}, {3,8} d’un côté et {1,2}, {1,8}, {4,6}, {5,6} de l’autre. ∎

## 4. Contrôles

- Un second programme, en entiers exacts et avec une autre méthode de réduction, trouve les mêmes 219 classes. Il laisse 51 familles sans contrôler le signe des longueurs. Le premier programme montre que toutes sont impossibles.
- Une recherche directe, avec tous les côtés jusqu’à 30, donne 22 360 configurations qui vérifient la condition des côtés. Aucune ne vérifie la parité.
- Les 234 paires homométriques de diamètre au plus 17 vérifient toutes la parité, comme l’exige le lemme.

### Certificats

Chaque branche porte maintenant sa justification en nombres entiers. Le programme `verifie.py` ne résout aucun système. Il refait des additions et des multiplications, et contrôle qu’aucune branche ne manque.

- **Certificat 1.** Il suit les 219 classes, avec 2 141 nœuds. Le vérificateur reconstruit aussi les 7 560 systèmes et contrôle que chacun se ramène à une classe certifiée.
- **Certificat 2.** Il suit un autre arbre, sans réduction par symétrie, avec 88 626 nœuds. Les triplets y sont écrits avec p ≤ q et rangés par somme p + q décroissante, dans A comme dans B. On part de deux faits : les plus grands côtés de A et de B sont égaux, et les sommes des côtés sont égales.

Deux sortes de feuilles suffisent, et chacune est une contradiction :

1. une somme à coefficients positifs de longueurs strictement positives, et éventuellement de quantités positives ou nulles, vaut zéro ;
2. un triplet de A est égal à un triplet de B.

Les deux certificats sont acceptés. Sur 300 modifications au hasard du premier, 299 sont rejetées. La dernière change seulement le multiplicateur d’une égalité 0 = 0, qui reste valable. Une classe retirée est détectée.

Des falsifications ciblées complètent ce test : signe changé, coefficient modifié, branche supprimée, branches permutées, indice négatif, égalité à multiplicateur nul. Les 462 essais, répartis sur les deux certificats, sont tous rejetés.

### Vérification en Lean

Le théorème `Trois.trois_impossible` est vérifié en Lean 4, sans `sorry` ni `native_decide`, avec les seuls axiomes standards. Il dit ceci : deux collections de trois triplets, écrits avec 0 < p ≤ q, sans type commun, ne peuvent pas avoir les mêmes côtés et vérifier la parité du lemme. Aucune taille n’est bornée.

La correction du contrôleur est elle-même démontrée en Lean. Le noyau parcourt ensuite les 88 626 nœuds du certificat 2.

Le théorème `Trois.au_moins_quatre` réunit toutes les étapes. Il part de deux ensembles finis d’entiers, de même nombre de points et de mêmes distances. Il conclut que leurs triplets non orientés coïncident, ou qu’au moins 4 triplets de A manquent dans B. **Il ne suppose plus l’écriture A = PQ, B = PQ°.**

**Preuve sans factorisation du lemme de parité.** On pose N(w) = A(w) A(1/w), qui ne dépend que des distances. On écrit A(w)² = A(w²) + 2e(w). Alors :

`A(w)² A(1/w²) + A(1/w)² A(w²) = N(w²) + N(w)² − 4 e(w) e(1/w)`.

Modulo 4, le membre de gauche est donc le même pour A et pour B. La suite de la preuve de la section 2 ne change pas.

| Étape | Statut |
| --- | --- |
| Lemme de parité, mêmes côtés dans A et B | Lean |
| Cas m = 1, 2 et 3 | Lean |
| Mêmes triplets implique congruents (m = 0) | à la main ; résultat connu |

## 5. Et pour le 7 ?

Les valeurs m = 4, 5 et 6 existent toutes à 9 points. Il ne faut donc pas les exclure, mais montrer qu’elles forcent n = 9. La conjecture m ≥ 7 pour n ≥ 10 équivaut à ceci : si m ≤ 6, alors n ≤ 9.

**Ce que laisse la parité** (calculs sans borne sur la taille, avec un test de positivité en virgule flottante) :

| m | Configurations isolées, à l’échelle près | Familles à deux paramètres |
| --- | --- | --- |
| 3 | 0 | 0 |
| 4 | 3 | 5 |
| 5 | 19 | 6 au plus |

Un premier calcul donnait 5 configurations isolées pour m = 4. Deux d’entre elles ne réapparaissent pas dans la liste séparée du second calcul ; il reste à vérifier qu’elles appartiennent aux familles.

**Lemme du diamètre.** Si A et B sont homométriques et non congruents, le plus grand côté des triplets restants est égal au diamètre de A.

**Preuve.** On place A et B dans \[0, N\], avec leurs extrémités en 0 et N. On note `P*` le polynôme P lu à l’envers. Les triplets de côté N sont les {x, N − x}, avec x entre 0 et N. Leur comptage dans A et dans B diffère selon `A + A* − B − B* = (P − P*)(Q − Q*)`. Si aucun triplet de côté N ne restait, ce produit serait nul. Alors P ou Q serait symétrique, et A et B seraient congruents. ∎

**Conséquence.** Une configuration isolée fixe le diamètre, une fois l’échelle choisie. Il ne reste alors qu’un nombre fini d’ensembles à examiner.

**Contrôle.** Sur les 26 209 paires de diamètre au plus 27, le lemme est toujours vérifié. Toutes les paires avec m ≤ 6 ont exactement 9 points : 15 avec m = 4, 6 avec m = 5 et 994 avec m = 6.

Pour démontrer la conjecture m ≥ 7 à partir de 10 points, il reste à :

1. montrer que, si tous les côtés restants sont multiples de g, alors les ensembles le sont aussi (jamais contredit sur les 26 209 paires) ;
2. traiter les familles à deux paramètres pour m = 4 et m = 5 ;
3. traiter m = 6, où les familles auront davantage de paramètres.

Ces trois points sont ouverts. L’unicité de la famille à sept triplets est une question distincte, ouverte elle aussi.

## 6. Correction d’un calcul antérieur

Le premier calcul annonçait 3 635 configurations jusqu’au côté 20. Il ignorait celles dont tous les côtés ont un diviseur commun. Le nombre complet est 3 775. La preuve ci-dessus ne dépend plus de ce calcul.
