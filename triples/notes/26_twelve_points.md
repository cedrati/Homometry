# On a clock, twelve points are enough

*Olivier Cedrati, with Claude (Anthropic). 25 December 2026.*
*Status: the theorem is checked by Lean ([`Douze`](../lean/Douze.lean)). It uses a theorem of Pebody (2004) as an explicit assumption. **The result is not new:** it follows from a general theorem of Radcliffe and Scott (section 4). What this note adds is a short direct proof and its check in Lean. No human has reviewed it.*

## 1. The question

Take a clock with n equally spaced positions, and choose some of them. The *shapes with k points* of this set are the shapes of all its parts with k points, up to a rotation or a flip, counted with multiplicity.

[Note 21](21_lengths_only.md) shows that shapes with 3 or 4 points are not always enough to recognize a set. Is some fixed number always enough, whatever the size of the clock?

**Theorem.** Yes. If two sets on the same clock have the same shapes with at most 12 points, they are equal up to a rotation or a flip.

The best number is not known to us. Domina and Ceriotti (2026) publish two different sets, on 20,790 positions, with the same shapes up to 7 points. We did not check that pair. If it is right, **the best number is between 8 and 12**.

## 2. What was known: six points, with the direction

Count the ways to place a pattern P in a set X **without flipping it**: this is d(X, P), the number of rotations that send P into X.

**Theorem (Pebody, 2004).** On any clock, if d(X, P) = d(Y, P) for every pattern P with at most 6 points, then Y is X after a rotation.

But shapes do not tell the direction. They only give the sum d(X, P) + d′(X, P), where d′ counts the placements of the flipped pattern. We must find the direction again.

## 3. Proof: double the number of points

Write s(X, P) = d(X, P) + d′(X, P) and u(X, P) = d(X, P) − d′(X, P). The shapes give s. The number u measures the direction, and it is hidden.

**Step 1. The product of two hidden numbers is visible.** Place P and Q independently in X. If Q is at a rotation t from P, this places one larger pattern, with at most |P| + |Q| points. Adding over all t,

- d(X, P)·d(X, Q) + d′(X, P)·d′(X, Q) is a sum of numbers s(X, P ∪ (Q + t));
- d(X, P)·d′(X, Q) + d′(X, P)·d(X, Q) is a sum of numbers s(X, P ∪ (t − Q)).

The difference of the two lines is **u(X, P)·u(X, Q)**. So the shapes with at most 12 points give all these products for patterns of at most 6 points.

**Step 2. Only one sign is missing.** Suppose that X and Y have the same shapes with at most 12 points. Then u(X, P)·u(X, Q) = u(Y, P)·u(Y, Q) for all P and Q with at most 6 points. So u(Y, ·) is u(X, ·) or −u(X, ·), with the same sign for all patterns. Flipping Y changes this sign. So after a flip of Y if needed, d(X, P) = d(Y, P) for all patterns with at most 6 points.

**Step 3.** By Pebody's theorem, Y is X after a rotation, and possibly a flip. ∎

**Often, fewer points are enough.** The same proof gives more:

- if some pattern with at most j points already tells X from its flip, then 6 + j points are enough. For example 9 points, when j = 3;
- if r points with the direction are enough on a given clock, then 2r points are enough without it. Pebody proved r = 3 when n is a power of an odd prime or a product of two odd primes: there, **6 points are enough**.

## 4. This is a known method

- Radcliffe and Scott, *Reconstructing under group actions*, prove that the number of points is at most multiplied by the corresponding number for the quotient group. For the flip, this factor is 2. With Pebody's 6, this gives 12 on a clock.
- They write the consequence for the plane: **36 points are enough** for every finite set of the plane, up to isometry. It comes from the 18 points of Pebody, Radcliffe and Scott (2003), which are for motions that keep the direction.
- For each dimension, Pebody, Radcliffe and Scott conjecture that some number of points is enough. As far as we found, this is open from dimension 3 on. This number must grow with the dimension ([note 21](21_lengths_only.md), section 4).

We found these papers after writing the proof above.

## 5. Why pairs that need many points exist

This explains the construction of Domina and Ceriotti. Let n = n₀·n₁·n₂, without common divisors. Choose a pattern α on a clock with n₁ positions and a pattern β on a clock with n₂ positions. A position t is in X if

- n₀ divides t, and t modulo n₁ is in α, or
- n₀ does not divide t, and t modulo n₂ is in β.

Flip α only: this gives X′. To see a difference, a pattern must show the direction of α **and** the direction of β at the same time. Suppose that p points are needed to see the direction of α, and q for β. Then X and X′ have the same shapes with fewer than p + q points.

*Proof.* A pattern P is split in two by each position g: the part I that falls on multiples of n₀, and the rest J. So d(X, P) is a sum over the ways to split of d(α, I)·d(β, J). In s(X, P) − s(X′, P), each term becomes u(α, I)·u(β, J), up to sign. It is 0 if I has fewer than p points or J fewer than q points. ∎

With n = 2·7·11 = 154 and three points in each pattern, p = q = 3, so the shapes agree up to 5 points. A [program](../computations/lengths_only/README.md) confirms it for one choice.

## 6. What Lean checks

| Statement | Lean |
| --- | --- |
| The number of shapes gives d + d′ | `Douze.compte` |
| The two sums of step 1 | `Douze.meme_sens`, `Douze.sens_contraire` |
| Step 2, with r + j points | `Douze.orienter` |
| If r points with the direction are enough in a finite commutative group, 2r points are enough without it | `Douze.double` |
| 12 points are enough on every clock | `Douze.douze`, with Pebody's theorem as the assumption `Douze.Pebody` |
| The version with r + j points | `Douze.plus_fin` |

**Not in Lean.** Pebody's theorem; section 5; and the fact that two parts of a clock are congruent in the plane exactly when a rotation or a flip of the clock sends one to the other. This last point is easy: three points determine the circle, so an isometry between two parts with at least 3 points sends the circle to itself.

## 7. Sources

- L. Pebody, [*The reconstructibility of finite abelian groups*](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/reconstructibility-of-finite-abelian-groups/AC34CE37E4EADC905C023A24E93C9951), Combin. Probab. Comput. 13 (2004), 867–892. Abstract only; the case r = 3 is quoted from [Keleti and Kolountzakis](https://arxiv.org/abs/math/0603415).
- A. J. Radcliffe, A. D. Scott, [*Reconstructing under group actions*](https://people.maths.ox.ac.uk/scott/Papers/actions.pdf). Read in part.
- L. Pebody, A. J. Radcliffe, A. D. Scott, [*Finite subsets of the plane are 18-reconstructible*](https://people.maths.ox.ac.uk/scott/Papers/plane.pdf), SIAM J. Discrete Math. 16 (2003), 262–275. Read in part.
- M. Domina, M. Ceriotti, [*Using large language models to probe the limits of atom-centered structural descriptors*](https://arxiv.org/abs/2607.26984) (2026). Read in part.
