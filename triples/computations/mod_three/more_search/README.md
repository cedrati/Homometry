# A further search for exceptions to Conjecture 3

For [note 30](../../../notes/30_counting_by_three.md), section 4. The first and last coefficients are 1.

- `struct.c` (family 1 to 7): 109,893,536 products built on purpose, for example with cyclotomic factors.
- `anneal.c`: guided random search, 265,140,000 steps. "Energy" is the sum of the absolute values, with a penalty on the axes. For most seeds the weight 9 is forbidden, and the best energy is then 168, that is $m = 7$. Seeds 15, 16 and 23 allow it.
- [`output.txt`](output.txt): what they printed. **No exception.**
- [`m7.txt`](m7.txt): the 22 products found with $m = 7$. `verify.py` computes them again from the definition.

```bash
gcc -O3 -march=native struct.c -o struct -lm && ./struct 1 95
gcc -O3 -march=native anneal.c -o anneal -lm && ./anneal 11 90 10 20 2 0 0
python3 verify.py < m7.txt
```

The searches stop after a time limit, so the numbers can change from one machine to another.
