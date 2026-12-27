# L’écart des triplets se factorise

> *Working note in French. For the main result in English, see [note 01](01_main_note.md).*

Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI). 23 décembre 2026.

**Résultat.** Entre deux jumeaux homométriques, l’écart des triplets est le produit de deux défauts de symétrie. On en tire que trois triplets au moins diffèrent toujours. Une recherche exhaustive suggère que, dès 10 points, le minimum est exactement sept.

> **Mise à jour, 25 décembre 2026.** Cette note est une étape. Le minimum démontré en Lean est maintenant 4, et non 3 ([note 02](02_at_least_four.md)). Une recherche par ordinateur donne au moins 7 dès 10 points ([note 19](19_six_triples.md)). Le cas des longs blocs pleins est repris dans la [note 24](24_long_middle_tiles.md).

**Statut.** Théorèmes 1 à 6 démontrés, à la main ou en Lean selon le tableau de la section Vérifications, sans relecture humaine. **La conjecture $(m \ge 7)$ n’est pas démontrée.** Les recherches bibliographiques n’ont pas trouvé d’équivalent, ce qui n’établit pas la nouveauté.

## Le cadre

Un ensemble fini d’entiers $A$ est codé par $A(x)$ = somme des $x^{a}$. Son miroir est $A^{\ast}(x) = A(1/x)$. Deux ensembles homométriques s’écrivent, à translation près, $A = PQ$ et $B = PQ^{\ast}$, où $P$ et $Q$ ont des coefficients entiers (Rosenblatt et Seymour, 1982).

Pour $xyz = 1$, on pose $p = P(x)P(y)P(z)$, et $p^{\ast}$ la même quantité pour $P^{\ast}$. De même pour $q$ et $q^{\ast}$. L’expression $T_{A} = A(x)A(y)A(z)$ code les triplets de $A$ avec leur orientation, et $T_{A} + T_{A}^{\ast}$ les code sans orientation.

## Théorème 1 : la factorisation

$$(T_{A} + T_{A}^{\ast}) - (T_{B} + T_{B}^{\ast}) = (p - p^{\ast})(q - q^{\ast})$$

**Preuve.** On a $T_{A} = pq$, $T_{A}^{\ast} = p^{\ast}q^{\ast}$, $T_{B} = pq^{\ast}$ et $T_{B}^{\ast} = p^{\ast}q$. Il reste à développer. ∎

Le facteur $p - p^{\ast}$ mesure ce qui, dans les triplets de $P$, change quand on retourne $P$. C’est son **défaut de symétrie**. La version orientée est $T_{A} - T_{B} = p(q - q^{\ast})$.

**Corollaire (preuve courte d’un fait connu).** Si $A$ et $B$ sont homométriques et ont les mêmes triplets non orientés, ils sont égaux à translation et miroir près.

L’anneau est intègre, donc $p = p^{\ast}$ ou $q = q^{\ast}$. Si $p = p^{\ast}$, la fraction $F = P/P^{\ast}$ vérifie $F(x)F(y) = F(xy)$. C’est donc un monôme, et $P$ est son propre miroir à translation près. Alors $A$ et $B$ sont miroirs l’un de l’autre. De même, $q = q^{\ast}$ donne $A = B$ à translation près. ∎

L’énoncé général est dû à Rautenbach et Triesch (2002). L’argument vaut aussi dans $\mathbb{Z}^{d}$ et pour des points pondérés par des entiers.

## Théorème 2 : au moins trois triplets diffèrent

Soit $m$ le nombre de triplets propres à $A$, égal au nombre de triplets propres à $B$. **Si $A$ et $B$ sont homométriques sans être translatés ni miroirs, alors $m \ge 3$.**

**Preuve.** Un triplet d’écarts $\lbrace p, q\rbrace$ a pour côtés $p$, $q$ et $p + q$. Chaque distance d’un ensemble à $n$ points appartient à $n - 2$ triplets. Comme les distances sont les mêmes, les triplets propres à $A$ et ceux propres à $B$ ont, réunis, les mêmes côtés.

