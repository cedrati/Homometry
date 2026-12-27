# Deep twins: what light cannot see, and why three states are needed

*Olivier Cedrati, with Claude (Anthropic). 26 December 2026.*
*Status: Theorem 1 (for the transmission), the principle of Theorem 3 and Theorem 5 are checked by Lean. The step from faces to layers, the equality of the reflections and Theorem 4 are written proofs. The completeness of the general rule for stacks is a **conjecture**, true up to 29 layers. The table for loops is a computation. Theorem 6 and the other ingredients are classical (section 6). No human has reviewed this note.*
*Correction: a first conjecture, published here on 26 December 2026, was wrong. Section 3 gives the counterexamples. Two more corrections the same day: the general rule was already known for knots, in another form (section 6), and we wrongly said that a pair of loops with 24 letters resisted both mechanisms.*

<p align="center">
  <img src="../../assets/deep_twins.svg" alt="Top: the same block of layers repeated at distances 1, 4, 2 and at distances 2, 4, 1. Bottom: two states joined by a trip there and back, and three states in a loop." width="820">
</p>

## 1. The question

Homometric sets have the same distances, so X-rays cannot tell them apart. But X-rays only bounce once. Visible light in a stack of layers bounces many times. Can it tell the twins apart?

Read a set of whole numbers as a stack of thin layers: one material at the positions of the set, and another one, the *host*, everywhere else, before and after too.

**Usually, yes.** For example, $\lbrace0,1,2,6,8,11\rbrace$ and $\lbrace0,1,6,7,9,11\rbrace$ reflect different colours, in a simulation, when the two materials are different enough.

**Sometimes, never.** We call these pairs *deep twins*.

## 2. The theorem

> **Theorem 1.** Take any block of layers. Repeat it in the host, at any distances $g_1, g_2, \ldots, g_k$. Then repeat it at the opposite distances $g_k, \ldots, g_2, g_1$, **without turning the blocks over**. The two stacks transmit exactly the same light, at every colour and every angle.

If the block is its own mirror image, the second stack is the first one turned over, and nothing is surprising. If the list of distances reads the same in both directions, the two stacks are equal. Otherwise they are usually different objects.

*Proof.* Use the two waves that travel in the host, forward and backward. A stretch of host multiplies each of them by a number: its matrix $Z$ is diagonal. The block has some matrix $X$ with entries $p, q, r, s$. Let $D$ be the diagonal matrix with entries $r, q$. Then $DX$ is symmetric, so $DX = X^{T}D$, and also $DZ = Z^{T}D$. Move $D$ through a whole product, one factor at a time:

$$D\cdot(X Z_1 X Z_2 \cdots X) = (X \cdots Z_2 X Z_1 X)^{T}\cdot D.$$

The first diagonal entries of the two sides give $r\cdot M_{11} = r\cdot N_{11}$, where $M$ and $N$ are the matrices of the two stacks. The transmitted wave is $1/M_{11}$, so it is the same. If $r = 0$, all matrices are triangular, and $M_{11}$ is a product of numbers whose order does not matter. $\square$

This is `DeepTwins.same_transmission` in Lean, for any field, any block and any host stretches.

**The reflections.** Without absorption, what is not transmitted is reflected, so the reflected intensities are equal too. With absorption, the transmitted light is still the same, but the reflected light can be very different. A little absorption betrays the twins, only by reflection.

**Example.** With the block $X$ = `1101`, the stacks $X\thinspace X\thinspace0\thinspace X$ and $X\thinspace0\thinspace X\thinspace X$ are `1101110101101` and `1101011011101`: 13 layers. It is the smallest pair found.

## 3. When the layers take the same time to cross

