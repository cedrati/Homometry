# When both factors have three points

*Olivier Cedrati, with Claude (Anthropic), after a remark by ChatGPT (OpenAI). December 2026.*
*Status: section 1 is a written proof, not checked by Lean or by a human. Section 2 is a computation. Section 3 is a conjecture.*

Let $A$ and $B$ be homometric, not congruent. As in the [main note](01_main_note.md), $A = PQ$ and $B = PQ^{\circ}$, up to shifts, where $P$ and $Q$ are polynomials with integer coefficients. The norm $\lVert f\rVert$ is the sum of the absolute values of the coefficients. Put

- $U = \langle P\rangle - \langle P^{\circ}\rangle$ and $t(P) = \lVert U\rVert/12$, and the same for $Q$.

Then $24 m(A, B) = \lVert UV\rVert \le \lVert U\rVert \lVert V\rVert$, so **$m \le 6 t(P) t(Q)$**. If $t(P) = t(Q) = 1$, then $m \le 6$. ChatGPT asked for the converse: does $m = 6$ force $t(P) = t(Q) = 1$? And does this give 9 points?

The second question needs care. The main note proves that $t(P) = 1$ forces three points, for *sets*. Here $P$ may have other coefficients, and then the statement is **false in general**: $P = 1 + 3y + 2y^{2}$ has $t(P) = 1$. It becomes true with the condition below, which always holds here.

## 1. Factors with $t = 1$

**The end coefficients of $P$ are equal, and equal to $\pm1$.** Shift $P$ and $Q$ so that they start in degree 0, with degrees $N$ and $M$. The ends of $A$ and of $B$ have coefficient 1, so $p_{0} q_{0} = p_{N} q_{M} = 1$ and $p_{0} q_{M} = p_{N} q_{0} = 1$. All four numbers are $\pm1$, and $p_{0} = p_{N}$. Changing the signs of both $P$ and $Q$, we take $p_{0} = p_{N} = 1$.

**Proposition.** Let $P$ have integer coefficients, $p_{0} = p_{N} = 1$, and $P \ne P^{\ast}$, where $P^{\ast}(y) = y^{N} P(1/y)$. Then

1. $\lVert U\rVert \ge 6 \lVert P - P^{\ast}\rVert$, so $t(P) \ge 1$;
2. $t(P) = 1$ only if $P = 1 + y^{a} + y^{N}$ with $0 \lt a \lt N$ and $2a \ne N$.

**Proof of 1.** Eliminate $z$. The exponents of $U$ lie in the hexagon $\lvert i\rvert \le N$, $\lvert j\rvert \le N$, $\lvert i - j\rvert \le N$. The part of $U$ with $x$-exponent $N$ is $P - P^{\ast}$. By symmetry, each of the six edges of the hexagon carries the coefficients of $P - P^{\ast}$, up to sign. The corners carry $p_{0} - p_{N} = 0$, so nothing is counted twice. The nonzero coefficients of $P - P^{\ast}$ come in opposite pairs, so $\lVert P - P^{\ast}\rVert \ge 2$.

**Proof of 2.** If $\lVert U\rVert = 12$, then $P - P^{\ast} = D$ with $D = \pm(y^{a} - y^{N-a})$, $0 \lt a \lt N/2$, and $U$ vanishes inside the hexagon. Replacing $P$ by $P^{\ast}$ if needed, take the sign +.

For $0 \lt j \lt N$, the part of $U$ with $x$-exponent $N - j$ is $S_{j} P - S_{j}' P^{\ast}$, where $S_{j}$ is the sum over $i + i' = j$ of $p_{i} p_{N-i'} y^{-i}$, and $S_{j}'$ the same with $y^{-i'}$. On this line only the exponents $-j$ and $N$ are on the edge of the hexagon. So

$S_{j} P - S_{j}' P^{\ast} = c y^{-j} + c' y^{N}$. (1)

Let $j$ be the least positive index with $p_{j}$ or $p_{N-j}$ nonzero. Then $S_{j} = p_{N-j} + p_{j} y^{-j}$ and $S_{j}' = p_{j} + p_{N-j} y^{-j}$. Since $P^{\ast} = P - D$, (1) becomes

$(p_{j} - p_{N-j}) (y^{-j} - 1) P + S_{j}' D = c y^{-j} + c' y^{N}$. (2)

Suppose $j \ne a$. Then $p_{j} = p_{N-j} = p \ne 0$, because $j \le N/2$ and $D$ has no term $y^{j}$. The left side is $p (1 + y^{-j}) D$, which is not zero and has all its exponents strictly between $-j$ and $N$. This contradicts (2).

Hence $j = a$. Put $q = p_{N-a}$, so $p_{a} = q + 1$. Comparing the coefficients of $y^{-a}$ and $y^{N}$ in (2) gives $c = 1$ and $c' = -1$. Multiplying (2) by $y^{a}$ and solving,

$$(1 - y^{a}) P = (1 - y^{a})(1 + y^{a} + y^{N}) - q (1 + y^{a})(y^{a} - y^{N-a}).$$

If $q \ne 0$, then $1 - y^{a}$ divides $y^{a} - y^{N-a}$, so $a$ divides $N - 2a$, and

$$P = 1 + y^{a} + y^{N} - q y^{a} (1 + y^{a})(1 + y^{a} + \ldots + y^{N-3a}).$$

The coefficient of $y^{a}$ is then $1 - q$. It must be $q + 1$, so $q = 0$, a contradiction. Hence $q = 0$ and $P = 1 + y^{a} + y^{N}$. ∎

**Corollary.** If $t(P) = t(Q) = 1$, then $P$ and $Q$ are both of the form $\pm(1 + y^{a} + y^{N})$, so **$n = 9$** and $m \le 6$.

The proposition was also tested on 1.4 million polynomials: no exception.

## 2. What the known pairs show

For the 429 pairs with $m \le 6$ and diameter at most 23, every one has a factorization with $t(P) = t(Q) = 1$. This covers $m = 4$ (11 pairs), 5 (3) and 6 (415).

Large cancellations do occur elsewhere. In the family with seven triples, for $n = 17$, the best factorization has $t = 3$ and 95: the bound gives $m \le 1710$, and the true value is 7. So a proof cannot rest on norms alone. It must use that $A$ and $B$ have coefficients 0 and 1.

## 3. The question that remains

> **Update, 23 December 2026.** A computer search now gives a positive answer: see [note 19](19_six_triples.md). The text below was written before it.

> **Conjecture (rigidity).** If $m(A, B) \le 6$, then $A$ and $B$ have a factorization with $t(P) = t(Q) = 1$.

By the corollary, this would give $m \ge 7$ for $n \ge 10$. The case $m \le 5$ is consistent with [note 17](17_identical_ends.md), which finds 9 points by computer. The case $m = 6$ is open.

Programs: [`three_point_factors`](../computations/three_point_factors/).
