# With a long full middle, only the family has 7

*Olivier Cedrati, with Claude (Anthropic). 25 December 2026.*
*Status: a written proof that rests on a finite computer search (section 5). The search puts no bound on the size of the ends. Every case was done with exact fractions, and again with a different program. All these programs were written by Claude; no one else has reproduced the search. Several steps are checked by Lean (section 7). No human has reviewed it.*

## 1. Statement

Let $A$ be a set of integers with smallest element 0 and largest element $N$. Suppose that $A$ contains every integer from $w$ to $N - w$, where $w \ge 1$ and $N \ge 10w + 10$. Outside this block, at each end, $A$ is arbitrary.

**Theorem.** If a twin $B$ of $A$ leaves exactly 7 unmatched triples, then $\lbrace A, B\rbrace$ is the [family with seven](04_seven_triples_family.md), up to a shift or a flip.

[Note 20](20_why_seven.md) had checked this for ends of at most 14 cells. Here **the ends can have any size**. So, if the computer search is right, the uniqueness of 7 is settled for sets with a long full middle. It stays open for the others.

Notation: $X^{\circ}$ is $X(1/y)$; $\langle X\rangle = X(x)X(y)X(z)$ with $xyz = 1$; $D = (1 - x)(1 - y)(1 - z)$; "up to a shift" means up to a power of $y$.

## 2. The twin is made with one tile

**Lemma 1.** $B$ also has a full middle: it contains every integer from $2w + 1$ to $N - 2w - 1$.

*Proof.* $A$ and $B$ have the same number $k$ of holes in $[0, N]$. For $w \le d \le N - 2w$, each hole of $A$ spoils exactly one pair at distance $d$, and no pair is spoiled twice. So $A$, and hence $B$, has $N + 1 - d - k$ pairs at distance $d$. Take $d = N - 2w$, which is larger than $N/2$. In $B$, a pair $\lbrace x, x + d\rbrace$ is spoiled by a hole in $[0, N - d]$ or in $[d, N]$. To spoil $k$ pairs, all the holes must be there, so none is strictly between $2w$ and $N - 2w$. ∎

**Proposition.** Up to a shift, and a flip of $B$, **$A = b\cdot M$ and $B = b^{\circ}\cdot M$**, where $b$ is a polynomial with integer coefficients that divides both ends of $A$.

*Where it comes from.* With Lemma 1, this is Corollary 2 of [note 11](11_full_block.md), which assumed that both sets have a full middle. Here is a proof with the exact form that we need.

*Proof.* Write $(1 - y)A = \alpha + y^{N} \beta$ and $(1 - y)B = \gamma + y^{N} \delta$, where $\alpha$, $\beta$, $\gamma$, $\delta$ only involve the ends. Since $N$ is large, equal distances mean $\alpha\beta^{\circ} = \gamma\delta^{\circ}$ and $\alpha\alpha^{\circ} + \beta\beta^{\circ} = \gamma\gamma^{\circ} + \delta\delta^{\circ}$.

Put $p = \gcd(\alpha, \gamma)$, $\alpha = pq$, $\gamma = pr$. Then $\beta = r^{\circ}t^{\circ}$ and $\delta = q^{\circ}t^{\circ}$ for some $t$, and the second equation becomes

$$(pp^{\circ} - tt^{\circ})(qq^{\circ} - rr^{\circ}) = 0.$$

- If $qq^{\circ} = rr^{\circ}$, then $r = \pm q^{\circ}$ up to a shift, because $q$ and $r$ have no common factor. Take $b = q$.
- If $pp^{\circ} = tt^{\circ}$, write $p = af$ and $t = \pm a^{\circ}f$ up to a shift, with $a$ and the cofactor of $f$ without common factor. Then $a$ divides the four ends: $(1 - y)A = a\cdot(fq \pm y^{N} f^{\circ}r^{\circ})$ and $(1 - y)B = a\cdot(fr \pm y^{N} f^{\circ}q^{\circ})$. The mirror of the second factor is, up to sign and shift, the first one. So after a flip of $B$, $A = a\cdot M$ and $B = a^{\circ}\cdot M$, the first case with $b = a$. ∎

No theorem from outside is needed, and the length is explicit. Write $(1 - y)M = u + y^{N} v^{\circ}$, so that the two ends of $A$ are $b\cdot u$ and $b\cdot v^{\circ}$. The first coefficient of $b\cdot u$ is 1 and its sum is 1; the last coefficient of $b\cdot v^{\circ}$ is $-1$. So the first and last coefficients of $b$, $u_{0}$ and the lowest coefficient of $v$ are $\pm1$, $b(1) = \pm1$, and $v(1) = -u(1)$.

## 3. Short and long triples

