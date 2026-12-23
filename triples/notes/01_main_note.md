# Homometric sets that differ in few triples: a factorization, an extremal family and a conjecture

Olivier Cedrati. AI contributors: Claude (Anthropic) and ChatGPT (OpenAI). Preprint, 23 December 2026. Not peer reviewed.

**Abstract.** Two finite sets of integers are homometric if they have the same multiset of pairwise distances. The multiset of three-point subsets, each taken up to isometry, is known to determine a finite set of integers up to isometry. We ask how few of these triples can separate two non-congruent homometric sets. We show that the difference of their triple counts factors as a product of two asymmetry terms, one for each factor of the pair. Combining this with a parity argument, we show that at least four triples always differ, which is best possible, and we give an infinite family, one pair for every size n ≥ 10, in which exactly seven differ. This family is a tiling by {0, 1, 5} with one gap, which explains why the number seven does not depend on n. In an exhaustive computation up to diameter 32, seven is the minimum for n ≥ 10. A further computer search, with no bound on the diameter, also gives at least seven for n ≥ 10. This search has not been checked independently, and we state the bound as a conjecture.

## 1. Notation

Encode a finite set A of integers by `A(x) = Σ x^a` over a in A, and write `A°(x) = A(1/x)` for its mirror image. Rosenblatt and Seymour \[1\] showed that homometric sets can be written, up to translation, as `A = PQ` and `B = PQ°`, where P and Q are Laurent polynomials with integer coefficients.

Let x, y, z satisfy `xyz = 1`. For a Laurent polynomial f put `⟨f⟩ = f(x) f(y) f(z)`. The coefficients of ⟨A⟩ count the oriented triples of A up to translation, and those of ⟨A⟩ + ⟨A°⟩ count the unoriented ones.

An ordered pair (p, q) denotes an oriented triple with first gap p and second gap q. We write {p, q} for its unoriented type, which is shared by (p, q) and (q, p). Triples are always counted with multiplicity. Let m(A, B) be the number of triples of A that remain after cancelling the types common to A and B. Since A and B have the same number of points, the same number remain in B. We call these remaining triples unmatched.

## 2. The factorization

**Theorem 1.** If `A = PQ` and `B = PQ°`, then

`(⟨A⟩ + ⟨A°⟩) − (⟨B⟩ + ⟨B°⟩) = (⟨P⟩ − ⟨P°⟩)(⟨Q⟩ − ⟨Q°⟩)`.

**Proof.** The bracket ⟨·⟩ is multiplicative, so the left side is ⟨P⟩⟨Q⟩ + ⟨P°⟩⟨Q°⟩ − ⟨P⟩⟨Q°⟩ − ⟨P°⟩⟨Q⟩. ∎

The factor ⟨P⟩ − ⟨P°⟩ records the signed differences between the multiplicity of each oriented triple (p, q) in P and that of its reversal (q, p).

**Corollary.** Homometric sets with the same unoriented triples are congruent.

**Proof.** Laurent polynomials in two variables form an integral domain, so one factor vanishes, say ⟨P⟩ = ⟨P°⟩. Then F = P/P° satisfies F(x)F(y) = F(xy), hence F is a monomial and P is symmetric up to translation. So B is a translate of A°. If the other factor vanishes, B is a translate of A. ∎

This statement is not new: for finite subsets of the line it is covered by the reconstruction theorem of Rautenbach and Triesch \[3\]. Only the short proof through Theorem 1 is given here.

## 3. At least four triples differ

**Theorem 2.** If A and B are homometric and not congruent, then m(A, B) ≥ 4. The value 4 is attained for n = 9.

**Proof.** The corollary excludes m = 0. A triple {p, q} has sides p, q and p + q. In a set of n points, every pair of points lies in n − 2 triples. So the multiset of sides of all triples is determined by the multiset of distances, and it is the same for A and B. Cancelling the common triples removes the same sides from both. Hence the unmatched triples of A and those of B have the same multiset of sides.

If m = 1, the largest side is p + q, and the sides determine the triple, a contradiction.

Let m = 2. Attach to a triple its largest side L = p + q and the product u = pq, so that its sides are the roots of (X − L)(X² − LX + u). Let the unmatched triples of A be (L, u) and (L′, u′), with L ≥ L′. The largest of the six sides is L, so one unmatched triple of B has largest side L; call it (L, w). The sides of a triple add up to twice its largest side, so the six sides add up to 2(L + L′). The other triple of B therefore has largest side L′; call it (L′, w′). Equality of the side multisets, after cancelling the common linear factors, gives

