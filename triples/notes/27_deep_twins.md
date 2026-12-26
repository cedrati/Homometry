# Deep twins: what light cannot see, and why three states are needed

*Olivier Cedrati, with Claude (Anthropic). 26 December 2026.*
*Status: Theorem 1 (for the transmission) and Theorem 3 are checked by Lean. The step from faces to layers and the equality of the reflections are short written proofs. The completeness of the rule is a **conjecture**, true for all pairs up to 24 layers. Theorem 4 and the other ingredients are classical (section 6). No human has reviewed this note.*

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

## 3. All the twins, when the layers take the same time to cross

Now suppose that every layer takes the same time to cross. More pairs become invisible, for example the twins of [Cedra](https://github.com/cedrati/cedra). One rule explains them all, if we look at the **faces** between materials instead of the layers.

Let $E$ be the matrix of a face, combined with a change of sign of the backward wave. It satisfies $E^2 = 1$ (`DeepTwins.face_sq`), and a layer of the second material is $E Z E$, with the same $Z$ as the host. So a stack is only a sequence of faces at some distances, and Theorem 1 applies with a new kind of block.

> **Theorem 2 (the rule of faces).** Repeat a cluster of faces at distances $g_1, \ldots, g_k$, then at the opposite distances. Distance 0 is allowed: the two faces that meet cancel. The two stacks reflect and transmit the same light.

*Proof.* Theorem 1, with the cluster as the block. At distance 0, two matrices $E$ meet, and $E\cdot E = 1$. $\square$

After an odd number of faces the two materials are exchanged, so a copy of the cluster can appear in negative. This is what hides the pattern.

**The twins of Cedra**, with 16 layers, are made of 4 copies of one cluster of 3 faces, with inner distances 2 and 1. The distances between the copies are $4, 0, 0$ for one twin, and $0, 0, 4$ for the other.

> **Conjecture.** With two materials and layers of equal crossing time, the rule of faces gives all the pairs that light cannot tell apart, up to a mirror image.

**Evidence.** Two such sets must have the same distances: this is what light sees when the materials are almost the same. So it is enough to test the homometric pairs. We tested all of them up to 24 layers:

| Layers | Pairs with the same distances | Invisible to light | of these, for any thickness | Errors of the rule |
|---|---|---|---|---|
| up to 20 | 682 | 152 | 63 | 0 |
| 21 to 24 | 3,904 | 713 | 277 | 0 |

The rule was fixed on the first line, and the second line was computed after. There was no false alarm and no miss. "Invisible" is decided with floating-point numbers, at five random settings.

## 4. The law behind it: two states, three states

The proof of Theorem 1 says nothing about light. It works for anything with two states: here, the two directions of a wave.

> **Theorem 3.** Consider a system with states $1, \ldots, n$. A block of evolution $X$ alternates with waits that act on each state separately. Suppose that $X$ is *balanced*: there are nonzero weights with $d_i X_{ij} = X_{ji} d_j$. Then a history, and the history with its waits in the opposite order, give each state the same amplitude to come back to itself.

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

> **Theorem 4.**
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

- **Kolmogorov's criterion** says that a random process is reversible when the products around all loops agree in both directions. So two states are always reversible ([arXiv:1806.10154](https://arxiv.org/abs/1806.10154), read in part). The condition of Theorem 3 is the same one.
- **For a two-level quantum system**, the final populations do not change when the pulse is reversed in time ([arXiv:1106.3501](https://arxiv.org/abs/1106.3501), read in part). With three levels in a closed loop, a symmetry of this kind can fail ([arXiv:2603.16512](https://arxiv.org/abs/2603.16512), read in part).
- **Reflectivity does not determine a stack**: this is the phase problem of reflectometry ([arXiv:2010.07634](https://arxiv.org/abs/2010.07634), read in part).
- **Products of two matrices** whose trace does not change in the opposite order go back to Fricke and Horowitz ([exposition by Goldman](https://arxiv.org/abs/math/0402103), read in part).
- **Theorem 4 is classical**: the products $F(a)F(b)F(-a-b)$ are the *triplet invariants* of crystallography, or the bispectrum. They can be measured with three beams ([arXiv:cond-mat/0409487](https://arxiv.org/abs/cond-mat/0409487), read in part). The role of the zeros is known too ([Jaming and Kolountzakis](https://arxiv.org/abs/math/0207051), abstract only).
- **The count for quarks**: Rosner, [*Present and future aspects of CP violation*](https://arxiv.org/abs/hep-ph/9506364) (1995), read in part.
- **Not found:** the rule for blocks at opposite distances, the rule of faces, and their link with homometric sets. Our search was short. The proof is easy, so a specialist may know it.

## 7. Reproduce

[`deep_twins.py`](../computations/deep_twins/README.md) tests the theorem, the rule and the comparison of two and three states. It also checks Theorem 4 on the pair of 9 points of [`demo.py`](../../demo.py) and finds the clock with 12 positions. The Lean files are [`Profonds`](../lean/Profonds.lean) and [`Fleche`](../lean/Fleche.lean).
