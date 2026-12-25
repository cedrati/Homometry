# Audit des propositions 1 à 3 et du filtre

> *Working note in French. For the main result in English, see [note 01](01_main_note.md).*

Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI). 23 décembre 2026.

**Verdict.** Les trois propositions sont correctes après trois corrections d’énoncé. L’injectivité est fausse quand $q_{1} = q_{2}$, et vraie dès que $q_{1} \ne q_{2}$. Chaque étape du filtre est nécessaire, aucune n’est heuristique, mais l’ensemble n’est pas suffisant. Le résultat numérique reste limité à des envergures finies : il ne démontre pas $m \ge 7$.

**Statut.** Preuves à la main, sans relecture humaine et sans Lean, sauf la classification des bords, déjà en Lean.

## Conventions

- Le miroir est noté $F^{\circ}$ : on remplace chaque variable par son inverse. Ainsi $V^{\circ}(z) = V(1/z)$.
- On travaille avec des polynômes de Laurent en $x$, $y$, $z$ soumis à $xyz = 1$, donc en $y$ et $z$ avec $x = 1/(yz)$. Cet anneau est intègre.
- Pour un polynôme $f$ d’une variable, $\langle f\rangle = f(x) f(y) f(z)$.
- $\delta = (1 - x)(1 - y)(1 - z)$. Comme $xyz = 1$, on a $\delta^{\circ} = -\delta$.
- $V[i]$ désigne le coefficient de $z^{i}$ dans $V$, et $D$ le degré de $V$.
- $T_{A} = \langle A\rangle$ et $\Delta = T_{A} + T_{A}^{\circ} - T_{B} - T_{B}^{\circ}$.
- Le niveau d’un monôme $x^{a} y^{b} z^{c}$ est $\max(a, b, c) - \min(a, b, c)$. Il ne dépend pas de l’écriture choisie.

## Lemme 0 : d’où viennent $V$, $q_{1}$ et $q_{2}$

On part de deux ensembles $A$ et $B$ homométriques, commençant en 0, de même longueur, à bords fixes et à bloc plein assez long. On écrit

$(1 - z) A = a(z) - z^{M} b^{\circ}(z)$ et $(1 - z) B = a'(z) - z^{M} b'^{\circ}(z)$,

où $a$, $b$, $a'$, $b'$ sont entiers, de coefficient constant 1. Le bloc plein impose $a(1) = b(1) = a'(1) = b'(1) = 1$.

La classification des bords, vérifiée en Lean, donne $ab = a'b'$ et, quitte à remplacer $B$ par son miroir, $aa^{\circ} = a'a'^{\circ}$ et $bb^{\circ} = b'b'^{\circ}$.

**Affirmation.** Il existe $V$, $q_{1}$, $q_{2}$ entiers tels que, à une puissance de $z$ près, $a = V q_{1}$, $a' = V^{\circ} q_{1}$, $b = V^{\circ} q_{2}$, $b' = V q_{2}$.

**Preuve.**

1. Les polynômes a et $a'$ sont primitifs, car ils valent 1 en 1. Soit $w$ leur pgcd dans $\mathbb{Z}[z]$, $a = wv$ et $a' = wv'$, avec $v$ et $v'$ premiers entre eux.
2. De $aa^{\circ} = a'a'^{\circ}$ on tire $vv^{\circ} = v'v'^{\circ}$. Donc $v$ divise $v'^{\circ}$ et réciproquement : $v' = \pm v^{\circ}$ à une puissance de $z$ près.
3. En $z = 1$, $w(1)v(1) = 1$ et $\pm w(1)v(1) = 1$. Le signe est donc +.
4. De $ab = a'b'$ on tire $v b = v^{\circ} b'$. Comme $v$ et $v^{\circ}$ sont premiers entre eux, $v^{\circ}$ divise $b$. On pose $b = v^{\circ} q_{2}$, d’où $b' = v q_{2}$.
5. On prend $V = v$ et $q_{1} = w$. ∎