- **$m = 0$** est exclu par le corollaire.
- **$m = 1$** : les trois côtés déterminent le triplet, donc les deux seraient égaux.
- **$m = 2$** : soit $L$ le plus grand côté. Il est la somme des deux autres côtés dans un triplet $\lbrace a, b, L\rbrace$ de $A$ et dans un triplet $\lbrace a', b', L\rbrace$ de $B$. L’autre triplet de $A$ a pour côtés $c$, $d$ et $c + d$.
  - Si $\lbrace a, b\rbrace = \lbrace a', b'\rbrace$, les triplets restants ont les mêmes côtés et sont égaux.
  - Sinon, $a'$ et $b'$ sont pris parmi $c$, $d$, $c + d$. S’ils valent $c$ et $d$, alors $L = c + d$ et les deux collections coïncident.
  - S’ils valent $c$ et $c + d$, le dernier triplet de $B$ a pour côtés a, $b$, $d$, avec $a + b = 2c + d$. Comme $d \lt L$, le plus grand est a ou $b$, par exemple $a = b + d$. Alors $b = c$ et $a = c + d$, donc $\lbrace a, b\rbrace = \lbrace a', b'\rbrace$, ce qui est exclu.

Dans tous les cas on contredit le fait que ces triplets diffèrent. ∎

Les côtés seuls n’excluent pas $m = 3$ : $\lbrace1,2\rbrace$, $\lbrace1,2\rbrace$, $\lbrace1,4\rbrace$ et $\lbrace1,1\rbrace$, $\lbrace1,3\rbrace$, $\lbrace2,3\rbrace$ ont les mêmes côtés. Aucune paire homométrique avec $m = 3$ n’a été trouvée.

## Théorème 3 : une majoration

Soit $t(P)$ le défaut de symétrie de $P$, c’est-à-dire la somme, sur les écarts $p \lt q$, de $\lvert T(p, q) - T(q, p)\rvert$, où $T(p, q)$ compte les triplets de $P$ d’écarts successifs $p$ puis $q$. Alors **$m \le 6 \cdot t(P) \cdot t(Q)$**.

**Preuve.** Chaque triplet différent donne 12 monômes si ses écarts sont distincts, ou 6 monômes de coefficient 2 s’ils sont égaux. La somme des valeurs absolues des coefficients de l’écart vaut donc $24m$. Celle de $p - p^{\ast}$ vaut 12 $t(P)$, et celle d’un produit est au plus le produit des sommes. ∎

Un ensemble de trois points non symétrique a $t = 1$. Toute paire de 9 points de la forme $P + Q$ et $P - Q$, avec trois points de chaque côté, vérifie donc $m \le 6$.

## Théorème 4 : seuls les ensembles de trois points ont un défaut de 1

**Si $P$ est un ensemble fini d’entiers et $t(P) = 1$, alors $P$ a exactement trois points.**

**Preuve.** Appelons portée d’un triplet la distance $p + q$ entre ses extrémités. Le retournement change $(p, q)$ en $(q, p)$ et conserve la portée. Des triplets de portées différentes ne se compensent donc jamais, et **$t(P)$ est la somme des défauts calculés portée par portée**.

On centre $P$ : ses extrémités sont $-h$ et $h$. Les triplets de portée $2h$ sont décrits par les points intérieurs de $P$. Leur défaut est le nombre de paires $\lbrace x, -x\rbrace$ dont un seul élément est dans $P$. S’il était nul, $P$ serait symétrique et $t(P) = 0$. Il vaut donc au moins 1, et exactement 1 puisque $t(P) = 1$. L’unique unité de défaut est ainsi utilisée à la portée $2h$ : **pour toute portée plus petite, le défaut est nul**.

Donc $P = S \cup \lbrace a\rbrace$, avec $S$ symétrique contenant $-h$ et $h$, et $a \notin S$, $-a \notin S$. Quitte à retourner, $a \gt 0$.

Supposons que $S$ ait d’autres points. Soit $b \ge 0$ le plus grand point de $S$ inférieur à $h$.

