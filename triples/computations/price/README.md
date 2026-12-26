# The price of a twin

For [note 25](../../notes/25_price_of_a_twin.md). These are computations; the theorem is in Lean ([`Prix`](../../../Lean/Homometry/Price/Prix.lean), [`Minimum`](../../../Lean/Homometry/Price/Minimum.lean)).

- `price.py` (needs NumPy): price of the family, the pairs at the lowest price, all sets with a twin up to width 17, and how often the test answers ([output](price_output.txt)).
- `price_and_seven.py` (needs NumPy and SymPy): is the price linked to the number of unmatched triples? Not enough to explain 7 ([output](price_and_seven_output.txt)).

```bash
python3 price.py             # about 5 seconds
python3 price_and_seven.py   # about 15 seconds
```
