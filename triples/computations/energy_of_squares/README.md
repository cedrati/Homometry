# The energy of squares, and two kinds of witness

For [note 31](../../notes/31_energy_of_squares.md). The pairs of twins are always listed by the program itself.

- `energies.cpp`: smallest energies for all pairs up to a given diameter, section 2 ([output](energies_output.txt)).
- `ceilings.py`: ceilings of the simple witnesses, section 3 ([output](ceilings_output.txt)).
- `simple_witness.py`: search for a simple witness, section 3 ([output](simple_witness_output.txt)). The list of twins is only used to compare.
- `independent.py`: are the vectors of the pairs independent? Section 4 ([output](independent_output.txt)).
- `squares_witness.py`: search for a witness with squares, section 4 ([output](squares_witness_output.txt)). It needs `elim`. The line "doubtful fractions" must say 0; otherwise the result is wrong. This is what happens for $n = 8$, $D = 13$. For $n = 10$, $D = 15$, 10,745 unknowns remain, against 336 for $n = 7$, $D = 12$, and 7 GB of memory are not enough.
- `reading.py`: the solution at 9 points, section 5 ([output](reading_output.txt)). Needs `elim`.

The bounds are numerical: a solver finds them with a small error. They are not proofs.

```bash
pip install numpy scipy scs                      # we used SCS 3.4
g++ -O3 -march=native energies.cpp -o energies
g++ -O3 -march=native elim.cpp -o elim
./energies 27                                    # about 15 seconds, 2 GB of memory
python3 ceilings.py 10 15 21
python3 independent.py 10,15 12,19
python3 simple_witness.py 9 11 "1,2;1,3" 20
python3 squares_witness.py 7 12 "0,0" 20         # about 2 minutes
python3 reading.py 9 11 "1,2" 10
```
