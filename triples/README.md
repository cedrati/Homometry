# How many triples tell twins apart?

Two sets are *homometric* when they have the same distances. When they also have different shapes, we call them twins. This folder answers one question: **how many of their triples must differ?**

**At least 4.** And from 10 points up, at least 7, according to two separately written computer searches.

```mermaid
flowchart TD
    A["Two sets of integers,<br/>same distances"] --> B["Compare their triples"]
    B --> C["The difference factors<br/>into a product"]
    B --> D["Parity rule"]
    D --> E["1, 2 or 3 unmatched triples:<br/>impossible"]
    E --> F["0, or at least 4<br/>(reached at 9 points)"]
    F -.-> G["10 points or more:<br/>at least 7<br/>(computer search)"]
```

## Read

| Note | Language | In short |
| --- | --- | --- |
| ⭐ [Main note](notes/01_main_note.md) ([PDF](notes/01_main_note.pdf)) | English | The paper: factorization, the bound 4, the family with 7 as a tiling, the conjecture, the scale lemma |
| [At least four](notes/02_at_least_four.md) | English | The proof step by step, the certificates, and the road to 7 |
| [The family with seven](notes/04_seven_triples_family.md) | English | Twins of every size from 10 up that differ in exactly 7 triples |
| [Dimensions and scale](notes/08_dimensions_and_scale.md) | English | What happens in the plane, on a circle, and an open problem |
| [The scale lemma](notes/16_scale_lemma.md) | English | A short proof, and a step towards 7 |
| [Identical ends](notes/17_identical_ends.md) | English | Why 4 or 5 unmatched triples force 9 points |
| [Six triples](notes/19_six_triples.md) | English | The computer search that gives at least 7 from 10 points up |
| [Three-point factors](notes/18_three_point_factors.md) | English | Why pairs with 4 to 6 unmatched triples are made of two factors with three points |
| [Moving a part](notes/22_moved_part.md) | English | The family as one necklace cut at two places, or one tile that moves; what remains for the uniqueness of 7; the gap between 7 and 10 |
| [Only one twin](notes/23_single_twin.md) | English | Each member of the family with seven has exactly one twin, for every size |
| ⭐ [Long middle](notes/24_long_middle_tiles.md) | English | With a long full middle and ends of any size, only the family has exactly 7 (rests on a computer search) |
| [Why at least 7](notes/29_at_least_seven.md) | English | With a long full middle: the hexagon, the short triples and the long ones that pay for them |
| [Counting by three](notes/30_counting_by_three.md) | English | Why 9? A proof for about half of the pairs with 6 unmatched triples, and a conjecture for the others |
| [The energy of squares](notes/31_energy_of_squares.md) | English | Another way to measure the difference between twins, and why a method of proof stops |
| [Which twin has the lower energy?](notes/32_three_body_energy.md) | English | With the classical force between three atoms, the same twin of the family with seven always has the lower energy, for every size |
| [Who wins? A general rule](notes/33_who_wins.md) | English | For twins built from two sets that lean, the side decides which one has the larger sum, for all powers from 1 up |
| [No winner at every width](notes/34_no_winner_at_every_width.md) | English | With a bell, neither twin wins at every width: a short remark, close to known results |
| [A ladder of winners](notes/35_a_ladder_of_winners.md) | English | Powers, exponential, bell, counting: how often does the winner change? And why some twins need a copy |
| [The price of a twin](notes/25_price_of_a_twin.md) | English | A number read from the distances: below 1.7548…, a set has no twin |
| [Lengths only](notes/21_lengths_only.md) | English | On a circle, in a cube, on a sphere, in a network, in space-time: how many points must we look at together? |
| [Twelve points](notes/26_twelve_points.md) | English | On a clock of any size, groups of at most 12 points are always enough, and 7 are not. Checked in Lean; the first part assumes a theorem of Pebody (2004) |
| ⭐ [Deep twins](notes/27_deep_twins.md) | English | Pairs that light cannot tell apart even with all its bounces, the rule that finds them, and why three states are needed to see an order |
| [Why seven?](notes/20_why_seven.md) | English | The family is a tiling with one gap, why the 7 never moves, and some hypotheses |
| [Factorization](notes/03_factorization_fr.md) | French | Why the difference is a product |
| [Audit](notes/05_audit_fr.md) and [supplement](notes/06_audit_supplement_fr.md) | French | Checks of the main note |
| [Bridges](notes/07_bridges_fr.md) | French | Ideas linking triples to other fields, several of them negative |

