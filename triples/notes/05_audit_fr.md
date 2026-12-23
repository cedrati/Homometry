# Audit des propositions 1 à 3 et du filtre

> *Working note in French. For the main result in English, see [note 01](01_main_note.md).*

Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI). 23 décembre 2026.

**Verdict.** Les trois propositions sont correctes après trois corrections d’énoncé. L’injectivité est fausse quand q₁ = q₂, et vraie dès que q₁ ≠ q₂. Chaque étape du filtre est nécessaire, aucune n’est heuristique, mais l’ensemble n’est pas suffisant. Le résultat numérique reste limité à des envergures finies : il ne démontre pas m ≥ 7.

**Statut.** Preuves à la main, sans relecture humaine et sans Lean, sauf la classification des bords, déjà en Lean.

## Conventions

- Le miroir est noté `F°` : on remplace chaque variable par son inverse. Ainsi `V°(z) = V(1/z)`.
- On travaille avec des polynômes de Laurent en x, y, z soumis à `xyz = 1`, donc en y et z avec `x = 1/(yz)`. Cet anneau est intègre.
- Pour un polynôme f d’une variable, `⟨f⟩ = f(x) f(y) f(z)`.
- `δ = (1 − x)(1 − y)(1 − z)`. Comme xyz = 1, on a `δ° = −δ`.
- `V[i]` désigne le coefficient de z^i dans V, et D le degré de V.
- `T_A = ⟨A⟩` et `Δ = T_A + T_A° − T_B − T_B°`.
- Le niveau d’un monôme x^a y^b z^c est `max(a, b, c) − min(a, b, c)`. Il ne dépend pas de l’écriture choisie.

## Lemme 0 : d’où viennent V, q₁ et q₂

On part de deux ensembles A et B homométriques, commençant en 0, de même longueur, à bords fixes et à bloc plein assez long. On écrit

`(1 − z) A = a(z) − z^M b°(z)` et `(1 − z) B = a′(z) − z^M b′°(z)`,

où a, b, a′, b′ sont entiers, de coefficient constant 1. Le bloc plein impose a(1) = b(1) = a′(1) = b′(1) = 1.

La classification des bords, vérifiée en Lean, donne `ab = a′b′` et, quitte à remplacer B par son miroir, `aa° = a′a′°` et `bb° = b′b′°`.

**Affirmation.** Il existe V, q₁, q₂ entiers tels que, à une puissance de z près, `a = V q₁`, `a′ = V° q₁`, `b = V° q₂`, `b′ = V q₂`.

**Preuve.**

1. Les polynômes a et a′ sont primitifs, car ils valent 1 en 1. Soit w leur pgcd dans ℤ\[z\], a = wv et a′ = wv′, avec v et v′ premiers entre eux.
2. De aa° = a′a′° on tire vv° = v′v′°. Donc v divise v′° et réciproquement : v′ = ± v° à une puissance de z près.
3. En z = 1, w(1)v(1) = 1 et ± w(1)v(1) = 1. Le signe est donc +.
4. De ab = a′b′ on tire v b = v° b′. Comme v et v° sont premiers entre eux, v° divise b. On pose b = v° q₂, d’où b′ = v q₂.
5. On prend V = v et q₁ = w. ∎

On a donc `A = V Q` et `B = V° Q` à translation près, avec `Q = (q₁(z) − z^M q₂°(z)) / (1 − z)`. De plus V(1) q₁(1) = V(1) q₂(1) = 1, donc **q₁(1) = q₂(1) = V(1) = ±1**.

Ce lemme remplace l’hypothèse vague « V est court » de la première note.

## Proposition 3 : les coefficients extrêmes

**Énoncé.** On a V\[0\] = V\[D\] = q₁\[0\] = q₂\[0\] = ±1. Quitte à changer le signe de V et de Q ensemble, ces quatre nombres valent 1. Le coefficient de `⟨V⟩ − ⟨V°⟩` aux points (0, 0, D) est nul.

**Preuve des égalités.** Les quatre bords commencent par 1 :

- a\[0\] = V\[0\] q₁\[0\] = 1 ;
- a′\[0\] = V\[D\] q₁\[0\] = 1, car a′ est V° q₁ ramené à un polynôme ;
- b\[0\] = V\[D\] q₂\[0\] = 1 ;
- b′\[0\] = V\[0\] q₂\[0\] = 1.

