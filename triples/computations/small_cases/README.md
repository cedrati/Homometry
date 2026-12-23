# Pairs with 4 or 5 unmatched triples

These programs follow [note 02](../../notes/02_at_least_four.md) and the [scale lemma](../../notes/16_scale_lemma.md). The goal is to show that 4 or 5 unmatched triples force 9 points.

## Isolated configurations: done

`isolated.txt` lists the 22 isolated configurations (3 with 4 triples, 19 with 5). By the scale lemma, each one fixes the diameter once common factors are removed. `iso.cpp` then searches every pair from the two ends inwards.

**Result:** all three configurations with 4 triples, and five of the 19 with 5 triples, come from actual pairs. **Every one of these pairs has 9 points.** The other 14 never occur.

```bash
g++ -O3 iso.cpp -o iso && ./iso < isolated.txt
```

## Two-parameter families: partly done

`families.txt` lists the 11 families (5 with 4 triples, 6 with 5). `famsearch.cpp` treats all values of the parameters at once: positions are linear forms, and the domain is cut whenever an order changes.

**Result so far:** two families are searched to the end. In the other nine, a region is left where one gap becomes very small compared with the others. Every pair found has 9 points. The special directions where the domain is cut must still be treated separately.

**Why the search stops there.** When one gap is tiny, A and B can share long identical stretches near their ends. Such stretches satisfy every local condition, so the number of cases grows exponentially with their length. More computing time does not help: a run with a higher limit (`./famsearch 200 100000`) stalls at the same place. A proof is needed there, showing that identical stretches at the ends can be removed or forced.

## Limits

These are computations, not proofs. The two lists come from a search with a floating-point sign test ([`m4_m5`](../m4_m5/)). The programs have not been checked by a second implementation, except that they agree with the exhaustive search up to diameter 32.