- **Si $b \lt a$.** La plus grande distance après $2h$ est $a + h$, réalisée par la seule paire $(-h, a)$. Les points de $P$ entre $-h$ et a sont ceux de $S$ privé de $\pm h$. Ils sont symétriques autour de 0. L’équilibre exigerait qu’ils le soient aussi autour de $(a - h)/2$, qui est non nul. C’est impossible pour un ensemble fini non vide.
- **Si $b \gt a$.** La plus grande distance après $2h$ est $b + h$, réalisée par $(-h, b)$ et $(-b, h)$. Les points de $S$ entre ces paires se correspondent par miroir et s’équilibrent. Il reste a, vu aux positions $a + h$ et $a + b$. L’équilibre exigerait $\lbrace a + h, a + b\rbrace = \lbrace b - a, h - a\rbrace$. Or $a + h$ dépasse ces deux nombres. C’est impossible.

Donc $S = \lbrace-h, h\rbrace$. ∎

## Théorème 5 : le cas des échelles séparées

Soient $P$ et $Q$ deux ensembles finis d’entiers non symétriques, et $M \gt 2\cdot\mathrm{diam}(P)$. On pose $A = P + M\cdot Q$ et $B = P - M\cdot Q$. Alors **$m = 6 \cdot t(P) \cdot t(Q)$** exactement. En particulier **$m = 6$ si $A$ a 9 points, et $m \ge 12$ sinon**.

**Preuve.** Deux monômes différents de $q - q^{\ast}$, dilatés par $M$, sont distants d’au moins $M$ en norme max $\lvert e_{i} - e_{j}\rvert$. Deux monômes de $p - p^{\ast}$ sont distants d’au plus $2\cdot\mathrm{diam}(P)$. Aucun produit ne se superpose à un autre, donc la majoration du théorème 3 est une égalité. Un ensemble non symétrique a au moins trois points, et le théorème 4 donne $t(P)\cdot t(Q) \ge 2$ dès que l’un des deux en a plus de trois. ∎

**La conjecture est donc démontrée pour cette classe infinie.**

## Théorème 6 : des ensembles presque symétriques de toute taille

**Pour $N \ge 6$, l’ensemble $E = \lbrace0, 1\rbrace \cup [3, N - 3] \cup \lbrace N\rbrace$ vérifie $t(E) = 3$.** Les trois triplets non équilibrés sont $(1, N - 1)$, $(1, N - 4)$ et $(2, N - 3)$.

**Preuve.** $E$ privé de 1 est symétrique, donc seuls comptent les triplets contenant 1 :

- avec 0 et $N$ : $(1, N - 1)$ ;
- avec 0 et un point du bloc : $(1, v)$ pour $v$ de 2 à $N - 4$ ;
- avec un point du bloc et $N$ : $(u, N - 1 - u)$ pour $u$ de 2 à $N - 4$ ; le miroir parcourt $u$ de 3 à $N - 3$, il reste donc $(2, N - 3)$ ;
- avec deux points du bloc : $(u, v)$ pour $u \ge 2$, $v \ge 1$ et $u + v \le N - 4$ ; ceux où $v \ge 2$ s’équilibrent, il reste $(u, 1)$ pour $u$ de 2 à $N - 5$.

Les $(u, 1)$ compensent les $(1, v)$ sauf $(1, N - 4)$. ∎

## Ce que montre le calcul

**Toutes les paires homométriques de longueur au plus 29** ont été énumérées, à translation et miroir près.

| Nombre de points | Plus petit $m$ trouvé |
| --- | --- |
| 6 | 10 |
| 7 ou 8 | 7 |
| 9 | 4 |
| 10 ou plus | 7 |

- Les valeurs $m = 1$, 2 et 3 n’apparaissent jamais.
- Dès 10 points, $m = 7$ est atteint une seule fois pour chaque longueur vérifiée de 24 à 29 : par la famille des sept triplets.
- 354 780 paires de la seule forme $P + Q$ et $P - Q$, de 12 à 21 points et de longueur jusqu’à 51, ne descendent pas non plus sous 7.

**Au-delà de la longueur 29.** Un second programme construit tous les jumeaux dont un facteur $P$ a des coefficients $-1$, 0 ou 1 et un diamètre donné. L’autre facteur a des coefficients entiers quelconques. Ces paires ne sont pas seulement des sommes $P + Q$.

| Diamètre de $P$ | Longueur couverte entièrement | Plus petit $m$ dès 10 points |
| --- | --- | --- |
| 3 | 48 | 7 |
| 4 | 40 | 8 |
| 5 | 52 | 7 |
| 6 | 50 | 7 |
| 7 | 44 | 7 |
| 8 | 42 | 7 |
| 9 | 40 | 7 |
| 10 | 36 | 7 |

