# Homometric sets with a long full block

22 December 2026

Lead author: Olivier Cedrati. AI co-contributors: Claude (Anthropic), ChatGPT (OpenAI).

**Status.** Draft for expert reading. The proofs were written by an AI and have not been refereed. The parts marked \[Lean\] were checked with Lean 4.37.0 and Mathlib b19a33db, without `sorry`, on a local machine. A short literature search on 22 December 2026 found no equivalent statement, but closely related work exists in phase retrieval (see the section on related work).

## Summary

Two finite sets of integers are homometric if they have the same multiset of differences. We classify homometric pairs that share a long interval in the middle. All the ambiguity sits in two polynomials, one per edge. Three consequences follow: one defect-free edge forces uniqueness, almost all triples are determined by distances, and arbitrarily large pairs exist whose triples differ in only seven places.

## Setting

Let $0 \lt K$ and $N \ge 3K$. A set $S$ is **full in the middle** if it lies in $[0, N]$ and contains every integer from $K$ to $N-K$. We assume that 0 and $N$ belong to $S$. Its mirror image is $N - S$.

We write $S(z)$ for the sum of $z^{x}$ over $x$ in $S$, and $f^{\ast}(z) = f(1/z)$. Homometry of $S$ and $S'$ means $S S^{\ast} = S' S'^{\ast}$.

Multiplying by $1 - z$ removes the block:

```math
(1-z)\,S(z)=a(z)-z^{N+1}\,b^{*}(z)
```

Here a and $b$ have degree at most $K$. The polynomial a depends only on the left edge, and $b$ only on the right edge read backwards. A defect-free edge gives the polynomial 1. Always $a(1) = b(1) = 1$.

## Classification

**Theorem 1 \[Lean\].** Let $S$ and $S'$ be full in the middle, with edge polynomials $(a, b)$ and $(a', b')$. They are homometric if and only if, after possibly exchanging $a'$ and $b'$ (that is, taking the mirror image of $S'$):

```math
ab=a'b',\qquad aa^{*}=a'a'^{*},\qquad bb^{*}=b'b'^{*}
```

**Proof.** Expanding the product gives three groups of terms:

```math
(aa^{*}+bb^{*})-z^{N+1}(ab)^{*}-z^{-(N+1)}ab
```

Since $N \ge 3K$, their exponents do not overlap. Homometry therefore means that $ab$ and $aa^{\ast} + bb^{\ast}$ are both preserved. The product $(aa^{\ast})(bb^{\ast}) = (ab)(ab)^{\ast}$ is then preserved too. Two elements of an integral domain are determined, up to order, by their sum and product. ∎

**Stability \[Lean, at the level of polynomials\].** The conditions do not involve $N$. A pair of edges that is homometric for one $N \ge 3K$ stays homometric for every length.

**Corollary 2 (one factor is flipped).** In Theorem 1 there are integer polynomials $U$, $V$, $W$ such that, with $\tilde{V}$ the reversal of $V$:

```math
a=UV,\quad a'=U\tilde V,\quad b=\tilde V W,\quad b'=VW,\qquad V(1)=\pm1
```

So $S'$ comes from $S$ by reversing one factor $V$ of $(1-z)S$, and $V$ does not depend on $N$. This refines the Rosenblatt–Seymour factorisation for these sets.

**Proof.** Divide a and $a'$ by their gcd $U$, leaving coprime $V$ and $V'$. The equality of $aa^{\ast}$ and $a'a'^{\ast}$ gives $VV^{\ast} = V'V'^{\ast}$. So $V$ divides $V'^{\ast}$ and conversely, and $V'$ is $\tilde{V}$ up to sign. Then $ab = a'b'$ gives $b = V'W$ and $b' = VW$ for some $W$. Evaluating at 1 fixes the sign and gives $V(1) = \pm1$. ∎

## One clean edge is enough

**Theorem 3 \[Lean\].** Suppose $S$ contains every integer from 0 to $K$. If $S'$ is full in the middle and homometric to $S$, then $S'$ is $S$ or its mirror image.

**Proof.** Here $a = 1$. After a possible mirror, $a'a'^{\ast} = 1$. The constant term of $a'a'^{\ast}$ is the sum of the squares of the coefficients of $a'$. The constant coefficient of $a'$ is 1 because 0 is in $S'$. So $a' = 1$, and $b' = b$. ∎

## Triples

Let $D(d)$ be the number of pairs of $S$ at distance $d$. Let $T(p, q)$ be the number of triples $x$, $x+p$, $x+p+q$ in $S$.

**Theorem 4 \[Lean\].**

1. If $p$, $q \ge K$, then $T(p, q) = D(p+q)$.
2. If $0 \le p \le K \le q \le N-2K$, then the following holds.

