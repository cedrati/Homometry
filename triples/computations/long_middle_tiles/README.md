# Long full middle

For [note 24](../../notes/24_long_middle_tiles.md).

## The puzzle (section 5)

- `puzzle.cpp`: exact linear algebra modulo 2^61 - 1. Output for l = 5, s = 2: [`puzzle_output_l5_s2.txt`](puzzle_output_l5_s2.txt). Each solution appears twice there, once with a shift.
- `puzzle2.cpp`: a second method, faster, with random points. Outputs: [`l = 2 to 5`](puzzle2_output_l2_to_l5.txt) and [`l = 6, s = 1`](puzzle2_output_l6_s1.txt).
- `solver3.cpp`: a third method, modulo 2^61 - 1 but with exact decisions. Outputs: [`l = 1 to 4`](solver3_output_l1_to_l4.txt) and [`l = 5, s = 2`](solver3_output_l5_s2.txt).
- `solver4.cpp`: the same search with exact fractions (`-DRAT`). Outputs: [`l = 1 to 4`](solver4_rational_output_l1_to_l4.txt) and [`l = 5, s = 2`](solver4_rational_output_l5_s2.txt). It is too slow for l = 6.
- `solver8.cpp`: exact fractions again, with a faster first stage. Outputs: [`l = 2 to 5`](solver8_output_l2_to_l5.txt) and [`l = 6, s = 1`](solver8_output_l6_s1.txt).
- `factors_flint.py` (python-flint): factors and invariant products again, with another library ([output](factors_flint_output.txt)).
- `factors.py` (SymPy): factors of the three candidates ([output](factors_output.txt)).
- `invariant_products.py` (SymPy): every product of these factors, tested for invariance under the permutations of x, y, z ([output](invariant_products_output.txt)).
- `tile_solve.py` (SymPy): all tiles of degree 3 with W_b = ±W_P, for every shift ([output](tile_solve_output.txt)).

```bash
g++ -O3 -march=native puzzle2.cpp -o puzzle2
./puzzle2 4 0 0      # l = 4: every solution is "doubled"
./puzzle2 5 2 0      # about 2 minutes
./puzzle2 6 1 0      # about 10 minutes
g++ -O3 -march=native -DRAT solver4.cpp -o solver4
./solver4 5 2        # exact fractions, a few minutes
g++ -O3 -march=native -DRAT -pthread solver8.cpp -o solver8
for c in 12 8+4 6+6 4+4+4; do ./solver8 6 1 $c 8; done   # exact fractions, about 20 minutes
```

## At least 7 ([note 29](../../notes/29_at_least_seven.md))

- `multiple_of_6.py`: each step of the proof on 3,000 random pairs ([output](multiple_of_6_output.txt)).
- `./solver4 4 3` and `./solver4 5 1`: [output](solver4_rational_output_l5_s1.txt).
- `last_candidate.py` (SymPy): the last candidate is excluded ([output](last_candidate_output.txt)).

## All pairs with ends of at most 12 cells (section 8)

- `list_pairs.cpp`: the pairs, with a middle of [22](pairs_middle22.txt) and of [34](pairs_middle34.txt) cells: number of unmatched triples, then the two sets.
- `hypotheses.py` (SymPy): does the tile divide both ends? Also the hypotheses of Schinzel's theorem ([output](hypotheses_output.txt)).
- `conditions.py` (SymPy): the rules of the puzzle on these pairs ([output](conditions_output.txt)).
- `tile_norm.py`: the size of W for the best tiles ([output](tile_norm_output.txt)).