Environ 455 millions de cas d’au moins 10 points ont été examinés, une même paire pouvant être comptée plusieurs fois. **Tous les cas $m = 7$ appartiennent à la famille des sept triplets**, au changement d’échelle près. Restent hors de portée les paires dont les deux facteurs sont grands ou ont de grands coefficients.

**Défaut de symétrie.** De 10 à 23 points, aucun ensemble de longueur au plus 25 n’a un défaut non nul inférieur à 3, la valeur du théorème 6.

## Conjecture

**Pour des jumeaux homométriques d’au moins 10 points, $m \ge 7$.** L’égalité n’aurait lieu que pour la famille des sept triplets, à translation, miroir et changement d’échelle près.

Le théorème des sept triplets, vérifié en Lean, montre que 7 est atteint pour tout nombre de points $n \ge 10$. La minoration est démontrée pour les échelles séparées (théorème 5). En général, cette note démontre seulement $m \ge 3$ ; la [note 02](02_at_least_four.md) démontre $m \ge 4$, avec Lean.

**Pourquoi la formule ne suffit pas.** Prenons $P = \lbrace0, 2, 3\rbrace$ et $Q = \lbrace0, 1, 3, 4, 5\rbrace$. Le produit $PQ$ a un poids total de 15, mais certaines sommes se répètent : ce n’est pas un ensemble. L’écart calculé par la formule vaut alors 5. Une preuve de $m \ge 7$ doit donc utiliser que $A$ et $B$ n’ont que des coefficients 0 ou 1. C’est la partie manquante.

## D’où vient le sept : $7 = 2 + 5$

On se place dans le cas d’un long bloc plein avec deux bords fixes, comme la famille des sept triplets. Si $K$ est la largeur des bords et $M - 1$ la longueur, $M \ge 4K$ suffit. Les triplets différents sont alors de deux sortes : les **petits**, dont les trois côtés sont courts, et les **longs**, qui ont un côté court et deux côtés longs. La famille a 2 petits et 5 longs de chaque côté.

**Loi d’équilibre (démontrée).** Représentons chaque long triplet par un trait reliant ses deux longs côtés. Chaque longue distance touche alors autant de traits de $A$ que de traits de $B$.

**Preuve.** Les triplets propres à $A$ et ceux propres à $B$ ont les mêmes côtés (théorème 2). Les petits triplets n’ont aucun côté long. L’égalité des longs côtés porte donc sur les seuls longs triplets. ∎

On peut donc parcourir ces traits en alternant $A$ et $B$, et l’on revient toujours au départ. **Dans la famille, les 5 longs triplets de $A$ et les 5 de $B$ forment une seule boucle de 10 traits.** En notant $k$ la distance $n + k$ :

$$-5 \to -1 \to -2 \to -4 \to 4 \to 2 \to 1 \to 5 \to -2 \to 2 \to -5$$

Le premier trait est de $A$, le suivant de $B$, et ainsi de suite. Cette boucle ne dépend pas de $n$, ce qui explique que l’écart reste 7 à toute taille.

**Calcul.** Pour tous les bords de largeur au plus 14, avec un petit facteur de diamètre au plus 8 et de coefficients $-1$, 0 ou 1 (581 couples), les plus petits cas sont :

| Petits | Longs | Total |
| --- | --- | --- |
| 2 | 5 | 7 |
| 3 | 7 | 10 |
| 0 | 12 | 12 |
| 4 | 8 | 12 |

Le nombre de longs triplets n’y descend jamais sous 5. **Ce qui manque pour une preuve dans ce cas :** montrer qu’il faut toujours au moins 5 longs triplets, et que 5 ou 6 longs imposent assez de petits pour atteindre 7. La loi d’équilibre seule autoriserait des boucles plus courtes.

## Reconstituer les jumeaux à partir de la boucle

**Cadre.** $A$ et $B$ sont deux jumeaux de même longueur $M - 1$, avec des bords de largeur au plus $K$ et un bloc plein entre eux. **On suppose $M \ge 4K$**, donc un bloc d’au moins $2K$ points. La classification des bords montre alors que, à translation et miroir près, $A = V\cdot Q$ et $B = V^{\ast}\cdot Q$, avec

