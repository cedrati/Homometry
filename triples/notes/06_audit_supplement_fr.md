# Complément à l’audit : exhaustivité, seuil, certificat

> *Working note in French. For the main result in English, see [note 01](01_main_note.md).*

Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI). 23 décembre 2026.

**Résultat.** Les trois pièces demandées par l’audit de ChatGPT sont démontrées ici : le programme essaie bien tous les facteurs invariants possibles, le seuil « bloc assez long » devient $M \ge 4K$, et la boucle survivante a un certificat vérifiable à la main.

**Statut.** Preuves à la main, sans relecture humaine et sans Lean. Aucun nouveau calcul informatique n’a été lancé pour ce complément. Rédaction précisée après un audit de ChatGPT : fonctions directionnelles, identité centrale développée, formule (F) rappelée. Les notations sont celles de l’audit : $V^{\circ}$ est le miroir de $V$, $\langle f\rangle = f(x)f(y)f(z)$, $xyz = 1$, $\delta = (1 - x)(1 - y)(1 - z)$.

## 1. Exhaustivité des diviseurs invariants

### Le passage de Laurent aux polynômes

Soit $L$ l’anneau des polynômes de Laurent entiers en $y$ et $z$. Ses unités sont les $\pm y^{a} z^{b}$. Pour $f$ non nul, on note $\pi(f)$ l’unique polynôme de $\mathbb{Z}[y, z]$ égal à $f$ fois un monôme, et divisible ni par y ni par $z$.

**Lemme A.** Pour $f$ et $g$ non nuls : $\pi(fg) = \pi(f)\pi(g)$, et $f$ divise $g$ dans $L$ si et seulement si $\pi(f)$ divise $\pi(g)$ dans $\mathbb{Z}[y, z]$.

**Preuve.** Les polynômes y et $z$ sont premiers dans $\mathbb{Z}[y, z]$. Si ni y ni $z$ ne divise $\pi(f)$ et $\pi(g)$, aucun ne divise leur produit. Ce produit est donc $\pi(fg)$. Si $g = fh$ dans $L$, alors $\pi(g) = \pi(f)\pi(h)$. La réciproque est immédiate, car les monômes sont inversibles dans $L$. ∎

**Lemme B (Gauss).** Le contenu d’un polynôme entier est le pgcd de ses coefficients. Le contenu d’un produit est le produit des contenus. Un polynôme primitif qui divise $g$ sur $\mathbb{Q}$ le divise sur $\mathbb{Z}$.

### Le théorème d’exhaustivité

**Théorème.** Soit $g = \pm r E$, à un monôme près, provenant de vrais jumeaux. Alors le programme essaie un couple $(r_{0}, c)$ tel que $c\cdot r_{0} = \pm \pi(r)$.

**Preuve.**

1. **Facteurs évidents.** Comme $q_{1}(1) = q_{2}(1)$, $E$ s’annule en $y = 1$ et en $z = 1$. Donc $E = (1 - y)(1 - z) e$, avec $e$ entier.
2. **Rotations.** La rotation de $x$, $y$, $z$ est un automorphisme de $L$. Elle laisse $r$ invariant. Les trois rotations de $g$, privées de leurs deux facteurs évidents, sont donc toutes divisibles par $r$ dans $L$.
3. **Pgcd.** D’après le lemme A, $\pi(r)$ divise les trois polynômes normalisés, donc leur pgcd $G$ dans $\mathbb{Z}[y, z]$.
4. **Contenu.** Écrivons $\pi(r) = \pm c\cdot r_{0}$, avec $c \ge 1$ le contenu et $r_{0}$ primitif. D’après le lemme B, $c$ divise le contenu de $g$.
5. **Partie primitive.** $\mathbb{Z}[y, z]$ est factoriel. À un signe près, $r_{0}$ est un produit de facteurs irréductibles non constants de $G$, chacun pris au plus autant de fois que dans $G$.
6. **Ni oubli du cas constant.** $r_{0}$ n’est pas constant, comme démontré dans l’audit. Au moins un facteur est donc pris.
7. **Invariance.** Si $r$ est invariant, ses images par rotation, échange de $y$ et $z$, et miroir ont la même forme normalisée, au signe près. Le test d’invariance ne peut donc pas l’écarter. ∎

**Réponse aux trois distinctions de ChatGPT.**

| Question | Réponse |
| --- | --- |
| Factoriser dans $\mathbb{Z}[y, z]$ ou dans $L$ ? | Équivalent après normalisation (lemme A) |
| Facteurs rationnels ? | Un facteur primitif rationnel est entier (lemme B) |
| Monôme et constante ? | Le monôme est une unité ; la constante $c$ est essayée parmi tous les diviseurs du contenu ; les deux signes sont essayés |

