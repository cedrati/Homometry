# At most 6 unmatched triples: 9 points

*Olivier Cedrati, with Claude (Anthropic) and ChatGPT (OpenAI). December 2026.*
*Status: section 1 is a written proof, read by ChatGPT, which found no error. Section 2 is a computer search; ChatGPT read the programs and its objections were tested ([details](../computations/six_triples/README.md)), and a [second search](../computations/independent_check/README.md), also by Claude but written separately, gives the same result. Nothing here has been checked by Lean or by a human.*

> **Result (computer search).** Let $A$ and $B$ be finite sets of integers with the same distances, not congruent. If at most 6 triples are unmatched, then both sets have 9 points.
> So **from 10 points up, at least 7 triples are unmatched**. The value 7 is reached for every size ([note 04](04_seven_triples_family.md)).

The search also finds the shape of these pairs: $A = PQ$ and $B = PQ^{\circ}$, where $P$ and $Q$ have three points each. This is the rigidity asked for in [note 18](18_three_point_factors.md).

Three or fewer unmatched triples are impossible unless the sets are congruent (Lean). For 4, 5 and 6 the search has no bound on the size of the sets.

## 1. The closing rule

Some branches of the search never end: the sets fill up with long regular blocks. They are closed by the following statement. $U(P)$ means $\langle P\rangle - \langle P^{\circ}\rangle$, and $P^{\ast}$ is $P$ read backwards. All polynomials below have integer coefficients.

**Lemma (uniqueness).** Let $Q$ and $Q'$ have the same degree $N$, with first and last coefficients equal to 1. If $U(Q) = U(Q') \ne 0$, then $Q = Q'$.

**Proof.** The part of $U(Q)$ with $x$-exponent $N$ is $D = Q - Q^{\ast}$. It is not 0: otherwise $Q$ would be symmetric and $U(Q) = 0$. It is the same for $Q'$, so $Z = Q' - Q$ is symmetric. Suppose $Z \ne 0$, and let $j$ be its first exponent, with coefficient $\delta$. Then $0 \lt j \le N/2$.

For $i \le N$, write $S_{i}$ for the sum over $c + c' = i$ of $q_{c} q_{N-c'} y^{-c}$, and $S_{i}'$ for the same sum with $y^{-c'}$. The part of $U(Q)$ with $x$-exponent $N - i$ is $S_{i} Q - S_{i}' Q^{\ast}$. For $0 \lt i \lt j$ these sums are the same for $Q$ and $Q'$, so $(S_{i} - S_{i}') Z = 0$ and $S_{i} = S_{i}'$. It follows by induction that $q_{i} = q_{N-i}$ for $i \lt j$. Hence $S_{j} - S_{j}' = \varepsilon (y^{-j} - 1)$, with $\varepsilon = q_{j} - q_{N-j}$.

*First case:* $2j \lt N$. Passing from $Q$ to $Q'$ adds $\sigma = \delta (1 + y^{-j})$ to both $S_{j}$ and $S_{j}'$. Comparing the parts with $x$-exponent $N - j$ gives

$\sigma D + (S_{j} - S_{j}') Z = 0$, that is $\delta (1 + y^{-j}) D = \varepsilon (1 - y^{-j}) Z$.

If $\varepsilon = 0$, then $D = 0$, a contradiction. If not, $D$ starts with $\varepsilon y^{j}$ and $Z$ with $\delta y^{j}$. The lowest terms are $\delta\varepsilon$ on the left and $-\varepsilon\delta$ on the right, a contradiction.

*Second case:* $2j = N$. Then $Q$ is symmetric, so $D = 0$, a contradiction. ∎

**Closing rule.** Let $A = PQ$ and $B = PQ^{\circ}$ be a homometric pair, up to shifts, with $E = A - B$. Suppose that $P_{0} = 1 + y^{a} + y^{h}$ and $Q_{0} = 1 + y^{b} + y^{g}$ satisfy

1. $P_{0}^{\ast} E = P_{0} (E - T_{0})$, where $T_{0} = E + E^{\ast}$ is the part of longest side;
2. $U(P_{0}) U(Q_{0}) = U(P) U(Q)$, that is, $P_{0}$ and $Q_{0}$ give the same unmatched triples.

Then $A = P_{0} Q_{0}$. In particular the sets have 9 points.

**Proof.** Up to a shift, $E = P (Q^{\ast} - Q)$ up to sign, so $E^{\ast} = -P^{\ast} (Q^{\ast} - Q)$ up to the same sign. Since $T_{0} - E = E^{\ast}$, condition 1 says $P_{0}^{\ast} P = P_{0} P^{\ast}$. So $P/P_{0} = s/h$ in lowest terms, where $s$ and $h$ are symmetric or both antisymmetric. Both antisymmetric is impossible: they would both vanish at $y = 1$. As $h$ divides $P_{0}$, whose end coefficients are 1, and $P$ has end coefficients $\pm1$ (note 18), we may take $s$ and $h$ with end coefficients 1, after changing the signs of $P$ and $Q$.

The bracket is multiplicative, and $\langle s\rangle = \langle s^{\circ}\rangle$ for a symmetric $s$. So $U(P) \langle h\rangle = U(P_{0}) \langle s\rangle$. With condition 2, and since $U(P_{0}) \ne 0$, this gives $U(Q_{0}) \langle h\rangle = U(Q) \langle s\rangle$, that is $U(Q_{0} h) = U(Q s)$. Both polynomials have end coefficients 1, so by the lemma $Q_{0} h = Q s$. Hence $PQ = P_{0} Q_{0}$. ∎

## 2. The search

1. **Matching the sides.** The 6 unmatched triples of $A$ and the 6 of $B$ have the same 18 sides. This leaves 392,191 linear systems, up to symmetry.
2. **Parity rule** (Lean). It leaves 3,131 families of configurations, with 1 to 4 free parameters.
3. **Pairs.** For each family, $A$ and $B$ are built from their two ends, with the ends lemma (Lean). Positions are linear forms in the parameters. When a comparison depends on the parameters, the domain is cut in three parts, including the boundary, so no special value is left out. A branch is dropped only for one of these reasons:
   - a known part of an equation of [note 17](17_identical_ends.md) fails;
   - up to five of these equations contradict each other, shown by an exact identity between polynomials;
   - $A - B$, which note 17 determines, would have a coefficient other than $-1$, 0 or 1;
   - a triple of $A$ becomes equal to a triple of $B$: this is a case with fewer unmatched triples;
   - the closing rule applies: the sets have 9 points.

**Every family ends.** No pair with 10 points or more is found.

The programs, outputs and controls are in [`six_triples`](../computations/six_triples/README.md).

## 3. What remains

- **Checks by others.** Every program was written by Claude. *Update, 27 December 2026:* a [second search](../computations/independent_check/README.md), also by Claude but written separately, gives the same 3,131 families, cut differently, and 9 points only. A program by someone else would still be valuable.
- **Uniqueness for 7.** Is the family of note 04 the only one with exactly 7 unmatched triples, up to scaling? This part of the conjecture is still open. The known searches found no other pair with 7 from 10 points up. *Update, 25 December 2026:* [note 24](24_long_middle_tiles.md) treats the sets with a long full middle, also with a computer search.