$$Q = (q_{1}(z) - z^{M} q_{2}^{\ast}(z))/(1 - z).$$

Les polynômes entiers $q_{1}$ et $q_{2}$ décrivent les deux bords. Quitte à changer le signe de $V$ et de $Q$ ensemble, $q_{1}(0) = q_{2}(0) = 1$. Le bloc plein impose $V(1) = q_{1}(1) = q_{2}(1) = \pm1$.

Les dérivations complètes sont dans deux documents séparés : [Audit des propositions 1 à 3 et du filtre](05_audit_fr.md) et [Complément à l’audit](06_audit_supplement_fr.md).

On code la boucle des longs triplets par un polynôme $g(y, z)$. Un long triplet dont les deux longs côtés valent $\ell$ et $\ell'$ apporte $y^{i} z^{j} + y^{j} z^{i}$, avec **$i = M - \ell$ et $j = M - \ell'$**, le signe + pour $A$ et − pour $B$. Numéroter par $\ell$ au lieu de $M - \ell$ revient à retourner la boucle.

**Proposition 1 (preuve à la main).** Pour $M \ge 4K$, $g = - r \cdot E$, avec :

- $r = (v - v^{\ast})/((1 - x)(1 - y)(1 - z))$, où $v = V(x)V(y)V(z)$ et $xyz = 1$. Ce facteur est invariant par les six permutations de $x$, $y$, $z$ et par le miroir ;
- $E(y, z) = q_{2}(yz) q_{1}(y) q_{1}(z) - q_{1}(yz) q_{2}(y) q_{2}(z)$.

C’est la factorisation du théorème 1, dont on ne garde que les termes où deux points sont pris à un bord et le troisième au bord opposé. La condition sur $M$ garantit que ces termes ne se mélangent pas aux autres.

**Proposition 2 (preuve à la main).** On a $E = 0$ si et seulement si $q_{1} = q_{2}$. **Si $q_{1} \ne q_{2}$, $E$ détermine le couple $(q_{1}, q_{2})$ de façon unique.**

La condition est nécessaire : les couples $(1, 1)$ et $(1 + t, 1 + t)$ donnent tous deux $E = 0$. Ce cas ne concerne pas de vrais jumeaux, car il entraîne un écart nul.

**Idée de la preuve.** On a $E(y, 0) = q_{1}(y) - q_{2}(y) = d(y)$. Supposons $d$ non nul, et soit $d_{k}$ son premier coefficient non nul. Le coefficient de $z^{k}$ dans $E$ vaut $q_{2}(y) d_{k} (1 - y^{k}) + d(y)\cdot(\ldots)$, où la parenthèse ne contient que les $k + 1$ premiers coefficients de $q_{2}$. Les termes de degré inférieur à $k$ donnent ces premiers coefficients, celui de degré $k$ donne le suivant, et le reste suit de proche en proche. Le degré de $E$ en $y$ vaut exactement $\deg q_{1} + \deg q_{2}$, donc le calcul s’arrête. ∎

**Proposition 3 (preuve à la main).** Soit $D$ le degré de $V$. Ses coefficients extrêmes $V[0]$ et $V[D]$ sont égaux, et le coefficient de $v - v^{\ast}$ au point $(0, 0, D)$ est nul.

**Preuve.** $A$ et $B$ commencent tous deux par le coefficient 1. On lit $V[0]\cdot q_{1}(0) = 1$ sur $A$ et $V[D]\cdot q_{1}(0) = 1$ sur $B$, donc $V[0] = V[D]$. Le coefficient cherché vaut $V[0]^{2}V[D] - V[0]V[D]^{2} = 0$. ∎ Cela exclut par exemple le facteur $(1 + x)(1 + y)(1 + z)$, qui viendrait d’un $V$ symétrique.

**Conséquence.** Une boucle ne peut venir de vrais jumeaux que si elle passe trois tests : contenir un facteur $r$ invariant vérifiant la proposition 3, donner des bords $q_{1}$ et $q_{2}$ par la proposition 2, et vérifier $q_{1}(1) = q_{2}(1) = \pm1$. **Ces tests sont nécessaires, pas suffisants** : une boucle acceptée doit être contrôlée séparément. Aucune limite n’est fixée d’avance à $V$ ni aux coefficients, mais l’envergure testée limite indirectement leur taille.

