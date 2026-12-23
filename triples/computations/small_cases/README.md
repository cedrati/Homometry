# Pairs with 4 or 5 unmatched triples

**Result: they all have 9 points.** So from 10 points up, at least 6 triples are unmatched. This is a computer search based on [note 16](../../notes/16_scale_lemma.md) and [note 17](../../notes/17_identical_ends.md), not a formal proof.

## Steps

1. **Lists.** `isolated.txt` has the 22 isolated configurations (3 with 4 triples, 19 with 5), and `families.txt` the 11 two-parameter families (5 and 6). They come from [`m4_m5`](../m4_m5/), where `exact.cpp` certifies every rejected case with integers.
2. **Isolated configurations.** `iso.cpp` searches every pair from the two ends inwards. Eight configurations come from actual pairs, all with 9 points. The other 14 never occur.
3. **Families.** `famsearch.cpp` treats all values of the parameters at once: positions are linear forms, and the domain is cut whenever an order changes. All 11 families end, with 9 points only.
4. **Special directions.** The 53 directions where the domain is cut are searched one by one: 9 points only.

```bash
g++ -O3 iso.cpp -o iso && ./iso < isolated.txt
g++ -O3 famsearch.cpp -o famsearch
./famsearch 200 100000 < families.txt > cones.txt      # step 3, also writes prunings.txt
python3 exact_prunings.py families.txt > rays.txt      # exact certificates for step 3, list of directions
./famsearch 0 5000000 families.txt < rays.txt          # step 4
```

## Why it used to stop

When one gap is tiny, A and B can share long identical ends, and the number of cases exploded. All the equations share the same unknowns, and checking that they are compatible removes these cases (note 17).

`famsearch.cpp` tests this modulo a prime. In step 3, `exact_prunings.py` replaces each test by an exact identity between polynomials. In step 4 no replacement is needed: a true solution stays a solution modulo a prime, so none can be lost.

## Controls

- `control.py` gives the program the unmatched triples of each of the 1,846 homometric pairs up to diameter 21, with 6 to 18 points. It finds every pair again. To run it, build `famsearch.cpp` as `ctl` with every pair printed (replace `if(n>9||found[n]==1)` by `if(1)`).
- On 98 members of the families with diameter at most 34, `iso.cpp`, which does not use the new test, gives the same answer.
- On the 22 isolated configurations, both programs agree.
- On all 53 special directions (diameters 5 to 35), `iso.cpp` gives the same answer. It uses neither the ends lemma nor the compatibility test ([configurations](rays_as_configurations.txt), [output](rays_iso_output.txt)).
- `second.py` is a second program for the 11 families, written from the notes in exact arithmetic, with no modular test. It ends on all 11 families, with 9 points only. It compares fewer positions, so it needs only 34 special directions, all among the 53. Run `python3 second.py families.txt second_rays.txt`; output in `second_output.txt`.
- No limit was reached: `families_output.txt` and `rays_output.txt` contain no `STOP` and no `LIMIT`. `famsearch.cpp` now also prints `INCOMPLETE` and returns an error if one is reached.

## Limits

These programs do not handle 6 unmatched triples. `m4_m5/exact.cpp` stores the sides in a format that is too small beyond 5 triples, and its first phase becomes too slow. `famsearch.cpp` only treats two parameters, while 6 triples need up to four: two gaps for P and two for MQ in Theorem 4 of the main note.

Both programs were written by the same author (Claude) and rely on the ends lemma, which is [checked in Lean](../../lean/README.md). ChatGPT reviewed the proofs of note 17 and `famsearch.cpp`, found no error, and reports that its own enumeration confirms five special directions of family 1. No human has checked this work.
