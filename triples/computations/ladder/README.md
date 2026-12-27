# The ladder, and the copies

For [note 35](../../notes/35_a_ladder_of_winners.md).

- `pairs.cpp`: writes all pairs of twins up to a given diameter.
- `ladder.cpp`: the inequalities of section 1 on each pair ([output](ladder_output.txt)). The changes of sign of the powers, of the exponential and of the bell are read on grids: they are lower bounds.
- `exact.py`: the changes of sign of $G$, with exact integers ([output](exact_output.txt)).
- `copies.cpp`: how many copies does the test need? ([output](copies_output.txt)) It works in high precision, not exactly. The first line of totals says 6,586 pairs with one copy, not 6,590: in 4 pairs a partial product is the same on both sides, and the program does not decide. `exact.py` does. These 4 pairs are then counted with 2 copies (895 instead of 891).

```bash
g++ -O3 -std=c++17 pairs.cpp -o pairs && ./pairs 27 > pairs.txt        # less than one minute
g++ -O3 -std=c++17 ladder.cpp -o ladder && ./ladder pairs.txt          # about 5 minutes
python3 exact.py pairs.txt                                             # a few seconds
g++ -O3 -std=gnu++17 copies.cpp -lquadmath -o copies && ./copies pairs.txt 5   # about 9 minutes, several GB of memory
```