`(X² − LX + u)(X² − L′X + u′) = (X² − LX + w)(X² − L′X + w′)`.

The coefficients of X² and X give u + u′ = w + w′ and Lu′ + L′u = Lw′ + L′w, hence (L − L′)(u − w) = 0. If L ≠ L′, then u = w and u′ = w′. If L = L′, the constant terms give uu′ = ww′, so {u, u′} = {w, w′}. Since L and u determine {p, q}, the unmatched triples of A and B coincide in both cases, a contradiction.

Sides alone do not exclude m = 3: the triples {1,2}, {1,2}, {1,4} and {1,1}, {1,3}, {2,3} have the same sides. A second condition is needed.

**Parity lemma.** Take the 2m unmatched triples {p, q} of A and B together, and list the 6m numbers 2p + q, p + 2q and |p − q|. Every nonzero value occurs an even number of times in this list.

**Proof of the lemma.** The factorization is not needed here. Put N(w) = A(w) A(1/w), which depends only on the distances of A and on its number of points. Put x = y = w and z = 1/w², so that ⟨A⟩ + ⟨A°⟩ becomes A(w)² A(1/w²) + A(1/w)² A(w²). For integer coefficients, A(w)² = A(w²) + 2e(w) for some integer Laurent polynomial e. Substituting this and the same relation for 1/w gives the identity

`A(w)² A(1/w²) + A(1/w)² A(w²) = N(w²) + N(w)² − 4 e(w) e(1/w)`.

So, modulo 4, the left side depends only on N. It is therefore the same for A and for B, and at this point the left side of Theorem 1 vanishes modulo 4.

The terms of ⟨A⟩ and ⟨B⟩ that use a repeated point depend only on the distances, so they cancel. Three distinct points a, b, c contribute w^(a + b − 2c) for each choice of c, and each term occurs twice. With the mirror image, a triple {p, q} contributes 2 Σ (w^v + w^(−v)), where v runs over 2p + q, p + 2q and |p − q|. Dividing by 2, the sum of these terms over A minus the sum over B vanishes modulo 2. Signs play no role modulo 2, and for v > 0 the coefficient of w^v counts the occurrences of v. ∎

**End of the proof of Theorem 2.** Let m = 3. The nine sides of the unmatched triples of A are distributed into three triples of B, with one side of each being the sum of the other two. This gives 280 · 27 = 7560 linear systems in the six gaps of A, with no bound on the size of the sets. In each system, a value that occurs an odd number of times must vanish or agree, up to sign, with another value, by the parity lemma. Each choice adds an independent linear equation, so the case tree is finite. Every branch ends in a contradiction: a nonnegative combination of lengths, with at least one positive length, would vanish, or A and B would share an unmatched type. The tree has been checked by the Lean 4 kernel. ∎

**Remark (higher dimension).** The bound m ≥ 4 also holds for finite subsets of ℝ^d with the same multiset of difference vectors up to sign, when triples are taken up to translation and point reflection. The points generate a free abelian group of finite rank. A linear map from this group to the integers that separates the finitely many differences and triple types involved preserves the hypotheses and m, and reduces the claim to Theorem 2.

The value 4 occurs for n = 9, for example for

- {0, 1, 2, 3, 4, 6, 7, 8, 11} and {0, 1, 4, 5, 6, 7, 8, 9, 11}.

## 4. A family with exactly seven differing triples

**Theorem 3.** Let n ≥ 10 and let C consist of 0, the integers from 3 to n − 4, and n − 1, n, n + 5. Put

`A = C ∪ {1, n + 1}` and `B = C ∪ {n − 2, n + 4}`.

Then A and B have n points, are homometric, and m(A, B) = 7. The unmatched triples are:

| In A only | In B only |
| --- | --- |
| {1, 7} | {2, 2} |
| {1, 7} | {4, 4} |
| {2, n − 4} | {1, n − 2} |
| {2, n + 2} | {1, n + 1} |
| {4, n − 5} | {7, n − 5} |
| {4, n − 2} | {7, n − 2} |
| {4, n + 1} | {8, n − 4} |

The proof is by cancellation of the triples meeting the interval, and it has been checked in Lean 4 for all n ≥ 10. The next statement explains where the family comes from, and why the number 7 does not depend on n.

**Proposition (tiling with one gap).** Put `N(y) = 1 − y^(n−3) + y^n − y^(n+3)`. For every n ≥ 10,

`(1 − y^3) A(y) = (1 + y + y^5) N(y)` and `(1 − y^3) B(y) = (1 + y^4 + y^5) N(y)`.

