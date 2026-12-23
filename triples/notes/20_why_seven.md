# Why seven? Some hypotheses

*Olivier Cedrati, with Claude (Anthropic). December 2026.*
*Status: the identity of section 1 is checked in Lean. Section 2 is a written proof. Section 3 is a computation. Section 4 contains hypotheses only.*

The [family with seven triples](04_seven_triples_family.md) has twins A and B of every size n ≥ 10. This note looks for the reason behind the number 7.

## 1. The family is a tiling with one gap

Write A(y) for the sum of y^a over a in A. For every n ≥ 10,

> (1 − y³) A(y) = (1 + y + y⁵) (1 − y^(n−3) + y^n − y^(n+3)),
>
> (1 − y³) B(y) = (1 + y⁴ + y⁵) (1 − y^(n−3) + y^n − y^(n+3)).

This is `Brique.pavage`, checked in [Lean](../lean/README.md).

**When n is a multiple of 3**, this says that A is made of copies of the tile {0, 1, 5}, placed at 0, 3, 6, …, n − 6 and n: **the place n − 3 is left empty**. For n = 12:

{0, 1, 5} + {0, 3, 6, 12} = {0, 1, 3, 4, 5, 6, 7, 8, 11, 12, 13, 17}.

B uses the mirror tile {0, 4, 5} at the same places. The numbers 0, 1 and 5 leave the three possible remainders modulo 3, so the copies fit together and fill the middle.

**For the other sizes** the tile is hidden. Since 1 + y + y⁵ = (1 + y + y²)(1 − y² + y³), we get A = PQ with

P = 1 − y² + y³ and Q = N / (1 − y), where N = 1 − y^(n−3) + y^n − y^(n+3),

and B = P\* Q, with P\* = 1 − y + y³.

## 2. Why the 7 never moves

Write D = (1 − x)(1 − y)(1 − z), with xyz = 1, and ⟨P⟩ = P(x)P(y)P(z). Reversing 1 − y changes the sign of D. So

⟨Q⟩ − ⟨Q°⟩ = (⟨N⟩ + ⟨N°⟩) / D.

The tile is remarkable: its own asymmetry is divisible by D, and the quotient has **only six terms**, all with coefficient −1:

⟨P⟩ − ⟨P°⟩ = −W D, with W = x²y + xy² + x/y + y/x + 1/(xy²) + 1/(x²y).

The two factors D cancel. By the factorization of the [main note](01_main_note.md), the difference in triples is, up to sign,

> **F = W (⟨N⟩ + ⟨N°⟩).**

N has four terms, whatever n. This is why the long middle leaves no trace.

**The count does not depend on n.** Every exponent of F has the form n u + v, where the coordinates of u are −1, 0 or 1 and those of v are at most 8 in absolute value. For n ≥ 17, terms with different u never meet, so the number of terms is the same for all n. A direct count gives 7 for n = 17 and for n = 10 to 16 ([program](../computations/three_point_factors/frozen_seven.py)). ∎

This is a second proof, independent of the one in Lean, that the family has exactly 7 unmatched triples.

## 3. Other tiles do worse

We tried every non-symmetric tile {0, a, b} with b ≤ 14, placed at 5 to 8 regular places with one inner place empty, and steps 1 to 7. The value 7 occurs only for {0, 1, 5}, its mirror {0, 4, 5} and their doubles, with the gap next to one end. The best other tile, {0, 2, 7}, gives 8 ([program](../computations/three_point_factors/defect_tilings.py), [output](../computations/three_point_factors/defect_tilings_output.txt)).

## 4. Hypotheses

1. **Tilings with a defect.** From 10 points up, every pair with exactly 7 unmatched triples is a tiling with one gap, possibly divided by a symmetric factor.
2. **The smallest tile wins.** Among tiles that cover all remainders modulo 3, {0, 1, 2} and {0, 2, 4} are symmetric and give no twins. The next ones are {0, 1, 5} and its mirror. This would be why the family is alone.
3. **7 is the price of one defect.** A perfect tiling has a regular middle. One gap costs at least 7 triples near the ends, whatever the length.
4. **Two separate worlds.** Up to 6 unmatched triples, the twins are products of two three-point sets, with 9 points ([note 19](19_six_triples.md), computer search). From 7 on, tilings with a defect appear, and they can grow without limit.

**How to refute them.** One pair with 10 points or more, 7 unmatched triples and no such tile would refute the first hypothesis. The [exhaustive search](../computations/extended_search/README.md) up to diameter 32 finds no pair outside the family.

**What a proof would give.** If hypothesis 1 holds, the uniqueness of the family becomes a comparison of tiles, and the number 7 gets a reason, not only a computation.