```math
T(p,q)+T(q,p)=2D(p+q)+D(p)-|S|+p
```

So the number of triples with unordered gaps $\lbrace p, q\rbrace$ is determined by the distances, unless the smaller gap is below $K$ and the other is below $K$ or above $N-2K$. In particular, for a homometric pair, the number of differing triples is at most $5K^{3}$, whatever $N$. A similar formula holds for patterns with any number of points, as long as at most two are close to each end and the span lies between $2K$ and $N-2K$ \[Lean\].

## Seven triples

**Theorem 5 \[Lean\].** For $n \ge 10$, let $C$ consist of 0, the integers from 3 to $n-4$, and $n-1$, $n$, $n+5$. The sets $C \cup \lbrace1, n+1\rbrace$ and $C \cup \lbrace n-2, n+4\rbrace$ have $n$ points and the same distances. Exactly seven triples of each set, taken with unordered gaps and multiplicity, are missing from the other.

In the notation of Corollary 2, $U = 1$, $V = z^{3} - z^{2} + 1$ and $W = z^{6} - z^{3} + 1$.

**Lower bound.** Non-congruent homometric sets differ in at least three triples on each side. Finite sets on the line are determined up to isometry by their triples (Rautenbach–Triesch 2002), so some triple differs. The differing triples on both sides use the same distances. A direct check excludes one or two triples.

**Update, 23 December 2026.** The bound is now 4, checked in Lean ([note 02](02_at_least_four.md)).

**Computation.** Theorem 1 makes the search fast. Among all pairs with edges of width $K \le 20$ (about 80,000 families), the smallest number of differing triples is 7, reached by the family above only.

## Periodic middle

The proof of Theorem 1 also works when the middle is a periodic pattern of period $m$, with $1 - z^{m}$ in place of $1 - z$ and $N$ large enough. Theorem 4 fails in that case. With the pattern 1110 we found a homometric pair whose number of differing triples grows linearly, from 22 at 30 points to 94 at 138 points. This part is not checked in Lean, and the growth is a computation.

## Known clean edge, noise and related work

**Direct reading \[Lean\].** If $S$ lies in $[0, N]$ and is known to contain 0, …, $j$, then $N-j$ is in $S$ exactly when $D(N-j) - D(N-j+1) = 1$. Otherwise the difference is 0. Nothing is assumed about the middle. If every measured distance count is off by less than $1/4$, a threshold at $1/2$ still reads this point correctly.

This recurrence is not new in spirit. It is a one-dimensional binary instance of holographic recovery with a known block reference:

- M. Guizar-Sicairos, J. R. Fienup, [Holography with extended reference by autocorrelation linear differential operation](https://www.osapublishing.org/abstract.cfm?uri=oe-15-26-17592), 2007.
- D. A. Barmherzig et al., [Holographic phase retrieval and reference design](https://arxiv.org/pdf/1901.06453), 2019.

The ambiguities of one-dimensional phase retrieval, and ways to remove them with known signal values, are studied by $R$. Beinert and $G$. Plonka ([Ambiguities in one-dimensional discrete phase retrieval](https://num.math.uni-goettingen.de/plonka/pdfs/Beinert_Plonka.pdf)). Theorem 3 differs in one respect: the competing set $S'$ is not assumed to have a clean edge. Whether it follows from their results remains to be checked.

**Simulation.** With $K = 8$ and $N = 40$, we added independent Gaussian noise to each distance count and chose the closest candidate. A clean edge brings no visible gain over random edges: exact recovery is 82% against 86% at noise level 0.5. It removes exact twins, but these are rare here (8 candidates out of 16,384).

## Questions

1. Do Theorems 1 and 3 follow from known results on phase retrieval, in particular those of Beinert and Plonka?
2. Is 7 the minimum for all edge widths? *Update, 25 December 2026: yes from 10 points up, according to the computer search of [note 19](19_six_triples.md). [Note 24](24_long_middle_tiles.md) adds that only the family above reaches 7 when the middle is long enough; this also rests on a computer search.*
3. How many pairwise non-congruent homometric sets can share a long full block? We found at most two for $K \le 13$.

## References

- $J$. Rosenblatt, $P$. Seymour, The structure of homometric sets, 1982.
- D. Rautenbach, E. Triesch, Reconstruction up to isometries, Discrete Mathematics 259 (2002), 331–336.
- $A$. $J$. Radcliffe, $A$. $D$. Scott, [Reconstructing subsets of reals](https://people.maths.ox.ac.uk/scott/Papers/zqr.pdf), 1999.
- P. Jaming, M. Kolountzakis, [Reconstruction of functions from their triple correlations](https://arxiv.org/abs/math/0207051), 2003.

We consulted these works mostly through abstracts and excerpts.