On a donc $A = V Q$ et $B = V^{\circ} Q$ à translation près, avec $Q = (q_{1}(z) - z^{M} q_{2}^{\circ}(z)) / (1 - z)$. De plus $V(1) q_{1}(1) = V(1) q_{2}(1) = 1$, donc **$q_{1}(1) = q_{2}(1) = V(1) = \pm1$**.

Ce lemme remplace l’hypothèse vague « $V$ est court » de la première note.

## Proposition 3 : les coefficients extrêmes

**Énoncé.** On a $V[0] = V[D] = q_{1}[0] = q_{2}[0] = \pm1$. Quitte à changer le signe de $V$ et de $Q$ ensemble, ces quatre nombres valent 1. Le coefficient de $\langle V\rangle - \langle V^{\circ}\rangle$ aux points $(0, 0, D)$ est nul.

**Preuve des égalités.** Les quatre bords commencent par 1 :

- $a[0] = V[0] q_{1}[0] = 1$ ;
- $a'[0] = V[D] q_{1}[0] = 1$, car $a'$ est $V^{\circ} q_{1}$ ramené à un polynôme ;
- $b[0] = V[D] q_{2}[0] = 1$ ;
- $b'[0] = V[0] q_{2}[0] = 1$.

Ce sont des entiers, donc tous valent $\pm1$. La première et la deuxième ligne donnent $V[0] = V[D] = q_{1}[0]$. La troisième donne $q_{2}[0] = V[D]$. L’égalité $V[0] = V[D]$ est ainsi **déduite** de $A$ et $B$, pas supposée.

**Preuve du coefficient nul.** Le coefficient de $\langle V\rangle$ au point $(e_{1}, e_{2}, e_{3})$, pris modulo $(1, 1, 1)$, est la somme sur $s$ de $V[s+e_{1}] V[s+e_{2}] V[s+e_{3}]$.

- Au point $(0, 0, D)$, seul $s = 0$ contribue : $V[0]^{2} V[D]$.
- Pour $\langle V^{\circ}\rangle$, on lit le point opposé $(0, 0, -D)$, équivalent à $(D, D, 0)$. Seul $s = 0$ contribue : $V[D]^{2} V[0]$.

La différence est $V[0] V[D] (V[0] - V[D]) = 0$. ∎

**Complément utilisé par le filtre.** Au point $(0, j, D)$, la différence vaut $V[0] V[D] (V[j] - V[D-j])$. Si $V$ n’est pas palindrome, elle est non nulle pour un $j$. Le niveau maximal de $\langle V\rangle - \langle V^{\circ}\rangle$ est donc exactement $D$. Si $V$ est palindrome, $\Delta = 0$ et $A$, $B$ ne sont pas de vrais jumeaux.

**Contrôle.** 2 000 polynômes $V$ aléatoires, aucun échec. Si l’on prend $V[0] \ne V[D]$, le coefficient n’est plus nul : l’hypothèse est nécessaire.

## Proposition 1 : la dérivation de $g = r E$

**Étape 1. Factoriser.** Comme $A = VQ$ et $B = V^{\circ}Q$, $\langle A\rangle = \langle V\rangle\langle Q\rangle$ et $\langle B\rangle = \langle V^{\circ}\rangle\langle Q\rangle$. En prenant aussi les miroirs :

$$\Delta = (\langle V\rangle - \langle V^{\circ}\rangle)(\langle Q\rangle - \langle Q\rangle^{\circ}).$$

Une translation multiplie $A$ par $z^{t}$, donc $\langle A\rangle$ par $(xyz)^{t} = 1$. Elle ne change rien.

**Étape 2. Développer.** Posons $a(t) = q_{1}(t)$ et $c(t) = t^{M} q_{2}^{\circ}(t)$. Alors

$$\delta\langle Q\rangle = (a(x) - c(x)) (a(y) - c(y)) (a(z) - c(z)).$$

Les huit termes se rangent en quatre groupes :

