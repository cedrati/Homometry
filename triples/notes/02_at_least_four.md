# Twins differ in at least four triples

Olivier Cedrati, with Claude (Anthropic) and ChatGPT (OpenAI). 23 December 2026.

**Theorem.** If $A$ and $B$ are two finite sets of integers that are homometric and not congruent, then $m(A, B) \ge 4$. The value 4 is reached at 9 points.

**Status.** The whole proof is checked in Lean, except for one known result: two sets with the same triples are congruent. No independent human has reviewed it.

**Words used here.** *Homometric*: same distances. *Congruent*: equal up to a shift or a flip. $m(A, B)$: the number of triples of $A$ left over after cancelling those that match a triple of $B$.

## 1. Notation

Write $A = PQ$ and $B = PQ^{\circ}$, where $P$ and $Q$ have integer coefficients and $P^{\circ}(x) = P(1/x)$. Put $\langle f\rangle = f(x) f(y) f(z)$ with $xyz = 1$. The difference in triples is a product, not a sum:

$$D = (\langle A\rangle + \langle A^{\circ}\rangle) - (\langle B\rangle + \langle B^{\circ}\rangle) = (\langle P\rangle - \langle P^{\circ}\rangle)(\langle Q\rangle - \langle Q^{\circ}\rangle).$$

This is Theorem 1 of the [main note](01_main_note.md). A triple with gaps $p$ and $q$ is written $\lbrace p, q\rbrace$. After cancelling common triples, $m$ remain in $A$ and $m$ in $B$, and no type appears on both sides. We call these triples unmatched.

## 2. The parity rule

**Lemma.** Take the $2m$ unmatched triples $\lbrace p, q\rbrace$ of $A$ and $B$, and list the $6m$ numbers $2p + q$, $p + 2q$ and $\lvert p - q\rvert$. Every nonzero value appears an even number of times.

**Proof.**

1. Put $x = y = w$ and $z = 1/w^{2}$. Then $\langle P\rangle$ becomes $P(w)^{2} P(w^{-2})$, and $\langle P^{\circ}\rangle$ becomes $P(w^{-1})^{2} P(w^{2})$.
2. For any polynomial with integer coefficients, $P(w)^{2} \equiv P(w^{2})$ modulo 2. So $\langle P\rangle - \langle P^{\circ}\rangle \equiv P(w^{2}) P(w^{-2}) - P(w^{-2}) P(w^{2}) = 0$ modulo 2. The same holds for $Q$.
3. So the product $D$ vanishes modulo 4 at this point.
4. Now compute $D$ another way. Terms of $\langle A\rangle$ and $\langle B\rangle$ that use a repeated point depend only on the distances, so they cancel. Three points $a$, $b$, $c$ give $w^{a + b - 2c}$ for each choice of $c$, and each term is counted twice. Adding the mirror image, the triple $\lbrace p, q\rbrace$ contributes $2 \sum (w^{v} + w^{-v})$, where $v$ runs over $2p + q$, $p + 2q$ and $\lvert p - q\rvert$.
5. Divide by 2. The sum of these terms, with + for $A$ and − for $B$, vanishes modulo 2, so signs no longer matter. For $v \gt 0$, the coefficient of $w^{v}$ is the number of times $v$ appears. So it is even. ∎

## 3. Down to finitely many systems

One more condition was already known: the $3m$ sides of the unmatched triples of $A$ and the $3m$ sides of those of $B$ form the same multiset.

Take $m = 3$. The unknowns are the six gaps of the triples of $A$, all strictly positive.

1. **Sides.** The nine sides of $A$ are shared out among three triples of $B$. In each one, one side is the sum of the other two. There are 280 ways to share them out and 27 choices of longest sides, so 7,560 linear systems. They cover every case, whatever the size of the sets.
2. **Parity.** Pick a value that appears an odd number of times. By the lemma it is zero, or equal up to sign to another value in the list. Each choice adds an independent equation, so the dimension drops by one. The tree of cases is finite.
3. **End of a branch.** A branch stops when parity is impossible, when $A$ and $B$ share a type, or when a length is forced to be zero or negative. Any other ending would be a solution.

| $m$ | Systems | Classes up to symmetry | Solutions |
| --- | --- | --- | --- |
| 2 | 90 | 18 | 0 |
| 3 | 7,560 | 219 | 0 |

The computation uses exact fractions, so there is no solution for $m = 3$. The main note rules out $m = 0$, 1 and 2.

**The value 4 is reached** by $\lbrace0, 1, 2, 3, 4, 6, 7, 8, 11\rbrace$ and $\lbrace0, 1, 4, 5, 6, 7, 8, 9, 11\rbrace$. The unmatched triples are $\lbrace1,5\rbrace$, $\lbrace1,9\rbrace$, $\lbrace2,4\rbrace$, $\lbrace3,8\rbrace$ on one side and $\lbrace1,2\rbrace$, $\lbrace1,8\rbrace$, $\lbrace4,6\rbrace$, $\lbrace5,6\rbrace$ on the other. ∎

## 4. Checks

- A second program, with exact integers and another reduction method, finds the same 219 classes. It leaves 51 families without testing the sign of the lengths. The first program shows that all of them are impossible.
- A direct search with all sides up to 30 finds 22,360 configurations that satisfy the condition on sides. None satisfies parity.
- All 234 homometric pairs of diameter at most 17 satisfy parity, as the lemma requires.