If n is a multiple of 3, then A is the union of the copies of the tile {0, 1, 5} placed at 0, 3, 6, …, n − 6 and n: the place n − 3 is left empty. B uses the mirror tile {0, 4, 5} at the same places. For the other sizes, `1 + y + y^5 = (1 + y + y^2)(1 − y^2 + y^3)` shows that the tile is still present, divided by a symmetric factor.

**Proof.** The integers from 3 to n − 4 give `(1 − y)(y^3 + … + y^(n−4)) = y^3 − y^(n−3)`. Multiply by 1 + y + y^2, add the other points of A or of B, and expand. ∎

**Why the number 7 does not depend on n.** Let `P = 1 − y^2 + y^3` and `Q = N/(1 − y)`, so that A = PQ, and B = P°Q up to a shift. Put D = (1 − x)(1 − y)(1 − z), with xyz = 1. Reversal changes the sign of D, so ⟨Q⟩ − ⟨Q°⟩ = (⟨N⟩ + ⟨N°⟩)/D. A direct expansion gives ⟨P⟩ − ⟨P°⟩ = −WD, where W is the sum of the six monomials

`x^2 y, x y^2, x/y, y/x, 1/(x y^2), 1/(x^2 y)`.

The factors D cancel. By Theorem 1, the difference between the triples of A and those of B is, up to sign, W(⟨N⟩ + ⟨N°⟩). The polynomial N has four terms for every n. The exponents have the form nu + v, where the coordinates of u are −1, 0 or 1 and those of v are at most 8 in absolute value. So for n ≥ 17 the count is the same for all n. It is 7 for n = 10, …, 17 by direct computation, which gives a second proof that m(A, B) = 7.

## 5. Separated scales

For a finite set P, let T(p, q) be the number of triples of P with first gap p and second gap q. Define its asymmetry `t(P) = Σ |T(p, q) − T(q, p)|` over p < q. It vanishes exactly when P is symmetric.

**Theorem 4.** Let P and Q be finite sets of integers that are not symmetric, and let M > 2 diam(P). For `A = P + MQ` and `B = P − MQ` we have `m(A, B) = 6 t(P) t(Q)`. Moreover t(P) = 1 only if P has three points. Hence m = 6 if n = 9, and m ≥ 12 otherwise.

**Proof of the formula.** Let ‖f‖ be the sum of the absolute values of the coefficients of f, after using xyz = 1 to eliminate z.

- An unmatched triple contributes 6 terms to ⟨A⟩ and 6 to ⟨A°⟩, or likewise for B. Unmatched triples of A and of B have different types, so nothing cancels, and the left side of Theorem 1 has norm 12 · 2m = 24m.
- In ⟨P⟩ − ⟨P°⟩, the terms that use at most two distinct points cancel, because P and P° have the same distances. Each pair p < q contributes 12 |T(p, q) − T(q, p)|. So the norm is 12 t(P), and likewise 12 t(Q) for Q.

The exponents in ⟨P⟩ − ⟨P°⟩ are integer pairs whose two coordinates have absolute value at most diam(P). In the factor coming from MQ, both coordinates of every exponent are multiples of M. Two different exponents of that factor differ by at least M > 2 diam(P) in some coordinate, so the corresponding translates of the first factor are disjoint. Hence norms multiply: 24m = 12 t(P) · 12 t(Q). ∎

**Proof that t(P) = 1 forces three points.** Rescale and translate so that the end points of P are −h and h. The span of a triple is the distance between its outer points. Reversal preserves the span, so t(P) is the sum of the asymmetries of the triples of each span.

The triples of span 2h are (−h, x, h) with x an interior point of P. Their asymmetry is the number of pairs {x, −x} with exactly one element in P. It is not zero, since P is not symmetric. As t(P) = 1, there is exactly one such pair, and the triples of every span less than 2h are balanced: (p, q) and (q, p) occur equally often. After reflection, `P = S ∪ {a}` with S symmetric about 0, 0 < a < h, and neither a nor −a in S.

Suppose that S contains a point other than −h and h. Let b ≥ 0 be the largest point of S below h. Then b ≠ a, and every point of S other than ±h lies in \[−b, b\].

- **Case b < a.** Consider the span a + h < 2h. The only pair of points of P at this distance is (−h, a), since any other pair except (−h, h) is at distance at most max(b + h, a + b, h − a) < a + h. The points of P strictly between −h and a form the set I = S \\ {−h, h}, which is not empty. Balance at this span says that I is symmetric about the midpoint (a − h)/2. But I is also symmetric about 0, and a ≠ h. The composition of the two reflections is a nonzero translation preserving I, which is impossible for a finite nonempty set.
- **Case b > a.** Then b > 0. Consider the span b + h < 2h. The only pairs of points of P at this distance are (−h, b) and (−b, h). A point x of S between −h and b gives the gaps (x + h, b − x). The point −x lies in S between −b and h and gives the gaps (b − x, x + h), the reversal. So the contributions of S are balanced. The point a lies in both intervals and adds the gaps (a + h, b − a) and (a + b, h − a). Balance would require this pair of ordered gaps to be unchanged by reversal, so a + h would equal b − a or h − a. But a + h is larger than both, a contradiction.

