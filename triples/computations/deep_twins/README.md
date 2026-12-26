# Deep twins

For [note 27](../../notes/27_deep_twins.md). Python 3.10 and nothing else, except the three C programs (gcc).

- `deep_twins.py` ([output](output.txt), up to width 23): the theorem on random stacks, the rule of faces for all pairs of sets with the same distances, two states against three, and the loops.
- `general_rule.py`: the counterexamples to the first conjecture, and the general rule ([output](general_output.txt)).
- `closed_words.c`: loops in two general matrices, up to 27 letters, against one use of the rule ([output](closed_words_output.txt)).
- `one_qubit.c`: words that one qubit cannot separate with certainty, up to 18 letters ([output](one_qubit_output.txt)).
- `loop_pairs.py`: 30 pairs of loops not explained by one use of the rule, and the cut that explains each of them ([output](loop_pairs_output.txt)).
- `all_stacks.c`: all the stacks up to 29 layers that transmit the same light.

```bash
python3 deep_twins.py                  # width 17, about a second
python3 deep_twins.py 23               # less than a minute, about 3 GB of memory
python3 general_rule.py                # the counterexamples, less than a second
gcc -O3 -march=native all_stacks.c -o all_stacks
./all_stacks 3 20 > families.txt       # a second; up to 29: about 1 minute and 5 GB
python3 general_rule.py levels         # one use is not always enough, a few minutes
python3 general_rule.py families.txt   # 5 seconds up to 20 layers; about an hour up to 29
gcc -O3 -march=native closed_words.c -o closed_words
./closed_words 12 20                   # a few seconds; up to 27: a few minutes
gcc -O3 -march=native one_qubit.c -o one_qubit -lm
./one_qubit 14 600                     # a few seconds; 18 with 200 settings: two minutes
```
