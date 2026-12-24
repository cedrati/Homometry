# When only lengths are known: circle, cube, sphere

*Olivier Cedrati, with Claude (Anthropic). 24 December 2026.*
*Status: sections 1 and 4 are written proofs; section 4 rests on a theorem of Spinoza and West. Sections 2 and 3 are computations. Section 5 is a question. Nothing here has been checked by Lean or by a human.*

On the line, twins with the same distances always differ in at least 4 triples ([main note](01_main_note.md)). There, a difference keeps its direction. This note looks at points in the plane, in space or on a sphere, when we only know **lengths**.

The *k-point shapes* of a set are the shapes of all its subsets with k points, up to isometry (reflections included), counted with multiplicity. For k = 2 these are the distances, for k = 3 the triangles.

## 1. One differing triangle is impossible

**Statement.** If two sets have the same distances, they cannot differ in exactly one triangle.

**Proof.** In a set of n points, each pair lies in n − 2 triangles. So the multiset of all sides of all triangles is the same for both sets. If all triangles but one match, the two triangles left have the same three sides, so they are the same triangle. ∎

Two is possible, already for 4 points in the plane ([note 08](08_dimensions_and_scale.md)). So is zero, as we now see.

## 2. On a circle: the same triangles, and still different

<img src="../../assets/clock.svg" alt="Two clocks with 18 positions. Eight points are common. The ninth point is at position 13 on the left and 10 on the right. In both cases its distances to the others are 1 to 8." width="720">

Take a clock with 18 positions, and

- A = {2, 5, 7, 8, 11, **13**, 14, 16, 17},
- B = {2, 5, 7, 8, **10**, 11, 14, 16, 17}.

One point moves. Before and after, it sees the eight others at distances 1, 2, …, 8 steps, once each. The two sets have **the same distances and the same triangles**, and no isometry sends one to the other.

**Computation.** We searched all subsets of all clocks with 6 to 30 equally spaced positions:

- pairs with the same triangles exist only for 18, 20, 21, 24, 26, 27, 28 and 30 positions;
- they have at least 9 points, and 9 is reached for 18, 24 and 30 positions;
- **the 4-point shapes always tell the two sets apart.**

## 3. In a cube

| Points of the grid | Sets searched | Pairs with the same triangles | Pairs with the same 4-point shapes |
| --- | --- | --- | --- |
| 2 × 2 × 2 | all | none | none |
| 3 × 3 × 3 | all | 6,171, from 6 points up | **none** |
| 4 × 4 × 4 | all sets with at most 8 points | 2,654, from 6 points up | **none** |

A smallest example in the 3 × 3 × 3 grid: the points 011, 021, 102, 120, 201, and a sixth point that is either 110 or 112. It moves from the centre of a face to the centre of the opposite face.

## 4. In high dimension, no number of points is enough

**Theorem.** For every k ≥ 3 there are two sets of 2k vertices of the hypercube of dimension 2k + 1 that have the same k-point shapes and are not congruent. All these points lie on one sphere.

**Proof.** Let P_m be the path and C_m the cycle with m vertices. Spinoza and West proved that the graphs P_(2k) and C_(k+1) + P_(k−1) have the same induced subgraphs with k vertices, counted with multiplicity ([arXiv:1609.00284](https://arxiv.org/abs/1609.00284)).

Both graphs have 2k − 1 edges, and all degrees are 2 except for two vertices of degree 1. Send each vertex to the 0–1 vector with one coordinate per edge, equal to 1 on the edges that contain it. Add one private coordinate, equal to 1, for each of the two vertices of degree 1. The dimension is 2k + 1, and every vector has exactly two 1s. Two vectors share a 1 exactly when the vertices are adjacent. So their squared distance is 2 for neighbours and 4 for the others.

The shape of a subset is then the induced subgraph, and nothing more. So the k-point shapes agree. A congruence would be an isomorphism of graphs, but one graph is connected and the other is not. The vertices of a hypercube all lie on one sphere. ∎

For k = 4, this gives two sets of 8 points in dimension 9 with the same distances, triangles and 4-point shapes. The construction was checked by computer for k = 3, 4 and 5.

## 5. The question that remains

| Where | Points to look at together |
| --- | --- |
| On a line, with the directions | 3 are enough (known) |
| On a circle or in a cube, lengths only | 3 are not enough; 4 were enough in every case we tried |
| In any dimension, lengths only | no fixed number is enough |

> **Question.** In our space of dimension 3, are the 4-point shapes always enough?

We have no proof, and only small cases support it. A counterexample could be large.

## 6. What is known

We made a short search only. We do not claim that these examples are new.

- Boutin and Kemper: most point sets are determined by their distances ([math/0304192](https://arxiv.org/abs/math/0304192)).
- Jiao, Stillinger and Torquato study sets of points with the same pair distances ([0908.1366](https://arxiv.org/abs/0908.1366)).
- Pozdnyakov and Ceriotti give different clouds of atoms that common machine-learning descriptions cannot separate ([2201.07136](https://arxiv.org/abs/2201.07136)). Their descriptions are not the k-point shapes used here.

Programs and outputs: [`lengths_only`](../computations/lengths_only/README.md).