| Points pris au bord droit | Contribution |
| --- | --- |
| aucun | $+ \langle q_{1}\rangle$ |
| un, en $x$ | $- x^{M} q_{2}^{\circ}(x) q_{1}(y) q_{1}(z)$, et de même en $y$ et en $z$ |
| deux, en $y$ et $z$ | $+ (yz)^{M} q_{2}^{\circ}(y) q_{2}^{\circ}(z) q_{1}(x) = + x^{-M} q_{1}(x) q_{2}^{\circ}(y) q_{2}^{\circ}(z)$, et de même |
| trois | $- (xyz)^{M} \langle q_{2}^{\circ}\rangle = - \langle q_{2}^{\circ}\rangle$ |

**Étape 3. Ajouter le miroir.** Comme $\delta^{\circ} = -\delta$, on a $\delta\langle Q\rangle^{\circ} = - (\delta\langle Q\rangle)^{\circ}$. Donc $\delta(\langle Q\rangle - \langle Q\rangle^{\circ}) = G + G^{\circ}$, où $G$ est la somme des huit termes. Le coefficient de $x^{M}$ dans $G + G^{\circ}$ reçoit exactement deux contributions :

- de $G$ : $- q_{2}^{\circ}(x) q_{1}(y) q_{1}(z)$ ;
- de $G^{\circ}$, par le miroir du terme en $x^{-M}$ : $+ q_{1}^{\circ}(x) q_{2}(y) q_{2}(z)$.

Or $q_{2}^{\circ}(x) = q_{2}(1/x) = q_{2}(yz)$, et de même pour $q_{1}$. Le total est $-E$, avec

$$E(y, z) = q_{2}(yz) q_{1}(y) q_{1}(z) - q_{1}(yz) q_{2}(y) q_{2}(z).$$

**Étape 4. Formule complète.** Avec $C = \langle q_{1}\rangle + \langle q_{1}^{\circ}\rangle - \langle q_{2}\rangle - \langle q_{2}^{\circ}\rangle$ et $r = (\langle V\rangle - \langle V^{\circ}\rangle)/\delta$ :

$$\Delta = r C - \sum x^{M} r E - \sum x^{-M} (r E)^{\circ},$$

où chaque somme porte sur les trois rotations de $(x, y, z)$. C’est une égalité exacte. Les huit termes et leurs miroirs y sont tous, sans omission.

**$r$ est bien un polynôme.** En $x = 1$, on a $yz = 1$ et $\langle V\rangle = V(1)V(y)V(1/y) = \langle V^{\circ}\rangle$. Donc $1 - x$ divise la différence. De même pour $1 - y$ et $1 - z$, et ces trois facteurs sont premiers entre eux. Le numérateur et $\delta$ sont tous deux changés de signe par le miroir et invariants par permutation. **$r$ est donc invariant par les six permutations et par le miroir.**

**Étape 5. Séparer.** Soit $\rho$ un majorant du niveau de tous les monômes de $rC$ et de $rE$. Les centres 1, $x^{\pm M}$, $y^{\pm M}$, $z^{\pm M}$ sont à distance de niveau au moins $M$ deux à deux. **Si $M \gt 2\rho$, les sept groupes sont disjoints**, et aucune annulation n’a lieu entre eux.

**Étape 6. Lire les triplets.** Un triplet de points $s_{1}$, $s_{2}$, $s_{3}$ apparaît dans le groupe $x^{M}$ dans deux cas : $s_{1}$ est au bord droit et les deux autres au bord gauche, ou bien, via le miroir, l’inverse. Dans les deux cas, le monôme est $x^{M} y^{i} z^{j}$ avec $i = M - \lvert s_{1} - s_{2}\rvert$ et $j = M - \lvert s_{1} - s_{3}\rvert$. Un long triplet, de longs côtés $\ell$ et $\ell'$, donne donc exactement $y^{i} z^{j} + y^{j} z^{i}$ avec $i = M - \ell$ et $j = M - \ell'$. D’où

**$\sum_{A} (y^{i} z^{j} + y^{j} z^{i}) - \sum_{B} (y^{i} z^{j} + y^{j} z^{i}) = - r E$.**

