# All pairs up to diameter 32

A second, separately written search for the conjecture on 7. It lists every homometric, non-congruent pair of integer sets of a given diameter and counts the unmatched triples.

```bash
g++ -O3 -march=native -pthread extend.cpp -o extend
./extend 29 2      # diameter, number of passes
```

- **Result:** for diameters 5 to 32, no pair with 10 points or more has fewer than 7 unmatched triples.
- **Agreement:** up to diameter 29, the number of pairs and the counts for 10 points or more match the first program (`../english_note/ex2.c`), which used another hash and another layout.
- **Exactness:** a hash only groups the candidates. Homometric sets always share the same hash, so none is missed. Each pair is then compared exactly.
- **Cost:** about 10 seconds for 29 and 4 minutes for 32, on two cores. Each step doubles the work. Use more passes to save memory (12 for diameter 32).

This is a finite computation, not a proof.

## Scale problem

`scale.cpp` is the same search with one more test. For each pair, it takes the greatest common divisor g of all sides of the unmatched triples. When g > 1, it checks that every point of the sets is a multiple of g (the sets start at 0).

```bash
g++ -O3 -march=native -pthread scale.cpp -o scale
./scale 31 4
```

- **Result:** for diameters 5 to 31, 73 pairs have g > 1, and in every one of them the sets are multiples of g. No counterexample.
- The statement now has a proof, checked in Lean: see the [scale lemma](../../notes/16_scale_lemma.md).

`ends.cpp` tests the stronger "ends lemma" of the same note on every position of every pair: 87,807 pairs of diameter 5 to 30, no violation. Output: `ends_output_5_to_30.txt`.
