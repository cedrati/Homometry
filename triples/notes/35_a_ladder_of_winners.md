# A ladder of winners, and why some twins need a copy

*Olivier Cedrati and Claude (Anthropic). 27 December 2026.*
*Status: section 1 has a written proof, not checked by Lean. In section 2, Lean checks the test, the converse in Proposition 2 for sums of powers (both with $\le$), and the example ([`Copies`](../../Lean/Homometry/Winner/Copies.lean)). The direct part of Proposition 2 is a published theorem. The rest has a written proof only. The counts are [computed](../computations/ladder/README.md). All the tools are known; what we add is their use for twins.*

Two sets are twins when they have the same distances, repetitions included, but not the same shape. Here the points are integers. For a group of three points, $p$ is the product of the three distances. We cancel the values of $p$ that the two sets share. Two lists remain, $a_{1}, \dots, a_{m}$ and $b_{1}, \dots, b_{m}$. They have no common value, they have the same length, and they have the same product ([note 32](32_three_body_energy.md)). We suppose that they are not empty.

Which twin has the larger sum? It depends on what we sum. This note compares four ways to sum.

## 1. The ladder

Let $c(p)$ be the number of times $p$ is in the first list, minus the number of times it is in the second. Four functions compare the twins:

| Name | Formula | Variable |
| --- | --- | --- |
| Powers | $P(s) = \sum c(p)\thinspace p^{s}$ | every real $s$ |
| Exponential | $E(t) = \sum c(p)\thinspace e^{-tp}$ | $t \gt 0$ |
| Bell | $B(t) = \sum c(p)\thinspace e^{-(tp)^{2}}$ | $t \gt 0$ |
| Counting | $N(x) = \sum_{p \le x} c(p)$ | $x \gt 0$ |

At $s = 0$, both $P$ and its derivative are 0: the lists have the same length and the same product. So $P$ has at least a double zero there. Let $z$ be the number of other real zeros of $P$ below 1, and $z'$ the number below 2, counted with multiplicity. (If $P$ has a zero of order $m$ at 0, it counts for $m - 2$ in $z$ and in $z'$.)

> **Proposition 1.** The numbers of changes of sign satisfy
>
> $$1 + z \thinspace\le\thinspace \mathrm{ch}(E) \thinspace\le\thinspace \mathrm{ch}(B) \thinspace\le\thinspace \mathrm{ch}(N), \qquad 1 + z' \le \mathrm{ch}(B).$$

So the winner changes with the exponential at most as often as with the bell, and with the bell at most as often as with simple counting. The powers come before the exponential only for $s \lt 1$, and before the bell only for $s \lt 2$. Over all real $s$, they can change more often. For {0, 1, 3, 6, 7, 12, 14, 16} and {0, 1, 5, 7, 11, 13, 14, 16}, $P$ is negative at $-1$, positive at 1, negative at 3 and positive at 5, but $E$ changes sign only twice. Section 2 gives a bound for all $s$. [Note 34](34_no_winner_at_every_width.md) said that $E$ and $B$ change sign at least once. This is the 1 on the left.

*Proof.* We use one classical fact (Schoenberg, Karlin). Take a function $f$ on the line, piecewise continuous, not 0 everywhere, with a finite number of changes of sign, and its integral $F(x) = \int f(y)\thinspace e^{xy}\thinspace dy$, on an open interval where it converges. Then $F$ has at most as many zeros, with multiplicity, as $f$ has changes of sign. A change of variable that is increasing or decreasing, and positive factors in $x$ or in $y$, change nothing. The functions $E$, $B$ and $N$ are not 0 everywhere, because the two lists have no common value.

- *From $E$ to $P$.* For $s \gt -1$ we have $\int_{0}^{\infty} E(t)\thinspace t^{s-1}\thinspace dt = \Gamma(s)\thinspace P(-s)$. The integral converges because $E(0) = 0$. The factor $\Gamma(s)$ is never 0 and has a simple pole at 0. So a zero of $P$ of order $m$ at 0 gives a zero of order $m - 1$, and the zeros of $P$ below 1 give the others.
- *From $B$ to $P$.* In the same way, $\int_{0}^{\infty} B(t)\thinspace t^{s-1}\thinspace dt = \tfrac{1}{2}\Gamma(s/2)\thinspace P(-s)$ for $s \gt -2$, because $B(t)$ is at most of the order of $t^{2}$ near 0.
- *From $B$ to $E$.* We have $e^{-x} = \pi^{-1/2} \int_{0}^{\infty} e^{-u}\thinspace u^{-1/2}\thinspace e^{-x^{2}/(4u)}\thinspace du$. Put $x = tp$ and $u = t^{2}/(4r^{2})$. Then $E(t)$ is an integral of $B(r)$ against $e^{-t^{2}/(4r^{2})}$, with positive factors in $t$ or in $r$.
- *From $N$ to $B$.* We have $B(t) = \int_{0}^{\infty} N(x)\thinspace 2t^{2}x\thinspace e^{-t^{2}x^{2}}\thinspace dx$. ∎

## 2. One winner for every power

Sum $N$ once more, on the scale of logarithms:

