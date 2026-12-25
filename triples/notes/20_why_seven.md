# Why seven? Some hypotheses

*Olivier Cedrati, with Claude (Anthropic). December 2026.*
*Status: the identity of section 1 is checked in Lean. Section 2 and the statement of section 3 are written proofs. The rest of section 3 and sections 4 and 5 are computations. Section 6 contains hypotheses only.*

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

The asymmetry of the tile is also divisible by D. The quotient has **only six terms**, all with coefficient −1:

⟨P⟩ − ⟨P°⟩ = −W D, with W = x²y + xy² + x/y + y/x + 1/(xy²) + 1/(x²y).

The two factors D cancel. By the factorization of the [main note](01_main_note.md), the difference in triples is, up to sign,

> **F = W (⟨N⟩ + ⟨N°⟩).**

N has four terms, whatever n. This is why the long middle leaves no trace.

**The count does not depend on n.** Every exponent of F has the form n u + v, where the coordinates of u are −1, 0 or 1 and those of v are at most 8 in absolute value. For n ≥ 17, terms with different u never meet, so the number of terms is the same for all n. A direct count gives 7 for n = 17 and for n = 10 to 16 ([program](../computations/three_point_factors/frozen_seven.py)). ∎

This is a second proof, independent of the one in Lean, that the family has exactly 7 unmatched triples.

> **Correction, 25 December 2026.** An earlier version presented the division by D as a special property of this tile. It holds for every P: for x = 1 we have z = 1/y, so ⟨P⟩ = P(1)P(y)P(1/y) = ⟨P°⟩, and the same for y = 1 and z = 1. What is special is that the quotient is so small, as the next section shows.

## 3. The tile is the smallest possible

For a polynomial P with integer coefficients and first and last coefficients equal to 1, write ⟨P⟩ − ⟨P°⟩ = −W_P D. Let ‖W_P‖ be the sum of the absolute values of the coefficients of W_P.

**Statement.** If P is not symmetric, then ‖W_P‖ ≥ 6. The tile P = 1 − y² + y³ reaches 6.

**Proof.** W_P does not change when x, y, z are permuted, nor when all three are inverted. These operations split the exponents into groups of 6 or 12, and the exponent 0 alone. So if ‖W_P‖ < 6, then W_P is a constant c. It is not 0, because P is not symmetric. The exponents of x in cD lie between −1 and 1. But the part of ⟨P⟩ − ⟨P°⟩ with x-exponent N = deg P is P(y) − y^N P(1/y), which is not 0, and N ≥ 2 because 1 + y is symmetric. This is a contradiction. ∎

**Computation.** Among 1,883 non-symmetric polynomials of degree at most 8 with small coefficients, only 1 − y² + y³ and its mirror reach 6. The next value is 12. A search aimed at the value 6 up to degree 31 finds no other ([programs](../computations/three_point_factors/README.md)).

**The gap is small too.** N vanishes at y = 1. With two terms, N = 1 − y^c, and ⟨N⟩ + ⟨N°⟩ = 0: a tiling without a gap gives no twins. N has four terms here.

## 4. Other tiles do worse

We tried every non-symmetric tile {0, a, b} with b ≤ 14, placed at 5 to 8 regular places with one inner place empty, and steps 1 to 7. The value 7 occurs only for {0, 1, 5}, its mirror {0, 4, 5} and their doubles, with the gap next to one end. The best other tile, {0, 2, 7}, gives 8, but only for the shortest tilings: with the same gap, longer ones give 13 ([program](../computations/three_point_factors/defect_tilings.py), [output](../computations/three_point_factors/defect_tilings_output.txt)).

## 5. All twins with a long full middle

We searched all sets made of a full middle and two arbitrary ends of at most 14 cells ([program](../computations/three_point_factors/long_middle.cpp), [output](../computations/three_point_factors/long_middle_output.txt)).

| Unmatched triples | Pairs found |
| --- | --- |
| **7** | **1: the family** |
| 8, 9 | none |
| 10 | 1: the tile {0, 1, 8} |
| 11 | none |
| 12 | 16 |

The middle has 22 cells here. Longer ends, or a middle with regular holes, are not covered. (*Update, 25 December 2026:* for exactly 7 unmatched triples, [note 24](24_long_middle_tiles.md) covers ends of any size, with a computer search.) For middles of period 2, 3 or 4, with 21 to 25 cells and ends of at most 9 cells, no pair has fewer than 18.

## 6. Hypotheses

1. **Tilings with a defect.** From 10 points up, every pair with exactly 7 unmatched triples is a tiling with one gap, possibly divided by a symmetric factor.
2. **The smallest tile wins.** Among tiles that cover all remainders modulo 3, {0, 1, 2} and {0, 2, 4} are symmetric and give no twins. The next ones are {0, 1, 5} and its mirror. This would be why the family is alone.
3. **7 is the price of one defect.** A perfect tiling has a regular middle. One gap costs at least 7 triples near the ends, whatever the length.
4. **Both pieces are minimal.** The family combines the smallest tile and a smallest gap. This would be why 7 is the lowest price for twins that can grow without limit. What is missing for a proof: larger pieces could cancel more when they are multiplied.
5. **Two separate worlds.** Up to 6 unmatched triples, the twins are products of two three-point sets, with 9 points ([note 19](19_six_triples.md), computer search). From 7 on, tilings with a defect appear, and they can grow without limit.

**How to refute them.** One pair with 10 points or more, 7 unmatched triples and no such tile would refute the first hypothesis. The [exhaustive search](../computations/extended_search/README.md) up to diameter 32 finds no pair outside the family.

**What a proof would give.** If hypothesis 1 holds, the uniqueness of the family becomes a comparison of tiles, and the number 7 gets a reason, not only a computation.
