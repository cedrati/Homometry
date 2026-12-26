# Long middle: why at least 7

*Olivier Cedrati, with Claude (Anthropic). 26 December 2026.*
*Status: written proof, plus one small exact computer search (section 4). Theorem 1 is checked by Lean. The proof was read by a second instance of Claude, with its own programs; it found no gap and asked for three clarifications, made here. No human has reviewed it.*

We use the setting and the notation of [note 24](24_long_middle_tiles.md). $A$ is a set of integers with a long full middle ($N \ge 10w + 10$), and $B$ is a twin of $A$. On each side, $s$ is the number of unmatched triples that are short (all sides near 0) and $l$ the number of long ones (one side near 0, two near $N$). So $m = s + l$.

> **Theorem.** For twins with a long full middle, **at least 7 triples are unmatched**. More precisely, $l \ge 5$, and if $s = 0$ then $l$ is a multiple of 6 and $l \ge 12$.

From 10 points up, this bound was known only by a [large computer search](19_six_triples.md). Here is a short reason, for these sets.

## 1. The hexagon

A long triple has two points near one end of $A$ and one near the other end. A short one has its three points near the same end. Three points and two ends give 8 cases, like the 8 corners of a cube. "All left" and "all right" look the same, because only gaps count. Seen along its diagonal, a cube is **a hexagon and its centre**: 6 places for the long triples, one for the short ones.

The balance of the small sides (rule 3 of note 24) says that the long triples must pay for the short ones. For the [family with seven](04_seven_triples_family.md), the short triples have the sides 1, 7, 8 (twice) in $A$, and 2, 2, 4 and 4, 4, 8 in $B$. One 8 is common, and 5 sides are left. A long triple has one small side, so 5 long triples are needed: $7 = 2 + 5$.

## 2. A multiple of 24

Work with $x$, $y$, $z$ and $xyz = 1$. Write $\langle P\rangle = P(x)P(y)P(z)$, $P^{\circ}(y) = P(1/y)$ and $D = (1 - x)(1 - y)(1 - z)$. Define $W_{b}$ by $\langle b\rangle - \langle b^{\circ}\rangle = -W_{b}\cdot D$.

> **Theorem 1.** For all polynomials $b$, $u$ in $y$ and $1/y$ with integer coefficients, the sum of the absolute values of the coefficients of $g = W_{b}\cdot(\langle u\rangle - \langle u^{\circ}\rangle)$ is a multiple of 24.

This is `Six.multiple_of_24` in [Lean](../../Lean/Homometry/Blocks/Six.lean). Here is the proof.

**Symmetry.** The 6 permutations of $x$, $y$, $z$ and the inversion of all three act on the exponents. They are the 12 symmetries of a hexagon. $W_{b}$ is fixed by all of them; $g$ is fixed by the permutations and changes sign under the inversion. The exponents form orbits:

| Orbit | Size | Coefficients of $g$ |
| --- | --- | --- |
| the origin | 1 | 0 |
| $x^{a}/y^{a}$ and its images | 6 | 0 |
| axis: $x^{k}$ and its images | 6 | $a$ three times, $-a$ three times |
| all others | 12 | $c$ six times, $-c$ six times |

So the sum is $12\sum\lvert c\rvert + 6\sum\lvert a\rvert$.

**Step 1: on the axes, every coefficient is even.** Take the elements fixed by the exchange of $y$ and $z$, keep only their monomials $x^{k}$, and reduce modulo 2. This is a ring homomorphism, because the other contributions to $x^{k}$ come in pairs (it is a case of the Brauer homomorphism). It sends $\langle b\rangle$ and $\langle b^{\circ}\rangle$ to the same thing, $b(x)b(1/x)$, and $D$ to $x + 1/x$, which is not 0. So it sends $W_{b}$ to 0. The coefficients of $W_{b}$ on the axes are even, origin included. The same follows for $h = W_{b}\cdot\langle u\rangle$ and for $g$.

**Step 2: it is enough to count modulo 4.** Let $\rho$ be the sum of the coefficients of $h$ at the origin and at the points $x^{a}/y^{a}$ and their images. With $g(x, y, z) = h(x, y, z) - h(1/x, 1/y, 1/z)$ and Step 1, the sum divided by 12 has the same parity as $(h(1, 1, 1) - \rho)/6$. So we need $h(1, 1, 1) = \rho$ modulo 4.