### Correspondance avec les programmes

| Étape de la preuve | Fonction | Ce qu’elle fait |
| --- | --- | --- |
| Lemme A | `pol` dans surv\_lib.py | retire le plus petit exposant de $y$ et de $z$ |
| Signe | `norm` dans inverse.py | rend le coefficient dominant positif |
| 1 et 2 | `rho`, puis `ex(p0, D0)`, `ex(…, D1)`, `ex(…, D2)` dans final2.py | tourne $g$, puis divise en vérifiant que le reste est nul |
| 3 | `sp.gcd` dans final2.py | pgcd exact sur les entiers |
| 4 | `ct` et `divs(ct)` | contenu de $g$ et tous ses diviseurs positifs |
| 5 | `factor_list` et `L` dans `facteurs` | chaque facteur est répété selon sa multiplicité |
| 5 et 6 | boucle sur `k` et `combinations` | toutes les sous-familles d’au moins un facteur |
| 7 | `inv6` | rotation, échange, miroir, au signe près |
| Signe de $E$ | boucle `for s in (1, -1)` | essaie $E$ et $-E$, donc les deux ordres de $(q_{1}, q_{2})$ |

Le contenu de $G$ renvoyé par `factor_list` est ignoré. C’est sans conséquence : le contenu utile est repris par `divs(ct)`.

**Hypothèse restante.** La preuve suppose que les fonctions `gcd`, `div` et `factor_list` de SymPy sont correctes. Elle démontre l’algorithme, pas la bibliothèque.

## 2. Un seuil explicite : $M \ge 4K$

**Cadre.** $A$ et $B$ commencent en 0, ont la même longueur $M - 1$ et contiennent tous les entiers de $K$ à $M - 1 - K$. Les bords a, $b$, $a'$, $b'$ ont alors un degré au plus $K$.

### Le seuil de la classification des bords

De $(1 - z)A = a - z^{M} b^{\circ}$, on tire

$$(1 - z)(1 - 1/z) A A^{\circ} = aa^{\circ} + bb^{\circ} - z^{-M} ab - z^{M} a^{\circ}b^{\circ}.$$

Le premier groupe a ses exposants entre $-K$ et $K$. Le deuxième les a entre $-M$ et $-M + 2K$, et le troisième est son miroir. **Si $M \gt 3K$, ces groupes sont disjoints.** L’homométrie donne alors séparément

$ab = a'b'$ et $aa^{\circ} + bb^{\circ} = a'a'^{\circ} + b'b'^{\circ}$.

Le produit $(aa^{\circ})(bb^{\circ}) = (ab)(ab)^{\circ}$ est aussi le même. Deux éléments d’un anneau intègre sont déterminés, à l’ordre près, par leur somme et leur produit. Donc $\lbrace aa^{\circ}, bb^{\circ}\rbrace = \lbrace a'a'^{\circ}, b'b'^{\circ}\rbrace$. On retrouve la classification, avec un seuil explicite. Le lemme 0 s’applique ensuite.

### Le seuil de séparation

**Six fonctions, une par direction.** Pour deux variables distinctes $u$ et $v$ parmi $x$, $y$, $z$, soit $h_{uv}(f)$ le maximum de (exposant de $u$) − (exposant de $v$) sur les monômes de $f$. Cette différence ne dépend pas de l’écriture choisie modulo $xyz = 1$. Il y a six fonctions.

- **Chacune est additive :** $h_{uv}(fg) = h_{uv}(f) + h_{uv}(g)$. En effet, les termes extrêmes de $f$ et de $g$ dans cette direction ont un produit non nul, car l’anneau est intègre.
- **Le niveau est leur maximum :** $\lambda(f) = \max h_{uv}(f)$. Le niveau n’est pas additif en général. Il est seulement **sous-additif** : $\lambda(fg) \le \lambda(f) + \lambda(g)$.

**Valeur de $h_{uv}(\delta)$.** On a $\delta = -x - y - z + 1/x + 1/y + 1/z$. Pour $h_{x}y$, les monômes $x$ et $1/y$ donnent 1, et aucun ne donne plus. Par symétrie, **$h_{uv}(\delta) = 1$ dans les six directions**.

**Valeur de $h_{uv}(\langle V\rangle - \langle V^{\circ}\rangle)$.** Aucun monôme ne dépasse $D$. Dans la direction $xy$, les monômes qui atteignent $D$ sont les $x^{D} z^{j}$. Leur coefficient est $V[0] V[D] (V[j] - V[D-j])$. Il est non nul pour au moins un $j$, car $V$ n’est pas palindrome. L’expression est invariante par permutation des variables, donc **$h_{uv}$ vaut $D$ dans les six directions**.