**Résultat du calcul.** L’envergure est l’écart entre la plus grande et la plus petite longue distance de la boucle.

| Longs de chaque côté | Envergures testées | Boucles restantes |
| --- | --- | --- |
| 1 | toutes (loi d’équilibre) | aucune |
| 2 | jusqu’à 15 | aucune |
| 3 | jusqu’à 15 | aucune |
| 4 | jusqu’à 15 | aucune |
| 5 | jusqu’à 11 | **une seule : la famille des sept triplets** |

**Fiabilité du calcul.** Un premier test est fait modulo un nombre premier. Il ne peut pas éliminer à tort une boucle valable si certains coefficients extrêmes sont non nuls, condition vérifiée sur les 24 284 305 boucles concernées. Un second point d’évaluation donne les mêmes 15 465 boucles. Un programme sans calcul modulaire donne les mêmes résultats sur 11 010 boucles. Les étapes suivantes sont exactes, et tous les facteurs invariants possibles sont essayés, ce qui est démontré dans le complément en supposant SymPy correct.

**La survivante.** $V = 1 - z^{2} + z^{3}$, $q_{1} = 1$, $q_{2} = 1 - t^{3} + t^{6}$. À un monôme et un signe près :

$$g = (x/y + y/x + x/z + z/x + y/z + z/y) \cdot (1 - y^{3})(1 - z^{3})(y^{3} + z^{3}).$$

**Ce qui manque encore pour les jumeaux à long bloc :** borner l’envergure des boucles, et montrer que 6 longs imposent au moins 1 petit triplet. Les jumeaux sans long bloc plein ne sont pas couverts.

## Vérifications

| Énoncé | Preuve | Contrôle par calcul |
| --- | --- | --- |
| Théorème 1, identité | Lean | 200 cas aléatoires |
| Corollaire du théorème 1 | à la main, alternative en Lean | aucun $m = 0$ jusqu’à la longueur 29 |
| Théorème 2, $m \ge 3$ | cas $m = 1$ et 2 en Lean, reste à la main | toutes les paires jusqu’à la longueur 29 |
| Théorème 3, majoration | à la main | 1 500 cas aléatoires |
| Théorème 4, défaut 1 | à la main | tous les ensembles jusqu’à la longueur 25 |
| Théorème 5, échelles séparées | à la main | 1 500 cas aléatoires |
| Théorème 6, famille $E$ | à la main | $N$ de 6 à 120 |
| Sept triplets, borne atteinte | Lean (note séparée) | $n$ de 10 à 60 |
| **Conjecture $m \ge 7$** | **ouverte** | toutes les paires jusqu’à la longueur 29 |

**Propositions 1 à 3 et seuil $M \ge 4K$** : preuves à la main, auditées par ChatGPT sans erreur fatale trouvée, puis précisées. L’identité de la proposition 1 est contrôlée sur 300 cas aléatoires. Aucune collision n’a été trouvée pour la proposition 2 sur 81 235 couples, hors du cas $q_{1} = q_{2}$.

Les fichiers Factorisation.lean et TroisTriplets.lean compilent avec Lean 4.37.0, sans `sorry`, avec les seuls axiomes standards. Ils ne sont pas passés par la CI du dépôt.

## Antériorité

- **Connu :** la forme $A = PQ$, $B = PQ^{\ast}$ (Rosenblatt et Seymour, 1982) ; la reconstruction par les triplets orientés (Radcliffe et Scott, 1999) et non orientés (Rautenbach et Triesch, 2002) ; la multiplicativité de la corrélation triple par convolution.
- **À citer aussi :** P. Jaming et M. Kolountzakis, *Reconstruction of functions from their triple correlations*, pour le cadre général des corrélations triples.
- **Non trouvé :** la factorisation appliquée aux jumeaux, un nombre minimal de triplets différents, et la conjecture. Cinq recherches ont été faites le 23 décembre 2026, sur des extraits. L’identité est si simple qu’elle peut figurer quelque part sous un autre nom.
