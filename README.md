<p align="center">
  <img src="assets/twins.svg" alt="Two clock faces with points at 0, 1, 4, 6 and at 0, 1, 3, 7. The shapes differ, but both contain each distance from 1 to 6 exactly once." width="820">
</p>

<h1 align="center">Homometry</h1>

<p align="center"><b>What can you rebuild when all you know is the distances?</b></p>

<p align="center">
  <a href="triples/README.md">The main result</a> ·
  <a href="triples/notes/01_main_note.pdf">Read the paper (PDF)</a> ·
  <a href="Lean/README.md">Lean proofs</a> ·
  <a href="#try-it-in-10-seconds">Try it</a>
</p>

---

Pick some points. Write down every distance between them, then throw the points away. Can you get them back?

**Not always.** Some sets are *homometric*: they have exactly the same distances, yet different shapes. Think of them as twins. This matters wherever only distances can be measured. In crystallography, for example, X-ray intensities reveal the differences between atom positions, not the positions themselves.

This repository asks: **how much more do you need to see to tell the twins apart?**

## The answer: look at three points at a time

Instead of pairs, compare **triples**: patterns of three points, such as "a gap of 1, then a gap of 5". The order of the two gaps does not matter.

> **Theorem.** Take two sets of whole numbers with the same size and the same distances. Either all their triples match, or **at least 4** triples of one set are missing from the other.

If all the triples match, the two sets are the same up to a shift or a flip. So twins always give themselves away at least four times. And you cannot do better than 4:

<p align="center">
  <img src="assets/record_pair.svg" alt="Two sets of nine points with the same 36 distances. Of their 84 triples, only four differ." width="820">
</p>

