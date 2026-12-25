# When only lengths are known: circle, cube, sphere

*Olivier Cedrati, with Claude (Anthropic). 24 December 2026.*
*Status: sections 1, 4 and 5 are written proofs; sections 4 and 5 rest on a theorem of Spinoza and West. Sections 2, 3 and 6 are searches by computer. The clock, the cube example and the two networks of 8 cities are checked in Lean ([`Longueurs`](../lean/README.md)); the searches are not. Section 7 was a question; published examples answer it. No human has reviewed this note.*

On the line, twins with the same distances always differ in at least 4 triples ([main note](01_main_note.md)). There, a difference keeps its direction. This note looks at points in the plane, in space or on a sphere, when we only know **lengths**.

The *$k$-point shapes* of a set are the shapes of all its subsets with $k$ points, up to isometry (reflections included), counted with multiplicity. For $k = 2$ these are the distances, for $k = 3$ the triangles.

## 1. One differing triangle is impossible

**Statement.** If two sets have the same distances, they cannot differ in exactly one triangle.

**Proof.** In a set of $n$ points, each pair lies in $n - 2$ triangles. So the multiset of all sides of all triangles is the same for both sets. If all triangles but one match, the two triangles left have the same three sides, so they are the same triangle. ∎

Two is possible, already for 4 points in the plane ([note 08](08_dimensions_and_scale.md)). So is zero, as we now see.

## 2. On a circle: the same triangles, and still different

<img src="../../assets/clock.svg" alt="Two clocks with 18 positions. Eight points are common. The ninth point is at position 13 on the left and 10 on the right. In both cases its distances to the others are 1 to 8." width="720">

Take a clock with 18 positions, and

- $A = \lbrace2, 5, 7, 8, 11, ^{\ast \ast}13^{\ast \ast}, 14, 16, 17\rbrace$,
- $B = \lbrace2, 5, 7, 8, ^{\ast \ast}10^{\ast \ast}, 11, 14, 16, 17\rbrace$.

One point moves. Before and after, it sees the eight others at distances 1, 2, …, 8 steps, once each. The two sets have **the same distances and the same triangles**, and no isometry sends one to the other: their 4-point shapes differ. This example is checked in Lean (`Longueurs.horloge`).

**Computation.** We searched all subsets of all clocks with 6 to 30 equally spaced positions:

- pairs with the same triangles exist only for 18, 20, 21, 24, 26, 27, 28 and 30 positions;
- they have at least 9 points, and 9 is reached for 18, 24 and 30 positions;
- **up to 30 positions, the 4-point shapes always tell the two sets apart.** With 36 positions they can fail (section 7).

