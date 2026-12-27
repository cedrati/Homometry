# Counting by three: why 9?

*Olivier Cedrati, with Claude (Anthropic). 26 December 2026.*
*Status: Theorem 1 and its corollary are checked by Lean. Lemma 2 and section 5 are written proofs. Conjecture 3 is supported by computation only. A second instance of Claude read this note with its own programs: it confirmed the proofs, and refuted the first form of the conjecture, which is corrected here. No human has reviewed this note.*

Two sets of integers with the same distances are *homometric*. If their shapes are different, we call them twins. Let $n$ be their number of points, and $m$ the number of triples of one that are missing from the other.

According to a [computer search](19_six_triples.md), $m \ge 7$ from 10 points up, and the pairs with $m \le 6$ all have 9 points. Why 9? This note gives a proof for a part of these pairs, and says where a proof for the others must look.

## 1. The theorem

Call a triple $i \lt j \lt k$ *balanced* if its two gaps $j - i$ and $k - j$ have the same remainder modulo 3. Let $T(A)$ be the number of balanced triples of $A$.

> **Theorem 1.** Let $A$ and $B$ be two finite sets of integers with the same distances, and $n$ points each. Then
>
> 1. $T(A) - T(B)$ is a multiple of 6;
> 2. if $n$ is not a multiple of 9, it is a multiple of 18;
> 3. if $n$ is not a multiple of 3, it is a multiple of 54.

> **Corollary.** If fewer than 18 triples are unmatched ($m \lt 18$) and $T(A) \ne T(B)$, then **$n$ is a multiple of 9**.

Indeed, matched triples count the same on both sides, so $\lvert T(A) - T(B)\rvert \le m$. In [Lean](../../Lean/Homometry/AtLeastFour/ModThree.lean): `ModThree.mod_three` and `ModThree.nine_divides`.

If $m \lt 6$, part 1 gives $T(A) = T(B)$. If $m = 6$ and $T(A) \ne T(B)$, the six unmatched triples are all balanced on one side, and none of them is on the other side.

## 2. The proof

Let $r_{0}, r_{1}, r_{2}$ be the numbers of points of $A$ with remainder 0, 1, 2 modulo 3, and $s_{0}, s_{1}, s_{2}$ the same numbers for $B$.

**What the distances say.** Both sums are $n$. The number of distances divisible by 3 is $\sum r_{i}(r_{i} - 1)/2$, so $\sum r_{i}^{2} = \sum s_{i}^{2}$. Hence the sums of the products two by two are equal too.

**What the triples say.** The triple $i, j, k$ is balanced when $i + j + k$ is a multiple of 3, that is, when the three remainders are all equal or all different. So

$$T(A) = \sum \frac{r_{i}(r_{i} - 1)(r_{i} - 2)}{6} + r_{0}r_{1}r_{2}.$$

The sum of the cubes is a function of the two sums above, plus $3r_{0}r_{1}r_{2}$. This gives

$$T(A) - T(B) = \tfrac{3}{2}\delta, \qquad \delta = r_{0}r_{1}r_{2} - s_{0}s_{1}s_{2}.$$

It remains to show that 4 divides $\delta$, that 9 divides it if $3 \nmid n$, and that 3 divides it if $3 \mid n$ and $9 \nmid n$.