Ce sont des entiers, donc tous valent ±1. La première et la deuxième ligne donnent V\[0\] = V\[D\] = q₁\[0\]. La troisième donne q₂\[0\] = V\[D\]. L’égalité V\[0\] = V\[D\] est ainsi **déduite** de A et B, pas supposée.

**Preuve du coefficient nul.** Le coefficient de ⟨V⟩ au point (e₁, e₂, e₃), pris modulo (1, 1, 1), est la somme sur s de V\[s+e₁\] V\[s+e₂\] V\[s+e₃\].

- Au point (0, 0, D), seul s = 0 contribue : V\[0\]² V\[D\].
- Pour ⟨V°⟩, on lit le point opposé (0, 0, −D), équivalent à (D, D, 0). Seul s = 0 contribue : V\[D\]² V\[0\].

La différence est V\[0\] V\[D\] (V\[0\] − V\[D\]) = 0. ∎

**Complément utilisé par le filtre.** Au point (0, j, D), la différence vaut V\[0\] V\[D\] (V\[j\] − V\[D−j\]). Si V n’est pas palindrome, elle est non nulle pour un j. Le niveau maximal de ⟨V⟩ − ⟨V°⟩ est donc exactement D. Si V est palindrome, Δ = 0 et A, B ne sont pas de vrais jumeaux.

**Contrôle.** 2 000 polynômes V aléatoires, aucun échec. Si l’on prend V\[0\] ≠ V\[D\], le coefficient n’est plus nul : l’hypothèse est nécessaire.

## Proposition 1 : la dérivation de g = r E

**Étape 1. Factoriser.** Comme A = VQ et B = V°Q, ⟨A⟩ = ⟨V⟩⟨Q⟩ et ⟨B⟩ = ⟨V°⟩⟨Q⟩. En prenant aussi les miroirs :

`Δ = (⟨V⟩ − ⟨V°⟩)(⟨Q⟩ − ⟨Q⟩°)`.

Une translation multiplie A par z^t, donc ⟨A⟩ par (xyz)^t = 1. Elle ne change rien.

**Étape 2. Développer.** Posons a(t) = q₁(t) et c(t) = t^M q₂°(t). Alors

`δ⟨Q⟩ = (a(x) − c(x)) (a(y) − c(y)) (a(z) − c(z))`.

Les huit termes se rangent en quatre groupes :

| Points pris au bord droit | Contribution |
| --- | --- |
| aucun | `+ ⟨q₁⟩` |
| un, en x | `− x^M q₂°(x) q₁(y) q₁(z)`, et de même en y et en z |
| deux, en y et z | `+ (yz)^M q₂°(y) q₂°(z) q₁(x) = + x^(−M) q₁(x) q₂°(y) q₂°(z)`, et de même |
| trois | `− (xyz)^M ⟨q₂°⟩ = − ⟨q₂°⟩` |

**Étape 3. Ajouter le miroir.** Comme δ° = −δ, on a `δ⟨Q⟩° = − (δ⟨Q⟩)°`. Donc `δ(⟨Q⟩ − ⟨Q⟩°) = G + G°`, où G est la somme des huit termes. Le coefficient de x^M dans G + G° reçoit exactement deux contributions :

- de G : `− q₂°(x) q₁(y) q₁(z)` ;
- de G°, par le miroir du terme en x^(−M) : `+ q₁°(x) q₂(y) q₂(z)`.

Or q₂°(x) = q₂(1/x) = q₂(yz), et de même pour q₁. Le total est −E, avec

`E(y, z) = q₂(yz) q₁(y) q₁(z) − q₁(yz) q₂(y) q₂(z)`.

**Étape 4. Formule complète.** Avec `C = ⟨q₁⟩ + ⟨q₁°⟩ − ⟨q₂⟩ − ⟨q₂°⟩` et `r = (⟨V⟩ − ⟨V°⟩)/δ` :

`Δ = r C − Σ x^M r E − Σ x^(−M) (r E)°`,

où chaque somme porte sur les trois rotations de (x, y, z). C’est une égalité exacte. Les huit termes et leurs miroirs y sont tous, sans omission.

