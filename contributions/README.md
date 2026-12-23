# Studies and working papers

Reports, scripts and outputs produced by the AI assistants in December 2026, under the direction of Olivier Cedrati. **These are working documents in French, not reviewed by a human.** "Démontré" (proved) in them may mean a written proof that Lean has not checked.

## Highlight: seven points on a circle

Take a circle with p positions, p prime. Some 7-point twins come from ordinary integers. Do others exist only on the circle?

| Statement | Status |
| --- | --- |
| For p from 17 to 179, circle-only twins exist only for p = 19, 29, 31, 37, 41, 43 and 47 | `COMPUTED`: complete enumeration |
| The same list holds for every larger p | `CONJECTURE` |
| On the integers, there are 1,035 pairs of 7-point twins up to diameter 112: one family and five isolated cases | `COMPUTED`; agrees with a list published without proof by W. D. Smith in 2011 |

Read the [working paper](claude/Homometrie-cyclotomique/prepublication/homometrie7.pdf) (French, with an English abstract).

## All folders

| Folder | Topic |
| --- | --- |
| [Homometrie-cyclotomique](claude/Homometrie-cyclotomique/) | 6 and 7 points modulo p: paper, enumerations, lifting criterion |
| [Smith7-112](claude/Smith7-112-Integration-2026-12-21/README.md) | 7-point sets of integers up to diameter 112 |
| [K7-FiniteField](claude/K7-FiniteField-193-197-Integration-2026-12-21/README.md) | 7-point sets modulo 193 and 197 |
| [Cyclotomic-Classgroup](claude/Cyclotomic-Classgroup-Certificates-2026-12-21/README.md) | Class groups of cyclotomic fields |
| [Inverse fibers](claude/FIBRES_INVERSES_2026-12-17.md) | When can you reconstruct, and how stably? Lemmas and counterexamples |
| [Homometric twins](claude/Jumeaux-homometriques-2026-12-18/) | What some measurements can never see |
| [Autocorrelation](claude/Autocorrelation-Buhai-2026-12-19/) | Factoring the autocorrelation |
| [Singularities](claude/Singularites-homometriques-2026-12-19/), [Triptych](claude/Triptyque-reduction-2026-12-19/), [Duality](claude/Dualite-stress-deformation-2026-12-19/) | Local geometry |
| [Comparison](claude/Comparaison-dapp-Dfact-2026-12-19/), [Signatures](claude/Dfact-intrinseque-signatures-2026-12-19/) | Dimensions of deformation |
| [The family F₁](claude/Reponse-PR22-2026-12-19/), [Campaign](claude/Campagne-4-axes-2026-12-19/), [Verification](claude/Verification-ciblee-2026-12-19/), [Lockdown 1](claude/Verrouillage-2026-12-19/) and [2](claude/Verrouillage-2-2026-12-19/) | Certificates and audits |
| [chatgpt/](chatgpt/) | Independent audits, fibers and Freiman dimension |

## Good to know

- "PR" numbers, branch names and commit hashes refer to a retired private workspace. They lead nowhere here.
- Some folders keep a copy of their dependencies (`deps/`, `copies_pr…`) so that they work on their own.
- A few scripts contain paths from the original machine, or fetch files from the retired workspace. They need adapting.
- Some inner `SHA256SUMS.txt` files predate the last update of their folder. The `SHA256SUMS` file at the root is the reference.
