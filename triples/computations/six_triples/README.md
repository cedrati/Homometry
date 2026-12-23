# Exactly 6 unmatched triples: an attempt that is too slow

`ends6.cpp` builds the two sets from their ends inwards, for a fixed diameter, and stops a branch as soon as more than 6 triples are certain to differ. It needs no list of configurations.

**It gives the right answers:** up to diameter 24, all pairs with at most 6 unmatched triples have 9 points, as the exhaustive search says ([output](output_10_to_24.txt)).

**It does not scale.** The number of cases doubles each time the diameter grows by 1, like a plain enumeration. Most cases have identical ends. Twelve unmatched triples have up to 12 different sides longer than half the diameter, so the equations of [note 17](../../notes/17_identical_ends.md) exclude nothing until very deep in the search. A version with that extra test had no effect up to diameter 25.

A second attempt listed the configurations while breaking symmetries with inequalities. It took 5 minutes for 4 triples, against 1 second for [`m4_m5`](../m4_m5/), and was dropped.

```bash
g++ -O3 ends6.cpp -o ends6 && ./ends6 6 10 24
```
