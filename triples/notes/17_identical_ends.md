# Twins with identical ends, and the cases of 4 and 5 triples

*Olivier Cedrati, with Claude (Anthropic), after an audit by ChatGPT (OpenAI). December 2026.*
*Status: sections 1 and 2 are written proofs, not checked by Lean. Section 3 is a computation. ChatGPT checked sections 1 and 2 by hand and found no error. No human has reviewed them.*

Notation as in [note 16](16_scale_lemma.md): A and B are homometric, not congruent, with least element 0 and greatest element N. A_i is 1 if i is in A, and 0 otherwise. A(y) is the sum of y^a over A, and A*(y) = y^N A(1/y). T_m is the part of ⟨A⟩ + ⟨A°⟩ − ⟨B⟩ − ⟨B°⟩ with x-exponent N − m. It only depends on the unmatched triples, and it is 0 when N − m is not one of their sides.

## 1. One linear system

For 0 ≤ m < N, let

- S_m = sum over c from 0 to m of A_c A_(N−m+c) y^(−c),
- S′_m = the same sum with y^(−(m−c)),
- R_m and R′_m = the same for B.

These polynomials only use points at distance at most m from the ends. Taking the part of x-exponent N − m gives

> **S_m A + S′_m A\* − R_m B − R′_m B\* = T_m.**

**This is the key remark:** the unknowns A, A\*, B, B\* are the same for every m. So all these equations must be compatible, even while most of A and B is unknown. If polynomials c_m satisfy Σ c_m (S_m, S′_m, R_m, R′_m) = 0, then Σ c_m T_m = 0.

## 2. Identical ends

**Proposition.** Suppose that A and B agree at all distances at most L from both ends. Let k ≥ 1 be the first position where A is not symmetric, that is A_k ≠ A_(N−k). Write E = A − B.

1. If 0 < m ≤ L, m < k, and m is in A, then N − m is a side of an unmatched triple.
2. If k ≤ L, then ±(y^(−k) − 1) E = T_k − S′_k T_0.

**Proof.** For m ≤ L we have R_m = S_m and R′_m = S′_m, so S_m E + S′_m E\* = T_m. For m = 0 this is E + E\* = T_0. Subtracting,

(S_m − S′_m) E = T_m − S′_m T_0.

For m < k, the ends are symmetric, so S_m = S′_m and T_m = S_m T_0. Here T_0 ≠ 0, by the mirror remark of note 16. If m is in A, so is N − m, and S_m ≠ 0. So T_m ≠ 0, which proves 1.

For m = k, the terms with 0 < c < k cancel in S_k − S′_k, by symmetry. What is left is (A_k − A_(N−k))(y^(−k) − 1), which proves 2. ∎

**In words.** Long identical ends are not free. Until the first asymmetry, they can only contain the few positions given by the unmatched triples. From the first asymmetry on, the whole difference A − B is fixed.

Both parts were tested on all 2,833 pairs up to diameter 22, in both orientations: no violation ([program](../computations/extended_search/identical_ends.cpp)).

## 3. What it gives: 4 or 5 unmatched triples

The search of the [small cases](../computations/small_cases/README.md) was stuck on long identical ends. With the compatibility test of section 1, it ends at once.

> **Result (computer search).** If exactly 4 or 5 triples are unmatched, the sets have **9 points**.
> So from 10 points up, at least **6** triples are unmatched.

This rests on the parity rule, the scale and ends lemmas of note 16 (both checked in Lean), section 1 above, and four programs:

| Step | Outcome |
| --- | --- |
| List of possible configurations | 22 isolated ones and 11 families. Every rejected case has an exact integer certificate |
| Isolated configurations | All searched: 9 points only |
| Families, general values | All 11 searched to the end: 9 points only. Each of the 64 cuts by the compatibility test has an exact certificate |
| Families, special directions | All 53 searched: 9 points only |

A second program, in exact arithmetic, gives the same result for the families. The special directions were confirmed by a search that does not use section 1.

**Still open:** 6 unmatched triples. The conjecture asks for at least 7.
