# Twins with identical ends, and the cases of 4 and 5 triples

*Olivier Cedrati, with Claude (Anthropic), after an audit by ChatGPT (OpenAI). December 2026.*
*Status: sections 1 and 2 are written proofs, not checked by Lean. Section 3 is a computation. ChatGPT checked sections 1 and 2 by hand and found no error. No human has reviewed them.*

Notation as in [note 16](16_scale_lemma.md): $A$ and $B$ are homometric, not congruent, with least element 0 and greatest element $N$. $A_{i}$ is 1 if $i$ is in $A$, and 0 otherwise. $A(y)$ is the sum of $y^{a}$ over $A$, and $A^{\ast}(y) = y^{N} A(1/y)$. $T_{m}$ is the part of $\langle A\rangle + \langle A^{\circ}\rangle - \langle B\rangle - \langle B^{\circ}\rangle$ with $x$-exponent $N - m$. It only depends on the unmatched triples, and it is 0 when $N - m$ is not one of their sides.

## 1. One linear system

For $0 \le m \lt N$, let

- $S_{m}$ is the sum over $c$ from 0 to $m$ of $A_{c} A_{N-m+c} y^{-c}$,
- $S_{m}'$ is the same sum with $y^{-(m-c)}$,
- $R_{m}$ and $R_{m}'$ are the same for $B$.

These polynomials only use points at distance at most $m$ from the ends. Taking the part of $x$-exponent $N - m$ gives

> **$S_{m} A + S_{m}' A^{\ast} - R_{m} B - R_{m}' B^{\ast} = T_{m}$.**

**This is the key remark:** the unknowns $A$, $A^{\ast}$, $B$, $B^{\ast}$ are the same for every $m$. So all these equations must be compatible, even while most of $A$ and $B$ is unknown. If polynomials $c_{m}$ satisfy $\sum c_{m} (S_{m}, S_{m}', R_{m}, R_{m}') = 0$, then $\sum c_{m} T_{m} = 0$.

## 2. Identical ends

**Proposition.** Suppose that $A$ and $B$ agree at all distances at most $L$ from both ends. Let $k \ge 1$ be the first position where $A$ is not symmetric, that is $A_{k} \ne A_{N-k}$. Write $E = A - B$.

1. If $0 \lt m \le L$, $m \lt k$, and $m$ is in $A$, then $N - m$ is a side of an unmatched triple.
2. If $k \le L$, then $\pm(y^{-k} - 1) E = T_{k} - S_{k}' T_{0}$.

**Proof.** For $m \le L$ we have $R_{m} = S_{m}$ and $R_{m}' = S_{m}'$, so $S_{m} E + S_{m}' E^{\ast} = T_{m}$. For $m = 0$ this is $E + E^{\ast} = T_{0}$. Subtracting,

$$(S_{m} - S_{m}') E = T_{m} - S_{m}' T_{0}.$$

For $m \lt k$, the ends are symmetric, so $S_{m} = S_{m}'$ and $T_{m} = S_{m} T_{0}$. Here $T_{0} \ne 0$, by the mirror remark of note 16. If $m$ is in $A$, so is $N - m$, and $S_{m} \ne 0$. So $T_{m} \ne 0$, which proves 1.

For $m = k$, the terms with $0 \lt c \lt k$ cancel in $S_{k} - S_{k}'$, by symmetry. What is left is $(A_{k} - A_{N-k})(y^{-k} - 1)$, which proves 2. ∎

**In words.** Long identical ends are not free. Until the first asymmetry, they can only contain the few positions given by the unmatched triples. From the first asymmetry on, the whole difference $A - B$ is fixed.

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

*Update, 26 December 2026:* a [second search](../computations/independent_check/README.md), written separately by Claude from the statements only, gives the same configurations and the same result.

**Six unmatched triples** are treated in [note 19](19_six_triples.md).