The theorem is checked by the [Lean 4](https://lean-lang.org) proof assistant, with no gaps and no added axioms.

## Try it in 10 seconds

```bash
python3 demo.py
```

```text
A  ● ● ● ● ● · ● ● ● · · ●
B  ● ● · · ● ● ● ● ● ● · ●

Same shape, even after a flip?  False
Same distances?                 True
Triples that differ:            4 out of 84
```

Change the points in [`demo.py`](demo.py) and hunt for your own twins.

## What we know, and what we don't

| Statement | Status |
| --- | --- |
| Twins differ in at least 4 triples | ✅ Proved in Lean |
| For every size from 10 points up, some twins differ in exactly 7 triples ([the family](triples/notes/04_seven_triples_family.md)) | ✅ Proved in Lean |
| If all triples match, the sets are the same up to a shift or a flip | 📚 Already known |
| If the unmatched triples are all multiples of one number, so are the twins ([scale lemma](triples/notes/16_scale_lemma.md)) | ✅ Proved in Lean |
| From 10 points up, twins always differ in at least 7 triples ([how](triples/notes/19_six_triples.md)) | 💻 **Computer search, done twice.** Two separately written sets of programs [agree](triples/computations/independent_check/README.md), for any size. Both are by Claude, and no human has checked them |
| This family is a tiling with one gap, for every size | ✅ Proved in Lean |
| In this family, each set has exactly one twin ([how](triples/notes/23_single_twin.md)) | ✅ Proved in Lean |
| With the classical force between three atoms (Axilrod and Teller), the same twin of this family always has the lower energy, for every size ([how](triples/notes/32_three_body_energy.md)) | ✅ Proved in Lean. New, to our knowledge |
| For twins made by adding, or subtracting, two sets that lean to the same side, the winner is always the same, for all powers from 1 up ([how](triples/notes/33_who_wins.md)) | ✅ Proved in Lean. New, to our knowledge |
| With a bell-shaped weight on the product of the three distances, neither twin wins at every width ([how](triples/notes/34_no_winner_at_every_width.md)) | ✅ Proved in Lean. A short remark, close to known results |
| When one twin wins for every power, a finite computation on several copies of the lists can prove it ([how](triples/notes/35_a_ladder_of_winners.md)) | ✅ The test and an example are proved in Lean. That enough copies always work is a published theorem |
| When the middle is full and long, we know why at least 7: 2 small triples, and 5 large ones that pay for them ([how](triples/notes/29_at_least_seven.md)) | 💻 **Written proof with a small computer search.** Its main theorem is checked in Lean |
| It is the only one with exactly 7 when the middle is full and long ([how](triples/notes/24_long_middle_tiles.md)) | 💻 **Written proof that rests on a computer search.** No one else has reproduced it |
| A number read from the distances can tell that a set has no twin ([how](triples/notes/25_price_of_a_twin.md)) | ✅ Proved in Lean, assuming a theorem of Smyth (1971) |
| On a clock, looking at 7 points at a time is not always enough ([how](triples/notes/26_twelve_points.md)) | ✅ Proved in Lean |
| On a clock, looking at 12 points at a time is always enough ([how](triples/notes/26_twelve_points.md)) | ✅ Proved in Lean, assuming a theorem of Pebody (2004). 📚 Already known |
| Some twins stay invisible to light, even with all its bounces ([how](triples/notes/27_deep_twins.md)) | ✅ Proved in Lean for the transmitted light |
| One rule, repeated if needed, finds all of these pairs, for two materials and equal crossing times | ❓ **Our conjecture, second version.** The first one was wrong. No exception among all stacks up to 29 layers. The rule itself was [already known for knots](https://arxiv.org/abs/2105.13897) (Lawrence and Rosenstein, 2021) |
| From 10 points up, this family is the only one with exactly 7, up to scaling | ❓ **Our conjecture.** No exception known |
| From 10 points up, twins differ in exactly 7 triples, or in at least 10. Two exceptions: 9 with 12 points, 8 with 15 points ([how](triples/notes/22_moved_part.md)) | ❓ **Our conjecture.** No other exception found |

**Want a challenge?** Check the search for 7 with your own program, or prove one of the last three lines. Or break them.

## A family that always stops at 7

From 10 points up, there are twins of every size that differ in **exactly 7** triples. Ten points or a billion, the count never moves. Why?

**Because they are a tiling with one gap.** Take the tile {0, 1, 5}. Place a copy every 3 steps, and leave the second to last place empty:

```text
{0, 1, 5} + {0, 3, 6, _, 12}  =  0 1 3 4 5 6 7 8 11 12 13 17
```

Its twin uses the mirror tile {0, 4, 5}. The copies fit together and fill the middle, so only the ends can tell the twins apart. When the size is not a multiple of 3, the same tile is there, but hidden. [Read why it gives 7](triples/notes/20_why_seven.md).

**And each set has only one twin.** Whatever the size, no third set has the same distances. The proof brings the whole question down to placing four points. [Read the proof](triples/notes/23_single_twin.md).

### The ghost point

Each triple has two gaps, so it is a point on a grid of hexagons. This grid has 12 symmetries, and they all turn around one centre. That centre stands for a triple with no size: three points in one place.

> **The centre is the only point that every symmetry leaves in place, and it is always empty.**

Nothing is there, yet everything turns around it. These 12 symmetries are the key to the main theorem behind this fact: with a long full middle, twins always differ in at least 7 triples. [Read the proof](triples/notes/29_at_least_seven.md).

## Twins have a minimum price

Every set of points has a "price", a number that can be computed from its distances alone. **A set that has a twin always costs at least 1.7548…** This is the square of the plastic number, 1.3247…, which the architect Hans van der Laan used for his proportions. Some twins cost exactly that. So below this price, the distances are enough: no twin can exist.

The price does not explain the number 7, and above 1.7548… it says nothing. [Read the note](triples/notes/25_price_of_a_twin.md).

## What twins can do: two quasicrystals, one X-ray picture

These twins also live in a sister project, [Cedra](https://github.com/cedrati/cedra). Used as windows, they draw **two different quasicrystals with exactly the same diffraction**. They can share 98 % of their points, or more, and diffraction still cannot tell them apart. Three points at a time can. [See the picture and the proof](https://github.com/cedrati/cedra/blob/main/docs/homometric-twins.md). The principle is due to Baake and Grimm (2007).

## Twin knots: a conjecture that fails

Knots have twins too: different knots with the same Jones polynomial. In another sister project, [Jones rational coincidences](https://github.com/cedrati/jones-rational-coincidences), we give two knots that the two moves of Lawrence and Rosenstein (2021) do not explain. So their conjecture, as stated on arXiv, is false. The proof is written, and one step is checked in Lean. **No human has reviewed it yet.**

## Deep twins: what light cannot see either

X-rays bounce once. Visible light bounces many times inside a stack of thin layers, and it tells most twins apart. **But not all.** Repeat the same block at some distances, then at the opposite distances: the light that comes out is exactly the same.

<p align="center">
  <img src="assets/deep_twins.svg" alt="Top: the same block of layers repeated at distances 1, 4, 2 and at distances 2, 4, 1. Bottom: two states joined by a trip there and back, and three states in a loop." width="820">
</p>

The reason goes beyond light. **A system with two states never sees this change of order. With three states, a loop can show it.** This is also why pairs of points miss the twins and triples catch them: pairs are loops with two steps, triples are loops with three. [Read the note](triples/notes/27_deep_twins.md).

## And in space?

On a line, three points at a time always tell twins apart. In the plane or in space, if we only know **lengths**, this fails:

<p align="center">
  <img src="assets/clock.svg" alt="Two clocks with 18 positions and 9 points each. One point moves, and it sees the others at the same distances, 1 to 8." width="640">
</p>

One point moves, and it still sees the others at 1, 2, …, 8 steps. The two figures have the same distances **and the same triangles**, yet they are different. Four points at a time tell these two apart, but not always: on a clock with 36 positions, two different sets share all their groups of four ([published in 2011](https://core.ac.uk/download/47721109.pdf)). Larger pairs need eight points at a time ([2026](https://arxiv.org/abs/2607.26984); we give one with 15,120 positions, checked in Lean).

**On a clock, the right number is between 8 and 12.** We do not know which ([why](triples/notes/26_twelve_points.md)). When the dimension grows, the number of points needed grows too: no fixed number works for all dimensions. The example of the clock is checked in Lean. [Read the note](triples/notes/21_lengths_only.md).

## How the proof works

```mermaid
flowchart TD
    A["Same distances"] --> B["Cancel the triples<br/>that match"]
    B --> C["A parity rule limits<br/>what can be left"]
    C --> D["1, 2 or 3 left over?<br/>Impossible"]
    D --> E["So 0,<br/>or at least 4"]
```

The case of 3 leftover triples splits into 7,560 systems of equations. A certificate rules out every one of them, and Lean checks it line by line. The [step-by-step note](triples/notes/02_at_least_four.md) tells the full story.

## Explore

| Folder | What's inside |
| --- | --- |
| ⭐ [`triples/`](triples/README.md) | **Start here.** The main result: notes and certificates |
| 🕐 [`contributions/`](contributions/README.md) | Twins on a circle, 7-point sets and other studies |
| 🔬 [`consolidation/`](consolidation/README.md) | How twins bend and deform: a study of 90 pairs |
| 📐 [`Lean/`](Lean/README.md) | All the Lean proofs, sorted by theme, with an index |
| 📎 [`appendix/`](appendix/README.md) | Side topics: finite fields, semifields |
| 📖 [`BIBLIOGRAPHY.md`](BIBLIOGRAPHY.md) | Sources |

Everything you need for the main result is in English. Older working notes are in French.

[Limits, use of AI and how to report a mistake](LIMITS.md)

## Cite and reuse

**Keywords:** homometric sets · Z-related sets · turnpike problem · phase retrieval · triple correlation · 3-deck · Mahler measure · plastic number · combinatorics · discrete geometry · Lean 4 · Mathlib · formal verification · AI-assisted research

By **Olivier Cedrati**, 2026. See [`CITATION.cff`](CITATION.cff). Code and Lean proofs: [Apache 2.0](LICENSE). Text and data: [CC BY 4.0](LICENSE-TEXT.md).

**Contact:** Olivier Cedrati, [olivier@cedrati.fr](mailto:olivier@cedrati.fr)
