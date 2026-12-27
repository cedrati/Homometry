# The energy of squares, and two kinds of witness

*Olivier Cedrati and Claude (Anthropic). 27 December 2026.*
*Status: section 2 counts pairs exactly (`COMPUTED`; a second program, written separately, gives the same numbers). Lemmas 1 to 3 are short written proofs (`WRITTEN_PROOF`). The bounds of sections 3 to 5 are numerical, not proofs, and were computed by one program only. No human has reviewed this note. To our knowledge, this quantity had not been studied for twins: see section 7.*

Two sets of integers with the same distances are *homometric*. If their shapes are different, we call them twins. $n$ is the number of points, $D$ the diameter, and $m$ the number of unmatched triples on each side. [Computer searches](19_six_triples.md) give $m \ge 7$ from 10 points up, but not a proof. This note studies a neighbouring quantity, the energy of squares. A bound on it would not prove $m \ge 7$. It tests a method, and we record where the method stops.

The word *energy* is only an image here. For a physical energy, see [note 32](32_three_body_energy.md).

## 1. Where the idea comes from

A recent OpenAI paper ([*An atomic certificate for triangular-lattice universal optimality*](https://github.com/openai/math/tree/main/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026), 26 September 2026) bounds an energy from below with an auxiliary function. We read its introduction, its overview and its section on energy, not the full proof.

The method does not apply directly to twins:

- it uses energies of pairs of points, and twins have the same distances, so these energies are equal;
- the difference between two twins changes sign when they are exchanged, so it has no lower bound of its own.

So we look at triples, and we square. The *type* of a triple is its two gaps, in any order. Let $w_{t}$ be the number of triples of type $t$ in $A$ minus the number in $B$. Then

$$m = \tfrac{1}{2}\sum_{t} \lvert w_{t}\rvert, \qquad E = \sum_{t} w_{t}^{2}.$$

We call $E$ the *energy of squares*. In usual terms, $2m$ and $E$ are the $\ell^{1}$ norm and the squared $\ell^{2}$ norm of the difference of the two counts of triples. It is 0 only if all triples are matched. The $w_{t}$ are integers, so $E \ge 2m$, with equality when no $\lvert w_{t}\rvert$ exceeds 1.

**Limit.** This inequality goes the wrong way for us: $E \ge 16$ would not by itself give $m \ge 7$.

## 2. What the count shows

Smallest values of $E$ over all 26,209 pairs of diameter at most 27, with the number of pairs in brackets. A set and its flip count once; scaled copies are included.

| $n$ | Smallest | Next |
| --- | --- | --- |
| 6 | 22 (2) | 26 |
| 7 | 16 (2) | 24 |
| 8 | 16 (2) | 24 |
| 9 | 8 (15) | 10 |
| 10, 11, 13, 14, 16 to 19, 21 | 16 (1) | 24 |
| 12 | 16 (1) | 20 |
| 15 | 16 (12) | 18 |
| 20, 22 | 16 (1) | 28 |
| 23 | 58 (1) | none |
| 24 | 36 (1) | 44 |

- From 10 to 22 points, the minimum is 16. The [family with seven triples](04_seven_triples_family.md) reaches it at each size. At 15 points, 11 other pairs, with $m = 8$, reach it too.
- At 23 and 24 points, the family has diameter $n + 5 \gt 27$, so it is outside this count.
- The gap above 16 has two exceptions, 12 and 15 points, the same as for $m$. Otherwise the next value is at least 24.

> **Lemma 1.** The family has $E = 16$ for every $n \ge 10$.

*Proof.* [Note 04](04_seven_triples_family.md) lists the seven unmatched triples of each side. No type is on both sides. For $n \ge 10$, only the type (1, 7) appears twice, and the other 12 types appear once. So $E = 2^{2} + 12$. ∎

**The choice of energy matters.** If a type with two equal gaps counts double, the family has energy 18 (20 at 12 points), and ten pairs at 15 points go below it, with 16.

Apart from Lemma 1, this section is an observation, not a theorem.

## 3. The simple witness, and why it fails

Fix $n$, $D$ and a type $t$. Exchanging $A$ and $B$ changes the sign of $w$, so we may assume $w_{t} \ge 1$ when $t$ is unmatched. A *simple witness* for the bound $c$ is a function $L$, linear in the $w_{s}$ plus a constant, such that

- $L(w) \le \sum w_{s}^{2}$ for **every** real vector $w$;
- $L(w) \ge c$ for all twins of these $n$ and $D$ with $w_{t} \ge 1$.

It proves $E \ge c$ for these twins.

> **Lemma 2.** If there is a simple witness for $c$, then $E(\bar w) \ge c$ for every average $\bar w$ of the vectors $w$ of these twins.

*Proof.* $L \ge c$ on the twins, so also on their averages, and $E \ge L$ everywhere. ∎

This is the usual duality of convex problems. In an average, coefficients of opposite signs cancel, so the energy of one average is a ceiling for all simple witnesses. Each pair needs one type that works for it. For the worst pair, with its best type, the ceiling is about:

| $D$ | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $n = 10$ | 10.8 | 16.0 | 9.3 | 6.3 | 5.3 | 6.3 | 3.8 |
| $n = 12$ | 20.0 | 17.0 | 6.0 | 4.5 | 2.5 | 2.4 | |

The target is 16. According to these numerical ceilings, no simple witness reaches it for $n = 10$, $D = 15$ and 17 to 21, nor for $n = 12$, $D = 17$ to 20, whatever the computing power.

**What this does not exclude.** The $w_{s}$ are integers. A function $L$ that is only below $E$ at integer points could go higher than these ceilings.

We also searched for simple witnesses, with a three-point relaxation that does not use the list of twins:

- $n = 9$, $D = 11$: one pair, $E = 8$. The bound is 8 (to 0.01) for the 5 types tried among its 8. The 10 types tried outside the pair are excluded.
- $n = 10$, $D = 15$: the bound is between 1.3 and 3.2 for 8 types.
- $n = 7$, $D = 12$: the bound is between 1.3 and 3.2 for 6 types. Here the ceiling of Lemma 2 is 16, so it is the relaxation that is weak.

## 4. The witness with squares

Now we look for an identity $E - c\thinspace w_{t}^{2} = \sum g_{i}^{2}$, valid for all homometric pairs of given $n$ and $D$. The $g_{i}$ are polynomials of degree at most 3 in the indicator variables of $A$ and $B$, and they change sign when $A$ and $B$ are exchanged. The identity is taken modulo the equations of the problem, up to degree 6. It gives $E \ge c$ as soon as $w_{t} \ne 0$.

> **Lemma 3.** Fix $n$ and $D$. If the vectors $w$ of the pairs of twins are linearly independent, there is such an identity on the set of these pairs, with $c$ the smallest $E/w_{t}^{2}$ over the pairs with $w_{t} \ne 0$, and with $g_{i}$ linear in $w$.

*Proof.* For each pair $p$, independence gives a linear form $u_{p}$ equal to 1 on $w(p)$ and 0 on the other vectors. Take $g_{p} = \sqrt{E(p) - c\thinspace w_{t}(p)^{2}}\thinspace u_{p}$. ∎

This is ordinary interpolation on a finite set.

The vectors are independent for $n = 10$ and $D = 15$ to 21, and for $n = 12$ and $D = 16$ to 18. They are not for $n = 12$, $D = 19$ (99 pairs, rank 64). In all these cases, each pair has a type for which $c$ is at least the smallest $E$ for that $n$ and $D$. So the obstacle of section 3 disappears when the vectors are independent. When they are not, the lemma says nothing.

**This does not give a proof.** Lemma 3 uses the list of twins. The question is whether the identity follows from the equations alone, in low degree.

A search that does not use the list gives:

| $n$, $D$ | Result |
| --- | --- |
| 9, 11 | 8, the true value, for the type (1, 2) |
| 7, 12 | 16 and 26, the true values for the two pairs |
| 8, 13 | **no result**: the fractions become too large, and the checks rejected the computation |
| 10, 15 | **no result**: too large for our machine |

For (7, 12), 28 types occur in the two pairs. The bound is the true value for 24 of them, and too low for (1, 1), (1, 2), (1, 4) and (2, 3). Each pair contains a type for which it is exact.

## 5. Reading the witness at 9 points

For $n = 9$, $D = 11$, the only pair is

- $A = \lbrace 0, 1, 2, 3, 4, 6, 7, 8, 11\rbrace$
- $B = \lbrace 0, 1, 4, 5, 6, 7, 8, 9, 11\rbrace$

With $P = \lbrace 0, 1, 4\rbrace$ and $Q = \lbrace 0, 2, 7\rbrace$, one is $P + Q$ and the other is $P - Q$, up to a shift.

Its unmatched types are (1, 5), (2, 4), (3, 8), (1, 9) on one side and (1, 2), (5, 6), (4, 6), (1, 8) on the other. Once $w_{(1,2)}^{2} = 1$ is imposed, the solution found satisfies $w_{s} = \pm w_{(1,2)}$ for these eight types, with the signs of the real pair, and $w_{s} = 0$ for the others. So $E = 8$. The solution seems to be unique (numerical test in three random directions).

The seven links $w_{s} = \pm w_{(1,2)}$ do not follow from the linear equations alone: none of them is exact without the squares. We found no short formula, and nothing that extends to other sizes.

## 6. What remains

- **Open:** is $E \ge 16$ for all twins with 10 points or more? No exception up to diameter 27.
- **Open:** is there an identity as in section 4 with a form that does not depend on $n$ and $D$?
- **Stopped by computation:** the simple witness of section 3, in the cases listed there. It is not excluded in general.
- **Not a good road:** larger computations of the same kind. Each $n$ and $D$ must be done again, and the size grows very fast.

The search at 9 points shows one unmatched triple forcing the others. This resembles the searches of notes [17](17_identical_ends.md) and [19](19_six_triples.md), which already give more: $m \ge 7$ from 10 points, with no bound on the diameter.

## 7. What is known, and what is ours

**Known.** Measuring how far apart two sets are from their triples is not a new idea: Kurlin (2023) defines distances between such descriptions, for sets of points in general. The two dualities behind Lemmas 2 and 3 are standard. Dakić (*On the Turnpike Problem*, thesis, 2000) already used semidefinite relaxations, in successive levels, to find a set from its distances. The aim here is different: to bound the difference between two sets with the same distances.

**Ours, to our knowledge.** The smallest value of $E$ for twins, with its gap from 16 to 24 and the two exceptions, and the use of these witnesses for this question. The search was the one described in [note 32](32_three_body_energy.md), section 6, with the same limits.

Programs: [`energy_of_squares`](../computations/energy_of_squares/README.md).
