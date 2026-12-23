# Why seven? Some hypotheses

*Olivier Cedrati, with Claude (Anthropic). December 2026.*
*Status: section 1 is a computation. Section 2 contains hypotheses only: nothing there is proved.*

The [family with seven triples](04_seven_triples_family.md) has twins of every size from 10 points up. This note looks for the reason behind the number 7.

## 1. What we observe

**The family is a tiling with one gap.** When n is a multiple of 3, set A is made of copies of the tile {0, 1, 5}, placed at 0, 3, 6, 9, …, with **the second to last place left empty**. For n = 12 the places are 0, 3, 6, 12:

{0, 1, 5} + {0, 3, 6, 12} = {0, 1, 3, 4, 5, 6, 7, 8, 11, 12, 13, 17}.

The numbers 0, 1 and 5 leave the three possible remainders modulo 3, so the copies fit together and fill the middle. B is the same construction with the places reversed. This gives 7 unmatched triples for n = 12, 15, …, 27.

**For other sizes the tile is hidden.** We have (1 + y + y²)(1 − y² + y³) = 1 + y + y⁵. For every n from 10 to 40, A = PQ and B is PQ° up to a shift, with P = 1 − y² + y³. So the same tile appears, divided by the symmetric factor 1 + y + y².

**Other tiles do worse.** We tried every non-symmetric tile {0, a, b} with b ≤ 14, placed at 5 to 8 regular places with one inner place empty, and steps 1 to 7. The value 7 occurs only for {0, 1, 5}, its mirror {0, 4, 5} and their doubles, with the gap next to one end. The best other tile, {0, 2, 7}, gives 8.

Program: [`defect_tilings.py`](../computations/three_point_factors/defect_tilings.py), [output](../computations/three_point_factors/defect_tilings_output.txt).

## 2. Hypotheses

1. **Tilings with a defect.** From 10 points up, every pair with exactly 7 unmatched triples is a tiling with one gap, possibly divided by a symmetric factor.
2. **The smallest tile wins.** Among tiles that cover all remainders modulo 3, {0, 1, 2} and {0, 2, 4} are symmetric and give no twins. The next ones are {0, 1, 5} and its mirror. This would be why the family is alone.
3. **7 is the price of one defect.** A perfect tiling has a regular middle. One gap costs 7 triples near the ends, whatever the length.
4. **Two separate worlds.** Up to 6 unmatched triples, the twins are products of two three-point sets, with 9 points ([note 19](19_six_triples.md), computer search). From 7 on, tilings with a defect appear, and they can grow without limit.

**How to refute them.** One pair with 10 points or more, 7 unmatched triples and no such tile would refute the first hypothesis. The [exhaustive search](../computations/extended_search/README.md) up to diameter 32 finds no pair outside the family.

**What a proof would give.** If hypothesis 1 holds, the uniqueness of the family becomes a comparison of tiles, and the number 7 gets a reason, not only a computation.
