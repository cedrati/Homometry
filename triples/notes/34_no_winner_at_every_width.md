# With a bell, no twin wins at every width

*Olivier Cedrati and Claude (Anthropic). 27 December 2026.*
*Status: the proposition is proved here and checked by Lean ([`NoWinner`](../../Lean/Homometry/Winner/NoWinner.lean)). The counts in section 4 are [computed](../computations/no_winner/README.md), not proved. The general fact about lists is known or very close to known results (section 3). This is a remark, not a major result.*

## 1. The statement

Take two finite sets of distinct points, in any space with a distance, with the same number of points and the same list of distances, repetitions included. Choose $k \ge 3$. For a group of $k$ points, let $p$ be the product of the distances inside the group. Suppose that the lists of the numbers $p$ of the two sets are different.

> **Proposition.** Let $D(t)$ be the sum of $e^{-tp}$ over the groups of the first set, minus the sum for the second set. Then $D(t)$ takes strictly positive and strictly negative values for $t \gt 0$. The same is true with the bell $e^{-(tp)^{2}}$.

So neither twin has the larger sum at every width.

*Proof.* Each pair of points lies in the same number of groups. So the product of all the numbers $p$ is the same for both sets. Write $a_{i}$ for the numbers $p$ of the first set and $b_{i}$ for those of the second. The two lists have the same length, so $D(t)/t$ stays bounded near 0, and the formula of Frullani gives

$$\int_{0}^{\infty} \frac{D(t)}{t}\thinspace dt = \sum_{i} \ln\frac{b_{i}}{a_{i}} = 0.$$

Suppose that $D$ never takes one of the two signs. A continuous function with one sign and with integral 0 is 0 everywhere. But the functions $e^{-tp}$, for different $p$, are linearly independent, so the two lists would be equal. For the bell, replace each $p$ by $p^{2}$ and $t$ by $t^{2}$. ∎

The two conditions on the sets are needed:

- **Repetitions count.** {0, 1, 2, 4} and {0, 1, 3, 4} have the same distances 1, 2, 3, 4 if repetitions are ignored. Their products are 2, 6, 12, 16 and 6, 6, 12, 12, and the first set wins at every width: with $x = e^{-2t}$, the difference is $x(1 - x^{2})(1 - x^{5})$.
- **The points are distinct.** With repeated points some products are 0, and one side can win at every width.

For another function $f(tp)$, with $f$ continuous and with finite limits at 0 and at infinity, the same integral shows this: either $D$ is 0 everywhere, or $D$ takes both signs (`balance` in Lean).

## 2. What it means

- A usual way to prove that one shape is best for a whole class of forces is to prove it for every Gaussian bell, and then to mix the bells (Cohn and Kumar, 2007). For the sum of $f(p)$, this cannot rank two twins: neither beats the other for every bell in $p$. This says nothing about other shapes.
- The bells here are bells in the product $p$, not in the distance. For a sum over pairs, two twins are always equal.
- There is no contradiction with [note 32](32_three_body_energy.md). The power $1/p^{s}$ is a mix of all the bells, with weights $t^{s-1}$. The balance can fall on the same side for every $s$, as in the family of note 32.

## 3. What was known

- The integral is known. Vila, Nakano and Castro ([arXiv:2606.14019](https://arxiv.org/abs/2606.14019), Theorem 5.2 and Corollary 5.3) use it to show that an order between two Laplace transforms gives an order between the means of $\ln X$. They call this comparison classical.
- Equality of laws for two variables in this order is a studied question (Bhattacharjee 1999, *Probab. Engrg. Inform. Sci.* 13, 201–207; Cai and Wu 1997, *J. Appl. Probab.* 34, 711–719). We read only the abstracts. The general fact about two lists may be there.
- What we add is one remark: two sets with the same distances always satisfy the condition, because the products over groups of $k$ points balance. We did not find this remark in a search of about twenty queries. This is not a proof that it is new.

## 4. Checks

- **Lean.** `twins_exp` and `twins_bell` prove the proposition for any two metric spaces. Axioms: the three usual ones.
- **All 26,209 pairs of twins of integers up to diameter 27** (scaled copies included), groups of 3. For each pair the two lists differ, and at least one change of sign was found. On a grid of widths, we found up to 6 changes for $e^{-tp}$ and up to 7 for the bell. These numbers are lower bounds: a grid can miss changes.
- **Other cases, no failure:** groups of 4 and 5 points up to diameter 16; twins of 4 and 5 points on small grids in the plane; the sets {0, 1, 4, 6} and {0, 1, 3, 7} among 12 equally spaced points on a circle.
