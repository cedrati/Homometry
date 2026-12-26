# The price of a twin

*Olivier Cedrati, with Claude (Anthropic). 25 December 2026.*
*Status: the theorem and its equality case are checked by Lean ([`Prix`](../../Lean/Homometry/Price/Prix.lean), [`Minimum`](../../Lean/Homometry/Price/Minimum.lean)). They use a theorem of Smyth (1971) as an explicit assumption: that theorem is not in the Lean library. No human has reviewed this note.*

## 1. In words

Two different sets with the same distances are called twins. Each set has a number, its **price**, that can be computed from the distances alone.

- A set that has a twin costs at least $\rho^{2} = 1.7548\ldots$, where $\rho = 1.3247\ldots$ is the **plastic number**: $\rho^{3} = \rho + 1$.
- So a set that costs less than $\rho^{2}$ has no twin: its distances give it back, up to a shift or a flip.
- The bound is exact: some twins cost $\rho^{2}$.

The price does **not** explain the number 7 (section 6).

## 2. The price

Write $A(y)$ for the sum of $y^{a}$ over $a$ in $A$, after a shift that makes the smallest point 0. The price $M(A)$ is the product of $\max(1, \lvert z\rvert)$ over the complex roots $z$ of $A(y)$. This is the **Mahler measure** of the polynomial. For any integer polynomial, one also multiplies by the absolute value of the leading coefficient. Three facts are used:

- $M(pq) = M(p)\cdot M(q)$;
- $M(p) \ge 1$ when $p$ has integer coefficients and is not 0;
- $M(p)$ does not change when $p$ is flipped, or multiplied by a power of $y$ (Lean needs only the power of $y$).

By Jensen's formula, $\log M(A)$ is also the average of $\log \lvert A(y)\rvert$ over the unit circle. In diffraction terms, $\lvert A(y)\rvert^{2}$ is the light intensity, and it is given by the distances. So twins have the same price, and the price can be read from the light without knowing the set.

**Smyth's theorem (1971).** Let $q$ be an irreducible polynomial with integer coefficients and $q(0) \ne 0$. If $q$ is not equal to its flip, up to sign, then $M(q) \ge \rho$.

## 3. Theorem

**Theorem.** Let $A$ be a finite set of integers. If $A$ has a twin $C$ (same size, same distances, not a shift or a flip of $A$), then $M(A) \ge \rho^{2}$.

**Proof.** Write $X^{\circ}$ for the flip of $X$. Same size and same distances mean $C\cdot C^{\circ} = A\cdot A^{\circ}$.

1. Let $P$ be the greatest common divisor of $A$ and $C$. Then $A = P\cdot Q$ and $C = P\cdot R$, where $Q$ and $R$ have no common factor. Dividing, $Q\cdot Q^{\circ} = R\cdot R^{\circ}$. So $R$ divides $Q^{\circ}$, and $Q^{\circ}$ divides $R$: $R$ is $Q^{\circ}$, up to sign and shift.
2. If $Q$ were equal to its flip (up to sign and shift), $C$ would be a copy of $A$. If $P$ were equal to its flip, $C$ would be a copy of the flip of $A$. Both are excluded, so neither $P$ nor $Q$ is equal to its flip.
3. A product of polynomials equal to their flips is equal to its flip. So $P$ has an irreducible factor that is not equal to its flip, and so does $Q$. By Smyth, $M(P) \ge \rho$ and $M(Q) \ge \rho$. Then $M(A) = M(P)\cdot M(Q) \ge \rho^{2}$. ∎

## 4. The bound is reached

The small tile of the [family with seven](04_seven_triples_family.md) is $P = 1 - y^{2} + y^{3}$. It vanishes at $-1/\rho$, and its price is exactly $\rho$: it is as cheap as Smyth allows.

Enlarging a polynomial ($y$ becomes $y^{3}$) does not change its price. A full block $1 + y + \ldots + y^{L-1}$ costs 1, because its roots are on the unit circle. So

$A = P(y)\cdot P(y^{3})\cdot(1 + y + \ldots + y^{L-1})$, with $B = P(y)\cdot P^{\circ}(y^{3})\cdot(1 + y + \ldots + y^{L-1})$,

costs exactly $\rho\cdot\rho\cdot1 = \rho^{2}$, for every $L$. It remains to choose $L$ so that the coefficients are 0 and 1. For $L = 9$:

- $A = \lbrace0, 1, 3, 4, 5, 8, 15, 16, 20\rbrace$
- $B = \lbrace0, 1, 5, 12, 13, 15, 16, 17, 20\rbrace$