**r est bien un polynôme.** En x = 1, on a yz = 1 et ⟨V⟩ = V(1)V(y)V(1/y) = ⟨V°⟩. Donc 1 − x divise la différence. De même pour 1 − y et 1 − z, et ces trois facteurs sont premiers entre eux. Le numérateur et δ sont tous deux changés de signe par le miroir et invariants par permutation. **r est donc invariant par les six permutations et par le miroir.**

**Étape 5. Séparer.** Soit ρ un majorant du niveau de tous les monômes de rC et de rE. Les centres 1, x^(±M), y^(±M), z^(±M) sont à distance de niveau au moins M deux à deux. **Si M > 2ρ, les sept groupes sont disjoints**, et aucune annulation n’a lieu entre eux.

**Étape 6. Lire les triplets.** Un triplet de points s₁, s₂, s₃ apparaît dans le groupe x^M dans deux cas : s₁ est au bord droit et les deux autres au bord gauche, ou bien, via le miroir, l’inverse. Dans les deux cas, le monôme est x^M y^i z^j avec i = M − |s₁ − s₂| et j = M − |s₁ − s₃|. Un long triplet, de longs côtés ℓ et ℓ′, donne donc exactement `y^i z^j + y^j z^i` avec i = M − ℓ et j = M − ℓ′. D’où

**`Σ_A (y^i z^j + y^j z^i) − Σ_B (y^i z^j + y^j z^i) = − r E`.**

Les longs triplets communs à A et à B se simplifient. Le groupe central r C contient les petits triplets. On obtient aussi `m = |rC|/24 + |rE|/4`, où |·| est la somme des valeurs absolues des coefficients.

**Correction de la note.** L’étiquette naturelle est M − ℓ, et non ℓ. Numéroter par ℓ revient à retourner la boucle. Comme le programme énumère chaque boucle et sa retournée, et teste les deux signes, le filtre reste correct. Une survivante est définie à retournement et échange de A et B près.

**Contrôle.** L’identité de l’étape 4 a été vérifiée exactement sur 300 triplets (V, q₁, q₂) aléatoires à coefficients entiers.

## Proposition 2 : reconstruire q₁ et q₂

**Énoncé corrigé.** Soient q₁, q₂ des polynômes entiers avec q₁(0) = q₂(0) = 1.

- E = 0 si et seulement si q₁ = q₂. Dans ce cas, E ne donne **aucune** information sur q₁.
- Si E ≠ 0, E détermine le couple ordonné (q₁, q₂) de façon unique.

**Cas d = q₁ − q₂ = 0.** On a E(y, 0) = q₁(y) − q₂(y) = d(y). Donc E = 0 entraîne d = 0, et la réciproque est immédiate.

**Contre-exemple à l’énoncé sans condition :** (1, 1) et (1 + t, 1 + t) donnent tous deux E = 0. Ce cas ne concerne pas de vrais jumeaux : si q₁ = q₂, alors C = 0 et E = 0, donc Δ = 0.

**Coefficient de z^k.** Supposons d ≠ 0 et soit k son premier exposant. On a k ≥ 1, car d(0) = 0. Notons q = q₂, d\[k\] le coefficient de tête bas de d, et Ek le coefficient de z^k dans E. Comme q₁\[i\] = q\[i\] pour i < k et q₁\[k\] = q\[k\] + d\[k\] :

- le premier terme de E donne `(q + d)(q[k] + d[k] + S + q[k] y^k)` ;
- le second donne `q (q[k] + S + (q[k] + d[k]) y^k)` ;
- avec `S = Σ q[i] q[k−i] y^i` pour i de 1 à k − 1.

La différence est

`E[k](y) = d[k] (1 − y^k) q(y) + d(y) · (q[k] + d[k] + S(y) + q[k] y^k)`.   (F)

**Récurrence.** Notons e\_j le coefficient de y^j dans E\[k\].

1. **j < k.** Le second terme de (F) commence en y^k. Donc `e_j = d[k] q[j]`, ce qui donne q\[0\], …, q\[k−1\].
2. **j = k.** On a `e_k = d[k](q[k] − 1) + d[k](q[k] + d[k])`, donc `q[k] = (e_k + d[k] − d[k]²) / (2 d[k])`.
3. **j > k.** La parenthèse de (F) est maintenant connue. Posons R = E\[k\] − d · (parenthèse). Alors `q[j] = q[j−k] + R[j]/d[k]`.

