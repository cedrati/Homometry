# A second, separately written search: 4, 5 and 6 triples

The [first search](../six_triples/README.md) says that twins with 4, 5 or 6 unmatched triples have 9 points. Here is a second set of programs for the whole question.

**Result: the two searches agree.** The lists of possible configurations are the same, and all pairs have 9 points. There is no bound on the size and no unfinished case. So from 10 points up, **at least 7 triples are unmatched**, according to two separate searches.

| Step | Program | Outcome |
| --- | --- | --- |
| 1. All configurations of 3, 4, 5 or 6 triples | `families/g6.cpp`, then `prep.py` and `post.py` | 0, 3, 19 and 512 families ([4](families/out4.txt), [5](families/out5.txt), [6](families/out6.txt)); 7 minutes for 6 ([output](families/search_output.txt)) |
| 2. Same lists as the first search? | `compare.cpp` | Yes, in both directions ([output](compare_output.txt)). The first lists have 5, 22 and 3,131 lines, because they are cut differently |
| 3. All pairs of each new family | `convert.py`, then `pairs/sym.cpp` | 534 families, all closed, 9 points only ([output](pairs/output.txt)); less than a minute |
| 4. All pairs of each family of the first lists | `pairs/sym.cpp` | 3,158 families, all closed, 9 points only ([output](pairs/output_first_list.txt)); 3 minutes |

Steps 1 and 3 do not use the first search at all.

## Limits

- **Same author.** Both sets were written by Claude, in separate sessions. No human has checked them. It is a computer search, not a Lean proof.
- **Not fully blind.** The programs were written from the statements, without opening the first programs. But the author of the last version of `sym.cpp` saw section 2 of [note 19](../../notes/19_six_triples.md) by mistake. It says that the first search combines several equations. The rule below is of this kind. Its code and its proof were written separately.
- **Shared facts.** Both searches use the equality of sides, the parity rule and the ends lemma (Lean), and [note 17](../../notes/17_identical_ends.md) (written proof).
- Step 2 is a test on random points, modulo a prime. The result does not depend on it.

## How it differs

**Step 1.** The equality of the sides matches the 18 sides of $A$ with those of $B$. This is a graph with 12 vertices, one for each triple, and three edges at each vertex. There are 61 such graphs, up to symmetry. For each one, the program chooses the longest side of each triple, then follows the parity rule. All rejections use integers only.

**Step 3.** Both sets are built from their two ends inwards, for all values of the parameters at once. When a comparison is undecided, the domain is cut in three: smaller, equal, larger.

**The rule that closes the long blocks.** For each known layer $i$, note 17 gives $S_{i}A + S_{i}'A^{\ast} - R_{i}B - R_{i}'B^{\ast} = T_{i}$, where all the coefficients are known. Take $r + 1$ layers, and $r$ of the four columns of coefficients. Let $c_{i}$ be the signed minors of size $r$.

- For the $r$ chosen columns, the sum of $c_{i}$ times the column is 0: it is a determinant with two equal columns.
- Suppose that it is also 0 for the other columns. Then $\sum c_{i}T_{i} = 0$ for any pair of twins.
- So if $\sum c_{i}T_{i}$ has a term that nothing can cancel, there is no pair.

The program checks both conditions on the exact expansion, for all values of the parameters.

## Controls

- **Another order of the cases.** `families/g6b.cpp` gives the same 512 families.
- **Another program for 4 and 5.** `families/cones5.cpp` gives the same 3 and 19 families.
- **Small gaps, without any of this.** `families/brute6.cpp` lists all solutions of the two rules with gaps up to 9: 349 for 6 triples, all in the list.
- **Real twins, step 1.** The 16, 4 and 496 configurations with 4, 5 and 6 triples of the pairs up to diameter 21 are in the lists (`twins.cpp`, `control.py`).
- **Real twins, step 3.** `sym.cpp` finds again the 373 pairs up to diameter 20 with at most 12 unmatched triples, and nothing else (`ctrl_sym.py`). These include pairs with 10 points and more: the program can see them.

## Run

```bash
g++ -O3 -march=native compare.cpp -o compare
cd families
g++ -O3 -march=native -std=c++17 g6.cpp -o g6
./g6 6 raw6.txt && python3 prep.py 6 pieces6.txt raw6.txt     # 7 minutes; g6 adds to raw6.txt if it exists
python3 post.py 6 new6.txt pieces6.txt                        # 7 minutes; gives out6.txt
cd ..
./compare 6 ../six_triples/families6.txt families/out6.txt 10 # 6 minutes
for m in 4 5 6; do python3 convert.py families/out$m.txt; done > lists.txt
cd pairs
g++ -O3 -march=native -std=c++17 sym.cpp -o sym
./sym 30 < ../lists.txt
cat ../../six_triples/families{4,5,6}.txt | ./sym 30
g++ -O3 -std=c++17 -DMDV=24 sym.cpp -o sym24 && g++ -O2 -std=c++17 gen.cpp -o gen
./gen 20 > pairs20.txt && python3 ctrl_sym.py pairs20.txt 12 30
```