Les longs triplets communs à $A$ et à $B$ se simplifient. Le groupe central $r C$ contient les petits triplets. On obtient aussi $m = \lvert rC\rvert/24 + \lvert rE\rvert/4$, où $\lvert\cdot\rvert$ est la somme des valeurs absolues des coefficients.

**Correction de la note.** L’étiquette naturelle est $M - \ell$, et non $\ell$. Numéroter par $\ell$ revient à retourner la boucle. Comme le programme énumère chaque boucle et sa retournée, et teste les deux signes, le filtre reste correct. Une survivante est définie à retournement et échange de $A$ et $B$ près.

**Contrôle.** L’identité de l’étape 4 a été vérifiée exactement sur 300 triplets $(V, q_{1}, q_{2})$ aléatoires à coefficients entiers.

## Proposition 2 : reconstruire $q_{1}$ et $q_{2}$

**Énoncé corrigé.** Soient $q_{1}$, $q_{2}$ des polynômes entiers avec $q_{1}(0) = q_{2}(0) = 1$.

- $E = 0$ si et seulement si $q_{1} = q_{2}$. Dans ce cas, $E$ ne donne **aucune** information sur $q_{1}$.
- Si $E \ne 0$, $E$ détermine le couple ordonné $(q_{1}, q_{2})$ de façon unique.

**Cas $d = q_{1} - q_{2} = 0$.** On a $E(y, 0) = q_{1}(y) - q_{2}(y) = d(y)$. Donc $E = 0$ entraîne $d = 0$, et la réciproque est immédiate.

**Contre-exemple à l’énoncé sans condition :** $(1, 1)$ et $(1 + t, 1 + t)$ donnent tous deux $E = 0$. Ce cas ne concerne pas de vrais jumeaux : si $q_{1} = q_{2}$, alors $C = 0$ et $E = 0$, donc $\Delta = 0$.

**Coefficient de $z^{k}$.** Supposons $d \ne 0$ et soit $k$ son premier exposant. On a $k \ge 1$, car $d(0) = 0$. Notons $q = q_{2}$, $d[k]$ le coefficient de tête bas de $d$, et Ek le coefficient de $z^{k}$ dans $E$. Comme $q_{1}[i] = q[i]$ pour $i \lt k$ et $q_{1}[k] = q[k] + d[k]$ :

- le premier terme de $E$ donne $(q + d)(q[k] + d[k] + S + q[k] y^{k})$ ;
- le second donne $q (q[k] + S + (q[k] + d[k]) y^{k})$ ;
- avec $S = \sum q[i] q[k-i] y^{i}$ pour $i$ de 1 à $k - 1$.

La différence est

```math
E[k](y) = d[k] (1 - y^{k}) q(y) + d(y) \cdot (q[k] + d[k] + S(y) + q[k] y^{k}). \qquad \text{(F)}
```

**Récurrence.** Notons $e_{j}$ le coefficient de $y^{j}$ dans $E[k]$.

1. **$j \lt k$.** Le second terme de (F) commence en $y^{k}$. Donc $e_{j} = d[k] q[j]$, ce qui donne $q[0]$, …, $q[k-1]$.
2. **$j = k$.** On a $e_{k} = d[k](q[k] - 1) + d[k](q[k] + d[k])$, donc $q[k] = (e_{k} + d[k] - d[k]^{2}) / (2 d[k])$.
3. **$j \gt k$.** La parenthèse de (F) est maintenant connue. Posons $R = E[k] - d$ · (parenthèse). Alors $q[j] = q[j-k] + R[j]/d[k]$.

**Unicité.** Chaque formule est une conséquence nécessaire de (F). Deux couples ayant le même $E \ne 0$ ont le même $d$, le même $k$, puis les mêmes coefficients un par un. Ils sont égaux. ∎ L’argument vaut sur tout corps de caractéristique différente de 2.

**Borne sur le degré.** Soient $n_{1}$ et $n_{2}$ les degrés de $q_{1}$ et $q_{2}$. **Le degré de $E$ en y est exactement $n_{1} + n_{2}$** si $q_{1} \ne q_{2}$.