As in note 20, the difference in triples is $F = W\cdot(\langle N\rangle + \langle N^{\circ}\rangle)$, up to sign, where $N = u + y^{N} v^{\circ}$ and $\langle b\rangle - \langle b^{\circ}\rangle = -W\cdot D$. For $B \ne A$, neither $b$ nor $M$ is symmetric.

**Separation.** Every monomial of $F$ is at distance at most $S \lt 2w$ from a point $N\cdot(a, b)$ with $a$, $b$ in $\lbrace-1, 0, 1\rbrace$. So each side of an unmatched triple is at most $S$ or at least $N - S$. All the separations used in this note hold when $N \gt 8w$; the hypothesis $N \ge 10w + 10$ leaves a margin.

An unmatched triple is *short* (three sides near 0) or *long* (one side near 0, two near $N$). Let $s$ and $l$ be their numbers on each side, so that **$m = s + l$**. The long triples are read on

$g(x, y) = W\cdot G$, with $G = v(xy)u(x)u(y) + u(xy)v(x)v(y)$.

A long triple with long sides $N - i$ and $N - j$ is an **edge** $i$ – $j$, red if it comes from $A$ and blue if it comes from $B$. It gives $\pm(x^{i} y^{j} + x^{j} y^{i})$ in $g$.

**Lemma 2 (rules of the puzzle).**

1. Each number has as many red edges as blue edges.
2. Each value $i + j$ occurs an even number of times. So does each value among $2i - j$ and $2j - i$.
3. The short sides $\lvert i - j\rvert$ and the sides of the short triples balance between red and blue.
4. For the short triples $(p, q)$, each nonzero value among $p - q$, $2p + q$, $p + 2q$ occurs an even number of times.

*Proof.* Two facts hold for any twins.

- **Balance.** The sides of the unmatched triples of $A$ and those of $B$ are the same, with multiplicity. This follows from `cotes_dist` (Lean, file `Parite`): the sides of all triples are determined by the distances.
- **Parity.** For each $v \ne 0$, the values $2p + q$, $p + 2q$ and $q - p$ of all unmatched triples $(p, q)$ of $A$ and $B$, taken together, contain $v$ an even number of times. This is `Trois.parite_h` (Lean).

A long triple with edge $i$ – $j$, $i \lt j$, has sides $j - i$, $N - j$ and $N - i$. Its three values are $N - (2j - i)$, $N - (2i - j)$ and $2N - (i + j)$. The values of the short triples are at most $2S$ in size. Since $N \gt 4S$, the values near 0, near $N$ and near $2N$ do not mix. The balance of the sides near $N$ gives (1), and that of the sides near 0 gives (3). Parity near $2N$ and near $N$ gives (2), and parity near 0 gives (4). ∎

## 4. Three cases without a computer

**Lemma 3.** Let $f$ and $g$ be nonzero polynomials in $y$ and $1/y$, over the integers or modulo 2. If $\langle f\rangle = \langle g\rangle$, then $g = y^{k}\cdot f$ for some $k$.

*Proof.* Let $\pi$ be an irreducible factor of $f$, not a power of $y$. Then $\pi(x)$ is prime in the ring of polynomials in $x$, $y$ and their inverses, and it divides neither $g(y)$ nor $g(1/(xy))$. So $\pi(x)$ has the same multiplicity in $f(x)$ and in $g(x)$. The same holds with $f$ and $g$ exchanged. So $g = c\cdot y^{k}\cdot f$ with $c$ a constant and $c^{3} = 1$, hence $c = 1$. ∎

**$l = 0$ is impossible.** Then $G = 0$, so $v = -y^{k} u$ (`G_nul` in Lean, after a shift). So $M$ is symmetric, and $B$ is a flip of $A$.

**If every edge appears an even number of times, $B$ is $A$.** Then $W\cdot G = 0$ modulo 2, so one of the two factors is 0 modulo 2. If $G = 0$ modulo 2, `G_nul` modulo 2 shows that $M$ is symmetric modulo 2. If $W = 0$ modulo 2, then $\langle b\rangle = \langle b^{\circ}\rangle$ modulo 2, and $b$ is symmetric modulo 2 by Lemma 3. In both cases $A$ and $B$, up to a shift and a flip, are equal modulo 2. Their coefficients are 0 and 1, so they are equal. We call these solutions *doubled*.

