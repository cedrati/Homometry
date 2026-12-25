# Beyond the line: dimensions, scale and strings

Olivier Cedrati, with Claude (Anthropic) and ChatGPT (OpenAI). 23 December 2026.

**Status: written arguments and finite computations.** Nothing on this page is checked in Lean or reviewed by a human.

## 1. Any dimension, if you know the vectors

**Statement (by hand, from the Lean result over $\mathbb{Z}$).** Let $A$ and $B$ be two sets of $n$ points in $\mathbb{R}^{d}$ with the same difference *vectors* up to sign, counted with multiplicity. Then their triples agree (up to translation and point reflection), or at least 4 triples of $A$ are missing from $B$.

**Argument.** Only finitely many vectors matter: the differences and their combinations with signs ±.

1. The group they generate is finitely generated and torsion-free, so it is isomorphic to some $\mathbb{Z}^{r}$.
2. Choose a map $L$: $\mathbb{Z}^{r} \to \mathbb{Z}$ that does not vanish on any of these nonzero vectors. This is possible because only finitely many hyperplanes must be avoided.
3. Then $L(A)$ and $L(B)$ are sets of integers with the same size and the same distances. Two triples have the same image exactly when they have the same side vectors, up to a global sign.
4. Apply the result for integers. ∎

So the conjecture on 7 is equivalent in every dimension, **under this assumption on vectors**.

## 2. In the plane, lengths alone are not enough

```text
A = {(0,0), (0,1), (0,2), (1,3)}
B = {(0,0), (0,1), (1,1), (1,3)}
```

The squared distances are 1, 1, 2, 4, 5, 10 in both cases. The triples, written with squared distances, are:

| A | $B$ |
| --- | --- |
| $(1, 1, 4)$ | $(1, 1, 2)$ |
| $(1, 2, 5)$ | $(1, 4, 5)$ |
| $(1, 5, 10)$ | $(1, 5, 10)$ |
| $(2, 4, 10)$ | $(2, 4, 10)$ |

Only two triples differ. So knowing the lengths cannot replace knowing the vectors. Script: `../computations/scale/plan.py`.

**On a circle it also fails**: $\lbrace0,1,4,6\rbrace$ and $\lbrace0,1,3,7\rbrace$ on a 12-hour clock differ in 2 triples.

**Three dimensions of space and one of time.** Part 1 applies to $\mathbb{R}^{4}$ if the difference vectors are known. It says nothing if only the Minkowski intervals are known. No physical link is established; this case is **open**.

## 3. The scale problem (now solved)

> **Update, 23 December 2026.** The answer is yes: see the [scale lemma](16_scale_lemma.md) for a written proof. The text below records the earlier attempts.

**Question.** If all sides of the unmatched triples are multiples of $g$, are $A$ and $B$, up to translation, made of multiples of $g$?

**Observation.** Never contradicted on the 26,209 pairs of diameter at most 27. This is not a proof.

**Splitting into classes (by hand).** Write $A = A_{0} + \ldots + A_{g-1}$ according to remainders modulo $g$, with $n_{t} = A_{t}(1)$. Put $C_{s,t}(x) = A_{s}(x)\cdot A_{t}(1/x)$. Triples with a side that is not a multiple of $g$ cancel between $A$ and $B$. Setting $y = 1$ in that equality gives, for every $(i, j) \ne (0, 0)$:

```text
Σ_t (n_{t+j} + n_{t+i−j}) · C_{t+i, t}   is the same for A and for B.
```

**Case $g = 2$.**

- With $i = 0$ and $j = 1$, the quantity $n_{1}C_{00} + n_{0}C_{11}$ is common to $A$ and $B$.
- At $x = 1$ this shows that $n_{0}n_{1}$ is common, so the class sizes agree too, after a shift if needed.
- Since $C_{00} + C_{11}$ is also common, if $n_{0} \ne n_{1}$ then $C_{00}$ and $C_{11}$ are common separately.
- If $n_{0} = n_{1}$ this route does not conclude: **open**.

**What does not work.**

- A coprimality lemma proposed by ChatGPT is **refuted**.
- For polynomials with integer coefficients the statement is **false**: 2,141 counterexamples were found, with coefficients between $-2$ and 2, for $g = 2$ and degrees up to 7. None of them is a set (coefficients 0 or 1).
- No counterexample was found with coefficients $-1$, 0, 1, up to degree 12 for $g = 2$, 3, 5 and up to degree 11 for $g = 7$.
- Setting $y = -1$, or differentiating in $y$, brings nothing new.

So any proof must use the fact that the coefficients are 0 or 1. **Idea**: for integers this is equivalent to $\sum c^{2} = \sum c$, as in the method of Ljunggren and Filaseta (see arXiv 2508.12242).

Scripts: `../computations/scale/join.cpp` and `join2.cpp`.

## 4. Binary strings

**Computation.** Among binary strings of length at most 14, strings that cannot be told apart by the compositions of their pieces (up to reversal) exist only at lengths 8, 11 and 14. When pairs of neighbouring pieces are added, the smallest number of differences is 6, 12 and 12. This is a finite observation, not a general statement. Script: `../computations/circle_and_strings/chaines.py`.

## 5. Quadruples

**Statement (by hand).** If $m$ triples are unmatched, at least $m(n-3)/4$ quadruples differ, so at least $n-3$ as soon as $m \ge 4$. Indeed, each triple belongs to $n-3$ quadruples and each quadruple contains 4 triples. Checked on 554 pairs.

**Negative result.** The relations modulo 9 that we tried for quadruples are compatible with every $n$ from 5 to 30, for the three configurations with $m = 4$ that we tested. So they do not force $n = 9$.
