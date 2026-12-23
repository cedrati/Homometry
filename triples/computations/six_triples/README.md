# Exactly 6 unmatched triples

**Result: every pair with exactly 6 unmatched triples has 9 points.** With the cases 4 and 5, this gives at least 7 unmatched triples from 10 points up. It is a computer search based on [note 19](../../notes/19_six_triples.md), not a formal proof, and nobody else has checked it.

| Step | Program | Outcome |
| --- | --- | --- |
| 1. Ways to match the sides of the two groups of 6 triples | `systems.cpp` | 392,191 systems, up to symmetry ([output](systems_output.txt)) |
| 2. Parity rule | `parity_tree.cpp`, then `merge.py` | 3,131 families, with 1 to 4 parameters ([list](families6.txt)) |
| 3. All pairs (A, B) of each family | `pairs.cpp` | All families end. No limit reached. 9 points only ([output](pairs_output.txt)) |

Steps 2 and 3 use integers only. In step 1, a system is rejected only with an exact certificate.

```bash
g++ -O3 -march=native systems.cpp -o systems && ./systems 6              # 16 minutes, writes sys6.bin
g++ -O3 -march=native parity_tree.cpp -o parity
./parity 6 sys6.bin 0 2 0 99999999 leaves0.txt > /dev/null &             # about 1 hour each
./parity 6 sys6.bin 1 2 0 99999999 leaves1.txt > /dev/null; wait
python3 merge.py leaves0.txt leaves1.txt                                 # writes families6.txt
g++ -O3 -march=native pairs.cpp -o pairs && ./pairs 3000000 0 1 v < families6.txt   # about 1 minute
```

`sys6.bin` (9 MB) is not stored here. `families4.txt` and `families5.txt` give the smaller cases with the same programs.

## Reading the output

`closed` counts the branches ended by the closing rule of note 19: there the pair is known, and it has 9 points. `sizes` lists the pairs found in any other way: there are none. `LIMIT` or `PAIR` would mark an unfinished family or a pair with 10 points or more: neither appears.

## Controls

- **Known results.** For 4 and 5, steps 1 and 2 give again the 3 and 19 isolated configurations of [`m4_m5`](../m4_m5/), and step 3 gives 9 points only.
- **Real pairs are not lost** (`control_pairs.py`). `pairs.cpp` receives the unmatched triples of the 1,023 pairs up to diameter 21 with at most 20 unmatched triples. All 723 pairs whose size is not 9 are found again, including 656 with 10 to 18 points. The 300 pairs with 9 points are either found or closed by the rule.
- **The list is complete on known cases** (`control_list.cpp`). The 415 pairs with 6 unmatched triples and diameter at most 23 were followed through steps 1 and 2. All their configurations are in the list.

For `control_pairs.py`, build `pairs.cpp` as `pairs40`, with every array size 12 replaced by 40.

## Limits

All the programs were written by Claude. The search relies on the ends lemma (checked in Lean), on note 17, and on the closing rule (written proof).

A [first attempt](first_attempt/README.md), too slow, is kept for the record.
