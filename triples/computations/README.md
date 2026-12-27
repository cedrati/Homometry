# Programs and certificates

These programs support the notes. A finite computation is not a general proof.

## Check the certificates

In a copy of `certificates/`:

```bash
gunzip arbre_m3.json.gz
python3 verifie.py
```

This takes about 2 seconds and should accept the certificates for 2 and 3 unmatched triples. The case of 3 covers 7,560 systems in 219 classes; the first certificate has 2,141 nodes and the second 88,626. `falsifie.py` checks that damaged certificates are rejected.

## Folders

| Folder | Contents |
| --- | --- |
| `certificates/` | 2 and 3 unmatched triples are impossible: generator, two certificates, checker |
| `english_note/` | Computations for the main note; `run_all.sh` reruns them |
| [`extended_search/`](extended_search/README.md) | All pairs up to diameter 32: no exception to the conjecture on 7 |
| [`small_cases/`](small_cases/README.md) | Which pairs have 4 or 5 unmatched triples? All have 9 points |
| [`six_triples/`](six_triples/README.md) | Which pairs have exactly 6 unmatched triples? All have 9 points |
| [`three_point_factors/`](three_point_factors/README.md) | Factors of the pairs, and the family with seven as a tiling with one gap |
| [`lengths_only/`](lengths_only/README.md) | On a circle or in a cube, which sets have the same triangles? |
| [`moved_part/`](moved_part/README.md) | Which twins differ by the move of a small part? |
| [`single_twin/`](single_twin/README.md) | Does a set of the family with seven have a second twin? No |
| [`long_middle_tiles/`](long_middle_tiles/README.md) | Long full middle: the puzzle with red and blue edges, and all pairs with short ends |
| [`price/`](price/README.md) | The lowest price of a twin, and why it does not explain 7 |
| [`independent_check/`](independent_check/README.md) | A second, separately written search for 4, 5 and 6 unmatched triples: same lists, same result |
| [`unique_seven/`](unique_seven/README.md) | **To run:** is the family with 7 the only one? About 45 hours of one core, in parts |
| [`levels/`](levels/README.md) | How many pairs for each number of unmatched triples |
| [`mod_three/`](mod_three/README.md) | Counting triples modulo 3, and products with empty axes |
| [`energy_of_squares/`](energy_of_squares/README.md) | The energy of squares of all pairs up to diameter 27, and two kinds of witness |
| [`three_body/`](three_body/README.md) | Three-body energy of twins: the family, argon, and all pairs up to diameter 27 |
| [`who_wins/`](who_wins/README.md) | Checks of the rule of note 33, and all pairs up to diameter 27 |
| [`no_winner/`](no_winner/README.md) | With a bell, how many times does the winner change? |
| [`ladder/`](ladder/README.md) | Four ways to compare twins, and the number of copies needed |
| [`deep_twins/`](deep_twins/README.md) | Which pairs can light not tell apart? The rules, their tests up to 29 layers, and the counterexamples to the first conjecture |
| `m4_m5/` | Exploration of 4 and 5 unmatched triples, and all pairs up to diameter 27 |
| `circle_and_strings/` | Sets on a circle (6 to 22 positions) and binary strings |
| `mod9/` | Quadruples modulo 9: a negative result |
| `scale/` | Polynomial counterexamples to the scale problem, and the plane test (`plan.py`) |
| `loop_audit/` | Checks for notes 05 and 06 |

Comments inside the programs are mostly in French. Two working scripts mentioned in older notes, `temoins.py` and `seuil.py`, are not included.
