# Twins by moving a part

For [note 22](../../notes/22_moved_part.md). These are computations, not proofs.

- `moved.cpp`: all twins obtained by moving three points {0, a, b}, within limits. Outputs: number of pairs for each size and number of unmatched triples, [without](output_coprime.txt) and [with](output_common_divisor.txt) a common divisor of a and b. The pairs with 7 to 9 are in [`pairs_up_to_9.txt`](pairs_up_to_9.txt).
- `which_part.py`: for a list of pairs, the smallest part that has moved ([output](which_part_output.txt)). "NO" means that no part works. The list comes from [`six_triples/first_attempt`](../six_triples/first_attempt/README.md), with every pair printed.

```bash
g++ -O3 -march=native moved.cpp -o moved
./moved 12 46 > pairs.txt        # 1 to 2 minutes; the table goes to the error output
./moved 14 42 x > pairs2.txt
```