En effet, le coefficient de $y^{n_{1}+n_{2}}$ vaut $q_{1}[n_{1}] q_{2}[n_{2}] (z^{n_{2}} q_{1}(z) - z^{n_{1}} q_{2}(z))$. Si $n_{1} = n_{2}$, la parenthèse est $z^{n_{1}} d(z) \ne 0$. Sinon, ses deux termes commencent à des exposants différents, car $q_{1}(0) = q_{2}(0) = 1$. Elle est non nulle.

Donc $n_{1}$ et $n_{2}$ sont au plus deg\_y($E$). La borne du programme, $N$ = deg\_y($E$) + deg\_z($E$) + 2, est suffisante et plus large que nécessaire.

**Correction du programme.** Il calcule le seul candidat possible, puis vérifie l’égalité exacte avec $E$. Il ne peut donc ni manquer une solution, ni en accepter une fausse.

**Signe et monôme.** Échanger $q_{1}$ et $q_{2}$ change $E$ en $-E$. Comme $E(y, 0) = d(y) \ne 0$ et $E(0, z) = d(z) \ne 0$, $E$ n’est divisible ni par y ni par $z$ : la normalisation par un monôme ne perd rien.

**Recherche de contre-exemples.**

| Degré au plus | Coefficients au plus | Couples testés | Collisions avec $E \ne 0$ |
| --- | --- | --- | --- |
| 2 | 4 | 6 561 | 0 |
| 3 | 2 | 15 625 | 0 |
| 5 | 1 | 59 049 | 0 |

Tous les cas $E = 0$ trouvés ont $q_{1} = q_{2}$, comme prévu.

## Audit du filtre

« Nécessaire » signifie : toute boucle provenant de vrais jumeaux à long bloc plein passe l’étape.

| Étape | Nécessaire ? | Raison |
| --- | --- | --- |
| Boucle disjointe | oui | on ne garde que la différence nette |
| Boucle équilibrée | oui | $E(y, 1) = 0$, car $q_{1}(1) = q_{2}(1)$ |
| Directions du polygone | oui | $r$ n’est pas constant et il est invariant |
| Facteur commun modulo $p$ | oui, **sous une condition vérifiée** | voir plus bas |
| Facteur commun exact | oui | $r$ divise $g$ et ses trois rotations |
| Choix de $r$ parmi les diviseurs invariants | oui | tous sont essayés, avec tous les contenus entiers |
| Coin nul | oui | proposition 3 |
| Reconstruction des bords | oui | proposition 2 |
| $q_{1}(1) = q_{2}(1) = \pm1$ | oui | bloc plein, lemme 0 |

**Aucune étape n’est heuristique. L’ensemble n’est pas suffisant** : le filtre ne vérifie pas qu’un $V$ existe avec le $r$ trouvé, ni que $A$ et $B$ n’ont que des coefficients 0 et 1. Une acceptation doit être contrôlée séparément, ce qui est fait pour la survivante.

**$r$ n’est pas constant.** Si $r$ était une constante, le niveau maximal de $r\delta$ serait 1, donc $D = 1$ et $V = V[0](1 + z)$, palindrome : exclu.

**Le polygone.** Le polygone de Newton de $r$ est invariant par le groupe d’ordre 12. Il n’est pas réduit à un point, donc il a au moins six côtés, dont les directions forment des orbites complètes. Le polygone d’un produit est la somme de Minkowski des polygones. Ces directions se retrouvent donc dans celui de $g$.

**Le test modulo $p$.** On remplace y par une valeur $y_{0}$ et on calcule modulo $p = 2^{31} - 1$.

- Les divisions par $1 - x$, $1 - y$, $1 - z$ viennent d’identités sur les entiers. Elles restent vraies modulo $p$.
- La spécialisation de $r$ divise celle des trois rotations. Le seul danger est que $r(y_{0}, z)$ perde son degré en $z$.
- Les coefficients extrêmes en $z$ de $g$ sont les produits de ceux de $r$ et de ceux du reste. **Si ceux de $g$ ne s’annulent pas en $y_{0}$ modulo $p$, ceux de $r$ non plus.** Le degré de $r$ est alors conservé et la boucle ne peut pas être rejetée à tort.

