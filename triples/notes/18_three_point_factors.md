# When both factors have three points

*Olivier Cedrati, with Claude (Anthropic), after a remark by ChatGPT (OpenAI). December 2026.*
*Status: section 1 is a written proof, not checked by Lean or by a human. Section 2 is a computation. Section 3 is a conjecture.*

Let A and B be homometric, not congruent. As in the [main note](01_main_note.md), A = PQ and B = PQ°, up to shifts, where P and Q are polynomials with integer coefficients. The norm ‖f‖ is the sum of the absolute values of the coefficients. Put

- U = ⟨P⟩ − ⟨P°⟩ and t(P) = ‖U‖/12, and the same for Q.

Then 24 m(A, B) = ‖UV‖ ≤ ‖U‖ ‖V‖, so **m ≤ 6 t(P) t(Q)**. If t(P) = t(Q) = 1, then m ≤ 6. ChatGPT asked for the converse: does m = 6 force t(P) = t(Q) = 1? And does this give 9 points?

The second question needs care. The main note proves "t(P) = 1 forces three points" for *sets*. Here P may have other coefficients, and then the statement is **false in general**: P = 1 + 3y + 2y² has t(P) = 1. It becomes true with the condition below, which always holds here.

## 1. Factors with t = 1

**The end coefficients of P are equal, and equal to ±1.** Shift P and Q so that they start in degree 0, with degrees N and M. The ends of A and of B have coefficient 1, so p_0 q_0 = p_N q_M = 1 and p_0 q_M = p_N q_0 = 1. All four numbers are ±1, and p_0 = p_N. Changing the signs of both P and Q, we take p_0 = p_N = 1.

**Proposition.** Let P have integer coefficients, p_0 = p_N = 1, and P ≠ P\*, where P\*(y) = y^N P(1/y). Then

1. ‖U‖ ≥ 6 ‖P − P\*‖, so t(P) ≥ 1;
2. t(P) = 1 only if P = 1 + y^a + y^N with 0 < a < N and 2a ≠ N.

**Proof of 1.** Eliminate z. The exponents of U lie in the hexagon |i| ≤ N, |j| ≤ N, |i − j| ≤ N. The part of U with x-exponent N is P − P\*. By symmetry, each of the six edges of the hexagon carries the coefficients of P − P\*, up to sign. The corners carry p_0 − p_N = 0, so nothing is counted twice. The nonzero coefficients of P − P\* come in opposite pairs, so ‖P − P\*‖ ≥ 2.

**Proof of 2.** If ‖U‖ = 12, then P − P\* = D with D = ±(y^a − y^(N−a)), 0 < a < N/2, and U vanishes inside the hexagon. Replacing P by P\* if needed, take the sign +.

For 0 < j < N, the part of U with x-exponent N − j is S_j P − S′_j P\*, where S_j is the sum over i + i′ = j of p_i p_(N−i′) y^(−i), and S′_j the same with y^(−i′). On this line only the exponents −j and N are on the edge of the hexagon. So

S_j P − S′_j P\* = c y^(−j) + c′ y^N. (1)

Let j be the least positive index with p_j or p_(N−j) nonzero. Then S_j = p_(N−j) + p_j y^(−j) and S′_j = p_j + p_(N−j) y^(−j). Since P\* = P − D, (1) becomes

(p_j − p_(N−j)) (y^(−j) − 1) P + S′_j D = c y^(−j) + c′ y^N. (2)

*If j ≠ a*, then p_j = p_(N−j) = p ≠ 0, because j ≤ N/2 and D has no term y^j. The left side is p (1 + y^(−j)) D, which is not zero and has all its exponents strictly between −j and N. This contradicts (2).

*So j = a.* Put q = p_(N−a), so p_a = q + 1. Comparing the coefficients of y^(−a) and y^N in (2) gives c = 1 and c′ = −1. Multiplying (2) by y^a and solving,

(1 − y^a) P = (1 − y^a)(1 + y^a + y^N) − q (1 + y^a)(y^a − y^(N−a)).

If q ≠ 0, then 1 − y^a divides y^a − y^(N−a), so a divides N − 2a, and

P = 1 + y^a + y^N − q y^a (1 + y^a)(1 + y^a + … + y^(N−3a)).

The coefficient of y^a is then 1 − q. It must be q + 1, so q = 0, a contradiction. Hence q = 0 and P = 1 + y^a + y^N. ∎

**Corollary.** If t(P) = t(Q) = 1, then P and Q are both of the form ±(1 + y^a + y^N), so **n = 9** and m ≤ 6.

The proposition was also tested on 1.4 million polynomials: no exception.

## 2. What the known pairs show

For the 429 pairs with m ≤ 6 and diameter at most 23, every one has a factorization with t(P) = t(Q) = 1. This covers m = 4 (11 pairs), 5 (3) and 6 (415).

Large cancellations do occur elsewhere. In the family with seven triples, for n = 17, the best factorization has t = 3 and 95: the bound gives m ≤ 1710, and the true value is 7. So a proof cannot rest on norms alone. It must use that A and B have coefficients 0 and 1.

## 3. The question that remains

> **Update, 23 December 2026.** A computer search now gives a positive answer: see [note 19](19_six_triples.md). The text below was written before it.

> **Conjecture (rigidity).** If m(A, B) ≤ 6, then A and B have a factorization with t(P) = t(Q) = 1.

By the corollary, this would give m ≥ 7 for n ≥ 10. The case m ≤ 5 is consistent with [note 17](17_identical_ends.md), which finds 9 points by computer. The case m = 6 is open.

Programs: [`three_point_factors`](../computations/three_point_factors/).
