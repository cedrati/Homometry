# Which twin has the larger sum? A general rule

*Olivier Cedrati and Claude (Anthropic). 27 December 2026.*
*Status: the theorem is checked by Lean ([`WhoWins`](../../Lean/Homometry/Winner/WhoWins.lean), `LEAN_VERIFIED`). A second instance of Claude tried to refute it with its own programs, and found no counterexample. The counts of section 5 are `COMPUTED`. To our knowledge the theorem is new; one of its two tools is known: see section 6. No human has reviewed this note.*

Two sets with the same distances are *homometric*. If their shapes are different, we call them twins. [Note 32](32_three_body_energy.md) treats one family. Here is a rule for every pair of twins built from two sets that *lean*.

## 1. The statement

Let $P$ and $Q$ be two finite sets of real numbers. Let $A$ be the set of the sums $x + y$, and $B$ the set of the differences $x - y$, with $x$ in $P$ and $y$ in $Q$. We suppose that all sums are different, and all differences too. Then $A$ and $B$ have the same distances.

A set **leans to the left** if, for any three of its points $x \lt y \lt z$, we have $y - x \le z - y$. It **leans to the right** if we always have $y - x \ge z - y$. For example, $\lbrace 0, 1, 4\rbrace$ and $\lbrace 0, 1, 2, 4, 8\rbrace$ lean to the left, and $\lbrace 0, 3, 4\rbrace$ leans to the right. A set with three points always leans to at least one side.

For three points, let $p$ be the product of their three distances.

> **Theorem.** If $P$ and $Q$ lean to the same side, then for every real $s \ge 1$ the sum of $p^{s}$ over the triples of $A$ is **at most** the sum over the triples of $B$. If they lean to opposite sides, it is at least that sum.

So the side decides, not the power. At $s = 1$ there can be a tie. If $A$ and $B$ are twins, there is none for $s \gt 1$ (section 4).

The same is true for the sum of $f(p)$, for every function $f$ that is continuous on $[0, \infty)$, does not decrease, is differentiable for $x \gt 0$, and such that $x f'(x)$ is convex.

## 2. First tool: an identity

For three numbers let $V(w) = (w_{1} - w_{2})(w_{2} - w_{3})(w_{3} - w_{1})$, and let

$$L(w) = (2w_{1} - w_{2} - w_{3})(2w_{2} - w_{3} - w_{1})(2w_{3} - w_{1} - w_{2}).$$

For three different points, $L \ge 0$ if they lean to the left, and $L \le 0$ if they lean to the right.

Take three points $u$ of $P$ and three points $v$ of $Q$. There are six ways to pair them. Let $X_{1}, X_{2}, X_{3}$ be the values of $V(u + \sigma v)$ for the three even permutations $\sigma$, and $Y_{1}, Y_{2}, Y_{3}$ the values of $V(u - \sigma v)$ for the three odd ones.

> **Lemma 1.** As polynomials in $x$, $\thinspace\prod (x - X_{j}) - \prod (x - Y_{j}) = L(u)\thinspace L(v)\thinspace x$.

*Proof.* Expand. ∎

So the $X_{j}$ and the $Y_{j}$ have **the same sum and the same product**. Only the middle coefficient changes. It is larger for $X$ by $L(u)L(v)$.

## 3. Second tool: three numbers with the same sum and the same product

Extend $f$ to an even function on the line. It is then convex.

> **Lemma 2.** Let $X$ and $Y$ be two triples of real numbers with the same sum and the same product. If $X_{1}X_{2} + X_{2}X_{3} + X_{3}X_{1} \ge Y_{1}Y_{2} + Y_{2}Y_{3} + Y_{3}Y_{1}$, then $\sum f(X_{j}) \le \sum f(Y_{j})$.

*Proof.* Changing all signs, we may suppose that we have $S \ge 0$ for the sum $S$. Let $K \ge 0$ be the difference of the two middle coefficients. Then $\prod (x - X_{j}) = \prod (x - Y_{j}) + Kx$.

