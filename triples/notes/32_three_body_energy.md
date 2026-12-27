# Which twin has the lower energy?

*Olivier Cedrati and Claude (Anthropic). 27 December 2026.*
*Status: the lemma, the theorem and the sign of the energy are checked by Lean ([`ThreeBody`](../../Lean/Homometry/SevenTriples/ThreeBody.lean), `LEAN_VERIFIED`). The figures for argon and the counts over all pairs are `COMPUTED`; a second program, written separately, gives the same. To our knowledge, the theorem is new: see section 6. No human has reviewed this note.*

Two sets of integers with the same distances are *homometric*. If their shapes are different, we call them twins.

Put identical atoms at the points of a set. If they only interact two by two, twins have exactly the same energy. A force between three atoms can separate them. This is known: Huang and von Lilienfeld (2016) showed it for two pairs of clusters of four argon atoms, not aligned, and Stillinger and Torquato (2019) studied such forces in general.

[Note 22](22_moved_part.md) gives a bound: for the family with seven triples, if each triple has an energy of size at most $\varepsilon$, the difference is at most $14\varepsilon$, for every size. Here we ask **which twin has the lower energy**. For this family, it is always the same one.

## 1. A product that twins share

For a triple with gaps $a$ and $b$, let $p = ab(a + b)$, the product of its three distances.

> **Lemma.** For any twins, the product of the numbers $p$ over the unmatched triples is the same on both sides.

*Proof.* In the product over all triples of a set with $n$ points, each distance appears $n - 2$ times. So this product depends only on the distances, and it is the same for both twins. Matched triples cancel. ∎

This is simple double counting. We do not claim it as new.

## 2. The theorem

Let $n \ge 10$, and let $A$ and $B$ be the two members of the [family](04_seven_triples_family.md), where $B$ has the *unmatched* triple with gaps $(2, 2)$.

> **Theorem.** For every $s \ne 0$, the sum of $p^{s}$ over all triples is strictly larger for $B$. More generally, the sum of $h(\ln p)$ is at least as large for $B$, for every function $h$ convex on the line.

*Proof.* The unmatched triples have the following $p$.

- For $A$: 56, 56, $2(n-4)(n-2)$, $2(n+2)(n+4)$, $4(n-5)(n-1)$, $4(n-2)(n+2)$, $4(n+1)(n+5)$.
- For $B$: 16, 128, $(n-2)(n-1)$, $(n+1)(n+2)$, $7(n-5)(n+2)$, $7(n-2)(n+5)$, $8(n-4)(n+4)$.

For $n \ge 18$ the list of $A$ is in increasing order. Let $A_{k}$ and $B_{k}$ be the products of the first $k$ numbers of each list. Then $A_{7} = B_{7}$ by the lemma, and

- $A_{1} - B_{1} = 40$ and $A_{2} - B_{2} = 1088$;
- $A_{3} - B_{3} = 384(n-2)(11n-60)$;
- $A_{4} - B_{4} = 256(n-2)(n+2)(41n^{2}-776)$;
- $A_{5} - B_{5} = 7168(n-5)(n-2)(n-1)(n+2)(5n^{2}-6n-116)$;
- $A_{6} - B_{6} = 100352(n-5)(n-2)^{2}(n-1)(n+2)^{2}(n^{2}-6n-37)$.

All are positive for $n \ge 10$. So the product of the $k$ smallest numbers of $A$ is at least that of some $k$ numbers of $B$, hence at least that of the $k$ smallest of $B$. For $n = 10$ to 17 the same inequalities were checked directly, after sorting. In logarithms, this says that the list of $B$ majorizes the list of $A$. The inequality of Karamata gives the result for every convex $h$. For $h(u) = e^{su}$, which is strictly convex, it is strict, since the lists differ. ∎

**In words.** The product is the same, but the numbers of $B$ are more spread out: some very small, some very large. A force that fades with distance favours the smallest ones.

This is not a general rule for twins. Among the 26,209 pairs of diameter at most 27, one list majorizes the other for 6,590, about one in four.

**In Lean:** `ThreeBody.unmatched_prod` for the lemma, `power_ne`, `convex_lt` and `convex_le` for the theorem, `two_two` for the triple $(2, 2)$. The parameter of `A m` and `B m` in Lean is $n - 6$, not the number of unmatched triples.

## 3. The physical energy

The classical formula of Axilrod and Teller gives, for three atoms with distances $x, y, z$ and angles $\gamma_{1}, \gamma_{2}, \gamma_{3}$, the energy

$$C\thinspace \frac{1 + 3\cos\gamma_{1}\cos\gamma_{2}\cos\gamma_{3}}{(xyz)^{3}}, \qquad C \gt 0.$$

For aligned atoms this is $-2C/(xyz)^{3}$. So, by the theorem with $s = -3$, **$B$ has the lower three-body energy, for every $n \ge 10$ and every step between the points**. In Lean, `ThreeBody.energy_lt` starts from the formula with its cosines.

## 4. An illustration: argon

We take a step of 3.76 Å, close to the equilibrium distance of two argon atoms, and $C = 518.3$ atomic units, a value usually credited to Kumar and Meath (1985). For the pairs we take a Lennard-Jones model with its minimum at 3.76 Å and a depth of 143.2 K. Energies are divided by the Boltzmann constant.

| $n$ | Pairs, both twins | Three-body, $A$ minus $B$ |
| --- | --- | --- |
| 10 | −879 K | 0.001666 K |
| 20 | −2,360 K | 0.001654 K |
| 100 | −14,211 K | 0.001654 K |

- The difference tends to a limit, given by the four triples that stay short: (1, 7) twice, (2, 2) and (4, 4). In units of $2C/d^{9}$, where $d$ is the step, it is $1/16^{3} + 1/128^{3} - 2/56^{3} = 167767/719323136$.
- The triple (2, 2) alone would give 0.001731 K. The thirteen others change this by about 4 %.

**Limits.** A chain of argon with holes would not hold by itself. The formula is less reliable for atoms that almost touch, and motion is ignored. The difference is about 50,000 times smaller than the thermal energy $k_{B}T$ at the melting point of argon. This is an illustration, not a prediction.

## 5. All pairs up to diameter 27

- **Fewer unmatched triples does not mean a smaller difference.** One pair with 4 unmatched triples, at 9 points and diameter 11, has a difference about 20 times larger than the family. Some pairs with 6 have a difference millions of times smaller.
- **No pair escapes.** The sums of $1/p^{3}$ differ for all 26,209 pairs, in exact arithmetic.

**Open:** can two twins have exactly the same sum of $1/p^{3}$?

## 6. What is known, and what is ours

**Known.**

- Twins have the same energy for every force between two points, and a force between three points can separate them (Huang and von Lilienfeld 2016; Stillinger and Torquato 2019).
- Majorization is a standard way to compare energies. Musin (2020) uses it for forces between two points, on the sphere.
- The lemma of section 1 is elementary.

**Ours, to our knowledge.** The theorem of section 2 and its consequence in section 3: an infinite family of twins, one for each size from 10 points up, where the same twin always has the lower three-body energy, whatever the step. Also the proof, the Lean file and the counts of section 5.

**How we searched.** On 27 December 2026, about 50 web searches and pages, in the words of crystallography, statistical physics, alloys, machine learning for molecules, music theory, combinatorics and distance geometry. We read mostly abstracts, excerpts and automatic summaries, not every full text. An absence in a search is not a proof. If you know an earlier reference, please tell us: we will cite it and correct this note.

Programs: [`three_body`](../computations/three_body/README.md).
