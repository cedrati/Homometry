# Factors with t = 1

For [note 18](../../notes/18_three_point_factors.md).

- `norm_one.cpp`: among 1.4 million polynomials with end coefficients 1, those with t(P) = 1 are exactly the 1 + y^a + y^N ([output](norm_one_output.txt)).
- `factors.py`: for every pair in `pairs.txt` (all pairs with m ≤ 7 and diameter 10 to 23), the factorization with the smallest t(P) t(Q). Needs `sympy`. Each line of the [output](factors_output.txt) gives (n, m), the number of pairs, and the values (t(P), t(Q)) found.
- `defect_tilings.py`: tiles {0, a, b} placed regularly with one gap, for [note 20](../../notes/20_why_seven.md) ([output](defect_tilings_output.txt)).
- `frozen_seven.py`: the count of note 20, section 2 ([output](frozen_seven_output.txt)).
- `smallest_tile.py`, `smallest_tile_long.py`: the size of W for many tiles, note 20, section 3 ([output](smallest_tile_output.txt)).
- `long_middle.cpp`: all twins with a long full middle, note 20, section 5 ([output](long_middle_output.txt)). `./long_middle 9 4` also tries middles of period 2 to 4.

These are computations, not proofs.
