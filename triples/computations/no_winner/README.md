# How many times does the winner change?

For [note 34](../../notes/34_no_winner_at_every_width.md). The signs are read on a grid of widths, so the counts are lower bounds, not proofs.

- `signs.cpp`: all pairs of twins up to a given diameter, groups of 3 ([output](signs_output.txt)).
- `check.py`: groups of 4 and 5, points in the plane and on a circle, and the example that shows that repetitions count ([output](check_output.txt)). For the plane, it compares the different lists of products found among sets with the same distances.

```bash
g++ -O3 -std=c++17 signs.cpp -o signs
./signs 27                                       # about 2 minutes
python3 check.py                                 # about 1 minute, needs numpy
```
