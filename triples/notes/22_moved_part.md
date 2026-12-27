# Twins by moving a part

*Olivier Cedrati, with Claude (Anthropic). 25 December 2026.*
*Status: sections 1 to 3 are written proofs; the last statement of section 3 rests on the computer search of note 19. Section 4 is a computation. Section 5 is open. Section 6 is a conjecture supported by computation, except its last paragraph, which is a short proof. Nothing here has been checked by Lean or by a human.*

The [family with seven triples](04_seven_triples_family.md) has a third description. Its twins are one necklace cut at two places, or one set in which a part of three points has moved.

## 1. One necklace, two cuts

For $n \ge 10$, let

- $A = \lbrace0, 1\rbrace \cup \lbrace3, \ldots, n - 4\rbrace \cup \lbrace n - 1, n, n + 1, n + 5\rbrace$,
- $B = \lbrace0\rbrace \cup \lbrace3, \ldots, n - 4\rbrace \cup \lbrace n - 2, n - 1, n, n + 4, n + 5\rbrace$.

**Statement.** On a circle with $n + 6$ positions, $B$ is the mirror image of $A$: $B = (n - 1) - A$ modulo $n + 6$.

**Proof.** The map $x \mapsto n - 1 - x$ sends 0, 1 to $n - 1$, $n - 2$, keeps $\lbrace3, \ldots, n - 4\rbrace$, and sends $n - 1$, $n$, $n + 1$, $n + 5$ to 0, $-1$, $-2$, $-6$. Modulo $n + 6$ the last three are $n + 5$, $n + 4$, $n$. ∎

So the twins are the same necklace, cut at two places and laid flat.

**A mirror case in the literature.** Keleti and Kolountzakis ([math/0603415](https://arxiv.org/abs/math/0603415), Theorem 2.22) give $E = \lbrace0\rbrace \cup \lbrace3, \ldots, k - 1\rbrace \cup \lbrace k + 1, k + 2\rbrace$ and $F = \lbrace0, 1\rbrace \cup \lbrace3, \ldots, k - 1\rbrace \cup \lbrace k + 2\rbrace$ on a circle with $2k$ positions: they have the same 3-deck and are not translates. On the line, $F$ is the mirror image of $E$. In our family it is the opposite: mirror images on a circle, but not on the line.

## 2. Moving a part

Write $X(z)$ for the sum of $z^{x}$ over $x$ in $X$.

**Lemma.** Let $A = X \cup Y$ and $B = (X + s) \cup Y$, both disjoint unions, with $s \ne 0$. Then $A$ and $B$ have the same distances if and only if

$$X(z) Y(1/z) = z^{-s} X(1/z) Y(z),$$

that is, if the differences $x - y$, counted with multiplicity, are symmetric around $-s/2$.

**Proof.** Remove the common terms $X(z)X(1/z)$ and $Y(z)Y(1/z)$. The condition becomes $(z^{s} - 1) X(z)Y(1/z) = (1 - z^{-s}) X(1/z)Y(z)$. Divide by $z^{s} - 1$. ∎

This way of building twins is simple, and probably known.

**The family.** Take $X = \lbrace n, n + 1, n + 5\rbrace$, a copy of the tile $\lbrace0, 1, 5\rbrace$, and move it by $-(n + 6)$. The result is the mirror image of $B$. So **one tile goes from one end to the other**.

## 3. Up to 6 unmatched triples

**Statement.** Let $P$ be a set, $Q = \lbrace0, q, r\rbrace$ with $0 \lt q \lt r$, and suppose that $A = P + Q$ and $B = P^{\circ} + Q$ have all their sums distinct (up to shifts). Then, up to a mirror image, $B$ is $A$ with one copy of $P$ moved.

**Proof.** Up to a shift, the mirror image of $B$ is $P + \lbrace0, r - q, r\rbrace$. It has the copies $P$ and $P + r$ in common with $A$. The middle copy $P + q$ has moved to $P + (r - q)$. ∎

By [note 19](19_six_triples.md), twins with at most 6 unmatched triples are of this form, with $\lvert P\rvert = 3$. So **up to 6 unmatched triples, twins always differ by the move of a part of three points**.

## 4. Computations

**Known pairs.** Among all pairs with at most 7 unmatched triples and diameter 10 to 26, and part of diameter 27, all 985 come from moving three points. With 8 or 9 unmatched triples, some need a part of 4 or 5 points. From 10 on, some pairs do not come from moving a part at all.

**All moves of three points, within limits.** For $X = \lbrace0, a, b\rbrace$ the lemma gives linear equations for $Y$, which can be solved directly. We took $b \le 12$ and $Y$ of diameter at most 46 when a and $b$ have no common divisor, and $b \le 14$ and diameter at most 42 otherwise. This gives about 3.5 million pairs, with up to 47 points. From 10 points up:

| Unmatched triples | Pairs |
| --- | --- |
| at most 6 | none |
| **7** | **the family, and its multiple by 2. Nothing else** |
| 8 | only with 15 points |
| 9 | only with 12 points |

The 128 pairs with 7 to 9 unmatched triples found by the program were checked again with separate code.

## 5. What remains

The uniqueness of the family would follow from two statements.

1. Among twins that differ by the move of three points, with 10 points or more, only the family has 7 unmatched triples or fewer. *Computed within the limits above, not proved.*
2. **From 10 points up, exactly 7 unmatched triples force the move of three points.** *True for every pair up to diameter 32 ([search](../computations/extended_search/README.md)). We have no idea of a proof in general. For sets with a long full middle, [note 24](24_long_middle_tiles.md) gives the uniqueness directly, with a computer search.*

## 6. A gap above 7

*Added on 27 December 2026.* The table of section 4 is about the moves of three points. The same thing happens for all the pairs we know.

> **Conjecture.** From 10 points up, twins have exactly 7 unmatched triples, or at least 10. There are only two exceptions: 9 with 12 points, and 8 with 15 points.

Two searches found no other exception:

- all pairs up to diameter 32 ([search](../computations/extended_search/README.md));
- all pairs with a short factor, up to diameter 50 ([programs](../computations/levels/README.md)). This search is not complete.

In the second one, up to scaling: the pairs with 7 are the family, one for each size from 10 to 45. There are 31 pairs with 8, all with 15 points, and one pair with 9, with 12 points. There are pairs with 10 for every size from 10 to 43, so 10 could not be replaced by 11.

This is computed, not proved. It is stronger than "at least 7", but it does not say that the family is the only one with 7.

**An image: energy.** Suppose that the energy of a set of particles is a sum over the pairs, which depends on the distances only. Then twins have the same energy. Add a sum over the triples, where each triple gives at most $\varepsilon$ in absolute value, and depends only on its shape. The matched triples cancel, so the energies of two twins differ by at most $2m\varepsilon$. For the family with 7, this is $14\varepsilon$, whatever the size. [Note 32](32_three_body_energy.md) says which twin has the lower energy.

Programs: [`moved_part`](../computations/moved_part/README.md).
