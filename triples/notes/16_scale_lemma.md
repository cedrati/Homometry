# The scale lemma

Olivier Cedrati, with Claude (Anthropic). 23 December 2026.

**Status: the theorem is checked in Lean** (`Echelle.echelle`, standard axioms only). In Lean, "non-congruent" is replaced by "with different triples", which is the same thing for homometric sets. No human has reviewed it. The stronger form of section 3 is checked in Lean too (`Echelle.bouts`); it was also tested on all 87,807 pairs of diameter 5 to 30, with no violation.

**Theorem.** Let A and B be homometric, non-congruent finite sets of integers, both with least element 0. If every side of every unmatched triple is a multiple of g, then all elements of A and B are multiples of g.

Unmatched triples are those left in A and in B after cancelling common types, as in the [main note](01_main_note.md). Sides of {p, q} are p, q and p + q.

## 1. Setting

Both sets have the same diameter N, so they lie in [0, N] and contain 0 and N. Write A(y) = Σ y^a, A°(y) = A(1/y), and A* = y^N A° for the mirror image N − A. Write A_i = 1 if i ∈ A and 0 otherwise. The same goes for B.

Consider the polynomial in x and y that adds x^(a−c) y^(b−c) over all ordered choices of a, b, c in A, does the same for A*, and subtracts the sums for B and B*. Choices with a repeated element depend only on the distances, so they cancel. Hence:

> (S) If u > 0 is not a side of an unmatched triple, the part of this polynomial with x-exponent u is zero.

For u = N − j, the condition a − c = N − j means a = N − i′ and c = i with i, i′ ≥ 0 and i + i′ = j. So the part with x-exponent N − j is

`Σ_{i+i′=j} [ A_i A_{N−i′} y^(−i) A + A_{i′} A_{N−i} y^(−i) A* ]` minus the same expression for B. (1)

**Mirror remark.** Suppose E = A − B satisfies E = −y^k E° for some integer k. Then A and B are congruent. Indeed, if E ≠ 0, then A A° = B B° with A = B + E gives E B° + B E° + E E° = 0. Substituting E° = −y^(−k) E and dividing by E gives B° = y^(−k)(B + E) = y^(−k) A, so A = y^k B°.

## 2. Proof

**N is a multiple of g.** For j = 0, expression (1) is A + A* − B − B*. If it were zero, then E = −E* = −y^N E°, and A, B would be congruent by the mirror remark. So by (S), N is a side of an unmatched triple, and g divides N.

**Induction.** Let 0 < j < N with g ∤ j. Suppose that no i with 0 < i < j and g ∤ i belongs to A, A*, B or B*. We show that j belongs to none of them.

Put p = A_j, q = A_{N−j}, r = B_j, s = B_{N−j}.

1. Since g divides N, g ∤ N − j. By (S), expression (1) is zero.
2. In (1), if 0 < i < j, then i or i′ is not a multiple of g. By the induction hypothesis that term is zero. Only i = 0 and i = j remain:

   `(q + p y^(−j)) A + (p + q y^(−j)) A* = (s + r y^(−j)) B + (r + s y^(−j)) B*`. (2)
3. The triple {j, N − j} has a side that is not a multiple of g, so it is not unmatched. The coefficient of y^j in A + A* − B − B* is therefore zero, that is, p + q = r + s.
4. **If p + q = 2**, then p = q = r = s = 1 and (2) reads (1 + y^(−j))(A + A* − B − B*) = 0. This is impossible, since A + A* ≠ B + B*.
5. **If p + q = 1**, replace A or B by its mirror image if needed, so that p = r = 1 and q = s = 0. Then (2) reads y^(−j) A + A* = y^(−j) B + B*, so E = −y^j E* = −y^(N+j) E°. By the mirror remark A and B are congruent, a contradiction.
6. So p + q = r + s = 0. ∎

The proof uses that coefficients are 0 or 1 in steps 4 and 5. This is necessary: the statement is false for general integer coefficients (see [note 08](08_dimensions_and_scale.md)).

## 3. A stronger form

The same argument, with "g ∤ N − j" replaced by "N − j is not a side of an unmatched triple", gives:

**Ends lemma.** Let 0 < j < N, and suppose that j or N − j belongs to A or to B. Then either N − j is a side of an unmatched triple, or j = i + i′ with 0 < i, i′ < j, where i and N − i′ both belong to A, or both belong to B.

So the few unmatched triples generate all positions, starting from the two ends. This is what `ends.cpp` tests ([program and output](../computations/extended_search/README.md)).

## 4. What it gives for the conjecture on 7

If the unmatched triples are known up to a common factor, that factor can be divided out of the sets. So each *isolated* configuration of [note 02](02_at_least_four.md) fixes the diameter, and leaves finitely many sets to examine.

- **4 unmatched triples:** the three isolated configurations have largest sides 11, 13 and 14. All pairs up to diameter 32 are known, and those with 4 unmatched triples all have 9 points.
- **5 unmatched triples:** the isolated configurations have sides up to 47. A [dedicated search](../computations/small_cases/README.md) finds pairs for five of them, all with 9 points.
- **Two-parameter families for 4 and 5:** settled by a computer search in [note 17](17_identical_ends.md), again with 9 points only.
- **The case of 6:** see [note 19](19_six_triples.md).

The lists of configurations come from a computer search. It was redone with an exact certificate for every rejected case. These consequences are computations, not formal proofs.
