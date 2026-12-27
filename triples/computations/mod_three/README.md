# Counting modulo 3, and the axes

For [note 30](../../notes/30_counting_by_three.md).

- `mod_three.py`: the theorem on all pairs of twins up to diameter 23 ([output](mod_three_output.txt)).
- `axes.c`: products of two polynomials with at most 6 unmatched triples, with empty axes or not ([output](axes_output.txt)).
- `axes_check.py`: the same counts from the definition, up to degree 8 ([output](axes_check_output.txt)). They agree with `axes.c`. Also the counterexamples to the first form of the conjecture.
- `axes_sparse.c`: a second search, among sparse polynomials of larger degree ([output](axes_sparse_output.txt)).
- `rings.py`: the statements of section 5 on random products, and the number $J$ on all pairs of twins up to diameter 21 ([output](rings_output.txt)).
- `price.py`: the shortcut of section 2, and the bounds given by one point, section 6 ([output](price_output.txt)). Needs NumPy.
- [`more_search/`](more_search/README.md): a further search for exceptions to Conjecture 3.

```bash
python3 mod_three.py 23        # about 30 seconds
gcc -O3 -march=native axes.c -o axes
./axes 11 0 1                  # degree at most 11, coefficients 0 and 1: about 90 seconds
./axes 8 0 1                   # to compare with the next line
python3 axes_check.py 8        # about 30 seconds
gcc -O3 -march=native axes_sparse.c -o axes_sparse
for mode in 14 4 6; do ./axes_sparse $mode 300 0; ./axes_sparse $mode 300 1; done   # about one minute
```