**Conséquence.** Comme $\langle V\rangle - \langle V^{\circ}\rangle = \delta r$, l’additivité de chaque $h_{uv}$ donne **$h_{uv}(r) = D - 1$ dans les six directions**, donc $\lambda(r) = D - 1$. Pour la suite, la sous-additivité suffit :

- **$\lambda(r) = D - 1$**, démontré ci-dessus.
- **$\lambda(C) \le \max(n_{1}, n_{2})$**, où $n_{1}$ et $n_{2}$ sont les degrés de $q_{1}$ et $q_{2}$. Une constante non nulle a le degré 0.
- **$\lambda(E) \le n_{1} + n_{2}$.** Ses monômes sont des $x^{-i} y^{j} z^{k}$, avec $i \le n_{2}$ et $j$, $k \le n_{1}$, ou l’inverse.

Donc $\lambda(rC)$ et $\lambda(rE)$ sont au plus $D - 1 + n_{1} + n_{2}$. Les centres des sept groupes sont à distance au moins $M$. **Les groupes sont disjoints dès que $M \gt 2(D - 1 + n_{1} + n_{2})$.**

Comme $a = Vq_{1}$ et que $b$ vaut $V^{\circ}q_{2}$ à un monôme près, $D + n_{1} \le K$ et $D + n_{2} \le K$. D’où $n_{1} + n_{2} \le 2K - 2D$. De plus $D \ge 3$ : si $D$ vaut 1 ou 2, $V[0] = V[D]$ rend $V$ palindrome. Le seuil devient

$$2(D - 1 + n_{1} + n_{2}) \le 2(2K - D - 1) \le 4K - 8.$$

**Conclusion.** Si **$M \ge 4K$**, la classification et la séparation sont toutes deux valables, pour toute la classe. Il suffit que le bloc plein contienne au moins $2K$ points. Le seuil ne dépend plus de chaque configuration.

## 3. Certificat de la survivante

Tout ce qui suit se vérifie à la main.

**Données.** $V = 1 - z^{2} + z^{3}$, $q_{1} = 1$, $q_{2} = 1 - t^{3} + t^{6}$.

### Le facteur r

Notons $s = x + y + z$ et $\bar{s} = 1/x + 1/y + 1/z$. Comme $xyz = 1$, $s^{2} = (x^{2} + y^{2} + z^{2}) + 2\bar{s}$, et de même pour le miroir. Posons

$$R = x/y + y/x + x/z + z/x + y/z + z/y = s\cdot\bar{s} - 3.$$

**Affirmation :** $\langle V\rangle - \langle V^{\circ}\rangle = -\delta R$.

**Premier membre, les 27 termes.** Les coefficients de $V$ sont + en degré 0, − en degré 2, + en degré 3. On classe les produits selon les trois degrés choisis, puis on réduit avec $xyz = 1$.

| Degrés | Nombre | Signe | Réduction | Total dans $\langle V\rangle$ |
| --- | --- | --- | --- | --- |
| 0,0,0 ; 2,2,2 ; 3,3,3 | 3 | +, −, + | chacun vaut 1 | 1 |
| 0,0,2 | 3 | − | $x^{2}$ | $-(x^{2} + y^{2} + z^{2})$ |
| 0,2,2 | 3 | + | $y^{2}z^{2} = 1/x^{2}$ | $1/x^{2} + 1/y^{2} + 1/z^{2}$ |
| 0,0,3 | 3 | + | $x^{3}$ | $x^{3} + y^{3} + z^{3}$ |
| 0,3,3 | 3 | + | $y^{3}z^{3} = 1/x^{3}$ | $1/x^{3} + 1/y^{3} + 1/z^{3}$ |
| 2,2,3 | 3 | + | $x^{2}y^{2}z^{3} = z$ | $s$ |
| 2,3,3 | 3 | − | $x^{2}y^{3}z^{3} = 1/x$ | $-\bar{s}$ |
| 0,2,3 | 6 | − | $x^{2}y^{3}$ | $-P$ |

On note

- $P = x^{2}y^{3} + x^{3}y^{2} + x^{2}z^{3} + x^{3}z^{2} + y^{2}z^{3} + y^{3}z^{2}$,
- $N = xy^{3} + x^{3}y + xz^{3} + x^{3}z + yz^{3} + y^{3}z$.