**If $s = 0$, then $l$ is a multiple of 3.** Then $\langle u\rangle + \langle u^{\circ}\rangle + \langle v\rangle + \langle v^{\circ}\rangle = 0$. At $x = 1$ this gives $uu^{\circ} = vv^{\circ}$. So $\langle u\rangle$ and $\langle u^{\circ}\rangle$, and $-\langle v\rangle$ and $-\langle v^{\circ}\rangle$, have the same sum and the same product. By Lemma 3, $v = -u$ or $v = -u^{\circ}$ up to a shift. The first case was excluded above. In the second one, $G = \pm(\langle u\rangle - \langle u^{\circ}\rangle) = \pm W_{u}\cdot D$ up to a power of $xy$, so $g = \pm W\cdot W_{u}\cdot D$ up to the same power. The polynomial $W\cdot W_{u}\cdot D$ does not change when $x$, $y$, $z$ are permuted, and changes sign when they are inverted. These 12 operations move the exponents in groups of 12, or of 6 for the exponents fixed by an exchange. An exponent fixed by an operation that changes the sign has coefficient 0. So the sum of the absolute values of the coefficients is a multiple of 6. It is also $4l$: each edge gives two distinct monomials, and a red edge never equals a blue one. In particular **$l = 7$, $s = 0$ is impossible**. ∎

## 5. The puzzle

For $m = 7$, the pairs $(l, s)$ left are those with $1 \le l \le 6$ and $s = 7 - l$. By rule 1, the edges form closed cycles with alternating colours. Each rule says that some values must coincide, so the solutions are found by solving linear systems. A value that occurs an odd number of times must equal another such value, so each branch of the search is forced. **There is no bound on the numbers.** The search is exhaustive ([programs](../computations/long_middle_tiles/README.md)):

| $l$ | $s$ | Solutions |
| --- | --- | --- |
| 1 | 6 | none (a red edge would equal a blue one) |
| 2, 3 | 5, 4 | none |
| 4 | 3 | only solutions where every edge appears an even number of times: excluded |
| 5 | 2 | 2 |
| 6 | 1 | 1, besides excluded ones as for $l = 4$ |

So three candidates remain. Now $g = W\cdot G$, and $W$ does not change when $x$, $y$, $z$ are permuted. So $W$ must be a product of factors of $g$ with this property, and $W$ is not constant (note 20: $\lVert W\rVert \ge 6$). We factored $g$ for the three candidates ([output](../computations/long_middle_tiles/factors_output.txt)).

- For two of them, no product of factors has this property: we tested every product with two independent libraries, SymPy ([output](../computations/long_middle_tiles/invariant_products_output.txt)) and FLINT ([output](../computations/long_middle_tiles/factors_flint_output.txt)). They are excluded.
- For the third one, up to a power, **$g = (1 - x^{3})(1 - y^{3})(x^{3} + y^{3})\cdot W_{P}$**, where $W_{P}$ is the six-term polynomial of the tile $P = 1 - y^{2} + y^{3}$. The only invariant product of factors is $W_{P}$ itself, so $W = \pm W_{P}$.

**Scale.** The solutions are found up to a shift and a factor $k$. By the diameter lemma (note 02), $N$ is a side of an unmatched triple. By the ends lemma (`Echelle.bouts` in Lean, with $j = 1$), so is $N - 1$. So 0 and 1 are both ends of edges. In each candidate the ends of the edges have no common divisor, so $k = \pm1$.

## 6. The third candidate is the family

**The tile.** The highest power of $x$ in $W_{b}$ is $\deg b - 1$, and it is 2 for $W_{P}$, so $b$ has degree 3. Its first and last coefficients are $\pm1$ (section 2). Solving $W_{b} = \pm W_{P}$ coefficient by coefficient leaves only $P$ and its flip, up to sign ([output](../computations/long_middle_tiles/tile_solve_output.txt)). So $b = P$.

**The rest.** We have $G = \pm(1 - x^{3})(1 - y^{3})(x^{3} + y^{3})$, once $u$ and $v$ are shifted to start at exponent 0 ($G$ is symmetric in $x$ and $y$, so the power of $xy$ is the same on both sides). Let $d$ be the degree of $u$. The lowest power of $y$ in $G$ gives $v = -u + \varepsilon(y^{3} - y^{6})$. The highest power is $d + \deg v$; its coefficient cannot vanish, otherwise $v = -u$ and $G = 0$. So $d + \deg v = 6$, and comparing the highest coefficients gives

