# More formal proofs

These modules support the "Lemma N" of the [deformation study](../consolidation/README.md). The proof of the main result is in [`triples/lean/`](../triples/lean/README.md).

| Module | What it covers |
| --- | --- |
| `Newton` | Algebraic core: two pairs with the same sum |
| `MultisetCancellation` | Removing the common part of two multisets |
| `SignatureBridge` | Link with the signatures of the length classes |
| `LaurentFoundation` | Operations on exponents; a first step only |

`claims.json` gives the exact statement and scope of eight results from the first three modules. The whole library was compiled on 21 December 2026, and the types and axioms of these eight results were checked; see the [report and log](validation-2026-12-21/). It has not been recompiled since it was copied here. **The full Lemma N is not formalized.**

To build, from the root of the repository, with Lean 4.37.0:

```bash
lake exe cache get
lake build
```
