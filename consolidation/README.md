# How twins bend and deform

A study of 90 pairs of homometric sets. When two sets have the same distances, can you move their points a little and keep it that way? In how many directions? What happens where several families of twins meet?

**These are working documents in French, not reviewed by a human.**

## Where to start

1. [Report](RAPPORT_CONSOLIDATION.md): results, corrections and limits in brief
2. [Scientific note](NOTE_CONSOLIDATION_HOMOMETRIE.md): definitions, spaces, branches, local structure and data
3. [Dependency graph](GRAPHE_DEPENDANCES.md): which statement relies on which
4. [What could be wrong](CE_QUI_POURRAIT_ETRE_FAUX.md): the weakest points, listed first
5. [Questions for an outside reader](QUESTIONS_RELECTURE_EXTERIEURE.md)
6. [Audit of the programs](AUDIT_MOTEURS.md)
7. [How to reproduce](REPRODUIRE.sh) and [results of the reproduction](RESULTATS_REPRODUCTION.md)

## How far to trust it

- Statements marked **[D]** are proofs proposed by AI. No mathematician has reviewed them.
- Results marked **[Calc]** hold only for the data and ranges given.
- Reproducing a computation shows that it can be repeated, not that the mathematics is right.
- One earlier claim was wrong and is corrected here: embedded components do exist. Singular finds 25 of them in the cases studied.

## Later analyses

- [Minimal dependencies by triples](AUDIT_DEPENDANCES_TRIPLES_V1.0.md): exact protocol on the 90 cases, with 1,396 positive triples
- [D4 decomposition](DECOMPOSITION_D4_TRIPLETS_INTERCLASSES_V1.0.md): classification of these 1,396 triples
- [Obstructions and multiplicities](PISTE_EXP-LG-01_obstructions_multiplicites_piccard.md): an idea, not validated
- [Complete results](resultats_dependances/README.md)

To rerun them you need `python-flint` and about two hours. Run in order: `analyse_supports_certificats.py`, `test_necessite_interclasse.py`, `test_necessite_interclasse_groupes.py`, `preflight_triplets_interclasses.py`, `test_necessite_interclasse_triplets.py`, `analyse_quotients_triplets_interclasses.py`, `analyse_decomposition_D4_triplets.py`. The first step was rerun on 23 December 2026 and gave an identical file.

`EMPREINTES_SHA256.txt` covers the files of the original study. The `ANALYSE_*` files were added later.