**Unicité.** Chaque formule est une conséquence nécessaire de (F). Deux couples ayant le même E ≠ 0 ont le même d, le même k, puis les mêmes coefficients un par un. Ils sont égaux. ∎ L’argument vaut sur tout corps de caractéristique différente de 2.

**Borne sur le degré.** Soient n₁ et n₂ les degrés de q₁ et q₂. **Le degré de E en y est exactement n₁ + n₂** si q₁ ≠ q₂.

En effet, le coefficient de y^(n₁+n₂) vaut `q₁[n₁] q₂[n₂] (z^n₂ q₁(z) − z^n₁ q₂(z))`. Si n₁ = n₂, la parenthèse est z^n₁ d(z) ≠ 0. Sinon, ses deux termes commencent à des exposants différents, car q₁(0) = q₂(0) = 1. Elle est non nulle.

Donc n₁ et n₂ sont au plus deg\_y(E). La borne du programme, N = deg\_y(E) + deg\_z(E) + 2, est suffisante et plus large que nécessaire.

**Correction du programme.** Il calcule le seul candidat possible, puis vérifie l’égalité exacte avec E. Il ne peut donc ni manquer une solution, ni en accepter une fausse.

**Signe et monôme.** Échanger q₁ et q₂ change E en −E. Comme E(y, 0) = d(y) ≠ 0 et E(0, z) = d(z) ≠ 0, E n’est divisible ni par y ni par z : la normalisation par un monôme ne perd rien.

**Recherche de contre-exemples.**

| Degré au plus | Coefficients au plus | Couples testés | Collisions avec E ≠ 0 |
| --- | --- | --- | --- |
| 2 | 4 | 6 561 | 0 |
| 3 | 2 | 15 625 | 0 |
| 5 | 1 | 59 049 | 0 |

Tous les cas E = 0 trouvés ont q₁ = q₂, comme prévu.

## Audit du filtre

« Nécessaire » signifie : toute boucle provenant de vrais jumeaux à long bloc plein passe l’étape.

| Étape | Nécessaire ? | Raison |
| --- | --- | --- |
| Boucle disjointe | oui | on ne garde que la différence nette |
| Boucle équilibrée | oui | E(y, 1) = 0, car q₁(1) = q₂(1) |
| Directions du polygone | oui | r n’est pas constant et il est invariant |
| Facteur commun modulo p | oui, **sous une condition vérifiée** | voir plus bas |
| Facteur commun exact | oui | r divise g et ses trois rotations |
| Choix de r parmi les diviseurs invariants | oui | tous sont essayés, avec tous les contenus entiers |
| Coin nul | oui | proposition 3 |
| Reconstruction des bords | oui | proposition 2 |
| q₁(1) = q₂(1) = ±1 | oui | bloc plein, lemme 0 |

**Aucune étape n’est heuristique. L’ensemble n’est pas suffisant** : le filtre ne vérifie pas qu’un V existe avec le r trouvé, ni que A et B n’ont que des coefficients 0 et 1. Une acceptation doit être contrôlée séparément, ce qui est fait pour la survivante.

**r n’est pas constant.** Si r était une constante, le niveau maximal de rδ serait 1, donc D = 1 et V = V\[0\](1 + z), palindrome : exclu.

**Le polygone.** Le polygone de Newton de r est invariant par le groupe d’ordre 12. Il n’est pas réduit à un point, donc il a au moins six côtés, dont les directions forment des orbites complètes. Le polygone d’un produit est la somme de Minkowski des polygones. Ces directions se retrouvent donc dans celui de g.

**Le test modulo p.** On remplace y par une valeur y₀ et on calcule modulo p = 2³¹ − 1.

- Les divisions par 1 − x, 1 − y, 1 − z viennent d’identités sur les entiers. Elles restent vraies modulo p.
- La spécialisation de r divise celle des trois rotations. Le seul danger est que r(y₀, z) perde son degré en z.
- Les coefficients extrêmes en z de g sont les produits de ceux de r et de ceux du reste. **Si ceux de g ne s’annulent pas en y₀ modulo p, ceux de r non plus.** Le degré de r est alors conservé et la boucle ne peut pas être rejetée à tort.

Le programme `boucles4.cpp` contrôle cette condition pour chaque boucle testée : **24 284 305 boucles, aucune annulation**. Le rejet modulo p est donc rigoureux ici. Une acceptation modulo p peut être fausse, mais elle est ensuite contrôlée sur les entiers.