Le programme `boucles4.cpp` contrôle cette condition pour chaque boucle testée : **24 284 305 boucles, aucune annulation**. Le rejet modulo $p$ est donc rigoureux ici. Une acceptation modulo $p$ peut être fausse, mais elle est ensuite contrôlée sur les entiers.

**Deux contrôles indépendants.**

- Un second point $y_{0}$ donne exactement les mêmes 15 465 boucles.
- Un programme Python séparé, sans polygone ni calcul modulo $p$, a traité 11 010 boucles sur les entiers. Il donne les mêmes survivantes que le programme $C$++ dans les 23 cas comparés.

**Défaut corrigé.** Dans `final.py`, les divisions exactes ne vérifiaient pas que le reste était nul. `final2.py` le vérifie à chaque fois. Aucun reste non nul n’a été trouvé et la conclusion est inchangée.

## Bilan reproductible

| Étape | 2 longs | 3 longs | 4 longs | 5 longs |
| --- | --- | --- | --- | --- |
| Envergures | 2 à 15 | 2 à 15 | 2 à 15 | 2 à 11 |
| Boucles équilibrées et disjointes | 1 365 | 200 655 | 35 035 455 | 136 174 500 |
| Polygone admissible | 49 | 15 688 | 3 481 349 | 20 787 219 |
| Facteur commun | 14 | 240 | 6 649 | 8 562 |
| Divisible par un $r$ invariant | 14 | 240 | 6 649 | 8 562 |
| $r$ sans coin | 0 | 11 | 5 | 11 |
| Bords entiers | 0 | 0 | 0 | 1 |
| $q_{1}(1) = q_{2}(1) = \pm1$ | 0 | 0 | 0 | **1** |

Un seul long triplet de chaque côté est impossible à toute envergure : deux traits ayant les mêmes extrémités sont égaux. Zéro long triplet est impossible aussi, car $E = 0$ donne $\Delta = 0$.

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
- **Traits d’un côté :** $\lbrace0,4\rbrace$, $\lbrace1,3\rbrace$, $\lbrace3,7\rbrace$, $\lbrace6,10\rbrace$, $\lbrace7,9\rbrace$.
- **Traits de l’autre :** $\lbrace0,7\rbrace$, $\lbrace1,9\rbrace$, $\lbrace3,4\rbrace$, $\lbrace3,10\rbrace$, $\lbrace6,7\rbrace$.
- **Symétrie :** la boucle est égale à sa retournée $i \to 10 - i$.
- **Facteur :** $r = y + z + yz^{3} + y^{3}z + y^{3}z^{4} + y^{4}z^{3}$, avec $r(1, 1) = 6$.
- **Petit morceau :** $V = 1 - z^{2} + z^{3}$. Son $r$ est bien celui-là, au signe près. $D = 3$, égal au niveau maximal trouvé.
- **Bords :** $q_{1} = 1$ et $q_{2} = 1 - t^{3} + t^{6}$, ou l’échange des deux.
- **Jumeaux :** pour $M$ de 9 à 59, `VQ` et $V^{\circ}Q$ n’ont que des coefficients 0 et 1. Pour les 47 valeurs où $n = M - 3$ est au moins 10, ce sont exactement les ensembles de la famille des sept triplets, et $m = 7$.

## Ce que l’audit autorise à dire

**On peut dire :** parmi les jumeaux à bloc plein assez long, aucun n’a 1 à 4 longs triplets différents d’envergure au plus 15. Avec 5 longs d’envergure au plus 11, la seule boucle possible est celle de la famille.

**On ne peut pas dire** que $m \ge 7$ est démontré, même pour les jumeaux à long bloc. Il manque :

1. une borne sur l’envergure ;
2. le cas de 6 longs sans petit triplet ;
3. un seuil explicite pour « assez long » ;
4. les jumeaux sans long bloc plein.
