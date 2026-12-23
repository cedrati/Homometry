# Correctif de reproduction (réponse à l'audit de ChatGPT sur la PR #33)

> **Note du 23 décembre 2026.** Les versions v3 et v4 du script et les traces antérieures à v5, citées ci-dessous, ont été retirées : v5 les remplace. Elles restent dans l'historique Git.

*Ajout seul. `REPRODUIRE_v2.sh`, `RESULTATS_EXECUTION.md`, `environnement_propre/` et le manifeste `EMPREINTES_SHA256_VERROUILLAGE2.txt` sont conservés tels quels.*

## Les deux défauts signalés : confirmés

1. **Chemin de travail.** `REPRODUIRE_v2.sh` fait `cd "$(dirname "$0")"`, mais il appelle les scripts de la PR #31. Placé dans `Verrouillage-2-2026-12-19/`, il n'était donc **pas exécutable directement**. Lors du test du §4 de la PR #33, il avait été **copié** dans le clone de la PR #31. Ce point n'était pas documenté.
2. **Couverture.** v2 ne lançait **pas** les trois nouveaux certificats (`murs_temoins.py`, `capelli_certificat.py`, `rang_jacobien_exact.py`). Les « 20/20 empreintes identiques » validaient **seulement** les artefacts de la PR #31.

## Correctifs ajoutés

| Script | Rôle |
|---|---|
| `REPRODUIRE_v3.sh` | S'exécute **depuis son propre emplacement**. **Partie A** : les 3 nouveaux certificats sont exécutés dans `reproduction_v3/A/`, sans écraser les sorties de référence ; on compare les sorties (`diff`) et les SHA-256 au manifeste `EMPREINTES_SHA256_VERROUILLAGE2.txt`. **Partie B** : la PR #31 est extraite automatiquement (`git fetch` + `git archive` de `claude/verrouillage-2026-12-19`), ou fournie par `DOSSIER_PR31=...`, puis on y lance `REPRODUIRE_v2.sh`. |
| `REPRODUIRE_v4.sh` | Correctif de v3, décrit ci-dessous. |

**L'anomalie de v3, conservée.**

- Dans l'environnement propre, v3 a signalé « EMPREINTES A DIFFÉRENTES », alors que les **trois sorties étaient identiques** (`diff` vide).
- La cause est un **faux écart d'ordre** : la référence suit l'ordre alphabétique du manifeste, le recalcul suit l'ordre des scripts. Après tri, les empreintes sont identiques.
- La trace complète est dans `environnement_propre_v3/` (`A/DIFF_EMPREINTES_A.txt` montre la simple permutation de lignes).
- v4 compare les deux manifestes **après tri**. Le reste est inchangé.

## Exécution de v4 en environnement propre (`environnement_propre_v4/`)

**Conditions.**

- Clone neuf de la branche de la PR #33 ; commit dans `COMMIT_CLONE.txt`.
- Environnement virtuel vierge : Python 3.13.18, sympy 1.14.0, mpmath 1.3.0, cypari2 2.2.9, PARI 2.19.1.
- Commande : `PY=/tmp/envpropre/bin/python ./REPRODUIRE_v4.sh`, lancée **depuis son emplacement**.

**Partie A (PR #33).**

- `sortie_murs_temoins.txt` : **IDENTIQUE**.
- `sortie_capelli_certificat.txt` : **IDENTIQUE**.
- `sortie_rang_jacobien_exact.txt` : **IDENTIQUE**.
- **Empreintes A identiques** au manifeste.

**Partie B (PR #31, extraite par `git archive`, origine dans `ORIGINE_B.txt`).** Les **20 empreintes sont identiques** au manifeste de référence de la PR #31.

**BILAN : partie A OK ; partie B OK.**

**Manifestes conservés.**

- PR #31 : `EMPREINTES_B_REFERENCE.txt` et `EMPREINTES_B_RECALCULEES.txt`.
- PR #33 : `A/EMPREINTES_A_REFERENCE.txt` et `A/EMPREINTES_A_RECALCULEES.txt`.

## Limites

- **[Ouvert]** Versions identiques à l'environnement de travail ; aucun test multi-versions.
- La partie B exige un dépôt git avec accès au distant (`git fetch`), ou la variable `DOSSIER_PR31`.
