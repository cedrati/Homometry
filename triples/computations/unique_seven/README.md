# Is the family with 7 the only one? A computation to run

**Open question.** From 10 points up, is the [family with seven](../../notes/04_seven_triples_family.md) the only one with exactly 7 unmatched triples, up to scaling? No exception is known (TRI-21). The programs that settled [4, 5 and 6 triples](../independent_check/README.md) can be pushed to 7. **This has not been run yet.**

| Step | State |
| --- | --- |
| 1. List all configurations of 7 triples | **Program ready, not run.** About 45 hours of one core, so about 6 hours with 8 cores |
| 2. Remove repetitions, then build all pairs of each configuration | To adapt from [`independent_check`](../independent_check/README.md) once the list is known |

The time is an estimate from random samples. It can be wrong by a factor of 2.

## Run step 1

On Linux or macOS, with a C++ compiler:

```bash
./run.sh          # all cores
./run.sh 6        # or 6 cores
./run.sh status   # how many of the 200 parts are done
```

Each part takes about 15 minutes. **You can stop at any time with Ctrl-C and start again later**: finished parts are kept in `parts/`, only the parts in progress are lost. The union of the files `parts/*.txt` is the list, and each file `parts/*.done` ends with a line `DONE`.

If you run it, please keep the whole folder `parts/` and [tell us](https://github.com/cedrati/Homometry/issues).

## The idea that saves a third

`list.cpp` follows the method of [`g6.cpp`](../independent_check/families/g6.cpp): match the 21 sides of the triples of $A$ with those of $B$, then follow the parity rule.

The same configuration is often reached from several matchings. When two matched pairs of sides become equal, their partners can be exchanged, and this gives another matching of the same configurations. Give each matching a number that does not depend on the names of the triples. **If the exchange gives a smaller number, the branch is dropped.** Nothing is lost: each configuration has a matching with the smallest number, and that one is never dropped.

## Controls

- For 4, 5 and 6 triples, `list.cpp` gives the same 3, 19 and 512 families as `g6.cpp`, after removing the repetitions.
- The work cut in parts gives the same list as the whole (5 triples).
- The plain version, for processors without AVX2, gives the same files (5 and 6 triples).

To repeat them: `./list 6 out.txt`, with [`prep.py` and `post.py`](../independent_check/README.md). `graphs7.txt` holds the 213 graphs of step 1; for smaller cases the program computes them.
