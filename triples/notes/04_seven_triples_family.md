# Twins of every size that differ in seven triples

Olivier Cedrati, with Claude (Anthropic) and ChatGPT (OpenAI). 22 December 2026.

**Result.** There are arbitrarily large pairs of integer sets with the same distances whose triples all match except seven.

**Status.** Proved by hand and checked in Lean for every size n ≥ 10. Not reviewed by a human. A search on 22 December 2026, limited to excerpts, found no equivalent statement.

## Statement

For n ≥ 10, let C be the set made of 0, the integers from 3 to n−4, and n−1, n, n+5. Put:

- A = C together with 1 and n+1;
- B = C together with n−2 and n+4.

A triple is described by its two successive gaps {p, q}, in either order.

**Theorem.** A and B have n points and the same multiset of distances. Their multisets of triples differ only by the seven triples below on each side.

| Only in A | Only in B |
| --- | --- |
| {1, 7} | {2, 2} |
| {1, 7} | {4, 4} |
| {2, n−4} | {1, n−2} |
| {2, n+2} | {1, n+1} |
| {4, n−5} | {7, n−5} |
| {4, n−2} | {7, n−2} |
| {4, n+1} | {8, n−4} |

**No other twin.** For n ≥ 10, B is the only twin of A, up to a shift or a flip ([note 23](23_single_twin.md), checked in Lean).

**Consequence.** Even with all the distances and n(n−1)(n−2)/6 − 7 badly chosen triples of A, you cannot rule out B. On the other hand, the single triple {2, n+2} is enough: in B, the only points at distance n+4 are 0 and n+4, and neither 2 nor n+2 belongs to B. The triple {1, 7} also appears in B from n = 11 on, but twice less often. This consequence is not formalized in Lean.

## Proof

The two sets differ by only two points. The distances and triples inside C cancel.

### Distances

After cancelling common terms, what remains is:

- for A: n−1, n, n+1 and the integers from 5 to n−2;
- for B: 5, 6, 7 and the integers from 8 to n+1.

Both lists give the integers from 5 to n+1, once each.

### Triples

Compare the triples that contain at least one added point, according to how many points they take in the central block, from 3 to n−4.

1. **Two points of the block.** Those containing 1 (in A) and those containing n−2 (in B) correspond when the block is flipped. Those containing n+1 and n+4 form two triangles of indices shifted by three steps. Their difference reduces to three rows and three diagonals.
2. **One point of the block.** These triples form rows {k, x} or diagonals {x, s−x}, where x runs over an interval. Rows and diagonals of the same type differ only by a shift, so only by their ends.
3. **No point of the block.** Finitely many triples remain, independent of n.

Putting together the ends and the terms of point 3, everything cancels except the seven triples in each column. For n ≥ 10, no triple of one column appears in the other, so the difference is exactly seven.

## Checks

- **Lean 4.37.0, Mathlib b19a33db**: the theorem `sept_triplets` in `SeptTriplets.lean` proves the statement for every m = n − 6 ≥ 4. There is no `sorry`, and the only axioms are propext, Classical.choice and Quot.sound.
- **Independent computation in Python**: equal distances and a count of seven, for each n from 10 to 60. For n = 9 some triples coincide and only four remain.

## Limits

- Seven is not proved to be minimal. At n = 9 the number already drops to four. From 10 points up, a computer search gives at least 7 ([note 19](19_six_triples.md)).
- The theorem is about sets of integers and unoriented triples.
- Radcliffe and Scott (1999) showed that all triples up to translation, hence with their orientation, determine a set on the line. For the unoriented triples used here, this is a theorem of Rautenbach and Triesch (*Reconstruction up to isometries*, Discrete Mathematics 259, 2002, 331–336): any finite set on the line with at least 3 points is determined up to isometry. Here we measure how small the difference can be.

## How much light does it take to tell A from B?

**Model.** Each point emits disordered light, independent of the others (complex Gaussian amplitude). A snapshot is the far-field image of one emission. On average, μ photons are detected per point and per snapshot, with no other noise.

**Weak light: no method beats n³/μ³** (proof by hand, not reviewed, for fixed n and μ tending to 0).

1. The probabilities of detecting 0, 1 or 2 photons at given places are exactly the same for A and B, since they depend only on the distances. The first difference comes from triples of photons.
2. For three photons, the normalized density g₃ is the permanent of a positive Hermitian matrix with diagonal 1. A classical theorem then gives g₃ ≥ 1.
3. The difference Δg₃ is a sum of modes, one group per unmatched triple. For n ≥ 13, Parseval's identity gives the mean of (Δg₃)², equal to 216/n⁶.
4. So the information per snapshot (chi-squared distance) is at most (μn)³/6 · 216/n⁶ = **36 μ³/n³** to leading order.

So the number of snapshots must be at least of order n³/μ³. For an error of about 2%, the Gaussian approximation gives **0.44 n³/μ³**. The method of triples, even without tuning, needs about 0.56 to 0.59 n³/μ³ at μ = 0.1 in the simulation.

**Strong light: the cost is no longer n³.** Without detection noise, a plain sum over the triples needs about 0.2 n³ snapshots. A sum weighted by the noise of each triple needs only about 4n:

| Points | Plain sum | Weighted sum |
| --- | --- | --- |
| 12 | 111 | 33 |
| 40 | 12,500 | 158 |
| 80 | 107,000 | 322 |
| 320 | 6.7 million | 1,320 |

These values are numerical. The explanation is that triples such as {2, n+2} use large distances, which occur very few times and so carry little noise. A single perfect snapshot, fully analysed, is even almost always enough (see [note 09](09_single_snapshot_fr.md), in French).

## Earlier work

- **The cost principle** is known. For signals buried in noise, the first moment that separates two signals sets the number of observations (Perry, Weed, Bandeira, Rigollet, Singer, *The sample complexity of multi-reference alignment*, arXiv 1707.00943).
- **Seven triples and the constant 36**: searches on 22 and 23 December 2026 found neither an equivalent infinite family nor this computation. They covered excerpts only and do not prove novelty.
