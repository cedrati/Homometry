# Lean proofs

Lean 4.37.0, Mathlib `b19a33db`. Compiled locally: status `LEAN_VERIFIED` for the exact statements below. There is no `sorry` and no `native_decide`, and `#print axioms` shows only `propext`, `Classical.choice` and `Quot.sound`.

## The main statement

```lean
theorem au_moins_quatre (A B : Finset ℤ)
    (hn : A.card = B.card) (hd : distances A = distances B) :
    triplets A = triplets B ∨ 4 ≤ (triplets A - triplets B).card
```

In words: two finite sets of integers with the same size and the same distances have the same triples, or at least 4 triples of A are missing from B. (*Au moins quatre* means "at least four".)

## Files

| File | Main statements |
| --- | --- |
| `Factorisation` | `Factorisation.ecart`, `memes_triplets`: algebra only; the link with sets is proved by hand |
| `SeptTriplets` | `SeptTriplets.homometrique`, `triplets_eq`, `sept_triplets`: the family with seven |
| `Longueurs` | Four examples with lengths only (note 21): the clock, the cube, two networks, and the best trips. No library needed |
| `Brique` | `Brique.pavage`: the family with seven is a tiling with one gap (note 20) |
| `UnJumeau` | `UnJumeau.un_seul_jumeau`: each set of the family with seven has exactly one twin (note 23); `B_jumeau`, `B_different` |
| `LongMilieu`, `UneTuile`, `Bord` | Note 24: `milieu_plein` (the twin also has a full middle), `une_tuile_laurent` (twins with a long full middle come from one tile), `milieu_famille` (the last step); also `G_nul`, `cle`, `candidat` |
| `Prix`, `Minimum` | Note 25: `prix_jumeau` (a set with a twin costs at least θ², with Smyth's theorem as an explicit assumption), `minimum_atteint` (a pair at price ρ²), `prix_minimal` |
| `Douze` | Note 26: `double` (2r points without the direction, if r are enough with it), `douze` (12 points are enough on a clock, with Pebody's theorem as an explicit assumption) |
| `Huit` | Note 26: `huit` (two different sets on a clock with 15,120 positions, with the same shapes up to 7 points) |
| `Profonds` | Note 27: `DeepTwins.same_transmission` (the same block at opposite distances), `same_product`, `face_sq` |
| `Fleche` | Note 27: `Arrow.no_arrow` (the general law), `two_states`, `three_states`, `square`, `same_weights` (several blocks) |
| `TroisTriplets` | `TroisTriplets.un`, `deux`: 1 or 2 unmatched triples are impossible |
| `Trois0` to `Trois3`, `Trois` | `Trois.trois_impossible`: 3 unmatched triples are impossible |
| `Echelle1`, `Echelle2` | `Echelle.echelle`: the scale lemma |
| `Echelle3` | `Echelle.bouts`: the ends lemma (note 16, section 3), for sets placed with ends 0 and N |
| `Parite`, `Quatre` | `Trois.parite_h` (parity rule) and `Trois.au_moins_quatre` (main statement) |

The first 24 files (this folder and `autres/`) were recompiled from scratch on 25 December 2026: no error, no `sorry`. The three files of note 24, the two files of note 25 and the two files of note 26 were added and compiled the same day. The two files of note 27 were added on 26 December. The proof of note 24 also uses `classification_ensembles`, in `autres/Bords`.

## Build

Run `gunzip -k trois.json.gz`, keep `trois.json` next to the files, then compile in this order:

1. `Factorisation`, `SeptTriplets`, `Brique`, `Longueurs`, `Douze`, `Profonds` and `Fleche` (independent)
2. `Trois0`, `Trois1`, `Trois2`, `Trois3`, `Trois`
3. `TroisTriplets`, `Parite`, `Quatre`
4. `Echelle1`, `Echelle2`, `Echelle3`, `UnJumeau`
5. `LongMilieu`, then `UneTuile` and `Bord`
6. `Prix`, then `Minimum`
7. `Huit` (after `Douze`)

`Trois2` makes the Lean kernel walk through the certificate for 3 triples. It takes about 17 minutes; set a memory limit with `lean -M`.

## Folder `autres/` (other proofs)

These files go with notes 09 to 15. Each one covers only part of its note:

| File | Scope |
| --- | --- |
| `BlocPlein`, `Bords`, `Lecture` | full block, classification, and reading one edge |
| `Echange` | step 4 of note 09 only |
| `Etape3` | step 3 of note 12 only |
| `ThR` | uniqueness of the block factorization, not all of Theorem R |
| `Miroirs` | algebraic steps of note 15 |
| `LemmeN` | assembly; the bound `X.card ≤ 2` is an **assumption that is false in general** |