$$G(x) = \sum_{p \le x} c(p)\thinspace \ln\frac{x}{p}.$$

$G$ is 0 outside a bounded interval, because the lists have the same length and the same product. Two integrations by parts give $P(s) = s^{2} \int_{0}^{\infty} G(x)\thinspace x^{s-1}\thinspace dx$. So, by the same fact, **the zeros of $P$ other than 0 are at most as many as the changes of sign of $G$.** And $G$ is the integral of $N(u)/u$. It is 0 at both ends, so it changes sign less often than $N$. So the powers, for all $s$, always change winner less often than counting.

**The test.** If $G$ is never positive, the second twin has the larger sum for every power $s \ne 0$. If $G$ is never negative, it is the first. This is the inequality of Karamata. It is an exact test on integers: sort the two lists in decreasing order, multiply step by step, and compare the products at each step. If the first list never gets ahead, $G$ is never positive, and the second one wins. (Lean: `test`, with $\le$.)

**Copies.** The test can fail although the winner never changes. Then take $n$ copies: replace each list by the list of all products of $n$ terms, one from each copy ($m^{n}$ products). The sum of powers becomes $(\sum a_{i}^{s})^{n}$, so the winner for each power stays the same. But the test may now succeed.

> **Proposition 2.** Let $\sum \ln^{2} a_{i} \lt \sum \ln^{2} b_{i}$ and $\sum a_{i}^{s} \lt \sum b_{i}^{s}$ for every real $s \ne 0$. Then the test succeeds for $n$ copies, for every $n$ large enough. Conversely, if the test succeeds for one $n$, all these inequalities hold.

*Proof.* First the converse. If the lists of $n$ copies were equal, then $(\sum a_{i}^{s})^{n} = (\sum b_{i}^{s})^{n}$ for every $s$, and the two first lists would be equal. So they are different, and the inequalities for $n$ copies are strict, because $e^{sx}$ (for $s \ne 0$) and $x^{2}$ are strictly convex. The $n$-th root gives the powers (Lean: `copies`, with $\le$). For the squares, the means of the logarithms are equal, and the variance for $n$ copies is $n$ times the variance for one. The direct part is Theorem 4 of Mu, Pomatto, Strack and Tamuz ([arXiv:1906.02838v1](https://arxiv.org/abs/1906.02838v1)), for a logarithm chosen at random in each list. It asks for the same mean, and for different smallest and largest values. Twins give both: the products are equal, and the lists have no common value. ∎

So, when one twin wins strictly in all these sums, a finite computation with integers can prove it. We have no bound on $n$ in advance. If the test fails for many $n$, this proves nothing.

**Example.** For {0, 2, 3, 5, 9, 10, 15} and {0, 2, 5, 6, 7, 12, 15}, each list has 11 terms. The test fails with one copy and succeeds with two (121 products). So the second twin has the larger sum for every real power other than 0. Lean checks that the distances are the same (`twins`), that one copy fails (`one_copy_fails`) and the final inequality with $\le$ (`example_wins`).

## 3. The link with quantum information

Two people share a pure quantum state. With local operations and messages only, some changes of state are impossible. They can become possible with several copies, or with a catalyst: a state that helps and is given back unchanged. Klimesh ([2007](https://arxiv.org/abs/0709.3680)) and Turgut ([2007](https://arxiv.org/abs/0707.0444)) gave the exact condition for catalysts: strict inequalities between power means for every real exponent, with the entropy at exponent 1 and the geometric mean at exponent 0. Aubrun and Nechita ([2009](https://arxiv.org/abs/0707.0211)) and Jensen ([2019](https://arxiv.org/abs/1808.05157)) studied large numbers of copies.

Our situation has the same form, but it is not the same theorem. For quantum states, the numbers have the same sum, and it is the numbers that are compared. For twins, they have the same product, and it is their logarithms that are compared. The theorem that we need is the one of Mu, Pomatto, Strack and Tamuz, written for games of chance repeated many times.

## 4. Computations

For the 26,209 pairs of twins up to diameter 27 (scaled copies included):

- **The ladder.** No exception to Proposition 1. In 23,745 pairs we found $1 + z = \mathrm{ch}(E)$. These numbers are read on grids, so they can miss changes.
- **The test** succeeds with one copy for 6,590 pairs (exact computation with integers). For them, one twin wins for every power other than 0.
- **Copies.** For 1,915 other pairs, the test fails, but we saw a single winner on 1,000 values of $s$. With at most 5 copies, the test succeeds for 1,515 of them: 891 with 2 copies, 379 with 3, 159 with 4 and 86 with 5. For the other 400, it did not succeed or the lists became too long. This part was computed in high precision, not exactly.
- For the last 17,704 pairs, we saw the winner change with the power.

Groups of 3 were used here. Sections 1 and 2 hold for groups of $k$ points, with the product of all their distances, as in note 34, when the lists left are not empty.

## 5. What is new?

The tools are not new: the fact on changes of sign, the inequality of Karamata, the theorem on copies. We did not find them used for sets with the same distances, but we searched little. Nothing in the two propositions is special to twins, except that twins always give two lists with the same length and the same product. The example shows with small integers that one copy can fail and two can be enough.
