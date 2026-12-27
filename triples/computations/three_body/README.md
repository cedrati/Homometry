# Three-body energy of twins

For [note 32](../../notes/32_three_body_energy.md).

- `argon.py`: the family with seven triples, with the constants of argon ([output](argon_output.txt)).
- `order.py`: the numbers of the proof, in exact algebra ([output](order_output.txt)). Needs SymPy.
- `all_pairs.cpp`: all pairs of twins up to a given diameter ([output](all_pairs_output.txt)). It gives the difference `q` of the sums of $1/p^{3}$. A difference of zero is tested modulo two primes. The count of pairs where one list majorizes the other uses logarithms with a small tolerance; a second program with exact integers gives the same count, 6,590.

```bash
python3 argon.py
python3 order.py
g++ -O3 -march=native all_pairs.cpp -o all_pairs
./all_pairs 27                                   # about 15 seconds, 2 GB of memory
```
