# Décomposition D4 des triplets minimaux interclasses — V1.0

**Statut : [Calc] post-traitement exact des dimensions déjà archivées ; aucune appartenance à un idéal ni aucun rang matriciel n'a été recalculé.**

**Provenance :** CI run [#245](https://github.com/cedrati/maths/actions/runs/50804897920), terminé `success`, HEAD `d4839570d2d1169d449e1261ce7c12d5adb265629feae6ec0cec25d07f505e31`, artifact `17448073214`. SHA-256 de `interclass-quotient-geometry.json` : `47f6449c354228b4465acdf6f4ebdd9e297f3fc0733908cc7e39e3a68d090b19` ; SHA-256 de `certificate-support-detail.json` : `dfca940ff61ef6af41c088f0307aa2630b5eba75e4c3c0bd60cb0511266a7675`.

- Triplets positifs : **1 396**
- Clés distinctes `(cas, degré, triplet de classes sources)` : **402** (les cibles répétées sont regroupées)
- Classes d'isomorphisme D4 distinctes : **71**
- Multiplicités D4 entières et non négatives : **1 396/1 396**
- Défauts de distributivité cycliques égaux : **1 396/1 396**
- Multiplicités privées égales `a1=a2=a3` : **1 396/1 396**
- Loi binaire `a1=a2=a3∈{0,d−1}` : **1 396/1 396**

## 1. Invariant triangulaire et distributivité

Pour les trois images de classes `U1,U2,U3` dans `Q_T`, on calcule :

\[
\tau=\dim U_1+\dim U_2+\dim U_3
-\dim(U_1\cap U_2)-\dim(U_1\cap U_3)-\dim(U_2\cap U_3)
+\dim(U_1\cap U_2\cap U_3)-\dim Q_T.
\]

C'est le défaut de distributivité
\[
\dim((U_1+U_2)\cap U_3)
-\dim((U_1\cap U_3)+(U_2\cap U_3)).
\]
Les trois permutations donnent la même valeur dans les 1 396 cas.

| `tau` | Triplets (lignes) | Clés source-triple distinctes |
|---:|---:|---:|
| 0 | 1 304 | 352 |
| 2 | 30 | 14 |
| 3 | 30 | 14 |
| 4 | 24 | 14 |
| 5 | 8 | 8 |

- Triplets distributifs (`tau=0`) : **1 304**.
- Triplets non distributifs (`tau>0`) : **92**.
- Aucun cas `tau=1` n'apparaît dans ce corpus.

## 2. Décomposition en indécomposables du carquois D4

On ordonne le vecteur de multiplicité comme
\[
(a_1,a_2,a_3,a_{12},a_{13},a_{23},a_{123},a_\triangle),
\]
où les trois premiers termes sont les composantes propres aux branches, les trois suivants les composantes communes à deux branches seulement, `a123` la composante commune aux trois, et `a△` le bloc triangulaire de dimension centrale 2.

En notant `u_i=dim(U_i)`, `p_ij=dim(U_i∩U_j)`, `t=dim(U1∩U2∩U3)` et `q=dim(Q_T)`, les multiplicités sont calculées par :
- `a123=t`, `a12=p12−t`, `a13=p13−t`, `a23=p23−t` ;
- `a△=u1+u2+u3−p12−p13−p23+t−q` ;
- `a1=u1−p12−p13+t−a△` et permutations cycliques.

La composante complémentaire `a0` de Kac est nulle puisque `Q_T=U1+U2+U3` par construction. Les reconstructions vérifiées pour chaque ligne sont :
- `dim U1 = a1+a12+a13+a123+a△` (et permutations cycliques) ;
- `dim(Ui∩Uj) = aij+a123` ;
- `dim(U1∩U2∩U3) = a123` ;
- `dim Q_T = a1+a2+a3+a12+a13+a23+a123+2a△`.

Les **71 vecteurs** observés sont les **71 classes d'isomorphisme D4** des triplets de sous-espaces à branches étiquetées dans ce corpus. Les **402 clés source-triple** `(cas, degré, triplet de classes sources)` regroupent les lignes ayant des cibles répétées. L'audit confirme que toutes les lignes d'une même clé ont le même vecteur D4 ; le regroupement ne fusionne donc pas des profils D4 distincts. Il ne faut toutefois pas interpréter 402 comme le nombre de triplets cible-source individuels, qui est 1 396.

| Multiplicité | Type indécomposable `(dim centrale ; dim branches 1,2,3)` |
|---|---|
| `a1,a2,a3` | `(1;1,0,0)`, `(1;0,1,0)`, `(1;0,0,1)` |
| `a12,a13,a23` | `(1;1,1,0)`, `(1;1,0,1)`, `(1;0,1,1)` |
| `a123` | `(1;1,1,1)` |
| `a△` | `(2;1,1,1)` |

## 3. Distributivité et asymétrie

- **1 304** triplets sont distributifs (`a△=0`), dont **340** ont des dimensions d'images asymétriques.
- **92** triplets sont non distributifs (`a△>0`) ; ils ont tous `a1=a2=a3=a12=a13=a23=0`.
- Parmi les **1 056** lignes équilibrées (images de même dimension et intersections deux à deux égales à l'intersection triple), **964** sont distributives et **92** non distributives.
- Les 14 cas `collision pure` sont dans le sous-ensemble distributif et se réduisent à la composante commune `a123`.

## 4. Structure des 1 290 cas T3 distributifs

Sur les 1 396 lignes, les trois multiplicités privées sont égales et ne prennent que les valeurs `0` ou `d−1`. Les 1 290 lignes T3 distributives sont exactement celles où elles valent `d−1` ; les 106 autres lignes (92 T3 non distributives et 14 collisions pures) ont les trois multiplicités privées nulles.

Les 1 290 lignes T3 avec `a△=0` satisfont toutes
\[
a_1=a_2=a_3=d-1.
\]
Leur répartition est exhaustive :
- **908** lignes dans la famille dominante décrite ci-dessous ;
- **42** lignes équilibrées mais hors de la formule dominante ;
- **340** lignes asymétriques.

Pour les **340** lignes asymétriques, l'asymétrie provient uniquement des composantes communes à deux branches :
- **313** lignes ont exactement une multiplicité non nulle parmi `(a12,a13,a23)` ;
- **27** lignes en ont exactement deux ;
- aucune n'en a trois.

Les 42 exceptions équilibrées correspondent à **16 arrangements** dans un seul cas k=10, sur six triplets de classes sources. Pour chaque couple (degré, triplet source), `a123` est constant quelle que soit la cible. Les vecteurs sont les suivants (le triplet `(a1,a2,a3)` vaut toujours `(d−1,d−1,d−1)` et les trois composantes par paires sont nulles) :

| Degré d | Multiplicité commune a123 | Nombre |
|---:|---:|---:|
| 4 | 11 | 17 |
| 4 | 13 | 8 |
| 5 | 18 | 9 |
| 5 | 24 | 1 |
| 5 | 25 | 3 |
| 6 | 26 | 3 |
| 6 | 38 | 1 |

À l'inverse, les **92** lignes T3 non distributives ont uniquement `a123` et `a△` non nuls ; les **14** lignes non-T3 de collision pure ont uniquement `a123` non nul.

## 5. Famille dominante

La famille dominante est retrouvée sur **908** lignes : pour `d=3,4,5,6`,
\[
(a_1,a_2,a_3,a_{12},a_{13},a_{23},a_{123},a_\triangle)
=(d-1,d-1,d-1,0,0,0,5(d-2),0).
\]
Elle correspond à trois composantes propres de même multiplicité `d−1`, plus une composante commune de multiplicité `5(d−2)`, sans intersection propre à une paire et sans bloc triangulaire.

## 6. Portée et limites

Ces calculs classent les triplets de sous-espaces associés aux 1 396 positifs dans le corpus fini de 90 configurations. Ils ne prouvent ni l'exhaustivité du corpus ni une formule universelle pour d'autres configurations. La décomposition D4 décrit l'arrangement linéaire des trois images dans chaque quotient, pas à elle seule la provenance des polynômes ni la généralisation du mécanisme de nécessité.

## 7. Références

- V. G. Kac, [*Montecatini lectures on invariant theory*](https://math.mit.edu/~kac/not-easily-available/montecatini.pdf#page=22), Lecture Notes in Mathematics 996 (1983), §1.17 : neuf types indécomposables et équations reliant leurs multiplicités aux dimensions des sous-espaces, intersections et somme.
- L. Hille, [*Koszul algebras and distributive lattices*](https://www.math.uni-bielefeld.de/birep/activities/topics/files/ws05-hille-koszul-algebras-and-distributive-lattices.pdf#page=2), notes WS 2005/06, section 2 : triplets de sous-espaces comme représentations de D4 et critère de distributivité.
- M. Brion, [*Representations of quivers*](https://scarlatti.u-ga.fr/sites/ifmaquette.ujf-grenoble.fr/files/notes_quivers.pdf), 2008, introduction : classification des triplets de sous-espaces par invariants combinatoires finis.
