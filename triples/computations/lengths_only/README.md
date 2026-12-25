# When only lengths are known

For [note 21](../../notes/21_lengths_only.md). These are computations, not proofs.

| Program | What it does | Time |
| --- | --- | --- |
| `clock.cpp` ([output](clock_output.txt)) | All subsets of the clocks with 6 to 30 positions. `n9:4` means 4 pairs of 9 points with the same triangles | 1 minute |
| `cube3.cpp` ([output](cube3_output.txt)) | All subsets of the 3 × 3 × 3 grid | 5 seconds |
| `cube4.cpp` ([output](cube4_output.txt)) | All subsets of the 4 × 4 × 4 grid with 4 to 8 points | 3 minutes, 2 GB of memory |
| `hypercube.py` ([output](hypercube_output.txt)) | Checks the construction of section 4 for k = 3, 4, 5 | seconds |
| `network.py` ([output](network_output.txt)) | Two networks of 8 cities: groups of cities, best trips | seconds |
| `spacetime.cpp` ([output](spacetime_output.txt)) | Square grids, in the plane and in space-time | 1 minute |
| `rings.py` ([output](rings_output.txt)) | Two kinds of published pairs, on 36 and 154 positions, that 4-point shapes do not separate | 1 minute |
| `seven_points.cpp` ([output](seven_points_output.txt)) | Note 26: a pair on 15,120 positions, tested on random patterns of 5 to 8 points | 1 minute |
| `clock_figure.py` | Draws the figure of the note | |

```bash
g++ -O3 -march=native clock.cpp -o clock && ./clock 6 30
g++ -O3 -march=native cube3.cpp -o cube3 && ./cube3
g++ -O3 -march=native cube4.cpp -o cube4 && ./cube4 4 8
python3 hypercube.py
python3 network.py
python3 rings.py
g++ -O3 -march=native spacetime.cpp -o spacetime && ./spacetime 5 1 12 && ./spacetime 5 -1 12
```

**Reliability.** On clocks, only subsets with at most half of the positions are searched. This is enough: the shapes of a set determine those of its complement. In the grids, shapes are compared through 64-bit fingerprints. Two equal lists always have equal fingerprints, so the answer "none" for 4-point shapes cannot come from a collision.