## Results and status

The labels are defined in [CONTRIBUTING.md](../CONTRIBUTING.md). Only `LEAN_VERIFIED` rows are checked by Lean, for the exact statement in the file. No human has reviewed any of this.

| ID | Statement | Status | Where |
| --- | --- | --- | --- |
| TRI-1 | The difference in triples factors: $(\langle A\rangle+\langle A^{\circ}\rangle)-(\langle B\rangle+\langle B^{\circ}\rangle) = (\langle P\rangle-\langle P^{\circ}\rangle)(\langle Q\rangle-\langle Q^{\circ}\rangle)$ | `LEAN_VERIFIED` for the algebra; `WRITTEN_PROOF` for its link with sets | `Factorisation.ecart` |
| TRI-2 | Parity rule over the integers | `LEAN_VERIFIED` | `Trois.parite_h` |
| TRI-3 | Same size, same distances: same triples, or at least 4 triples of $A$ missing from $B$ | `LEAN_VERIFIED` | `Trois.au_moins_quatre` |
| TRI-4 | A family with exactly 7 unmatched triples, for every $n \ge 10$ | `LEAN_VERIFIED` | `SeptTriplets.sept_triplets` |
| TRI-5 | The value 4 is reached at 9 points | `COMPUTED`: explicit example | [`demo.py`](../demo.py) |
| TRI-6 | Same triples ⇒ same set, up to a shift or a flip | `KNOWN` (Rautenbach–Triesch) | main note |
| TRI-7 | TRI-3 holds in any dimension when the difference *vectors* agree | `WRITTEN_PROOF` | note 08 |
| TRI-8 | If $m$ triples are unmatched, at least $m(n-3)/4$ quadruples are too | `WRITTEN_PROOF` | note 08 |
| TRI-9 | The longest unmatched side equals the diameter | `WRITTEN_PROOF` | note 02 |
| TRI-10 | From 10 points up, at least 7 triples are unmatched. Pairs with 4 to 6 have 9 points | `COMPUTED`: search with no bound on the size, exact certificates. A [second search](computations/independent_check/README.md), written separately, gives the same lists and the same result. Both are by Claude | note 19, [programs](computations/six_triples/README.md) |
| TRI-23 | The family of TRI-4 is a tiling by $\lbrace0, 1, 5\rbrace$ with one gap, for every $n \ge 10$ | `LEAN_VERIFIED` for the identity | `Brique.pavage`, note 20 |
| TRI-21 | From 10 points up, the family of TRI-4 is the only one with exactly 7, up to scaling | `CONJECTURE`; no exception known | main note |
| TRI-11 | Scale lemma: if all unmatched sides are multiples of $g$, so are the sets | `LEAN_VERIFIED`; also tested on [all pairs up to diameter 31](computations/extended_search/README.md) | `Echelle.echelle`, note 16, main note (Theorem 5) |
| TRI-18 | Ends lemma: the sides of the unmatched triples generate all positions, starting from the two ends | `LEAN_VERIFIED`; also tested on [all pairs up to diameter 30](computations/extended_search/README.md) | `Echelle.bouts`, note 16 |
| TRI-19 | If $t(P) = t(Q) = 1$, both factors have three points, so $n = 9$ and $m \le 6$ | `WRITTEN_PROOF` | note 18 |
| TRI-20 | Rigidity: if $m \le 6$, then $A$ and $B$ have a factorization with $t(P) = t(Q) = 1$, that is with three points in each factor. Other factorizations of the same sets can have more | `COMPUTED`, first search of TRI-10 | notes 18 and 19 |
| TRI-22 | Closing rule: two three-point factors with the right ratio and the right unmatched triples determine the pair | `WRITTEN_PROOF` | note 19 |
| TRI-14 | The conjecture on 7 holds for "separated scales": $A = P + MQ$, $B = P - MQ$ with $M \gt 2\cdot\mathrm{diam}(P)$. There $m = 6$ with 9 points, and $m \ge 12$ otherwise | `WRITTEN_PROOF` | main note, Theorem 4 |
| TRI-15 | With a long full block, triples can only differ near the ends, whatever the length of the block | `LEAN_VERIFIED` for the main statement | `BlocPlein.bloc_plein`, note 11 |
| TRI-16 | With exactly 4 or 5 unmatched triples, the sets have 9 points. So from 10 points up, at least 6 triples are unmatched | `COMPUTED`: computer search, with exact certificates for the rejected cases. A [second search](computations/independent_check/README.md), written separately, gives the same lists and the same result | note 17, [small cases](computations/small_cases/README.md) |
| TRI-17 | Identical ends: before the first asymmetry they only contain positions given by the unmatched triples; after it, $A - B$ is fixed | `WRITTEN_PROOF` | note 17 |
| TRI-24 | With lengths only, for every $k$ there are different sets of $2k$ points on a sphere with the same $k$-point shapes, in dimension $2k + 1$ | `WRITTEN_PROOF`, from a theorem of Spinoza and West | note 21 |
| TRI-25 | With lengths only, on clocks up to 30 positions and in small cubes: triangles can fail, 4-point shapes never do. Beyond, they can: a pair on 36 positions was published in 2011 | `COMPUTED` | note 21, [programs](computations/lengths_only/README.md) |
| TRI-26 | Two different sets of 9 points on a clock with 18 positions have the same distances and the same triangles | `LEAN_VERIFIED` | `Longueurs.horloge`, note 21 |
| TRI-27 | Two networks can agree on all groups of $k$ cities and have different best trips | `WRITTEN_PROOF`, from a theorem of Spinoza and West; `LEAN_VERIFIED` for 8 cities | `Longueurs.visite`, note 21 |
| TRI-28 | Space-time grids ($4 \times 4$ and $5 \times 5$) have no pair with the same triangles, unlike the plane | `COMPUTED`, up to 14 and 12 points | note 21 |
| TRI-29 | The tile of TRI-4 has the smallest possible asymmetry, 6 terms after division | `WRITTEN_PROOF` for the bound 6; `COMPUTED` for the uniqueness of the tile | note 20 |
| TRI-30 | Twins with a long full middle and ends of at most 14 cells: only the family has 7, and the next value is 10 | `COMPUTED` | note 20 |
| TRI-31 | The twins of TRI-4 are mirror images on a circle with $n + 6$ positions, and differ by the move of one tile | `WRITTEN_PROOF` | note 22 |
| TRI-32 | Up to 7 unmatched triples, twins differ by the move of three points | up to 6: from TRI-10, so `COMPUTED`; exactly 7: `CONJECTURE`, true up to diameter 32 from 10 points up, and up to 26 for smaller sets | note 22 |
| TRI-33 | For every $n \ge 10$, a set with the size and the distances of $A$ (TRI-4) is $A$ or $B$, up to a shift or a flip | `LEAN_VERIFIED` | `UnJumeau.un_seul_jumeau`, note 23 |
| TRI-34 | If $A$ has a long full middle, its twins are $A = bM$ and $B = b^{\circ}M$, up to a flip, where $b$ divides both ends | `LEAN_VERIFIED` for each step (`milieu_plein`, `Bords.classification_ensembles`, `une_tuile_laurent`); `WRITTEN_PROOF` for their assembly | note 24 |
| TRI-35 | If $A$ has a full middle from $w$ to $N - w$, with $N \ge 10w + 10$, exactly 7 unmatched triples force the family, whatever the ends | `WRITTEN_PROOF` that rests on a finite search (`COMPUTED`), done with exact fractions and with a second program; not reproduced by others | note 24 |
| TRI-36 | A set with a twin has Mahler measure at least $\rho^{2} = 1.7548\ldots$, where $\rho^{3} = \rho + 1$, and this bound is reached | `LEAN_VERIFIED`, with Smyth's theorem (1971) as an assumption for the bound; none for the equality case | `Prix.prix_minimal`, note 25 |
| TRI-37 | On a clock of any size, the shapes with at most 12 points determine a set, up to a rotation or a flip | `LEAN_VERIFIED`, with Pebody's theorem (2004) as an assumption. `KNOWN`: it follows from Radcliffe and Scott | `Douze.douze`, note 26 |
| TRI-38 | On a clock with 15,120 positions, two different sets have the same shapes up to 7 points | `LEAN_VERIFIED`; construction of Domina and Ceriotti, with other patterns | `Douze.huit`, note 26 |
| TRI-39 | The same block at distances $g_1, \ldots, g_k$ and at the opposite distances transmits the same light | `LEAN_VERIFIED`; the equality of the reflections, without absorption, is a `WRITTEN_PROOF` | `DeepTwins.same_transmission`, note 27 |
| TRI-40 | With two materials and layers of equal crossing time, the rule of faces (one block) gives all the pairs that light cannot tell apart | `REFUTED`: true up to 24 layers, false at 26 | note 27, [program](computations/deep_twins/README.md) |
| TRI-43 | Pieces with the same imbalance, put in the opposite order, give the same light | `LEAN_VERIFIED` for the principle; `WRITTEN_PROOF` for stacks; `KNOWN` for knots, in another form (Lawrence and Rosenstein, 2021) | `Arrow.same_weights`, note 27 |
| TRI-44 | Repeated use of the rule of TRI-43 gives all the pairs that light cannot tell apart, in the setting of TRI-40 | `CONJECTURE`; no exception among all stacks up to 29 layers. One use is not always enough (40 layers). On loops, the same statement for one use is false | note 27 |
| TRI-45 | If no whole-number relation links the optical thicknesses, the transmitted intensity determines a stack of two materials, up to a mirror image | `WRITTEN_PROOF` | note 27, Theorem 4 |
| TRI-46 | In a word, two blocks of size 2 with the same trace and the same determinant can be exchanged everywhere: $W(U,V)\thinspace S = S\thinspace W(V,U)$ with $S = U + V - t$ | `LEAN_VERIFIED`; the equality of traces assumes $S$ invertible | `Loops.exchange`, note 27 |
| TRI-47 | For all integer polynomials $b$, $u$, the sum of the absolute values of the coefficients of $W_{b}(\langle u\rangle - \langle u^{\circ}\rangle)$ is a multiple of 24 | `LEAN_VERIFIED` | `Six.multiple_of_24`, note 29 |
| TRI-48 | Twins with a long full middle leave at least 7 unmatched triples; with no short triple, a multiple of 6 and at least 12 | `WRITTEN_PROOF` for the second part; the bound 7 also uses a small exact search | note 29 |
| TRI-49 | If two sets with the same distances have fewer than 18 unmatched triples and different numbers of balanced triples (two gaps congruent modulo 3), their size is a multiple of 9 | `LEAN_VERIFIED` | `ModThree.nine_divides`, note 30 |
| TRI-50 | If the map of the differences is empty on its axes, $m \le 6$ and the first and last coefficients of $P$ and $Q$ are 1, the size is 9 | `CONJECTURE`; no exception among about 600,000 products with empty axes. Without the condition on the ends: `REFUTED` | note 30, Conjecture 3 |
| TRI-51 | For twins $A = PQ$, $B = PQ^{\circ}$, the sum of the squares of the products of the three sides, over the triples of $A$ minus those of $B$, is $-4\thinspace K(P)\thinspace K(Q)$. It is a multiple of 16 | `WRITTEN_PROOF`, tested on random products | note 30, section 5 |
| TRI-52 | From 10 points up, twins have exactly 7 unmatched triples or at least 10, except 9 with 12 points and 8 with 15 points | `CONJECTURE`; true for all pairs up to diameter 32, and for pairs with a short factor up to diameter 50 | note 22, section 6, [programs](computations/levels/README.md) |
| TRI-53 | For two sets with the same size and the same distances, the product of the three sides, multiplied over the unmatched triples, is the same on both sides | `LEAN_VERIFIED` | `ThreeBody.unmatched_prod`, note 32 |
| TRI-54 | In the family of TRI-4, the twin with the unmatched triple $\lbrace2, 2\rbrace$ always has the lower three-body energy (Axilrod–Teller formula, atoms on a line) | `LEAN_VERIFIED` | `ThreeBody.energy_lt`, note 32 |
| TRI-55 | No two twins of diameter at most 27 have the same sum of $1/p^{3}$, where $p$ is the product of the sides of a triple | `COMPUTED` | note 32 |
| TRI-56 | Among twins of diameter at most 27 with 10 to 22 points, the smallest energy of squares is 16 | `COMPUTED` | note 31 |
| TRI-57 | If $P$ and $Q$ lean to the same side, then for every $s \ge 1$ the sum of $p^{s}$ over the triples of $P + Q$ is at most the sum for $P - Q$, where $p$ is the product of the sides of a triple | `LEAN_VERIFIED` | `WhoWins.who_wins_pow`, note 33 |
| TRI-58 | Two finite sets with the same size and the same distances, in any metric spaces, and $p$ the product of the distances in a group of $k$ points: if the lists of $p$ differ, the difference of the sums of $e^{-tp}$ takes both signs. Same for $e^{-(tp)^{2}}$ | `LEAN_VERIFIED` | `NoWinner.twins_exp`, `NoWinner.twins_bell`, note 34. The general fact on lists is close to known results |
| TRI-59 | If the test on partial products succeeds for the products of $n$ terms, the same twin has the larger sum of $p^{s}$ for every real $s$. For {0, 2, 3, 5, 9, 10, 15} and {0, 2, 5, 6, 7, 12, 15}, one copy fails and two are enough | `LEAN_VERIFIED`, with $\le$ | `Copies.copies`, `Copies.example_wins`, note 35 |
| TRI-60 | The sum of $e^{-tp}$ changes winner at most as often as the sum of $e^{-(tp)^{2}}$, and this one at most as often as the count of the $p$ below a limit | Written proof, not in Lean | note 35, section 1 |
| TRI-41 | A balanced block does not see the order of the waits; two states are always balanced when both exchanges are possible, three states can fail | `LEAN_VERIFIED`; the condition is Kolmogorov's criterion, `KNOWN` | `Arrow.no_arrow`, note 27 |
| TRI-42 | Distances are the loops with two steps, and oriented triples the loops with three steps, of one matrix; a flip conjugates them | `WRITTEN_PROOF`; `KNOWN` as the triplet invariants of crystallography | note 27, section 5 |
| TRI-12 | TRI-3 in the plane, knowing only the *lengths* | `REFUTED` | note 08 |
| TRI-13 | TRI-3 on a circle | `REFUTED` | note 08 |