**Le miroir de $P$ est $N$.** Par exemple, le miroir de $x^{2}y^{3}$ est $1/(x^{2}y^{3})$, et en multipliant par $(xyz)^{3} = 1$ on trouve $xz^{3}$. Les six correspondances sont :

| Terme de $P$ | Son miroir, dans $N$ |
| --- | --- |
| $x^{2}y^{3}$ | $xz^{3}$ |
| $x^{3}y^{2}$ | $yz^{3}$ |
| $x^{2}z^{3}$ | $xy^{3}$ |
| $x^{3}z^{2}$ | $y^{3}z$ |
| $y^{2}z^{3}$ | $x^{3}y$ |
| $y^{3}z^{2}$ | $x^{3}z$ |

En retirant le miroir, la constante et les cubes disparaissent. Il reste :

$\langle V\rangle - \langle V^{\circ}\rangle = 2s - 2\bar{s} - 2\sum x^{2} + 2\sum1/x^{2} - P + N$.   (1)

Ici, $\sum x^{2} = x^{2} + y^{2} + z^{2}$ et $\sum1/x^{2} = 1/x^{2} + 1/y^{2} + 1/z^{2}$. La disparition des cubes est exactement la proposition 3.

**Second membre.** Les substitutions permises par $xyz = 1$ sont $xy = 1/z$, $xz = 1/y$ et $yz = 1/x$.

- Donc $\delta = 1 - s + (xy + xz + yz) - xyz = \bar{s} - s$.
- De même, $s^{2} = \sum x^{2} + 2\bar{s}$, et par miroir $\bar{s}^{2} = \sum1/x^{2} + 2s$.
- Le produit $\sum x^{2} \cdot \bar{s}$ a neuf termes. Les trois termes $x^{2}/x$, $y^{2}/y$, $z^{2}/z$ donnent $s$. Les six autres, multipliés par $xyz$, donnent $N$ :

| Terme | Après multiplication par $xyz$ |
| --- | --- |
| $x^{2}/y$ | $x^{3}z$ |
| $x^{2}/z$ | $x^{3}y$ |
| $y^{2}/x$ | $y^{3}z$ |
| $y^{2}/z$ | $xy^{3}$ |
| $z^{2}/x$ | $yz^{3}$ |
| $z^{2}/y$ | $xz^{3}$ |

Donc $\sum x^{2} \cdot \bar{s} = s + N$, puis $s^{2}\cdot\bar{s} = s + N + 2\bar{s}^{2} = s + N + 2\sum1/x^{2} + 4s$. On obtient, puis on prend le miroir :

- $s^{2}\cdot\bar{s} = 5s + 2\sum1/x^{2} + N$,
- $s\cdot\bar{s}^{2} = 5\bar{s} + 2\sum x^{2} + P$.

Comme $R = s\cdot\bar{s} - 3$ :

$\delta R = (\bar{s} - s)(s\cdot\bar{s} - 3) = s\cdot\bar{s}^{2} - s^{2}\cdot\bar{s} - 3\bar{s} + 3s = 2\bar{s} - 2s + 2\sum x^{2} - 2\sum1/x^{2} + P - N$.   (2)

Les expressions (1) et (2) sont opposées terme à terme. ∎

**Contrôle numérique à la main.** Prenons $x = y = 2$ et $z = 1/4$.

- $V(2) = 5$ et $V(1/4) = 61/64$, donc $\langle V\rangle = 1525/64$.
- $V(1/2) = 7/8$ et $V(4) = 49$, donc $\langle V^{\circ}\rangle = 2401/64$.
- La différence vaut $-876/64 = -219/16$.
- $\delta = (-1)(-1)(3/4) = 3/4$, $s = 17/4$, $\bar{s} = 5$, $R = 73/4$, donc $-\delta R = -219/16$.

Multiplié par $y^{2}z^{2}$, $R$ devient $y + z + yz^{3} + y^{3}z + y^{3}z^{4} + y^{4}z^{3}$, le facteur affiché par le programme.

### Le quotient E

Posons $Y = y^{3}$ et $Z = z^{3}$. Alors

$$E = q_{2}(yz) - q_{2}(y) q_{2}(z) = (1 - YZ + Y^{2}Z^{2}) - (1 - Y + Y^{2})(1 - Z + Z^{2})$$

$$= Y + Z - Y^{2} - Z^{2} - 2YZ + Y^{2}Z + YZ^{2} = (1 - Y)(1 - Z)(Y + Z).$$

### L’identité finale

À un monôme près,

$$g = (x/y + y/x + x/z + z/x + y/z + z/y) \cdot (1 - y^{3})(1 - z^{3})(y^{3} + z^{3}).$$

