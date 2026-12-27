# Which twin has the larger sum?

For [note 33](../../notes/33_who_wins.md).

- `check.py`: the identity, the theorem on 4,000 random pairs, the formula for $s = 2$, and an example where the rule fails below 1 ([output](check_output.txt)).
- `all_pairs.cpp`: all pairs of twins up to a given diameter ([output](all_pairs_output.txt)). It compares the sign for 16 powers from 1 to 9. The first line gives, for each size $n$, the pairs with a constant sign and all pairs. A tie is not counted as a change of sign.

```bash
python3 check.py                                 # less than one minute
g++ -O2 all_pairs.cpp -o all_pairs
./all_pairs 27                                   # about 2 minutes
```
