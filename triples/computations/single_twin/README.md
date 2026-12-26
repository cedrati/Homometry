# Only one twin

For [note 23](../../notes/23_single_twin.md). These are computations; the proof is in Lean ([`UnJumeau.lean`](../../../Lean/Homometry/SevenTriples/UnJumeau.lean)).

- `single_twin.py` (needs SymPy): the product and the four-point step, for n = 10 to 200; then the number of non-reciprocal factors of A, for n = 10 to 40 ([output](single_twin_output.txt)).
- `twin_count.cpp`: all sets with the distances of A, up to a shift and a flip, for n = 10 to 40. It does not use the proof ([output](twin_count_output.txt)).

```bash
python3 single_twin.py                       # about 30 seconds
g++ -O2 twin_count.cpp -o twin_count
./twin_count
```