**A shortcut for the factor 3** *(added on 27 December 2026).* For three points, count 1, take away 1 for each pair with equal remainders, and add 3 if the three remainders are equal. The result is 1 if the triple is balanced, and 0 if not. The first two parts only depend on the distances. So $T(A) - T(B)$ is 3 times the difference of the numbers of triples with three equal remainders. This shows at once that it is a multiple of 3. The same function, "all equal or all different modulo 3", is used for sunflower-free families in recent work on tensors ([Maaz](https://www.mmaaz.ca/writings/tensorgeometry.html), read through a summary).

**A shift.** Put $a = s_{0} - r_{0}$, $b = s_{1} - r_{0}$, $c = s_{2} - r_{0}$, $x = r_{1} - r_{0}$, $y = r_{2} - r_{0}$. Then

$$x + y = a + b + c, \qquad xy = ab + bc + ca, \qquad \delta = -abc.$$

**4 divides $\delta$.** If $a, b, c$ are all odd, $x + y$ and $xy$ are both odd, which is impossible. If two of them are even, we are done. If only $a$ is even, then $xy$ is odd and $xy = a(b + c) + bc \equiv bc$ modulo 4. For odd numbers, the product modulo 4 determines the sum modulo 4. So $x + y \equiv b + c$, and 4 divides $a$.

**If $3 \nmid n$, 9 divides $\delta$.** Here $a + b + c = n - 3r_{0}$ is not a multiple of 3.
- If none of $a, b, c$ is a multiple of 3, two are equal modulo 3 and the third is their opposite. Up to a global sign, $x + y \equiv 1$ and $xy \equiv 2$ modulo 3, which has no solution.
- If only $a$ is a multiple of 3, then $b \equiv c$, because $b + c$ is not a multiple of 3. So $xy \equiv b^{2}$ and $x + y \equiv 2b$, hence $x \equiv y$ modulo 3. Then $(x - y)^{2}$ and $(b - c)^{2}$ are multiples of 9. But $(x - y)^{2} = (b - c)^{2} + a^{2} - 2a(b + c)$, so 9 divides $a$.
- If two of them are multiples of 3, we are done.

**If $3 \mid n$ and $9 \nmid n$, 3 divides $\delta$.** Three numbers whose sum is a multiple of 3 are all equal or all different modulo 3, and the sum of the squares is 0 or 2. So $A$ and $B$ are in the same case. If the remainders are all different, both products are multiples of 3. If all $r_{i} \equiv r$ and all $s_{i} \equiv s$, we need one more fact: the sum of the squares of the distances, $n\sum a_{i}^{2} - \left(\sum a_{i}\right)^{2}$, where the $a_{i}$ are the points. The sum of the points is $\equiv 3r \equiv 0$ modulo 3, on both sides. So 9 divides $n\left(\sum a_{i}^{2} - \sum b_{i}^{2}\right)$, and since $9 \nmid n$, 3 divides the difference of the two sums of squares. These sums are $\equiv 2r$ and $\equiv 2s$. So $r \equiv s$, and 3 divides $\delta$. ∎

This extra fact is needed: with 6 points, the counts $(0, 3, 3)$ and $(1, 1, 4)$ have the same sum and the same sum of squares, but $T$ differs by 6 (`two_equalities_not_enough` in Lean: not a multiple of 18).

## 3. How much does it explain?

All pairs of twins up to diameter 23 (4,586 pairs, [output](../computations/mod_three/mod_three_output.txt)):

| Unmatched triples | Points | Pairs | With $T(A) \ne T(B)$ |
| --- | --- | --- | --- |
| 4 | 9 | 11 | 0 |
| 5 | 9 | 3 | 0 |
| 6 | 9 | 415 | 227 |

So, up to this diameter, the corollary explains the multiple of 9 for **about half of the pairs with 6**, and never for 4 or 5. The other pairs are perfectly balanced modulo 3, and this argument does not see them. The corollary does not exclude 18, 27… points either. Among the 1,732 pairs whose size is not a multiple of 3, all have $T(A) = T(B)$: this list does not put part 3 to a real test.

## 4. The centre and the axes

Let $A = PQ$ and $B = PQ^{\circ}$ as in the [main note](01_main_note.md), with $\langle P\rangle = P(x)P(y)P(z)$ and $xyz = 1$. The map of the differences is

$$F = (\langle P\rangle - \langle P^{\circ}\rangle)(\langle Q\rangle - \langle Q^{\circ}\rangle) = \langle A\rangle + \langle A^{\circ}\rangle - \langle B\rangle - \langle B^{\circ}\rangle.$$

The sum of the absolute values of its coefficients is $24m$. It lives on a hexagonal grid, with a centre and three axes: the places of the "triples" with two equal points.

> **Lemma 2.** If $A$ and $B$ are sets, $F$ is zero at the centre and on the three axes.

*Proof.* On an axis, the coefficient of $\langle A\rangle$ is $\sum_{i} A_{i}^{2}A_{i-d}$ for some $d$. In a set each $A_{i}$ is 0 or 1, so $A_{i}^{2} = A_{i}$, and this is the number of pairs of points at distance $\lvert d\rvert$ (or $n$ if $d = 0$). It is the same for $A$, $A^{\circ}$, $B$ and $B^{\circ}$. ∎

This is false when a point can weigh more than 1, and then 9 is no longer the only size. Take $m$ to be the sum of the absolute values divided by 24, and the size to be the total weight:

| $P$ | $Q$ | Weight | $m$ |
| --- | --- | --- | --- |
| $\lbrace0, 1, 3\rbrace$ | $\lbrace0, 1, 2, 5\rbrace$ | 12 | 6 |
| $\lbrace0, 1, 3\rbrace$ | $\lbrace0, 1, 2, 4, 5\rbrace$ | 15 | 5 |

So **a proof of the bound 7 from 10 points up must use the fact that each point counts once**, as the [main note](01_main_note.md) already said (section 6). Lemma 2 says where this fact enters. Theorem 1 does not use it: it also holds for points counted several times (`ModThree.main_list`; the triples and the distances then include those with equal points). It cannot be enough alone.

> **Conjecture 3.** Let $P$ and $Q$ be polynomials with integer coefficients, whose first and last coefficients are 1, and neither equal to its mirror image. If $F$ is zero at the centre and on the three axes, and the sum of its absolute values is at most 144, then $\lvert P(1)Q(1)\rvert = 9$.

It would give the bound 7 from 10 points up without the search of note 19. Indeed, for twins, $A = PQ$ and $B = PQ^{\circ}$ up to shifts. The first and last coefficients of $P$ and $Q$ can be taken equal to 1 ([note 18](18_three_point_factors.md), section 1). Neither is its own mirror image, because $A$ and $B$ have different shapes. The axes are empty by Lemma 2, and $n = P(1)Q(1)$.

The number 144 cannot be replaced by 168: the [family with seven](04_seven_triples_family.md) has empty axes and any size from 10 up.

**The condition on the ends is needed.** Our first form of the conjecture did not have it, and it is false: $P = 2 + 3y + y^{2}$ and $Q = 1 + y + y^{4}$ give empty axes, $m = 6$ and weight 18.

We found no exception to Conjecture 3 in these ranges, where the first and last coefficients are 1 ([output](../computations/mod_three/axes_output.txt)):

| Degree of $P$, $Q$ | Coefficients | Products | Empty axes, $m \le 6$ |
| --- | --- | --- | --- |
| $\le 11$ | 0, 1 | 1,848,003 | 384, all of weight 9 |
| $\le 7$ | −1 to 1 | 514,605 | 12, all of weight 9 |
| $\le 6$ | −1 to 2 | 794,430 | 4, all of weight 9 |
| $\le 6$ | 0 to 3 | 794,430 | none |

Very few of these products have empty axes, so this is a weak test. A second program looked where empty axes are more frequent: polynomials with few terms, and quotients of such polynomials by $1 - y^{k}$, with degrees up to 40 and ends $\pm1$ ([output](../computations/mod_three/axes_sparse_output.txt)). Some products are counted several times.

| $P$ | $Q$ | Products | With empty axes | Exceptions |
| --- | --- | --- | --- | --- |
| at most 4 terms, degree $\le 12$ | at most 5 terms, degree 8 to 24 | 21,779,330 | 324,170 | 0 |
| degree $\le 5$ | quotient, degree $\le 40$ | 2,506,700 | 71,399 | 0 |
| degree 3 to 6 | quotient, degree $\le 26$ | 163,727,244 | 205,460 | 0 |

In these three searches, the smallest $m$ with empty axes and a weight other than 9 is exactly 7. A [further search](../computations/mod_three/more_search/README.md), with products built on purpose and a guided random search, found no exception either.

## 5. Tools for a proof

These statements are checked on random products by [`rings.py`](../computations/mod_three/rings.py). They are not in Lean, and nobody else has reviewed them. $P$ and $Q$ are as in Conjecture 3, with degrees $N$ and $M$.

**Rings.** Write a monomial of $F$ as $x^{i}y^{j}$, with $z = 1/(xy)$. Its ring is the largest of $\lvert i\rvert$, $\lvert j\rvert$, $\lvert i - j\rvert$. For sets, this is the longest side of the triple. The rotations of the hexagon permute the coefficients of $F$, and only the centre is fixed. So $F$ is made of six equal sectors, one of them being $0 \le j \lt i$, plus the centre. If the axes are empty, $m \le 6$ means that **the absolute values in one sector have a sum of at most 24**.

**The border.** On the last ring, $N + M$, one sector carries $G = (P - P^{\ast})(Q - Q^{\ast})$, up to sign. Its sum $e$ of absolute values is a multiple of 4, and at least 4. Indeed $G \ne 0$ is symmetric and $G(1) = 0$, so its middle coefficient $g$ is even, and twice the sum of the coefficients before the middle is $-g$. Modulo 4, this gives $e \equiv \lvert g\rvert - g \equiv 0$.

**Moving a symmetric factor.** If $S$ is its own mirror image, then replacing $(PS, Q)$ by $(P, QS)$ does not change $F$, because $\langle S\rangle = \langle S^{\circ}\rangle$. So "both factors have three terms" can only be true *for a good choice* of the factors. For example $P = 1 - y + y^{3}$ and $Q = 1 + y + y^{2} + y^{6} + \ldots + y^{11}$ give twins with 9 points and $m = 4$. Here $1 + y + y^{2}$ divides $Q$, and moving it gives $1 + y^{4} + y^{5}$ in place of $P$.

**A number that factors.** For a triple with sides $p$, $q$, $p + q$, take the square of the product of the sides. Let $J$ be the sum over the triples of $A$, minus the sum over those of $B$. Let $M_{r} = \sum p_{i}i^{r}$ and $K(P) = M_{0}^{2}M_{3} - 3M_{0}M_{1}M_{2} + 2M_{1}^{3}$. If $A$ and $B$ are sets, then

$$J = -4\thinspace K(P)\thinspace K(Q).$$

*Proof.* Put $x = e^{u}$, $y = e^{v}$, $z = e^{w}$ with $u + v + w = 0$. Expanding $\log P$, the first term of $\langle P\rangle - \langle P^{\circ}\rangle$ is $K(P)uvw$. So the part of degree 6 of $F$ is $K(P)K(Q)(uvw)^{2}$. Take $(u, v, w) = (t, t, -2t)$: this is $4K(P)K(Q)t^{6}$. On the other side, a triple gives $4\left(\alpha^{6} + \beta^{6} + \gamma^{6}\right)t^{6}/720$, with $\alpha = 2p + q$, $\beta = -(p + 2q)$, $\gamma = q - p$. The "triples" with two equal points cancel by Lemma 2. Let $n_{2} = p^{2} + pq + q^{2}$ and $D = (pq(p + q))^{2}$. Then $\alpha^{6} + \beta^{6} + \gamma^{6} = 66n_{2}^{3} - 81D$ and $p^{6} + q^{6} + (p + q)^{6} = 2n_{2}^{3} + 3D$. The sides of the triples are the same in $A$ and $B$, so the sum of the second numbers, with signs, is 0. Then the sum of the first ones is $-180J$, and $4K(P)K(Q) = -J$. ∎

$K(P)$ is always even, because $M_{1} \equiv M_{2} \equiv M_{3}$ modulo 2. So **$J$ is a multiple of 16**. If 3 does not divide $n$, a shift modulo 3 makes $M_{1} \equiv 0$, so $M_{3} \equiv 0$ and $K(P) \equiv 0$ modulo 3, and $J$ is a multiple of 144. Up to diameter 21, it is then even a multiple of 432 (723 pairs): observed, not proved.

## 6. Paths that led nowhere new

- **The symmetry of quarks, SU(3).** The hexagon and its centre are the weights of a representation of this group. The dictionary is correct, but it only says again what we knew. It did suggest looking at the point where $x = y = z$ is a cube root of 1, which led to Theorem 1.
- **Tomography.** Reading $F$ along lines, like a scanner, gives again the balance of the sides ([note 24](24_long_middle_tiles.md)), and less than the parity rule. This is an observation, not a theorem.
- **The border alone.** With $Q = 1 + y + y^{3}$ and $P = 1 + y^{2} + y^{3} + y^{4} + y^{5} + y^{12}$, we have $e = 4$, the smallest value, but $m = 35$ (the axes are not empty here). The border does not control the inside: a proof must enter the inner rings.
- **Large sets, large norms.** One could hope that some size of $F$ grows with $n$. It does not: in the family with seven, the sum of the absolute values is 168 for every $n$.
- **A price** *(added on 27 December 2026).* In the same work on tensors, an impossibility is proved by one "price": a function that respects products. Here $F$ is a product too, and $24m \ge \lvert F(x, y, z)\rvert$ whenever $\lvert x\rvert = \lvert y\rvert = \lvert z\rvert = 1$. By a classical theorem of Gelfand, the linear functions that respect products and never exceed the sum of the absolute values are exactly these values at one point. For the family with 7, from 10 to 21 points, the best point only gives $m \ge 2$ or $m \ge 3$ ([numerical](../computations/mod_three/price_output.txt)). So prices of this kind cannot prove the bound 7.

## 7. What is open

- The pairs with $T(A) = T(B)$: about half of the known pairs with $m = 6$, and all pairs with 4 or 5.
- Why 18, 27… points are impossible with $m \le 6$, without the computer search.
- Conjecture 3.

**Related work.** We found no earlier statement of Theorem 1, but the search was short. The proof is elementary, so it may be known. The reconstruction of sets from their triples is studied by Jaming and Kolountzakis, [*Reconstruction of functions from their triple correlations*](https://nyjm.albany.edu/j/2003/9-12.html), New York J. Math. 9 (2003), 149–164 (abstract read).

## 8. Reproduce

Programs in [`mod_three`](../computations/mod_three/README.md).
