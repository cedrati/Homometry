# Lean proofs

All the Lean files of the project are here, sorted by theme. Lean 4.37.0, Mathlib `b19a33db`.

**45 files. No `sorry`, no `native_decide`, no added axiom.** They were all recompiled from this folder on 26 December 2026, except `ThreeBody`, `WhoWins`, `NoWinner` and `Copies`, added and compiled on 27 December. Then [`Audit.lean`](Audit.lean) checked every theorem of the library at once: only `propext`, `Classical.choice` and `Quot.sound` are used ([output](logs/Audit.log)). Lean guarantees the exact statement in the file, not a broader sentence about it.

## The main statement

```lean
theorem au_moins_quatre (A B : Finset ℤ)
    (hn : A.card = B.card) (hd : distances A = distances B) :
    triplets A = triplets B ∨ 4 ≤ (triplets A - triplets B).card
```

In words: two finite sets of integers with the same size and the same distances have the same triples, or at least 4 triples of A are missing from B. (*Au moins quatre* means "at least four".)

## Map

| Theme | Question | Notes |
| --- | --- | --- |
| [`AtLeastFour`](#atleastfour) | How different are twins, at least? | [02](../triples/notes/02_at_least_four.md), [30](../triples/notes/30_counting_by_three.md) |
| [`SevenTriples`](#seventriples) | A family of twins with 7 unmatched triples | [04](../triples/notes/04_seven_triples_family.md), [20](../triples/notes/20_why_seven.md), [23](../triples/notes/23_single_twin.md), [32](../triples/notes/32_three_body_energy.md) |
| [`Winner`](#winner) | Which twin has the larger sum? | [33](../triples/notes/33_who_wins.md), [34](../triples/notes/34_no_winner_at_every_width.md), [35](../triples/notes/35_a_ladder_of_winners.md) |
| [`Scale`](#scale) | What the unmatched triples say about the whole set | [16](../triples/notes/16_scale_lemma.md) |
| [`Blocks`](#blocks) | Sets with a long full middle | [11](../triples/notes/11_full_block.md), [24](../triples/notes/24_long_middle_tiles.md), [29](../triples/notes/29_at_least_seven.md) |
| [`Price`](#price) | A number that shows that a set has no twin | [25](../triples/notes/25_price_of_a_twin.md) |
| [`Clocks`](#clocks) | How many points to look at on a clock? | [26](../triples/notes/26_twelve_points.md) |
| [`Lengths`](#lengths) | Knowing only the lengths | [21](../triples/notes/21_lengths_only.md) |
| [`Light`](#light) | Twins that light cannot tell apart | [27](../triples/notes/27_deep_twins.md) |
| [`Loops`](#loops) | The same question on a closed word | [27](../triples/notes/27_deep_twins.md) |
| [`Deformations`](#deformations) | How twins bend | [study](../consolidation/README.md) |
| [`SideNotes`](#sidenotes) | One step of each of four notes | 09, 12, 14, 15 |
| [`Incidence`](#incidence) | Tables of inclusions between subsets | none |

Some file and theorem names are in French.

### AtLeastFour

| File | Main statements |
| --- | --- |
| [`Factorisation`](Homometry/AtLeastFour/Factorisation.lean) | `Factorisation.ecart`, `memes_triplets`: algebra only; the link with sets is proved by hand |
| [`TroisTriplets`](Homometry/AtLeastFour/TroisTriplets.lean) | `TroisTriplets.un`, `deux`: 1 or 2 unmatched triples are impossible |
| [`Trois0`](Homometry/AtLeastFour/Trois0.lean) | the program that checks the certificate, and the proof that it is right |
| [`Trois1`](Homometry/AtLeastFour/Trois1.lean) | reads the certificate `trois.json` |
| [`Trois2`](Homometry/AtLeastFour/Trois2.lean) | the whole certificate |
| [`Trois3`](Homometry/AtLeastFour/Trois3.lean) | from the certificate to triples |
| [`Trois`](Homometry/AtLeastFour/Trois.lean) | `Trois.trois_impossible`: 3 unmatched triples are impossible |
| [`Parite`](Homometry/AtLeastFour/Parite.lean) | from sets of points to triples: sides, and tools for the parity rule |
| [`Quatre`](Homometry/AtLeastFour/Quatre.lean) | `Trois.parite_h`: the parity rule; `Trois.au_moins_quatre`: **the main statement** |
| [`ModThree`](Homometry/AtLeastFour/ModThree.lean) | Note 30: `ModThree.mod_three`: counting triples modulo 3; `nine_divides`: when the size must be a multiple of 9 |

### SevenTriples

| File | Main statements |
| --- | --- |
| [`SeptTriplets`](Homometry/SevenTriples/SeptTriplets.lean) | `SeptTriplets.homometrique`, `triplets_eq`, `sept_triplets`: the family |
| [`Brique`](Homometry/SevenTriples/Brique.lean) | `Brique.pavage`: the family is a tiling with one gap |
| [`UnJumeau`](Homometry/SevenTriples/UnJumeau.lean) | `UnJumeau.un_seul_jumeau`: each set of the family has exactly one twin; `B_jumeau`, `B_different` |
| [`ThreeBody`](Homometry/SevenTriples/ThreeBody.lean) | Note 32: `ThreeBody.unmatched_prod`: twins share a product; `power_ne`, `energy_lt`: which twin has the lower three-body energy |

### Winner

| File | Main statements |
| --- | --- |
| [`WhoWins`](Homometry/Winner/WhoWins.lean) | Note 33: `WhoWins.key`: the identity; `three`: three numbers with the same sum and product; `who_wins`, `who_wins_pow`: the rule |
| [`NoWinner`](Homometry/Winner/NoWinner.lean) | Note 34: `NoWinner.balance`: two lists with the same length and product; `group_prod`: the product over all groups; `twins_exp`, `twins_bell`: no twin wins at every width |
| [`Copies`](Homometry/Winner/Copies.lean) | Note 35: `Copies.test`: an exact test that gives the winner for every power; `copies`: the same with several copies; `example_wins`: twins that need two copies |

### Scale

| File | Main statements |
| --- | --- |
| [`Echelle1`](Homometry/Scale/Echelle1.lean) | the core, for two sets between 0 and N |
| [`Echelle2`](Homometry/Scale/Echelle2.lean) | `Echelle.echelle`: the scale lemma |
| [`Echelle3`](Homometry/Scale/Echelle3.lean) | `Echelle.bouts`: the ends lemma, for sets placed with ends 0 and N |

### Blocks

| File | Main statements |
| --- | --- |
| [`BlocPlein`](Homometry/Blocks/BlocPlein.lean) | `BlocPlein.bloc_plein`: with a long full block, triples can only differ near the ends |
| [`Bords`](Homometry/Blocks/Bords.lean) | `Bords.classification_ensembles`: the classification by the two ends |
| [`Lecture`](Homometry/Blocks/Lecture.lean) | reading one edge |
| [`LongMilieu`](Homometry/Blocks/LongMilieu.lean) | `LongMilieu.milieu_plein`: the twin also has a full middle; also `cle`, `candidat` |
| [`UneTuile`](Homometry/Blocks/UneTuile.lean) | `LongMilieu.une_tuile_laurent`: these twins come from one tile |
| [`Bord`](Homometry/Blocks/Bord.lean) | `LongMilieu.milieu_famille`: the last step; also `G_nul` |
| [`Six`](Homometry/Blocks/Six.lean) | Note 29: `Six.multiple_of_24`, `axis_even`, `same_triangle` |

### Price

| File | Main statements |
| --- | --- |
| [`Prix`](Homometry/Price/Prix.lean) | `Prix.prix_jumeau`: a set with a twin costs at least θ², with **Smyth's theorem as an explicit assumption** |
| [`Minimum`](Homometry/Price/Minimum.lean) | `Prix.minimum_atteint`: a pair at price ρ²; `prix_minimal` |

### Clocks

| File | Main statements |
| --- | --- |
| [`Douze`](Homometry/Clocks/Douze.lean) | `Douze.double`; `Douze.douze`: 12 points are enough, with **Pebody's theorem as an explicit assumption** |
| [`Huit`](Homometry/Clocks/Huit.lean) | `Douze.huit`: two different sets on a clock with 15,120 positions, with the same shapes up to 7 points |

### Lengths

| File | Main statements |
| --- | --- |
| [`Longueurs`](Homometry/Lengths/Longueurs.lean) | `Longueurs.horloge`, `visite` and two others: the clock, the cube, two networks, the best trips. No library needed |

### Light

| File | Main statements |
| --- | --- |
| [`Profonds`](Homometry/Light/Profonds.lean) | `DeepTwins.same_transmission`: the same block at opposite distances; `same_product`, `face_sq` |
| [`Fleche`](Homometry/Light/Fleche.lean) | `Arrow.no_arrow`: the general law; `two_states`, `three_states`, `square`; `same_weights`: several blocks |

### Loops

| File | Main statements |
| --- | --- |
| [`Exchange`](Homometry/Loops/Exchange.lean) | `Loops.exchange`: two blocks with the same trace and determinant can be exchanged everywhere; `same_trace`, when the matrix of the exchange is invertible |

### Deformations

| File | Main statements |
| --- | --- |
| [`Newton`](Homometry/Deformations/Newton.lean) | `lemmaN_core`: two pairs with the same sum |
| [`MultisetCancellation`](Homometry/Deformations/MultisetCancellation.lean) | `effective_card_zero_or_two`: removing the common part of two multisets |
| [`SignatureBridge`](Homometry/Deformations/SignatureBridge.lean) | `signature_bridge`: link with the signatures of the length classes |
| [`LaurentFoundation`](Homometry/Deformations/LaurentFoundation.lean) | operations on exponents; a first step only |
| [`LemmeN`](Homometry/Deformations/LemmeN.lean) | assembly. The bound `X.card ≤ 2` is an **assumption that is false in general**. The full Lemma N is not formalized |

### SideNotes

| File | Main statements |
| --- | --- |
| [`Echange`](Homometry/SideNotes/Echange.lean) | step 4 of [note 09](../triples/notes/09_single_snapshot_fr.md) only |
| [`Etape3`](Homometry/SideNotes/Etape3.lean) | step 3 of [note 12](../triples/notes/12_fiber_product_fr.md) only |
| [`ThR`](Homometry/SideNotes/ThR.lean) | uniqueness of the block factorization, not all of [Theorem R](../triples/notes/14_theorem_R_fr.md) |
| [`Miroirs`](Homometry/SideNotes/Miroirs.lean) | algebraic steps of [note 15](../triples/notes/15_symmetric_cone_fr.md) |

### Incidence

| File | Main statements |
| --- | --- |
| [`Incidence`](Homometry/Incidence/Incidence.lean) | `IncidenceFormalization.W_apply_eq_one_iff` and other first lemmas |

## Drafts, not proofs

Three older files contain `sorry`. They only state what one would like to prove. They stay in the archives, next to the texts they belong to, and are not part of this library:

- [`Enonces_Tstar_K.lean`](../appendix/kneser/suite/Enonces_Tstar_K.lean)
- [`TheoremeT_esquisse.lean`](../appendix/directions-corps-finis/contributions/PR-16-T-audit/TheoremeT_esquisse.lean)
- [`Releve_enonces.lean`](../contributions/claude/Homometrie-cyclotomique/audit-releve/Releve_enonces.lean)

## Build

From the root of the repository:

```bash
gunzip -k Lean/Homometry/AtLeastFour/trois.json.gz   # the certificate for 3 triples
lake exe cache get
lake build                                           # everything
lake build Homometry.Light.Fleche                    # or one file
lake env lean Lean/Audit.lean                        # the axioms of every theorem
```

`Trois2` makes the Lean kernel walk through the certificate. It takes 11 to 17 minutes. We compiled each file with `lean`, in the order of the imports; the command `lake build` itself could not be tested here, because the Mathlib cache was not reachable.

## Other files

- [`logs/`](logs/): what Lean printed for each file, on 26 December 2026 (27 December for `ThreeBody`, `WhoWins`, `NoWinner`, `Copies` and `Audit`). The six files with no log print nothing.
- [`claims.json`](claims.json): exact statement and scope of eight results of `Deformations`.
- [`validation-2026-12-21/`](validation-2026-12-21/): an earlier report on these eight results. It uses the old name of the folder, `CedratiMaths`.
