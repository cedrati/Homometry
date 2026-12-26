# A second, separately written search for 4 and 5 triples

The [first search](../small_cases/README.md) and the [search for 6](../six_triples/README.md) say that twins with 4, 5 or 6 unmatched triples have 9 points. Here is a second set of programs, written from the statements only: the author did not open the first programs.

**Result: for 4 and 5, the two searches agree.** The lists of possible configurations are the same, and all pairs have 9 points. So from 10 points up, at least 6 triples are unmatched, according to two separate searches.

**Limits.** Both sets were written by Claude, in separate sessions. Both use the parity rule and the ends lemma (Lean), and [note 17](../../notes/17_identical_ends.md) (written proof).

| Step | Program | Outcome |
| --- | --- | --- |
| 1. All configurations of 4 or 5 triples | `families/cones5.cpp`, then `post.py` | 3 families for 4, 19 for 5 ([list](families/out4.txt), [list](families/out5.txt)) |
| 2. Same list as the first search? | `compare.py` | Yes, in both directions ([output](compare_output.txt)). The first lists have 5 and 22 lines, because they are cut differently |
| 3. All pairs of each family | `pairs/sym.cpp`, on the first lists | 9 points only, no branch left open ([output](pairs/output_4_and_5.txt)) |

**How it differs.** Step 1 treats the sides and the parity rule together, instead of one after the other. Step 3 closes the long regular blocks with an identity instead of the closing rule of note 19. Let $E = A - B$. From $AA^{\circ} = BB^{\circ}$ we get $AE^{\circ} + A^{\circ}E = EE^{\circ}$, and note 17 gives $(y^{-k} - 1)E$.

## Controls

- All pairs of twins up to diameter 21: the 16 configurations with 4 triples and the 4 with 5 are in the lists (`control.py`).
- All pairs up to diameter 20 with at most 12 unmatched triples: 373 pairs, all found again by `sym.cpp`, and nothing else (`ctrl_sym.py`).

## The case of 6: not finished

- The pairs were done for 2,522 of the 3,131 families of the first list: 9 points only. 15 families were left open by the time limit or the size limit, and 594 were not run.
- The list itself was not computed again. It would take tens of hours.

So the bound 7 is **not** confirmed by this second search.

## Run

```bash
cd families
g++ -O2 -std=c++17 cones5.cpp -o cones5
TIE=2 ./cones5 5 raw5.txt && python3 post.py 5 new5.txt raw5.txt      # about 90 seconds
g++ -O2 -std=c++17 twins.cpp -o twins && ./twins 21 > twins21.txt
python3 control.py 5 out5.txt twins21.txt
cd .. && python3 compare.py
cd pairs
g++ -O3 -std=c++17 sym.cpp -o sym
cat ../../six_triples/families4.txt ../../six_triples/families5.txt | ./sym 30
g++ -O3 -std=c++17 -DMDV=24 sym.cpp -o sym24 && g++ -O2 -std=c++17 gen.cpp -o gen
./gen 20 > pairs20.txt && python3 ctrl_sym.py pairs20.txt 12 24
```
