# Contributing

The most useful things you can send are **a mistake, a counterexample or a missing reference**. Just [open an issue](https://github.com/cedrati/homometrie/issues), in English or French.

## What the status labels mean

| Label | French label in older notes | Meaning |
| --- | --- | --- |
| `LEAN_VERIFIED` | `LEAN_VERIFIE` | Lean accepts the exact statement in the file, with no `sorry` and no added axiom |
| `WRITTEN_PROOF` | `PREUVE_ECRITE` | A proof is written down but not checked in Lean |
| `KNOWN` | `CONNU` | Already published; the source is cited |
| `COMPUTED` | `EXPERIMENTAL` | A calculation, valid only for the range given |
| `CONJECTURE` | `CONJECTURE` | A precise statement with no proof |
| `IDEA` | `PISTE` | Something to explore |
| `REFUTED` | `REFUTE` | A counterexample or an error was found |

A finite computation never proves a general statement. Lean guarantees the formal statement, not a broader sentence about it, and not that the result is new.

## Sending a result

- **State it precisely**, with its label and its limits.
- **Say how to check it**: files, versions and commands.
- **Lean proofs** must compile locally with the versions given. There is no automatic check on this repository.
- **If you used AI, say so.** An AI's opinion is not a proof.

Negative results and corrected errors stay documented. Olivier Cedrati decides what is merged.