### Certificates

Every branch carries its own justification in whole numbers. The checker, `verifie.py`, solves no system. It redoes additions and multiplications, and checks that no branch is missing.

- **Certificate 1** follows the 219 classes, with 2,141 nodes. The checker also rebuilds the 7,560 systems and checks that each reduces to a certified class.
- **Certificate 2** follows another tree, without symmetry reduction, with 88,626 nodes. Triples are written with $p \le q$ and sorted by decreasing $p + q$, in $A$ and in $B$. It starts from two facts: the longest sides of $A$ and $B$ are equal, and the sums of the sides are equal.

Two kinds of leaves are enough, and each is a contradiction:

1. a sum of strictly positive lengths, with positive coefficients, plus possibly some nonnegative quantities, equals zero;
2. a triple of $A$ equals a triple of $B$.

Both certificates are accepted. Of 300 random changes to the first one, 299 are rejected. The last only changes the multiplier of an equality $0 = 0$, which stays valid. Removing a class is detected.

Targeted falsifications complete the test: a flipped sign, a changed coefficient, a deleted branch, swapped branches, a negative index, an equality with a zero multiplier. All 462 attempts, over both certificates, are rejected.

### Lean

The theorem `Trois.trois_impossible` is checked in Lean 4, without `sorry` or `native_decide`, using only the standard axioms. It says this: two collections of three triples, written with $0 \lt p \le q$ and with no type in common, cannot have the same sides and satisfy the parity rule. No size is bounded.

The correctness of the checker is itself proved in Lean. The kernel then walks through the 88,626 nodes of certificate 2.

The theorem `Trois.au_moins_quatre` puts all the steps together. It starts from two finite sets of integers with the same number of points and the same distances. It concludes that their unoriented triples agree, or that at least 4 triples of $A$ are missing from $B$. **It does not assume that $A = PQ$ and $B = PQ^{\circ}$.**

**The parity rule without the factorization.** Put $N(w) = A(w) A(1/w)$, which depends only on the distances. Write $A(w)^{2} = A(w^{2}) + 2e(w)$. Then:

$$A(w)^{2} A(1/w^{2}) + A(1/w)^{2} A(w^{2}) = N(w^{2}) + N(w)^{2} - 4 e(w) e(1/w).$$

So, modulo 4, the left side is the same for $A$ and for $B$. The rest of the proof in section 2 does not change.

| Step | Status |
| --- | --- |
| Parity rule; same sides in $A$ and $B$ | Lean |
| Cases $m = 1$, 2 and 3 | Lean |
| Same triples implies congruent $(m = 0)$ | by hand; known result |

## 5. What about 7?

The values $m = 4$, 5 and 6 all occur at 9 points. So the goal is not to rule them out, but to show that they force $n = 9$. The conjecture "$m \ge 7$ for $n \ge 10$" says exactly this: if $m \le 6$, then $n \le 9$.

**What parity leaves** (no bound on size; the sign test was later redone [with exact certificates](../computations/m4_m5/README_fr.txt)):

| $m$ | Isolated configurations, up to scale | Two-parameter families |
| --- | --- | --- |
| 3 | 0 | 0 |
| 4 | 3 | 5 |
| 5 | 19 | at most 6 |

A first computation gave 5 isolated configurations for $m = 4$. Two of them do not reappear in the separate list of the second computation; it remains to check that they belong to the families.

**Diameter lemma.** If $A$ and $B$ are homometric and not congruent, the longest side among the unmatched triples equals the diameter of $A$.

**Proof.** Place $A$ and $B$ in $[0, N]$ with endpoints at 0 and $N$. Write $P^{\ast}$ for the polynomial $P$ read backwards. The triples with a side $N$ are the $\lbrace x, N - x\rbrace$, for $x$ between 0 and $N$. Their counts in $A$ and in $B$ differ by $A + A^{\ast} - B - B^{\ast} = (P - P^{\ast})(Q - Q^{\ast})$. If no triple with a side $N$ were left, this product would vanish. Then $P$ or $Q$ would be symmetric, and $A$ and $B$ would be congruent. ∎

**Consequence.** Once the scale is chosen, an isolated configuration fixes the diameter. Only finitely many sets are left to examine.

**Check.** The lemma holds for all 26,209 pairs of diameter at most 27. Every pair with $m \le 6$ has exactly 9 points: 15 with $m = 4$, 6 with $m = 5$ and 994 with $m = 6$.

To prove the conjecture, three things remain:

1. show that if all unmatched sides are multiples of $g$, then so are the sets (**now proved in Lean**, see the [scale lemma](16_scale_lemma.md));
2. handle the two-parameter families for $m = 4$ and $m = 5$ (done by computer in [note 17](17_identical_ends.md));
3. handle $m = 6$, where the families have more parameters (done by computer in [note 19](19_six_triples.md)).

These two points are computations, not proofs. Whether the family with seven triples is unique is a separate question, also open.

## 6. Correction of an earlier computation

The first computation announced 3,635 configurations up to side 20. It ignored those whose sides all share a common divisor. The complete number is 3,775. The proof above no longer relies on this computation.
