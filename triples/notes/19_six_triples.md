# At most 6 unmatched triples: 9 points

*Olivier Cedrati, with Claude (Anthropic) and ChatGPT (OpenAI). December 2026.*
*Status: section 1 is a written proof, read by ChatGPT, which found no error. Section 2 is a computer search; ChatGPT read the programs and its objections were tested ([details](../computations/six_triples/README.md)), but nobody has reproduced the search. Nothing here has been checked by Lean or by a human.*

> **Result (computer search).** Let A and B be finite sets of integers with the same distances, not congruent. If at most 6 triples are unmatched, then both sets have 9 points.
> So **from 10 points up, at least 7 triples are unmatched**. The value 7 is reached for every size ([note 04](04_seven_triples_family.md)).

The search also finds the shape of these pairs: A = PQ and B = PQ°, where P and Q have three points each. This is the rigidity asked for in [note 18](18_three_point_factors.md).

Three or fewer unmatched triples are impossible unless the sets are congruent (Lean). For 4, 5 and 6 the search has no bound on the size of the sets.

## 1. The closing rule

Some branches of the search never end: the sets fill up with long regular blocks. They are closed by the following statement. U(P) means ⟨P⟩ − ⟨P°⟩, and P\* is P read backwards. All polynomials below have integer coefficients.

**Lemma (uniqueness).** Let Q and Q′ have the same degree N, with first and last coefficients equal to 1. If U(Q) = U(Q′) ≠ 0, then Q = Q′.

**Proof.** The part of U(Q) with x-exponent N is D = Q − Q\*. It is not 0: otherwise Q would be symmetric and U(Q) = 0. It is the same for Q′, so Z = Q′ − Q is symmetric. Suppose Z ≠ 0, and let j be its first exponent, with coefficient δ. Then 0 < j ≤ N/2.

For i ≤ N, write S_i for the sum over c + c′ = i of q_c q_(N−c′) y^(−c), and S′_i for the same sum with y^(−c′). The part of U(Q) with x-exponent N − i is S_i Q − S′_i Q\*. For 0 < i < j these sums are the same for Q and Q′, so (S_i − S′_i) Z = 0 and S_i = S′_i. It follows by induction that q_i = q_(N−i) for i < j. Hence S_j − S′_j = ε (y^(−j) − 1), with ε = q_j − q_(N−j).

*If 2j < N*, passing from Q to Q′ adds σ = δ (1 + y^(−j)) to both S_j and S′_j. Comparing the parts with x-exponent N − j gives

σ D + (S_j − S′_j) Z = 0, that is δ (1 + y^(−j)) D = ε (1 − y^(−j)) Z.

If ε = 0, then D = 0, a contradiction. If not, D starts with ε y^j and Z with δ y^j. The lowest terms are δε on the left and −εδ on the right, a contradiction.

*If 2j = N*, then Q is symmetric, so D = 0, a contradiction. ∎

**Closing rule.** Let A = PQ and B = PQ° be a homometric pair, up to shifts, with E = A − B. Suppose that P0 = 1 + y^a + y^h and Q0 = 1 + y^b + y^g satisfy

1. P0\* E = P0 (E − T_0), where T_0 = E + E\* is the part of longest side;
2. U(P0) U(Q0) = U(P) U(Q), that is, P0 and Q0 give the same unmatched triples.

Then A = P0 Q0. In particular the sets have 9 points.

**Proof.** Up to a shift, E = P (Q\* − Q) up to sign, so E\* = −P\* (Q\* − Q) up to the same sign. Since T_0 − E = E\*, condition 1 says P0\* P = P0 P\*. So P/P0 = s/h in lowest terms, where s and h are symmetric or both antisymmetric. Both antisymmetric is impossible: they would both vanish at y = 1. As h divides P0, whose end coefficients are 1, and P has end coefficients ±1 (note 18), we may take s and h with end coefficients 1, after changing the signs of P and Q.

The bracket is multiplicative, and ⟨s⟩ = ⟨s°⟩ for a symmetric s. So U(P) ⟨h⟩ = U(P0) ⟨s⟩. With condition 2, and since U(P0) ≠ 0, this gives U(Q0) ⟨h⟩ = U(Q) ⟨s⟩, that is U(Q0 h) = U(Q s). Both polynomials have end coefficients 1, so by the lemma Q0 h = Q s. Hence PQ = P0 Q0. ∎

## 2. The search

1. **Matching the sides.** The 6 unmatched triples of A and the 6 of B have the same 18 sides. This leaves 392,191 linear systems, up to symmetry.
2. **Parity rule** (Lean). It leaves 3,131 families of configurations, with 1 to 4 free parameters.
3. **Pairs.** For each family, A and B are built from their two ends, with the ends lemma (Lean). Positions are linear forms in the parameters. When a comparison depends on the parameters, the domain is cut in three parts, including the boundary, so no special value is left out. A branch is dropped only for one of these reasons:
   - a known part of an equation of [note 17](17_identical_ends.md) fails;
   - up to five of these equations contradict each other, shown by an exact identity between polynomials;
   - A − B, which note 17 determines, would have a coefficient other than −1, 0 or 1;
   - a triple of A becomes equal to a triple of B: this is a case with fewer unmatched triples;
   - the closing rule applies: the sets have 9 points.

**Every family ends.** No pair with 10 points or more is found.

The programs, outputs and controls are in [`six_triples`](../computations/six_triples/README.md).

## 3. What remains

- **Checks by others.** Every program was written by Claude. An independent program is needed before this can be called a computer-assisted proof.
- **Uniqueness for 7.** Is the family of note 04 the only one with exactly 7 unmatched triples, up to scaling? This part of the conjecture is still open. The known searches found no other pair with 7 from 10 points up. *Update, 25 December 2026:* [note 24](24_long_middle_tiles.md) treats the sets with a long full middle, also with a computer search.
