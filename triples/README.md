# How many triples tell twins apart?

Two sets are *homometric* when they have the same distances. When they also have different shapes, we call them twins. This folder answers one question: **how many of their triples must differ?**

**At least 4.** And from 10 points up, probably at least 7.

```mermaid
flowchart TD
    A["Two sets of integers,<br/>same distances"] --> B["Compare their triples"]
    B --> C["The difference factors<br/>into a product"]
    B --> D["Parity rule"]
    D --> E["1, 2 or 3 unmatched triples:<br/>impossible"]
    E --> F["0, or at least 4<br/>(reached at 9 points)"]
    F -.-> G["10 points or more:<br/>at least 7? (open)"]
```

## Read

| Note | Language | In short |
| --- | --- | --- |
| ⭐ [Main note](notes/01_main_note.md) ([PDF](notes/01_main_note.pdf)) | English | The paper: factorization, the bound 4, the family with 7, the conjecture, the scale lemma |
| [At least four](notes/02_at_least_four.md) | English | The proof step by step, the certificates, and the road to 7 |
| [The family with seven](notes/04_seven_triples_family.md) | English | Twins of every size from 10 up that differ in exactly 7 triples |
| [Dimensions and scale](notes/08_dimensions_and_scale.md) | English | What happens in the plane, on a circle, and an open problem |
| [The scale lemma](notes/16_scale_lemma.md) | English | A short proof, and a step towards 7 |
| [Identical ends](notes/17_identical_ends.md) | English | Why 4 or 5 unmatched triples force 9 points |
| [Three-point factors](notes/18_three_point_factors.md) | English | What is missing to exclude exactly 6 unmatched triples |
| [Factorization](notes/03_factorization_fr.md) | French | Why the difference is a product |
| [Audit](notes/05_audit_fr.md) and [supplement](notes/06_audit_supplement_fr.md) | French | Checks of the main note |
| [Bridges](notes/07_bridges_fr.md) | French | Ideas linking triples to other fields, several of them negative |

## Results and status

The labels are defined in [CONTRIBUTING.md](../CONTRIBUTING.md). Only `LEAN_VERIFIED` rows are checked by Lean, for the exact statement in the file. No human has reviewed any of this.

| ID | Statement | Status | Where |
| --- | --- | --- | --- |
| TRI-1 | The difference in triples factors: (⟨A⟩+⟨A°⟩)−(⟨B⟩+⟨B°⟩) = (⟨P⟩−⟨P°⟩)(⟨Q⟩−⟨Q°⟩) | `LEAN_VERIFIED` for the algebra; `WRITTEN_PROOF` for its link with sets | `Factorisation.ecart` |
| TRI-2 | Parity rule over the integers | `LEAN_VERIFIED` | `Trois.parite_h` |
| TRI-3 | Same size, same distances: same triples, or at least 4 triples of A missing from B | `LEAN_VERIFIED` | `Trois.au_moins_quatre` |
| TRI-4 | A family with exactly 7 unmatched triples, for every n ≥ 10 | `LEAN_VERIFIED` | `SeptTriplets.sept_triplets` |
| TRI-5 | The value 4 is reached at 9 points | `COMPUTED`: explicit example | [`demo.py`](../demo.py) |
| TRI-6 | Same triples ⇒ same set, up to a shift or a flip | `KNOWN` (Rautenbach–Triesch) | main note |
| TRI-7 | TRI-3 holds in any dimension when the difference *vectors* agree | `WRITTEN_PROOF` | note 08 |
| TRI-8 | If m triples are unmatched, at least m(n−3)/4 quadruples are too | `WRITTEN_PROOF` | note 08 |
| TRI-9 | The longest unmatched side equals the diameter | `WRITTEN_PROOF` | note 02 |
| TRI-10 | From 10 points up, at least 7 triples are unmatched | `CONJECTURE`; checked on all pairs up to [diameter 32](computations/extended_search/README.md), and on longer pairs built from one short factor (total length up to 36 to 56, depending on the factor) | main note, [outputs](computations/english_note/facteur2_output.txt) |
| TRI-11 | Scale lemma: if all unmatched sides are multiples of g, so are the sets | `LEAN_VERIFIED`; also tested on [all pairs up to diameter 31](computations/extended_search/README.md) | `Echelle.echelle`, note 16, main note (Theorem 5) |
| TRI-18 | Ends lemma: the sides of the unmatched triples generate all positions, starting from the two ends | `LEAN_VERIFIED`; also tested on [all pairs up to diameter 30](computations/extended_search/README.md) | `Echelle.bouts`, note 16 |
| TRI-19 | If t(P) = t(Q) = 1, both factors have three points, so n = 9 and m ≤ 6 | `WRITTEN_PROOF` | note 18 |
| TRI-20 | Rigidity: m ≤ 6 forces t(P) = t(Q) = 1. It would imply TRI-10 | `CONJECTURE`; true for the 429 pairs with m ≤ 6 up to diameter 23 | note 18 |
| TRI-14 | The conjecture on 7 holds for "separated scales": A = P + MQ, B = P − MQ with M > 2·diam(P). There m = 6 with 9 points, and m ≥ 12 otherwise | `WRITTEN_PROOF` | main note, Theorem 4 |
| TRI-15 | With a long full block, triples can only differ near the ends, whatever the length of the block | `LEAN_VERIFIED` for the main statement | `BlocPlein.bloc_plein`, note 11 |
| TRI-16 | With exactly 4 or 5 unmatched triples, the sets have 9 points. So from 10 points up, at least 6 triples are unmatched | `COMPUTED`: computer search, with exact certificates for the rejected cases | note 17, [small cases](computations/small_cases/README.md) |
| TRI-17 | Identical ends: before the first asymmetry they only contain positions given by the unmatched triples; after it, A − B is fixed | `WRITTEN_PROOF` | note 17 |
| TRI-12 | TRI-3 in the plane, knowing only the *lengths* | `REFUTED` | note 08 |
| TRI-13 | TRI-3 on a circle | `REFUTED` | note 08 |

## Check it yourself

- [Certificates and programs](computations/README.md): a few seconds with Python
- [Lean proofs](lean/README.md): about 17 minutes for the longest file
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

- The conjecture on 7 is open. The case of 6 unmatched triples is not settled.
- The result for 4 and 5 unmatched triples depends on programs. Two of them agree, but both were written by Claude.
- The enumeration up to diameter 27 groups sets by a 64-bit fingerprint and does not recheck the distances.
- An earlier claim that 5 unmatched triples never occur was wrong: they do, at 9 points.
- A proposed coprimality lemma for the scale problem was refuted.
- Building the pairs from their ends is too slow for [6 unmatched triples](computations/six_triples/README.md).
- Two approaches lead nowhere so far: one-variable derivatives, and quadruples modulo 9.

## Next steps

1. Settle the case of 6 unmatched triples. The current programs stop at 5: listing the configurations needs a faster method, and the search must handle up to four parameters. Another way is to prove the rigidity conjecture of [note 18](notes/18_three_point_factors.md).
2. Have the result for 4 and 5 checked by a program written by someone else.
3. Have the main note reviewed by a specialist.
