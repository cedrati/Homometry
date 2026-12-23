# Compléments : dimensions, contre-exemple plan, échelle, chaînes

Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI). 23 décembre 2026.

**Statut : arguments écrits à la main et calculs finis. Rien de ce document n'est vérifié en Lean, ni relu par un humain.**

## 1. Passage à toute dimension

**Énoncé (à la main, à partir du résultat Lean sur ℤ).** Soient A et B deux ensembles de n points de ℝ^d ayant les mêmes *vecteurs* de différence au signe près, avec multiplicités. Alors leurs triplets sont les mêmes (à translation et symétrie centrale près), ou bien au moins 4 triplets de A manquent dans B.

**Argument.** Seul un nombre fini de vecteurs intervient : les différences et leurs combinaisons à signes ±.

1. Le groupe engendré par ces vecteurs est de type fini et sans torsion, donc isomorphe à un ℤ^r.
2. On choisit un morphisme L : ℤ^r → ℤ qui ne s'annule sur aucun de ces vecteurs non nuls. C'est possible, car on n'évite qu'un nombre fini d'hyperplans.
3. L(A) et L(B) sont alors des ensembles d'entiers de même taille et de mêmes distances. Deux triplets ont la même image si et seulement s'ils ont les mêmes côtés vectoriels, au signe global près.
4. On applique le résultat entier. ∎

La conjecture du 7 est donc équivalente en toute dimension, **pour cette hypothèse sur les vecteurs**.

## 2. Avec les longueurs seules, c'est faux dans le plan

```text
A = {(0,0), (0,1), (0,2), (1,3)}
B = {(0,0), (0,1), (1,1), (1,3)}
```

Les carrés des distances sont 1, 1, 2, 4, 5, 10 dans les deux cas. Les triplets, en carrés de distances, sont :

| A | B |
| --- | --- |
| (1, 1, 4) | (1, 1, 2) |
| (1, 2, 5) | (1, 4, 5) |
| (1, 5, 10) | (1, 5, 10) |
| (2, 4, 10) | (2, 4, 10) |

Deux triplets seulement diffèrent. L'hypothèse sur les vecteurs ne peut donc pas être remplacée par une hypothèse sur les longueurs. Script : `../calculs/echelle/plan.py`.

**Sur un cercle, c'est faux aussi** : {0,1,4,6} et {0,1,3,7} dans ℤ/12 diffèrent par 2 triplets.

**Trois dimensions d'espace et une de temps.** L'énoncé de la partie 1 s'applique à ℝ⁴ si l'on connaît les vecteurs de différence. Il ne dit rien si l'on connaît seulement les intervalles de Minkowski. Aucun lien physique n'est établi ; ce cas reste **ouvert**.

## 3. Le problème d'échelle (ouvert)

**Question.** Si tous les côtés des triplets restants sont multiples de g, les ensembles A et B sont-ils, à translation près, formés de multiples de g ?

**Constat.** Jamais contredit sur les 26 209 paires de diamètre au plus 27. Ce n'est pas une preuve.

**Dérivation par classes (à la main).** On écrit A = A₀ + … + A_{g−1} selon les restes modulo g, avec n_t = A_t(1). On pose C_{s,t}(x) = A_s(x)·A_t(1/x). Les triplets dont un côté n'est pas multiple de g se compensent entre A et B. En posant y = 1 dans cette égalité, on obtient, pour tout (i, j) ≠ (0, 0) :

```text
Σ_t (n_{t+j} + n_{t+i−j}) · C_{t+i, t}   est la même quantité pour A et pour B.
```

**Cas g = 2.**

- Avec i = 0 et j = 1, la quantité n₁C₀₀ + n₀C₁₁ est commune à A et à B.
- En x = 1, on en tire que n₀n₁ est commun ; les tailles de classes le sont donc aussi, après un décalage éventuel.
- Comme C₀₀ + C₁₁ est aussi commun, si n₀ ≠ n₁ alors C₀₀ et C₁₁ sont communs séparément.
- Si n₀ = n₁, cette voie ne conclut pas : **ouvert**.

**Ce qui ne marche pas.**

- Le lemme de coprimalité proposé par ChatGPT est **réfuté**.
- Pour des polynômes à coefficients entiers, l'énoncé est **faux** : 2 141 contre-exemples trouvés, à coefficients entre −2 et 2, pour g = 2 et des degrés au plus 7. Aucun n'est un ensemble (coefficients 0 ou 1).
- Aucun contre-exemple n'a été trouvé avec des coefficients −1, 0, 1, jusqu'au degré 12 pour g = 2, 3, 5 et jusqu'au degré 11 pour g = 7.
- Évaluer en y = −1, ou dériver en y, n'apporte rien de nouveau.

Toute preuve doit donc utiliser que les coefficients valent 0 ou 1. **Piste** : cette contrainte équivaut, pour des entiers, à Σc² = Σc, comme dans la méthode de Ljunggren et Filaseta (voir arXiv 2508.12242).

Scripts : `../calculs/echelle/join.cpp` et `join2.cpp`.

## 4. Chaînes binaires

**Calcul.** Parmi les chaînes binaires de longueur au plus 14, il n'existe de chaînes confondues par les compositions de leurs morceaux (au retournement près) qu'aux longueurs 8, 11 et 14. En ajoutant les paires de morceaux voisins, le nombre minimal de différences est respectivement 6, 12 et 12. Constat fini, sans énoncé général. Script : `../calculs/cercle_et_chaines/chaines.py`.

## 5. Quadruplets

**Énoncé (à la main).** Si m triplets restent, au moins m(n−3)/4 quadruplets diffèrent, donc au moins n−3 dès que m ≥ 4. En effet, chaque triplet appartient à n−3 quadruplets et chaque quadruplet contient 4 triplets. Vérifié sur 554 paires.

**Résultat négatif.** Les relations modulo 9 essayées pour les quadruplets sont compatibles avec tous les n de 5 à 30, pour les trois configurations m = 4 testées. Elles ne forcent donc pas n = 9.
