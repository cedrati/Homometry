# Levels: how many triples differ

For [note 22](../../notes/22_moved_part.md), section 6. The *level* of a pair of twins is its number of unmatched triples.

| Program | What it does | Output |
| --- | --- | --- |
| `levels.cpp` | All pairs up to diameter 27, by number of points and level: `10(121)` means 121 pairs at level 10 | [levels](levels_output.txt) (first 16 levels of each size) |
| `by_factors.c` | All pairs $A = PQ$, $B = P^{\ast}Q$ with a short factor $P$, up to diameter 50 | [counts](by_factors_output.txt), with repetitions |
| `distinct.py` | The different pairs among them, up to mirror images and scaling | [pairs](distinct_output.txt) |

The levels up to diameter 32 are in [`extended_search`](../extended_search/README.md).

**The second search is not complete.** A pair is missed if none of its factors is short. Up to diameter 27, with degrees 2 to 9 and coefficients −1, 0, 1, it finds all pairs of levels 7, 8, 9 and 11, but only 112 of the 121 pairs of level 10.

```bash
g++ -O3 -march=native levels.cpp -o levels && ./levels 27          # about 10 seconds, 1 GB of memory
gcc -O3 -march=native by_factors.c -o by_factors
./by_factors 2 6 50 11 4000000000 p1.txt                            # about 75 seconds
./by_factors 7 9 40 11 4000000000 p2.txt
./by_factors 2 6 40 11 4000000000 p3.txt 2
python3 distinct.py p1.txt p2.txt p3.txt
```