## Check it yourself

- [Certificates and programs](computations/README.md): a few seconds with Python
- [Lean proofs](../Lean/README.md): sorted by theme; 11 to 17 minutes for the longest file
- File integrity: `sha256sum -c SHA256SUMS`

## Neighbouring notes

| Note | Language | Good to know |
| --- | --- | --- |
| [Sets with a long full block](notes/11_full_block.md) ([French version](notes/10_full_block_fr.md)) | English | Lean: `BlocPlein`, `Bords`, `Lecture` |
| [A single perfect snapshot](notes/09_single_snapshot_fr.md) | French | **Not new**: follows from a 2012 result. Only step 4 is in Lean |
| [Reduced fiber product](notes/12_fiber_product_fr.md) | French | Lean covers one step only |
| [The mirror of measurement](notes/13_mirror_of_measurement_fr.md) | French | Overview and interpretation; exploratory |
| [Theorem R](notes/14_theorem_R_fr.md) | French | Lean covers the algebraic core only |
| [Symmetric cone](notes/15_symmetric_cone_fr.md) | French | Lean covers algebraic steps; 16 review suggestions are still pending |

## Limits, dead ends and corrections

- The bound 7 rests on programs. Two separately written sets [agree](computations/independent_check/README.md) for 4, 5 and 6 unmatched triples, but both were written by Claude, and they share some rules. The uniqueness of the family with 7 is open in general. For sets with a long full middle it rests on a search that no one else has reproduced (note 24).
- The enumeration up to diameter 27 groups sets by a 64-bit fingerprint and does not recheck the distances.
- An earlier claim that 5 unmatched triples never occur was wrong: they do, at 9 points.
- A proposed coprimality lemma for the scale problem was refuted.
- A first conjecture on deep twins, published on 26 December 2026, was refuted the same day by a larger search (TRI-40).
- Building the pairs from their ends without a list of configurations is [too slow](computations/six_triples/first_attempt/README.md) for 6 unmatched triples.
- Some approaches lead nowhere so far: one-variable derivatives, quadruples modulo 9, and those listed in [note 30](notes/30_counting_by_three.md), section 6.

## Next steps

1. Have the search for 4, 5 and 6 unmatched triples checked by someone else than Claude, or by Lean.
2. Settle whether the family with exactly 7 is unique. [Note 24](notes/24_long_middle_tiles.md) treats the sets with a long full middle; for the others, [note 22](notes/22_moved_part.md) reduces it to two statements. A [computation](computations/unique_seven/README.md) that could settle it is ready, but it has not been run. The search of note 24 should be repeated by a program written by someone else.
3. Have the main note reviewed by a specialist.