Such pairs were already known: Mandereau and co-authors gave another pair of 9 points on 18 positions in [2011](https://core.ac.uk/download/47721109.pdf), and their table up to 37 positions contains the same list of sizes.

## 3. In a cube

| Points of the grid | Sets searched | Pairs with the same triangles | Pairs with the same 4-point shapes |
| --- | --- | --- | --- |
| $2 \times 2 \times 2$ | all | none | none |
| $3 \times 3 \times 3$ | all | 6,171, from 6 points up | **none** |
| $4 \times 4 \times 4$ | all sets with at most 8 points | 2,654, from 6 points up | **none** |

A smallest example in the $3 \times 3 \times 3$ grid: the points 011, 021, 102, 120, 201, and a sixth point that is either 110 or 112. It moves from the centre of a face to the centre of the opposite face (Lean: `Longueurs.cube`).

## 4. No number of points is enough for all dimensions

**Theorem.** For every $k \ge 3$ there are two sets of $2k$ vertices of the hypercube of dimension $2k + 1$ that have the same $k$-point shapes and are not congruent. All these points lie on one sphere.

**Proof.** Let $P_{m}$ be the path and $C_{m}$ the cycle with $m$ vertices. Spinoza and West proved that the graphs $P_{2k}$ and $C_{k+1} + P_{k-1}$ have the same induced subgraphs with $k$ vertices, counted with multiplicity ([arXiv:1609.00284](https://arxiv.org/abs/1609.00284)).

Both graphs have $2k - 1$ edges, and all degrees are 2 except for two vertices of degree 1. Send each vertex to the 0–1 vector with one coordinate per edge, equal to 1 on the edges that contain it. Add one private coordinate, equal to 1, for each of the two vertices of degree 1. The dimension is $2k + 1$, and every vector has exactly two $1s$. Two vectors share a 1 exactly when the vertices are adjacent. So their squared distance is 2 for neighbours and 4 for the others.

The shape of a subset is then the induced subgraph, and nothing more. So the $k$-point shapes agree. A congruence would be an isomorphism of graphs, but one graph is connected and the other is not. The vertices of a hypercube all lie on one sphere. ∎

For $k = 4$, this gives two sets of 8 points in dimension 9 with the same distances, triangles and 4-point shapes. The construction was checked by computer for $k = 3$, 4 and 5.

## 5. Costs and travel times

The theorem of section 4 does not need a space, only a table of costs. Take $2k$ cities. A direct road costs 1, any other trip costs 2. Network $A$ is a chain of $2k$ cities. Network $B$ is a loop of $k + 1$ cities and a chain of $k - 1$.

**Statement.** The two networks have the same costs in every count of groups of at most $k$ cities. Yet visiting all the cities costs $2k - 1$ in $A$, and $2k$ in $B$.

**Proof.** The first part is the theorem of Spinoza and West. In $A$, follow the chain. In $B$, a trip through all the cities has $2k - 1$ steps, and at least one is not a direct road, because $B$ is in two pieces. So it costs at least $2k$. One such step is enough. ∎

So perfect local statistics do not give the best global cost. For 8 cities $(k = 4)$, groups of 2, 3 and 4 cities agree, and the costs are 7 and 8. This case is checked in Lean (`Longueurs.reseaux`, `Longueurs.visite`).

## 6. Space-time

In relativity, the squared interval between two events is $t^{2} - x^{2}$ (one dimension of space, speed of light 1), with a minus sign. We took the same square grids of points, and measured them in both ways.

| Pairs with the same triangles | Plane, $t^{2} + x^{2}$ | Space-time, $t^{2} - x^{2}$ |
| --- | --- | --- |
| $4 \times 4$ grid, at most 14 points | 2 | **0** |
| $5 \times 5$ grid, at most 12 points | 18 | **0** |

In the plane, the smallest pairs have 8 points. In space-time, we found none.

> **Hypothesis.** The minus sign keeps a trace of the direction, so shapes in space-time are easier to recognize than shapes in space.

This rests on two small grids. A square grid also has more symmetries for $t^{2} + x^{2}$ than for $t^{2} - x^{2}$, which may explain part of the difference.

## 7. How many points are enough?

| Where | Points to look at together |
| --- | --- |
| On a line, with the directions | 3 are enough (known) |
| On a circle, lengths only | 12 are always enough ([note 26](26_twelve_points.md)); 4 are not, and even 7 are not (published, see below) |
| In the plane, lengths only | 36 are always enough (known, [note 26](26_twelve_points.md)) |
| In a small cube, lengths only | 3 are not enough; 4 were enough in every case we tried |
| In space-time, small grids | 3 were enough in every case we tried |
| In all dimensions at once, or in a network of costs | no fixed number is enough |

> **Correction, 25 December 2026.** This note asked if the 4-point shapes are always enough in our space of dimension 3. **The answer is no, already in the plane.** The examples were published before or independently of this note, and we had missed them.

- On a clock with 36 positions, $\lbrace0, 1, 2, 3, 4, 5, 7, 10, 12, 15, 19, 20, 22, 23, 24, 25, 27, 28\rbrace$ and $\lbrace0, 1, 2, 3, 4, 5, 6, 9, 14, 17, 18, 19, 21, 22, 24, 26, 27, 29\rbrace$ have the same 4-point shapes and are not congruent ([Mandereau, Ghisi, Amiot, Andreatta and Agon, 2011](https://core.ac.uk/download/47721109.pdf)). Our search stopped at 30 positions.
- Domina and Ceriotti ([2026](https://arxiv.org/abs/2607.26984)) build larger pairs. One has 54 points on 154 positions and the same shapes up to 5 points. Their largest one, on 20,790 positions, agrees up to 7 points and differs at 8.

We checked again the pair on 36 positions, and a pair of 54 points on 154 positions made with the construction of 2026 ([program](../computations/lengths_only/rings.py), [output](../computations/lengths_only/rings_output.txt)). We did not check the larger ones, but [note 26](26_twelve_points.md) gives a pair on 15,120 positions, checked in Lean, that also agrees up to 7 points.

> **Question.** In our space of dimension 3, is some fixed number of points always enough? Pebody, Radcliffe and Scott conjecture it (2003). On a circle and in the plane, the answer is yes ([note 26](26_twelve_points.md)).

## 8. What is known

We made a short search only. We do not claim that these examples are new.

- Mandereau, Ghisi, Amiot, Andreatta and Agon, *Discrete phase retrieval in musical structures* ([2011](https://core.ac.uk/download/47721109.pdf)): different sets on a clock with the same 3-point or 4-point shapes. Read in part.
- Domina and Ceriotti, *Using large language models to probe the limits of atom-centered structural descriptors* ([2607.26984](https://arxiv.org/abs/2607.26984)): pairs that agree up to 7 points. Read in part.
- Boutin and Kemper: most point sets are determined by their distances ([math/0304192](https://arxiv.org/abs/math/0304192)).
- Jiao, Stillinger and Torquato study sets of points with the same pair distances ([0908.1366](https://arxiv.org/abs/0908.1366)).
- Pozdnyakov and Ceriotti give different clouds of atoms that common machine-learning descriptions cannot separate ([2201.07136](https://arxiv.org/abs/2201.07136)). Their descriptions are not the $k$-point shapes used here.

Programs and outputs: [`lengths_only`](../computations/lengths_only/README.md).