Après multiplication par $y^{2}z^{2}$, il reste 20 monômes, tous de coefficient $\pm1$ :

| Signe | Traits $\lbrace i, j\rbrace$, chacun pour $y^{i} z^{j} + y^{j} z^{i}$ |
| --- | --- |
| + | $\lbrace0,4\rbrace$, $\lbrace1,3\rbrace$, $\lbrace3,7\rbrace$, $\lbrace6,10\rbrace$, $\lbrace7,9\rbrace$ |
| − | $\lbrace0,7\rbrace$, $\lbrace1,9\rbrace$, $\lbrace3,4\rbrace$, $\lbrace3,10\rbrace$, $\lbrace6,7\rbrace$ |

### Reconstruction des bords

**Rappel de la formule (F).** Soit $d = q_{1} - q_{2} = E(y, 0)$, supposé non nul, $k$ son premier exposant et $d[k]$ le coefficient correspondant. Notons Ek le coefficient de $z^{k}$ dans $E$, et $S(y)$ la somme des $q_{2}[i] q_{2}[k-i] y^{i}$ pour $i$ de 1 à $k - 1$. Alors

```math
E[k](y) = d[k] (1 - y^{k}) q_{2}(y) + d(y) \cdot (q_{2}[k] + d[k] + S(y) + q_{2}[k] y^{k}). \qquad \text{(F)}
```

Elle s’obtient en lisant le coefficient de $z^{k}$ dans $q_{2}(yz) q_{1}(y) q_{1}(z) - q_{1}(yz) q_{2}(y) q_{2}(z)$, sachant que $q_{1}[i] = q_{2}[i]$ pour $i \lt k$ et $q_{1}[k] = q_{2}[k] + d[k]$. Le coefficient de $y^{j}$ donne $q_{2}[j] = e_{j} / d[k]$ pour $j \lt k$, et celui de $y^{k}$ donne $q_{2}[k] = (e_{k} + d[k] - d[k]^{2}) / (2 d[k])$, où $e_{j}$ est le coefficient de $y^{j}$ dans $E[k]$.

1. $E(y, 0) = Y - Y^{2} = y^{3} - y^{6}$, donc $q_{1} - q_{2} = y^{3} - y^{6}$, $k = 3$ et $d[3] = 1$.
2. Le coefficient de $z^{3}$ dans $E$ est $1 - 2Y + Y^{2}$. Ses termes de degré 0, 1, 2 en $y$ donnent $q_{2}[0] = 1$ et $q_{2}[1] = q_{2}[2] = 0$.
3. Le terme en $y^{3}$ vaut $-2$, donc $q_{2}[3] = (-2 + 1 - 1)/2 = -1$.
4. La parenthèse de la formule (F) vaut $0 + 0 - y^{3} = -Y$. Donc $(1 - Y) q_{2} = 1 - 2Y + Y^{2} + Y(Y - Y^{2}) = 1 - 2Y + 2Y^{2} - Y^{3} = (1 - Y)(1 - Y + Y^{2})$.
5. On retrouve **$q_{2} = 1 - y^{3} + y^{6}$** et $q_{1} = 1$.

### Contrôles de cohérence

- $V(1) = q_{1}(1) = q_{2}(1) = 1$.
- Coefficients extrêmes : $V[0] = V[3] = q_{1}[0] = q_{2}[0] = 1$.
- Niveau maximal de $r$ : $2 = D - 1$.
- Équilibre : $g$ s’annule en $y = 1$, grâce au facteur $1 - y^{3}$.
- L’écart total $m = 7$ de la famille correspondante est démontré en Lean séparément.

## Ce qui change dans le bilan

**Établi, avec les réserves indiquées :** pour des jumeaux à bords de largeur $K$ et $M \ge 4K$, aucun n’a 1 à 4 longs triplets différents d’envergure au plus 15. À 5 longs, d’envergure au plus 11, la seule boucle est celle de la famille des sept triplets. La réserve sur l’exhaustivité des diviseurs est levée ; restent la confiance dans les programmes et l’absence de relecture humaine.

**Toujours ouvert :**

1. borner l’envergure d’une boucle ayant peu de traits ;
2. montrer que 6 longs imposent au moins un petit triplet ;
3. traiter les jumeaux sans long bloc plein.

La conjecture $m \ge 7$ n’est donc pas démontrée.

> **Mise à jour, 25 décembre 2026.** Pour un écart de 7 exactement et un long bloc plein, la [note 24](24_long_middle_tiles.md) ne borne plus l’envergure : elle résout la boucle avec des positions inconnues. Elle repose sur une recherche par ordinateur. Le point 3 reste ouvert.