Now suppose that every layer takes the same time to cross. More pairs become invisible, for example the twins of [Cedra](https://github.com/cedrati/cedra). They appear if we look at the **faces** between materials instead of the layers.

Let $E$ be the matrix of a face, combined with a change of sign of the backward wave. It satisfies $E^2 = 1$ (`DeepTwins.face_sq`), and a layer of the second material is $E Z E$, with the same $Z$ as the host. So a stack is only a sequence of faces at some distances, and Theorem 1 applies with a new kind of block.

> **Theorem 2 (the rule of faces).** Repeat a cluster of faces at distances $g_1, \ldots, g_k$, then at the opposite distances. Distance 0 is allowed: the two faces that meet cancel. The two stacks reflect and transmit the same light.

*Proof.* Theorem 1, with the cluster as the block. At distance 0, two matrices $E$ meet, and $E\cdot E = 1$. $\square$

After an odd number of faces the two materials are exchanged, so a copy of the cluster can appear in negative. This is what hides the pattern.

**The twins of Cedra**, with 16 layers, are made of 4 copies of one cluster of 3 faces, with inner distances 2 and 1. The distances between the copies are $4, 0, 0$ for one twin, and $0, 0, 4$ for the other.

**This rule is not complete.** The first version of this note, published on 26 December 2026, conjectured that it was. It was true for all homometric pairs up to 24 layers. A larger search the same day found pairs that it misses, for two reasons.

- *Several levels.* A block can itself be made of blocks, and each level can be reversed alone. The first rule must then be used several times. An example has 40 layers.
- *Two different blocks.* The smallest pair found that starts and ends in the host has **26 layers**. Its distances between faces are $1,2,3,2,2,3,3,1,4,3,2$ and $1,3,2,2,3,2,3,3,4,1,2$. No repetition of the first rule explains it.

### The general rule

Call *imbalance* of a piece the ratio $X_{12}/X_{21}$ of its matrix. It depends on the colour.

> **Theorem 3 (the general rule).** Cut a stack into pieces that all have the same imbalance at every colour, with any distances between them, 0 included. Put the pieces and the distances in the opposite order, without turning the pieces over. The light is the same.

*Proof.* The proof of Theorem 1 only uses $DX = X^{T}D$ for each piece, with the same $D$. $\square$ (`Arrow.same_weights` in Lean, for any number of states.)

Copies of one block have the same imbalance, so this contains the rule of faces. The new pairs use a surprise: the pieces with distances $(1,2,3,1)$ and $(2,1,4,3,2)$ have the same imbalance, although neither is made from the other. At distance 0 they give the smallest new pair, with 19 layers. It starts in the host and ends in the other material.

> **Conjecture.** With two materials and layers of equal crossing time, repeated use of the general rule gives all the pairs that light cannot tell apart, up to a mirror image.

**Evidence.** This time we did not start from homometric pairs. We compared **all** the stacks with at most 29 layers, whatever the material at the end: about 268 million.

| | Number | not explained by the first rule | not explained by the general rule |
|---|---|---|---|
| families of stacks with the same light | 10,801 | 25 | 0 |

Up to 29 layers, one use is always enough, and each family has exactly two members up to a mirror image. **One use is not always enough:** the example with 40 layers belongs to a family of four, and two of its pairs need two uses. "Same light" is tested with whole numbers modulo $2^{61} - 1$, at five random settings.

We do not know how to prove the conjecture. It is close to a known open subject: which words in two matrices always have the same trace? Anderson (2003) gave a conjectural answer.

### The same question on a loop

Close a word in two general matrices $A, B$ of determinant 1 into a loop, and compare traces. This is the setting of Horowitz and Anderson. The number of these loops was already computed up to 28 letters at George Mason University; our counts agree at 14 and 19 letters. The general rule applies: cut the loop into pieces that share one symmetric form, and reverse their order. But here it is **not** complete, even up to a mirror image.

| Length of the loop | pairs with the same trace, beyond the mirror image | not explained by one use of the rule |
|---|---|---|
| 12 to 17 | 63 | 0 |
| 18 to 27 | 10,920 | 1,164 |

Some of the missing pairs come from a second mechanism, the **exchange**. The trace of a word in $U, V$ depends only on the traces of $U$, $V$ and $UV$ (Fricke). So if $U$ and $V$ have the same trace $t$, exchanging them everywhere keeps the trace. One matrix does the whole exchange: with $S = U + V - t$, one has $US = SV$ and $VS = SU$ (`Loops.exchange` in Lean, for every word). Example with 18 letters: $U$ = `aababb`, $V$ = `baabba`, and the loops $UUV$ and $VVU$. We did not sort all the missing pairs. We tested 30 of them, up to 24 letters: all are explained by one cut of the loop, whose pieces are put in the opposite order and replaced by partners with the same trace. (*Correction, 26 December 2026:* we first wrote that one pair with 24 letters resisted. We had copied it wrongly.)

**A link with one qubit.** In November 2026 Arnous gave two words of 14 letters, `abbabaabbababa` and `bababaabbabaab`, that one qubit cannot separate with certainty. This refutes a conjecture of Belovs, Montoya and Yakaryılmaz. Our search finds the same four pairs of 14 letters as he announces, with the same minimum of the trace, 47/64. In all four, the two words have the same trace. In two of them, including the pair above, the two words are the same loop, read from two starting points. In the two others, the loops are deep twins, as for `ababbababaabba` and `baabbababaabab`. **But this is not a general cause.** Leaving aside pairs that share a first or a last letter, we found no such pair with 15, 16 or 17 letters, and eight with 18 letters, such as `aababaabbaaababbaa` and `baaabaabbaaababaab`, whose traces are different. This is a numerical search, not a proof.

### Most stacks have no twin

> **Theorem 4.** Take a stack of two materials in a host made of the first one, without absorption, with fixed indices. Suppose that no whole-number relation links the optical thicknesses $a_1, \ldots, a_n$ of its layers, the layers of the host between them included. Then the intensity transmitted at all colours determines the stack, up to a mirror image.

*Proof.* Let $\rho$ be the reflection of one face, $0 < \rho^2 < 1$. Adding all the paths of light, one gets

$$M_{11} = \kappa\cdot e^{-ikN}\cdot G(k), \qquad G(k) = \sum_{A} \kappa_A\cdot e^{2ik\sigma_A}, \qquad \kappa_A = (-1)^{\lvert A\rvert}\rho^{2m},$$

where $k$ is the frequency, $N$ the total thickness, $A$ runs over the sets of layers, $\sigma_A$ is the total thickness of $A$, and $m$ is the number of runs of consecutive layers in $A$.

1. *From the intensity to* $G$. The transmitted intensity gives $\lvert G\rvert$ for real $k$. By causality, the transmitted wave is bounded for $k$ in the upper half-plane, and there $G$ has no zero and tends to 1. So $\log\lvert G\rvert$ is the Poisson integral of its values on the real line, and $G$ is determined.
2. *The thicknesses.* Without relations, all the $\sigma_A$ are different, so $G$ gives the list of pairs $(\sigma_A, \kappa_A)$. The $a_i$ are the $\sigma_A$ that are not a sum of two others.
3. *The order.* For two layers, $\kappa_A$ is $\rho^2$ if they touch, and $\rho^4$ otherwise. So we know which layers touch, and this gives the order, up to a mirror image. $\square$

So deep twins are exceptions: they need thicknesses that repeat or add up.

## 4. The law behind it: two states, three states

The proof of Theorem 1 says nothing about light. It works for anything with two states: here, the two directions of a wave.

> **Theorem 5.** Consider a system with states $1, \ldots, n$. A block of evolution $X$ alternates with waits that act on each state separately. Suppose that $X$ is *balanced*: there are nonzero weights with $d_i X_{ij} = X_{ji} d_j$. Then a history, and the history with its waits in the opposite order, give each state the same amplitude to come back to itself.

*Proof.* The same: move the diagonal matrix of the weights through the product (`Arrow.no_arrow`). $\square$

**With two states, a block is always balanced** when both exchanges are possible: take $d = (X_{21}, X_{12})$ (`Arrow.two_states`).

**With three states, it can fail.** Being balanced means that around every loop, the product is the same in both directions. The first loop that can break this rule needs three states: $1 \to 2 \to 3 \to 1$ is not $1 \to 3 \to 2 \to 1$. `Arrow.three_states` gives an example with whole numbers, where the two orders give 6 and 1.

| System | two states | three states |
|---|---|---|
| a wave in layers | forward, backward | |
| a quantum system | a qubit does not see the order | a system with three levels can |
| a random process | always reversible | can have an arrow of time |
| motion in relativity, in a plane | the same manoeuvre, with the turns between in the opposite order, gives the same final speed | |

The last line uses the fact that changes of speed in a plane can be written with matrices with two rows. The final direction can be different.

## 5. Pairs and triples are loops with two and three steps

In this repository, pairs of points do not tell twins apart, and triples do. In section 4, two states do not see an order, and three can. **This is the same fact.**

For a finite set $S$ of whole numbers, let $F(\theta) = \sum_{s \in S} e^{2i\pi s\theta}$. This is the wave scattered by $S$. Choose angles $\theta_1, \ldots, \theta_n$ and put

$$M_{ij} = F(\theta_i - \theta_j).$$

In a crystal made with $S$, this matrix couples $n$ beams: $M_{ij}$ sends light from beam $j$ to beam $i$. Its *loops* are the products around a cycle, the quantities of Kolmogorov's criterion.

> **Theorem 6.**
> 1. Two sets have the same distances if and only if all their loops with **two** steps are equal.
> 2. Two sets have the same oriented triples if and only if all their loops with **three** steps are equal.
> 3. Flipping the set changes each loop into its complex conjugate. So loops with two steps never see a flip, and loops with three steps see it in their imaginary part.

*Proof.* A loop with two steps is $F(a)F(-a) = \lvert F(a)\rvert^2$, the sum of $e^{2i\pi a(s-t)}$ over the pairs: it is known for all $a$ when the distances are known, and conversely. A loop with three steps is $F(a)F(b)F(-a-b)$, the sum of $e^{2i\pi(a(s-u) + b(t-u))}$ over the triples $s, t, u$: this counts the patterns $(s-u, t-u)$. For the flipped set, $F$ becomes its conjugate. $\square$

The triples of this repository forget the orientation. They are the real part of the loops with three steps. The imaginary part is the arrow.

**Why three is enough on a line.** A loop with four steps splits into two triangles:

$$M_{12}M_{23}M_{34}M_{41}\cdot M_{13}M_{31} = (M_{12}M_{23}M_{31})(M_{13}M_{34}M_{41}).$$

So triangles and pairs give all the loops, unless a coefficient is zero (`Arrow.square`). On a line, the zeros of $F$ are isolated, and triples are enough: this is a known theorem.

**Why three is not enough on a clock.** On a clock with $n$ positions, only the angles $j/n$ exist, and $F$ can be zero at many of them. The first clock where oriented triples fail has 12 positions. The set $\lbrace0,1,2,4,5,9\rbrace$ and its flip $\lbrace0,1,2,5,9,10\rbrace$ are not equal up to a rotation, but they have the same oriented triples. Their $F$ is zero at all even $j$ except 0. So a triangle with nonzero products would need three odd numbers whose sum is a multiple of 12, which is impossible. The triangles are blind to the arrow, and longer loops are needed ([note 26](26_twelve_points.md)).

**It can be measured.** With two beams, a crystal gives the same intensities for two twins. With three beams, the intensities differ, and this is a known way to measure the missing phases of X-rays.

**The same count in particle physics.** With $n$ states there are $(n-1)(n-2)/2$ independent loops that can carry an orientation: 0, 1, 3, 6... This is also the number of phases that allow a difference between matter and antimatter with $n$ families of quarks, in the theory of Kobayashi and Maskawa (1973): none with two families, one with three. The reason is similar, phases that no change of convention can remove. It is not the same theorem, and it does not explain why time goes forward in everyday life.

## 6. What was known

- **The general rule was already known for knots.** Ruth Lawrence and Ori Rosenstein, [*Jones rational coincidences*](https://arxiv.org/abs/2105.13897) (2021), read in part, study the rational knots with the same Jones polynomial. Their Theorem 7.10 puts pieces in the opposite order when they satisfy a condition of the same kind as our equal imbalance. We found their work only after publishing this note. The dictionary between knots and stacks is ours, and no human has checked it. They also **conjecture** that this move and a second one give all the coincidences, and they checked it for 80,317 knots. Their distances can be negative, ours cannot. In our tests with negative distances the second move is needed; with positive ones, we never needed it. *Added on 27 December 2026:* this conjecture is false. The knots 943/173 and 943/196 have the same Jones polynomial, and neither move joins them ([proof](https://github.com/cedrati/jones-rational-coincidences), not yet reviewed by a human).

- **Kolmogorov's criterion** says that a random process is reversible when the products around all loops agree in both directions. So two states are always reversible ([arXiv:1806.10154](https://arxiv.org/abs/1806.10154), read in part). The condition of Theorem 5 is the same one.
- **For a two-level quantum system**, the final populations do not change when the pulse is reversed in time ([arXiv:1106.3501](https://arxiv.org/abs/1106.3501), read in part). With three levels in a closed loop, a symmetry of this kind can fail ([arXiv:2603.16512](https://arxiv.org/abs/2603.16512), read in part).
- **Reflectivity does not determine a stack**: this is the phase problem of reflectometry ([arXiv:2010.07634](https://arxiv.org/abs/2010.07634), read in part).
- **Products of two matrices** whose trace does not change in the opposite order go back to Fricke and Horowitz ([exposition by Goldman](https://arxiv.org/abs/math/0402103), read in part).
- **Theorem 6 is classical**: the products $F(a)F(b)F(-a-b)$ are the *triplet invariants* of crystallography, or the bispectrum. They can be measured with three beams ([arXiv:cond-mat/0409487](https://arxiv.org/abs/cond-mat/0409487), read in part). The role of the zeros is known too ([Jaming and Kolountzakis](https://arxiv.org/abs/math/0207051), abstract only).
- **The count for quarks**: Rosner, [*Present and future aspects of CP violation*](https://arxiv.org/abs/hep-ph/9506364) (1995), read in part.
- **Words with the same trace**: Anderson, *Variations on a theme of Horowitz* (2003), known through [this paper](https://arxiv.org/abs/1312.1261), read in part. A theorem of the same shape, "reverse some of the factors", is known for ribbon Schur functions: [Billera, Thomas and van Willigenburg](https://arxiv.org/abs/math/0405434) (2006), abstract only.
- **One qubit and words**: Belovs, Montoya and Yakaryılmaz made the conjecture ([arXiv:1602.07967](https://arxiv.org/abs/1602.07967)), and Arnous gave the counterexample ([Zenodo](https://zenodo.org/records/24601703), 27 November 2026, not peer reviewed). Read in part.
- **Loops with the same trace**: counts up to 28 letters and a proved family, in a [student project at George Mason University](https://megl.science.gmu.edu/wp-content/uploads/2021/03/Special-Words-Final-Presentation-Widescreen.pdf) (2021), read in part. The exchange uses only classical identities.
- **Not found:** the use of this rule for light in layers, Theorem 4, and the link with homometric sets. Our search was short. The proof is easy, so a specialist may know it.

## 7. Reproduce

[`deep_twins.py`](../computations/deep_twins/README.md) tests Theorem 1, the first rule and the comparison of two and three states. It also checks Theorem 6 on the pair of 9 points of [`demo.py`](../../demo.py) and finds the clock with 12 positions. In the same folder, `all_stacks.c` lists all the stacks with the same light, and `general_rule.py` tests the general rule and shows the counterexamples. `closed_words.c` makes the table for loops. `one_qubit.c` searches for the words that one qubit cannot separate. The Lean files are [`Profonds`](../../Lean/Homometry/Light/Profonds.lean), [`Fleche`](../../Lean/Homometry/Light/Fleche.lean) and [`Exchange`](../../Lean/Homometry/Loops/Exchange.lean).
