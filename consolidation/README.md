# Consolidation homométrie — 19 décembre 2026

Ce dossier rassemble en un point canonique les travaux des PR #27, #37–#39 et #42–#44, avec leurs contrôles de consolidation initialement livrés dans la PR #45.

## Parcours de lecture

1. [Rapport de consolidation](RAPPORT_CONSOLIDATION.md) — résultats, corrections et limites en synthèse.
2. [Note scientifique](NOTE_CONSOLIDATION_HOMOMETRIE.md) — définitions, espaces, branches, schéma local et corpus.
3. [Graphe de dépendances](GRAPHE_DEPENDANCES.md) — dépendances entre énoncés, hypothèses et calculs.
4. [Audit des moteurs](AUDIT_MOTEURS.md) — indépendance réelle et limites des contrôles.
5. [Ce qui pourrait être faux](CE_QUI_POURRAIT_ETRE_FAUX.md) — objections et réfutations prioritaires.
6. [Questions de relecture extérieure](QUESTIONS_RELECTURE_EXTERIEURE.md) — points à soumettre à un spécialiste.
7. [Reproduction](REPRODUIRE.sh) et [résultats de reproduction](RESULTATS_REPRODUCTION.md).

## Statut épistémique

- Les énoncés [D] sont des preuves proposées par IA, non relues par un mathématicien humain.
- Les résultats [Calc] sont limités aux corpus et domaines explicitement indiqués.
- Les conjectures et questions ouvertes restent telles quelles.
- La reproduction établit la reproductibilité, non la validité mathématique.
- La consolidation signale une correction importante : la PR #44 affirmait l'absence de composantes immergées ; Singular en trouve 25 dans les corpus étudiés.

## Analyses ajoutées

- [Dépendances minimales par triplets](AUDIT_DEPENDANCES_TRIPLES_V1.0.md) — protocole exact sur les 90 cas et ses 1 396 triplets positifs.
- [Décomposition D4](DECOMPOSITION_D4_TRIPLETS_INTERCLASSES_V1.0.md) — classification de ces 1 396 triplets.
- [Obstructions et multiplicités](PISTE_EXP-LG-01_obstructions_multiplicites_piccard.md) — piste, non validée.

Ces analyses se rejouent avec `python-flint`, dans l'ordre : `analyse_supports_certificats.py`, `test_necessite_interclasse.py`, `test_necessite_interclasse_groupes.py`, `preflight_triplets_interclasses.py`, `test_necessite_interclasse_triplets.py`, `analyse_quotients_triplets_interclasses.py`, puis `analyse_decomposition_D4_triplets.py`. Compter environ deux heures. Les résultats complets sont dans [`resultats_dependances/`](resultats_dependances/README.md). La première étape a été rejouée le 23 décembre 2026 : empreinte identique à celle d'origine.

## Provenance et intégrité

Les fichiers viennent d'un dépôt de travail privé ; les numéros de PR y renvoient. `EMPREINTES_SHA256.txt` couvre les fichiers de la consolidation d'origine. Les analyses `ANALYSE_*` ont été ajoutées ensuite.