These are two different sets with the same distances, at the lowest possible price. The program finds that $L = 9$ and every $L$ from 12 to 60 also work.

This is not the only cheap shape. In an exhaustive list up to width 17, the narrowest twins at price $\rho^{2}$ have width 15: $\lbrace0, 1, 2, 3, 5, 7, 10, 11, 15\rbrace$ and $\lbrace0, 1, 5, 8, 9, 10, 11, 13, 15\rbrace$. They are again the tile, times the tile enlarged (by 2), times a symmetric part. The four sets of 14 points in [note 13](13_mirror_of_measurement_fr.md) (in French) also contain the tile and the tile enlarged by 3, but a third factor makes them more expensive. Whether all twins at price $\rho^{2}$ have this form is open here.

## 5. The two twins as a filter

For the family with seven, $P\cdot B = P'\cdot A$, where $P' = 1 - y + y^{3}$ is the flip of $P$. On the unit circle $\lvert P\rvert = \lvert P'\rvert$, so $B$ is $A$ passed through a filter that changes the phases and no intensity. Engineers call this an **all-pass filter**. It is an image, not a new result: any pair of twins has such a filter.

## 6. What this does not do

- **It does not explain 7.** On the 158 pairs of [note 24](24_long_middle_tiles.md) with a full middle, the family is only ninth in price: 1.9554 at the size used there. The pair at price $\rho^{2}$ has 12 unmatched triples, not 7. The price and the number of unmatched triples are only loosely linked (rank correlation 0.49).
- **It is a one-way test.** A price above $\rho^{2}$ says nothing. In random samples of 2000 sets, the test answers for 94% of dense sets of width 10 (density 0.9), 64% at width 20 and 19% at width 40. At density 0.5 it answers for 5% at width 20 and none at width 40.
- **The idea is probably not new.** Lemke, Skiena and Smith bound the number of twins of a set of $n$ points by $n^{\beta}/2$ with $\beta = 1.2324827$. That number is ln $2 / (2 \ln \rho)$: what one gets by counting factors that are not equal to their flip, each with price at least $\rho$. We have not read their proof. Our bound uses the same ingredients, and we claim no novelty. We did not find the statement $M(A) \ge \rho^{2}$, or its equality case, in a short search.

## 7. What is checked, and how

| Statement | Status |
| --- | --- |
| Smyth's theorem | assumption, `Prix.Smyth`; proved by Smyth in 1971, not in Lean |
| A twin costs at least $\theta^{2}$, if Smyth's bound holds with $\theta \ge 1$ | Lean, `Prix.prix_jumeau` |
| Below $\theta^{2}$, the distances determine the set | Lean, `Prix.distances_suffisent` |
| $M(P) = M(P(y^{3})) = \rho$, and $M(A) = \rho^{2}$ for the product of section 4, for every $L$ | Lean, without Smyth: `Prix.prix_tuile`, `prix_tuile3`, `prix_modele` |
| The pair with 9 points: same distances, not a copy, price $\rho^{2}$ | Lean, without Smyth: `Prix.minimum_atteint` |
| $\rho^{2}$ is the lowest price of a twin | Lean, with Smyth: `Prix.prix_minimal` |
| $P$ vanishes at $-1/\rho$; $P\cdot B = P'\cdot A$ for the family | Lean: `Prix.racine_plastique`, `Prix.passe_tout` |
| The price is an average over the circle, so the distances give it | classical (Jensen), not in Lean |
| Lengths $L$ up to 60, all sets up to width 17, figures of section 6 | computed ([`price`](../computations/price/README.md)) |

In Lean the price is defined by the complex roots, as in section 2. The theorem is stated for sets of non-negative integers; a shift gives the general case.

## 8. Sources

- C. J. Smyth, *On the product of the conjugates outside the unit circle of an algebraic integer*, Bull. London Math. Soc. 3 (1971), 169–175. Not read directly; statement taken from the next source.
- C. J. Smyth, [*The Mahler measure of algebraic numbers: a survey*](https://arxiv.org/abs/math/0701397). Read in part.
- P. Lemke, S. S. Skiena, W. D. Smith, [*Reconstructing sets from interpoint distances*](https://www.springerprofessional.de/reconstructing-sets-from-interpoint-distances/14341852) (2003). Abstract only; the bound is quoted from a [later paper](https://www.academia.edu/106168624/Reconstructing_Numbers_from_Pairwise_Function_Values).
- J. Rosenblatt, P. D. Seymour, *The structure of homometric sets*, SIAM J. Algebraic Discrete Methods 3 (1982), 343–350: twins as products $P\cdot Q$ and $P\cdot Q^{\circ}$. Not read directly.