*If the product is negative or 0*, write $X = (a, b, -c)$ and $Y = (a', b', -c')$ with $a \ge b \ge 0$, $c \ge 0$, and the same for $Y$. Taking $x = a$, then $x = -c'$, in the identity gives $a' \ge a$ and $c' \ge c$. As $a + b = S + c$ and $a' + b' = S + c'$, the absolute values of $Y$ weakly majorize those of $X$. This is enough, because $f$ is convex and does not decrease on $[0, \infty)$.

*If the product is positive*, each triple is either made of three positive numbers, or of one positive and two negative numbers.

- Both of the second kind: the same method works.
- $X$ of the first kind, $Y$ of the second: the positive number of $Y$ is at least $S = X_{1} + X_{2} + X_{3}$, and weak majorization holds again. The opposite case is impossible, by the signs of the middle coefficients.
- Both of the first kind, in decreasing order: the identity gives $X_{3} \le Y_{3} \le Y_{2} \le X_{2} \le X_{1} \le Y_{1}$. If $X_{3} = X_{2}$ or $X_{2} = Y_{1}$, the two triples are equal. If not, choose $H(x) = f(x) - \alpha - \beta x - \gamma\ln x$ that vanishes at $X_{3}$, $X_{2}$ and $Y_{1}$. Since $x H'(x) = x f'(x) - \beta x - \gamma$ is convex, $H \ge 0$ between $X_{3}$ and $X_{2}$, and $H \le 0$ between $X_{2}$ and $Y_{1}$. So $\sum H(X_{j}) \le 0 \le \sum H(Y_{j})$. The terms in $\alpha$, $\beta$, $\gamma$ are the same on both sides. ∎

## 4. Proof of the theorem

It is enough to compare the sums over all ordered triples of $A$ and of $B$, where a point may be repeated: the triples with a repeated point give the same number of terms $f(0)$ on both sides.

An ordered triple of $A$ comes from an ordered triple of $P$ and one of $Q$. Fix three points $u$ of $P$ and three points $v$ of $Q$, and add over the six orders of $v$. By Lemmas 1 and 2, applied to $v$ and to $v$ with two points exchanged, the part of $A$ minus the part of $B$ has the sign of $-L(u)L(v)$, or is 0.

- If the three points of $u$ are different, and those of $v$ too, this gives the sign announced.
- If two points of $u$ are equal, the term of $(a, a, b)$ cancels that of $(b, b, a)$: this changes $u$ into its mirror image. The same holds for $v$. If the three points are equal, the term is 0. ∎

**Ties.** This part is not in Lean. For $f(x) = x^{s}$ with $s \gt 1$, Lemma 2 is strict when $K \gt 0$. If $K = 0$ for all choices, then one of the two sets has $L = 0$ for all its triples. A set that leans and has this property has at most two points, or three equally spaced points. It is then its own mirror image, up to a shift, so $A$ and $B$ have the same shape and are not twins.

**In Lean:** `WhoWins.key` for Lemma 1, `three` for Lemma 2, `who_wins` and `who_wins_pow` for the theorem, when $P$ and $Q$ lean to the same side. For opposite sides, replace $Q$ by its mirror image: this exchanges $A$ and $B$. The sums there are over ordered triples, as above.

## 5. What it explains, and where it stops

- **Few unmatched triples.** According to our [computer lists](19_six_triples.md), all twins with at most 6 unmatched triples come from two sets with three points, up to a common scale and a shift. Such sets always lean. So the winner is the same for all $s \gt 1$. This holds for the 1,015 pairs of this kind up to diameter 27, for the 16 powers tested. At $s = 1$, 234 of them tie.
- **For $s = 2$ no hypothesis is needed.** By the formula of [note 30](30_counting_by_three.md), section 5, the difference is $-4K(P)K(Q)$, where $K(P)$ measures how much $P$ leans on average.
- **Below 1 the rule fails.** With $P = \lbrace 0, 1000, 2001\rbrace$ and $Q = \lbrace 0, 1, 5\rbrace$, which both lean to the left, $B$ wins for $s = 1.001$, and $A$ wins for $s = 0.999$, 0.5 and $-3$. So the physical force of note 32, with $s = -3$, is not covered.
- **The family with seven triples is not covered**: its factors are not two sets. Note 32 proves its rule separately.
- **Among all 26,209 pairs** up to diameter 27, the winner is the same for the 16 powers 1, 1.1, 1.25, 1.5, 1.75, 2, 2.25, 2.5, 3, 3.5, 4, 5, 6, 7, 8, 9 in 18,256 cases, about 70 %, if we ignore ties.

## 6. What is known, and what is ours

**Known.**

- For positive numbers, Lemma 2 is known. It is the case of three variables, with fixed sum and product, of a theorem of Pompe and Neff (2015). It is also contained in the "equal variable method" of Cîrtoaje (2007): his condition, $f'(1/x)$ convex, is equivalent to ours. We found the lemma before their papers, and claim only the extension to numbers of any sign, for even $f$, which we did not find stated.
- For one value instead of three points, comparing sums and differences is classical: $E\lvert X - Y\rvert^{s} \le E\lvert X + Y\rvert^{s}$ for independent variables with the same law and $0 \lt s \le 2$ (Buja, Logan, Reeds and Shepp 1994; Lifshits, Schilling and Tyurin 2012). Here the pair distances agree, and the first difference is between triples.
- Lemma 1 is an elementary identity between classical invariants of three points. We do not claim it as new.

**Ours, to our knowledge.** The theorem: the side on which $P$ and $Q$ lean decides the winner, for all powers $s \ge 1$ at once. Also its Lean proof.

**How we searched.** On 27 December 2026, 30 web searches and pages for this note, after about 50 for notes 31 and 32. We read mostly abstracts, excerpts and automatic summaries. An absence in a search is not a proof. If you know an earlier reference, please tell us: we will cite it and correct this note.

## 7. Open

- Which other pairs $P$, $Q$ have a winner that does not depend on the power?
- What replaces the rule for forces that fade with distance?

Programs: [`who_wins`](../computations/who_wins/README.md).