So P = {−h, a, h}. Conversely, a non-symmetric set of three points has t = 1.

**Conclusion.** Since M > 2 diam(P), the representations p + Mq of the points of A are distinct, so n = |P| |Q|. A non-symmetric set has at least three points, so n = 9 means |P| = |Q| = 3 and m = 6. Otherwise t(P) t(Q) ≥ 2 and m ≥ 12. ∎

## 6. Computation and conjecture

Except for Theorem 5 and the ends lemma, the results of this section are computations, not proofs, and they rest on the correctness of the programs supplied with this note.

**First search.** For each diameter up to 29, we listed all sets of integers with that diameter, up to reflection. Sets were grouped by a 64-bit linear hash of their distance counts. Homometric sets always share the same hash, so no pair can be missed. Within each group, the distance counts were compared exactly; no false collision occurred. The triples were then compared exactly. A second, separately written program gave the same counts and extended the search to diameter 32.

| n | 6 | 7 or 8 | 9 | 10 or more |
| --- | --- | --- | --- | --- |
| Smallest m found | 10 | 7 | 4 | 7 |

**Second search.** We fixed a factor P of diameter d with coefficients in {−1, 0, 1} and let Q be any integer polynomial such that PQ and PQ° have coefficients 0 and 1. For each d, the search ran through all such pairs up to the total diameter shown. No branch was cut short.

| d | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Total diameter at most | 48 | 56 | 52 | 50 | 44 | 42 | 40 | 36 |

No pair with n ≥ 10 and m < 7 was found. In this search, every pair with n ≥ 10 and m = 7 belonged to the family of Theorem 3, up to congruence and scaling.

**Conjecture.** If A and B are homometric, not congruent, and have n ≥ 10 points, then m(A, B) ≥ 7. Equality holds only for the family of Theorem 3, up to congruence and scaling.

Theorem 1 alone cannot prove this. For P = {0, 2, 3} and Q = {0, 1, 3, 4, 5}, the product PQ has total weight 15 but is not the indicator of a set, and the right side of Theorem 1 has weight 24 · 5. A proof must use that A and B have coefficients 0 and 1. The next result is a first step in that direction.

**Theorem 5 (scale lemma).** Let A and B be homometric, not congruent, and both have least element 0. If g divides every side of every unmatched triple, then g divides every element of A and of B.

**Proof.** Let N be the common diameter, so A and B lie in \[0, N\] and contain 0 and N. Write A\* for `y^N A(1/y)`, and A\_i for the coefficient of A at i. We first note a *mirror remark*: if E = A − B satisfies E = −y^k E° for some k, then A and B are congruent. For if E ≠ 0, expanding AA° = BB° with A = B + E and dividing by E gives A = y^k B°.

In ⟨A⟩ + ⟨A°⟩ − ⟨B⟩ − ⟨B°⟩, the part with x-exponent u > 0 is zero unless u is a side of an unmatched triple. For u = N − j this part is the sum over i + i′ = j of `A_i A_(N−i′) y^(−i) A + A_(i′) A_(N−i) y^(−i) A*`, minus the same for B.

For j = 0 it is A + A\* − B − B\*. If this were zero, then E = −y^N E°, against the mirror remark. So N is a side of an unmatched triple, and g divides N.

Let 0 < j < N with g not dividing j, and suppose that no i in (0, j) that is not a multiple of g belongs to A, A\*, B or B\*. Since g does not divide N − j, the part for u = N − j is zero, and only i = 0 and i = j contribute. With p = A\_j, q = A\_(N−j), r = B\_j and s = B\_(N−j), this reads

`(q + p y^(−j)) A + (p + q y^(−j)) A* = (s + r y^(−j)) B + (r + s y^(−j)) B*`.

The type {j, N − j} is not unmatched, so p + q = r + s. If this number is 2, then (1 + y^(−j))(A + A\* − B − B\*) = 0, which is impossible. If it is 1, we may replace A or B by its mirror image so that p = r = 1 and q = s = 0. Then E = −y^j E\* = −y^(N+j) E°, against the mirror remark. So p = q = r = s = 0, and the claim follows by induction on j. ∎