**Deux contrôles indépendants.**

- Un second point y₀ donne exactement les mêmes 15 465 boucles.
- Un programme Python séparé, sans polygone ni calcul modulo p, a traité 11 010 boucles sur les entiers. Il donne les mêmes survivantes que le programme C++ dans les 23 cas comparés.

**Défaut corrigé.** Dans `final.py`, les divisions exactes ne vérifiaient pas que le reste était nul. `final2.py` le vérifie à chaque fois. Aucun reste non nul n’a été trouvé et la conclusion est inchangée.

## Bilan reproductible

| Étape | 2 longs | 3 longs | 4 longs | 5 longs |
| --- | --- | --- | --- | --- |
| Envergures | 2 à 15 | 2 à 15 | 2 à 15 | 2 à 11 |
| Boucles équilibrées et disjointes | 1 365 | 200 655 | 35 035 455 | 136 174 500 |
| Polygone admissible | 49 | 15 688 | 3 481 349 | 20 787 219 |
| Facteur commun | 14 | 240 | 6 649 | 8 562 |
| Divisible par un r invariant | 14 | 240 | 6 649 | 8 562 |
| r sans coin | 0 | 11 | 5 | 11 |
| Bords entiers | 0 | 0 | 0 | 1 |
| q₁(1) = q₂(1) = ±1 | 0 | 0 | 0 | **1** |

Un seul long triplet de chaque côté est impossible à toute envergure : deux traits ayant les mêmes extrémités sont égaux. Zéro long triplet est impossible aussi, car E = 0 donne Δ = 0.

**Empreintes SHA-256**

- boucles3.cpp : `ac123edb6a38bb97ab37d402ad168049d0390902e84ab3d0fb7d3132281682a6`
- boucles4.cpp : `3c7e57b7be3c7d2a0b5a50320d7ec7d45c38099dff59be1587edc07df522cd00`
- inverse.py : `716091c65995d89ef0f43b9987234f3bb583f38e0ff252caee3d1e206897b325`
- final2.py : `c5f8b5f7c8837edb4cb2214d51fcef105a37d3ec06703303642d2bf230b7f717`
- Boucles après le facteur commun, triées (r\_all.txt) : `7c5a46d5c76b7cb3a105534891e03462fbcb947c11b87f6e83c64cba35154350`
- Sortie finale (final2.out) : `f9d17de8d78fd52cf66af0b5dba9d2a13fee470cb5b667d36440268c7dd08d31`

L’énumération n’a pas de fichier d’entrée : ses seuls paramètres sont le nombre de longs et l’envergure.

## La survivante à cinq longs

- **Envergure :** 10. Étiquettes 0, 1, 3, 4, 6, 7, 9, 10.
- **Traits d’un côté :** {0,4}, {1,3}, {3,7}, {6,10}, {7,9}.
- **Traits de l’autre :** {0,7}, {1,9}, {3,4}, {3,10}, {6,7}.
- **Symétrie :** la boucle est égale à sa retournée i → 10 − i.
- **Facteur :** `r = y + z + yz³ + y³z + y³z⁴ + y⁴z³`, avec r(1, 1) = 6.
- **Petit morceau :** `V = 1 − z² + z³`. Son r est bien celui-là, au signe près. D = 3, égal au niveau maximal trouvé.
- **Bords :** q₁ = 1 et q₂ = 1 − t³ + t⁶, ou l’échange des deux.
- **Jumeaux :** pour M de 9 à 59, `VQ` et `V°Q` n’ont que des coefficients 0 et 1. Pour les 47 valeurs où n = M − 3 est au moins 10, ce sont exactement les ensembles de la famille des sept triplets, et m = 7.

## Ce que l’audit autorise à dire

**On peut dire :** parmi les jumeaux à bloc plein assez long, aucun n’a 1 à 4 longs triplets différents d’envergure au plus 15. Avec 5 longs d’envergure au plus 11, la seule boucle possible est celle de la famille.

**On ne peut pas dire** que m ≥ 7 est démontré, même pour les jumeaux à long bloc. Il manque :

1. une borne sur l’envergure ;
2. le cas de 6 longs sans petit triplet ;
3. un seuil explicite pour « assez long » ;
4. les jumeaux sans long bloc plein.