**Step 3: put $x = y = t$, $z = 1/t^{2}$.** Modulo 2, a square $b(t)^{2}$ is $b(t^{2})$, so $\langle b\rangle - \langle b^{\circ}\rangle$ becomes 0 and $D$ does not. So $W_{b}$ becomes $2w$, where $w$ is symmetric under $t \to 1/t$. Let $w_{0}$ be the constant coefficient of $w$. The sum of the coefficients of $h$ on the line $x^{a}/y^{a}$ is the constant coefficient of $2w\cdot u(t)^{2}\cdot u(1/t^{2})$, which is $2u(1)w_{0}$ modulo 4: by symmetry, the other products come in pairs. There are three such lines, and they meet at the origin, where the coefficient is even. So $\rho = 6u(1)w_{0} = 2u(1)w_{0}$ modulo 4. And $h(1, 1, 1) = 2w(1)u(1)^{3} = 2u(1)w_{0}$ modulo 4. ∎

The number 24 cannot be improved: 48 and 72 both occur.

## 3. No short triple: 12 at least

Suppose $s = 0$. Note 24 (section 4) shows that $g = \pm W_{b}\cdot(\langle u\rangle - \langle u^{\circ}\rangle)$, up to a power of $xy$, and that the sum of the absolute values is $4l$. An edge $i$ – $j$ has $i \ne j$, so no power of $z$ occurs; by symmetry, no power of $x$ or $y$ either. Only orbits of size 12 are left. Let $n$ be the sum of the $\lvert c\rvert$. Then $4l = 12n$, so $l = 3n$, and $n$ is even by Theorem 1: **$l$ is a multiple of 6**.

**$n = 2$ is impossible.** If there is one orbit with $c = \pm2$, every edge appears an even number of times, and $B$ would be $A$ (note 24, section 4). If there are two orbits with $c = \pm1$, put $x = y = t$, $z = 1/t^{2}$ again. By Step 3, used for $b$ and for $u$, all coefficients of $g$ become multiples of 4. The orbit of $x^{p}y^{q}z^{r}$ gives $\pm2$ times the sum of the $t^{-e} - t^{e}$, for $e = 2p - q - r$ and its two analogues. So, in the two orbits together, each value $\lvert e\rvert$ occurs an even number of times. In one orbit the three $\lvert e\rvert$ are different and not 0. So the two orbits have the same three $\lvert e\rvert$. The three $e$ have sum 0, so they are the same up to order and a common sign (`Six.same_triangle`), and the two orbits are equal, a contradiction.

So $n \ge 4$ and **$l \ge 12$**. This value is reached: the ends `#.##.#.#.####.##` and `.#..#.#.#....#` of a long full middle give twins with $s = 0$ and $l = 12$. ∎

## 4. The other cases

The puzzle of note 24, solved with exact fractions:

- **$l \le 4$ is impossible, whatever $s$.** For $l \le 3$ no set of edges satisfies the rules. For $l = 4$, every solution has all its edges an even number of times, so $B$ would be $A$.
- **$l = 5$, $s = 1$: one candidate**, found by two programs. Its short triples have gaps $(4, 4)$ in $A$ and $(2, 2)$ in $B$. But $W_{b}$, which is not constant, must divide the polynomial of the long triples and the one of the short triples. Their greatest common divisor is 1 ([output](../computations/long_middle_tiles/last_candidate_output.txt)). So this candidate is excluded.

So $l \ge 5$, and $l = 5$ needs $s \ge 2$. With section 3, $m = s + l \ge 7$ in all cases. ∎

## 5. What this says, and what it does not

- For twins with a long full middle, 7 is the price of the smallest possible defect: 2 short triples, and the 5 long ones that pay for them.
- **It does not cover the other sets.** From 10 points up, the bound 7 for all sets still rests on the search of note 19.
- Not in Lean: the passage from the sets to $g$, section 3 except `same_triangle`, and the search of section 4.
- We tested the 721 twins with ends of at most 14 cells: 18 have $s = 0$, with $l$ = 12, 30, 36, 42, 54, 60, 72 or 78.

**Related work.** The homomorphism of Step 1 is classical: see D. Treumann, A. Venkatesh, [*Functoriality, Smith theory, and the Brauer homomorphism*](https://annals.math.princeton.edu/2016/183-1/p04), Annals of Math. 183 (2016), section 4.2 (read in part). The 12 symmetries of the bispectrum of a real signal are classical in signal processing. We found no earlier statement of Theorem 1, nor of a congruence on the number of unmatched triples, but the search was short.

## 6. Reproduce

In [`long_middle_tiles`](../computations/long_middle_tiles/README.md): `multiple_of_6.py` checks each step of section 2 on random polynomials, `solver4.cpp` solves the puzzle, `last_candidate.py` excludes the last candidate.
