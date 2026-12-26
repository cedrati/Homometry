# Deep twins

For [note 27](../../notes/27_deep_twins.md). `deep_twins.py` needs Python 3.10 and nothing else ([output](output.txt), up to width 23).

It tests the theorem on random stacks, compares the rule with a full calculation of light for all pairs of sets with the same distances, and compares two states with three.

```bash
python3 deep_twins.py        # width 17, about a second
python3 deep_twins.py 23     # less than a minute, about 3 GB of memory
```