The hypothesis on coefficients 0 and 1 is needed: the statement fails for general integer coefficients.

**Ends lemma.** Let A and B be as in Theorem 5, with greatest element N, and let 0 < j < N. If j or N − j belongs to A or to B, then N − j is a side of an unmatched triple, or j = i + i′ with i, i′ > 0, where i and N − i′ both belong to A or both belong to B.

The proof is that of Theorem 5, with “g does not divide N − j” replaced by “N − j is not a side of an unmatched triple”.

**Third search: 4, 5 or 6 unmatched triples.** This search has no bound on the diameter. The parity lemma and the equality of sides leave 5 families of configurations for 4 triples, 22 for 5 and 3,131 for 6, with 1 to 4 parameters. Every rejected configuration has an exact integer certificate. For each remaining one, all pairs were searched from the two ends, with the ends lemma. Every family was searched to the end, and every pair has 9 points.

**Computational result.** If 4, 5 or 6 triples are unmatched, then n = 9. So for n ≥ 10, at least 7 triples are unmatched.

This result depends on the programs. They were all written by Claude, and no one else has reproduced the search for 6 triples. Notes 17 and 19 of the repository describe them. The uniqueness of the family of Theorem 3 is a separate question, and it is open.

## 7. Related work

Reconstructing points on a line from their unlabelled distances is known as the turnpike problem \[6\]. It arises in DNA restriction mapping, where partial digestion gives the lengths of all fragments between cut sites \[7\]. Homometric sets are exactly the cases in which these data are ambiguous. On a circle, they are known in music theory as Z-related sets \[8\].

The triples of a finite subset of the line determine it up to translation when orientation is kept (Radcliffe and Scott \[2\]) and up to isometry when it is not (Rautenbach and Triesch \[3\]). Jaming and Kolountzakis \[4\] study reconstruction from triple correlations in general. A recent preprint \[5\] counts collisions between sums of three elements within one set; that number is determined by the distances, unlike the quantity studied here. The same preprint also uses squares modulo 4 and cubes modulo 9 of integer polynomials, to bound supports. The parity lemma of Section 3 relies on the same elementary congruence, applied to the comparison of triples between two sets. We have not found Theorem 1, the family of Theorem 3 or the conjecture in the literature, but our search was limited, and we would be grateful for references.

## 8. Verification and use of AI

Theorems 1, 3 and 5, the ends lemma and the two identities of the tiling proposition are formalized in Lean 4. In the formal version of Theorem 5, the sets are assumed to have different triples instead of being non-congruent. For Theorem 2, the formal statement is the following: if two finite sets of integers have the same number of points and the same distances, then either their unoriented triples coincide or at least four triples of A are unmatched. That equal triples imply congruence is the corollary above, also covered by \[3\]. The Lean files use only the standard axioms, without native\_decide and without `sorry`. The remaining arguments are written by hand and have not been checked by an independent human reader. The steps of the second half of the proof of Theorem 4 were also checked by computer on all sets of diameter at most 18; this finite check does not replace the proof. Claude was used for proof development, computation, formalization, literature search and drafting, and ChatGPT for adversarial review. The author takes responsibility for the content.

## References

1. J. Rosenblatt and P. D. Seymour, *The structure of homometric sets*, SIAM J. Algebraic Discrete Methods 3 (1982), 343–350.
2. A. J. Radcliffe and A. D. Scott, *Reconstructing subsets of reals*, Electronic J. Combinatorics 6 (1999), #R20.
3. D. Rautenbach and E. Triesch, *Reconstruction up to isometries*, Discrete Mathematics 259 (2002), 331–336.
4. P. Jaming and M. N. Kolountzakis, *Reconstruction of functions from their triple correlations*, New York J. Math. 9 (2003), 149–164.
5. foundanotusedname, *Three-term sum collisions in binary phase retrieval and homometric lattice sets*, preprint and repository github.com/foundanotusedname/binary-phase-retrieval, Zenodo (2026), [doi:10.5281/zenodo.25269290](https://doi.org/10.5281/zenodo.25269290).
6. P. Lemke, S. S. Skiena and W. D. Smith, Reconstructing sets from interpoint distances, DIMACS Technical Report 2002-37.
7. S. S. Skiena and G. Sundaram, A partial digest approach to restriction site mapping, Proc. First International Conference on Intelligent Systems for Molecular Biology (1993).
8. J. Mandereau, D. Ghisi, E. Amiot, M. Andreatta and C. Agon, Z-relation and homometry in musical distributions, J. Math. Music 5 (2011), no. 2, 83–98.
