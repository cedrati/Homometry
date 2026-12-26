# Each member of the family has only one twin

*Olivier Cedrati, with Claude (Anthropic). 25 December 2026.*
*Status: the theorem is checked by Lean ([`UnJumeau.un_seul_jumeau`](../../Lean/Homometry/SevenTriples/UnJumeau.lean)). The text below is the same proof in words. No human has reviewed it.*

## 1. Statement

For $n \ge 10$, let

- $A = \lbrace0, 1\rbrace \cup \lbrace3, \ldots, n - 4\rbrace \cup \lbrace n - 1, n, n + 1, n + 5\rbrace$,
- $B = \lbrace0\rbrace \cup \lbrace3, \ldots, n - 4\rbrace \cup \lbrace n - 2, n - 1, n, n + 4, n + 5\rbrace$,

the [family with seven triples](04_seven_triples_family.md).

**Theorem.** Let $C$ be a finite set of integers with the same size and the same distances as $A$. Then, up to a shift or a flip, $C$ is $A$ or $B$.

So $A$ has one twin, $B$, and no other, for every size.

## 2. Proof

Write $X(y)$ for the sum of $y^{x}$ over $x$ in $X$, and $X^{\circ}(y) = X(1/y)$. Two sets have the same size and the same distances exactly when $X\cdot X^{\circ}$ is the same for both. All polynomials here have integer coefficients, and negative powers of $y$ are allowed.

**Step 1. A hidden product.** Let

- $Q = \lbrace0, \ldots, n - 4\rbrace \cup \lbrace n, n + 1, n + 2\rbrace$: a long block, then a block of three,
- $P = 1 - y^{2} + y^{3}$, and its flip $P' = 1 - y + y^{3} = y^{3}\cdot P^{\circ}$.

Then **$A = P\cdot Q$ and $B = P'\cdot Q$**. To check it, multiply by $1 - y$, which turns each block into two terms. In particular $(1 - y)\cdot Q = N$, with

$$N = 1 - y^{n-3} + y^{n} - y^{n+3}.$$

So the family is one small signed tile, laid on $Q$ one way or the other.

**Step 2. $P$ goes entirely to one side.** $P$ has degree 3 and no integer root, so it cannot be factored: it is prime. Since $C\cdot C^{\circ} = A\cdot A^{\circ}$ is a multiple of $P$, either $C$ or $C^{\circ}$ is a multiple of $P$. Flipping $C$ if needed, write $C = P\cdot w$. Dividing by $P\cdot P^{\circ}$ leaves $w\cdot w^{\circ} = Q\cdot Q^{\circ}$.

**Step 3. Only four points to place.** Put $v = (1 - y)\cdot w$. Then $v\cdot v^{\circ} = N\cdot N^{\circ}$ and the coefficients of $v$ add up to 0. The squares of the coefficients of $v$ add up to 4, as for $N$. So $v$ has two coefficients +1 and two coefficients $-1$: a single $\pm2$ would not have sum 0.

For $d \gt 0$, the coefficients of $y^{d}$ in $N\cdot N^{\circ}$ are

| $d$ | 3 | 6 | $n - 3$ | $n$ | $n + 3$ |
| --- | --- | --- | --- | --- | --- |
| coefficient | $-2$ | +1 | $-1$ | +1 | $-1$ |

These distances are all different because $n \ge 10$. A positive coefficient can only come from two points with the same sign. So the two + points and the two − points of $v$ are at distances $n$ and 6, in one order or the other. The distance $n + 3$ must appear between a + and a −, and the distance 3 must appear twice. This leaves four positions: up to a shift, **$v$ is $N$, $N^{\circ}$, $-N$ or $-N^{\circ}$**.

**Step 4. Back to $C$.** Dividing by $1 - y$, $w$ is $\pm Q$ or $\pm Q^{\circ}$, up to a shift. The sign is +, because $C$ has a positive number of points. So $C = P\cdot Q = A$, or $C = P\cdot Q^{\circ}$, which is the flip of $B$. If $C$ was flipped in step 2, we get the flip of $A$, or $B$. ∎

## 3. What Lean checks

[`UnJumeau.lean`](../../Lean/Homometry/SevenTriples/UnJumeau.lean) contains three statements, for every $n \ge 10$:

- `un_seul_jumeau`: the theorem above;
- `B_jumeau`: $A$ and $B$ have the same distances $(A\cdot A^{\circ} = B\cdot B^{\circ})$;
- `B_different`: $B$ is not $A$, even after a shift or a flip.

Two programs agree with it ([`single_twin`](../computations/single_twin/README.md)). One checks steps 1 and 3 up to $n = 200$. The other lists all sets with the distances of $A$ up to $n = 40$, without using the proof.

## 4. What this gives, and what it does not

- **It does not prove that 7 is unique.** The theorem speaks of the twins of $A$. Another pair of sets, far from this family, could still differ in exactly 7 triples. The two statements of [note 22](22_moved_part.md) remain open.
- **The method is old.** Counting squares to limit the factors of a polynomial goes back to Ljunggren (1960). Filaseta, Finch and Nicol (2006, Lemma 2.1) state the link used here: a polynomial with coefficients 0 and 1 has a nontrivial twin exactly when its non-reciprocal part can be factored. We claim no novelty.
- **A possible next step.** The size $n$ never matters in step 3: only four points move. For other sets with a long full middle, [note 24](24_long_middle_tiles.md) describes the twins in another way.

## 5. Sources

- W. Ljunggren, *On the irreducibility of certain trinomials and quadrinomials*, Math. Scand. 8 (1960), 65–70. Not read directly.
- M. Filaseta, C. Finch, C. Nicol, [*On three questions concerning 0,1-polynomials*](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.549.pdf), J. Théor. Nombres Bordeaux (2006). Read in part.
- M. Filaseta, [*On the factorization of lacunary polynomials*](https://arxiv.org/abs/2207.11648) (2022). Read in part.