$(y^{6-d} - y^{d})\cdot u = (1 - y^{3})(\varepsilon' - \varepsilon\cdot y^{d+3})$, with $\varepsilon$, $\varepsilon' = \pm1$.

For $d = 3$ the left side is 0, and for $d = 1$, 2, 4, 5 it is 0 at $y = 0$, but the right side is not. For $d \gt 6$ the left side has negative powers. For $d = 0$, $u = \pm1$ and $v = \mp (1 - y^{3} + y^{6})$. For $d = 6$ the roles of $u$ and $v$ are exchanged, which is a flip. So $(1 - y)M = \pm(1 - y^{n-3} + y^{n} - y^{n+3})$ with $n = N - 5$. By [note 23](23_single_twin.md), $A = P\cdot M$ and $B = P^{\circ}\cdot M$ are the family. ∎

## 7. What Lean checks

Lean 4.37.0, Mathlib `b19a33db`, files `LongMilieu`, `UneTuile` and `Bord` in [`Lean/Homometry/Blocks`](../../Lean/README.md). No `sorry`, no added axiom.

| Step | Lean statement | Covers |
| --- | --- | --- |
| Lemma 1 | `milieu_plein` | Complete: sets of integers, distances as in the rest of the project |
| Proposition, from the sets to their ends | `classification_ensembles` ([`Blocks/Bords`](../../Lean/README.md), note 11) | Two sets with a full middle have the same differences exactly when their ends satisfy the two equations. With Lemma 1, it applies here with $K = 2w + 1$ |
| Proposition | `une_tuile_laurent` | The algebra, from the two equations on the ends to the tile $b$. It works with the real polynomials in $y$ and $1/y$; for this, Lean proves that they have unique factorization (`UniqueFactorizationMonoid ℤ[T;T⁻¹]`, which Mathlib did not have) |
| Proposition | `cle`, `miroir_associe` | The identity $(pp^{\circ} - tt^{\circ})(qq^{\circ} - rr^{\circ})$ and the step: $xx^{\circ} = zz^{\circ}$ without common factor gives $z = \pm x^{\circ}$ |
| Section 4, $l = 0$ and "doubled" solutions | `G_nul` | If $G = 0$, then $v = -u$. It holds over any domain, so also modulo 2 |
| Section 4, $s = 0$ | `paires` | Two pairs with the same sum and product are equal |
| Section 5, third candidate | `candidat` | The factorization of $g$ |
| Section 6 | `milieu_famille`, `pas_de_u`, `u_constant`, `u_six` | If $G = \pm(1 - x^{3})(1 - y^{3})(x^{3} + y^{3})$, the middle is the one of the family |

**Not in Lean.** The passage from the sets to the puzzle (section 3); the assembly of the steps into one theorem; Lemma 3; the reduction modulo 2 of $W$ and the count of terms by groups of 6 (section 4); the computer search (section 5); the factorizations of the other two candidates and the list of degree-3 tiles, which are done by computer algebra.

## 8. Checks

- **The puzzle, $l = 1$ to 5.** Three programs give the same solutions. The last one (`solver4.cpp`) works with exact fractions, without random points or rounding, and stops if a number is too large.
- **The puzzle, $l = 6$, $s = 1$.** Two programs give the same single solution. `puzzle2.cpp` compares numbers at random points modulo $2^{61} - 1$. `solver8.cpp` works with exact fractions, without random points; it takes about 20 minutes and visits about 8 million states. The intermediate lists agree too: of the 140 isolated edge configurations of the first program, 139 are printed by the second, and the last one lies in one of its families with two parameters.
- **Weakest point.** Both programs come from the same author and use the same rules (Lemma 2). A program written by someone else is still needed.
- All the programs were written by Claude. ChatGPT (OpenAI) audited an earlier version of this note. That audit led to the new proof of Lemma 2, to Lemma 3 and to the exact program. ChatGPT also checked the three solutions with its own program, but not that there are no others.
- While writing `solver3.cpp`, a sign error made it lose the family. The error was seen for that reason, and fixed.
- All 158 pairs with ends of at most 12 cells, with middles of 22 and 34 cells, follow the proposition: the tile divides both ends. They all satisfy the rules of the puzzle, and the six pairs with $s = 0$ have $l$ multiple of 3 ([output](../computations/long_middle_tiles/conditions_output.txt)).
- These pairs use 29 tiles. After 7, the smallest numbers are 10 for $1 - y^{2} + y^{3} - y^{5} + y^{6}$ and 12 for $1 - y^{4} + y^{6}$ and $1 - y + y^{2} - y^{4} + y^{5}$.

**A dead end.** We hoped for $m \ge \lVert W_{b}\rVert + 1$. It is false: $1 - y^{2} + y^{3} - y^{5} + y^{6}$ has $\lVert W\rVert = 30$ and gives 10.

## 9. What remains for the 7

*Update, 26 December 2026:* [note 29](29_at_least_seven.md) shows that twins with a long full middle always have $m \ge 7$. It also improves the case $s = 0$ of section 4: $l$ is a multiple of 6, and at least 12.

The proof uses the long middle only once, but in an essential way: it separates the short triples from the long ones, and it turns the twins into one tile. A set without a long full middle has no such separation. For these sets, note 22 still states what is missing. The search up to diameter 32 finds no other pair with 7 from 10 points up.

**Related work.** For fixed ends and $N$ large enough, the proposition also follows from a theorem of Schinzel on polynomials with a large gap (see W. Sawin, M. Shusterman, M. Stoll, [*Irreducibility of polynomials with a large gap*](https://arxiv.org/abs/1803.10811), Acta Arith. 192 (2020), Theorem 1.2), under extra hypotheses. The proof above does not use it.
