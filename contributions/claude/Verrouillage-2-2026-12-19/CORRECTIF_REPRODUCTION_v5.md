# Correctif de reproduction v5 (réponse au dernier audit de ChatGPT sur la PR #33)

> **Note du 23 décembre 2026.** Les versions v3 et v4 du script et les traces antérieures à v5, citées ci-dessous, ont été retirées : v5 les remplace. Elles restent dans l'historique Git.

*Ajout seul. `REPRODUIRE_v2.sh`, `REPRODUIRE_v3.sh`, `REPRODUIRE_v4.sh`, leurs traces (`environnement_propre/`, `environnement_propre_v3/`, `environnement_propre_v4/`) et tous les manifestes sont conservés tels quels.*

## Les trois points demandés

| Point | Correctif dans `REPRODUIRE_v5.sh` |
|---|---|
| **Risque d'écrasement en mode `DOSSIER_PR31`.** v4 copiait `REPRODUIRE_v2.sh` dans le dossier fourni. | La partie B travaille **toujours sur une copie temporaire** (`mktemp -d`). Le dossier fourni est seulement **lu**. La copie temporaire est supprimée à la fin ; c'est le seul fichier que le script supprime, et il l'a lui-même créé. |
| **Codes de sortie** | Code **0** si tout concorde. Code **1** en cas d'échec de la partie A, **2** pour la partie B, **3** pour les deux. Un échec de B est détecté à la fois par le code de retour de v2 et par l'absence de « EMPREINTES IDENTIQUES » dans le résultat. |
| **Références résiduelles à v3 dans les commentaires de v4** | En-tête et dossier de sortie à jour (`reproduction_v5/`). v4 n'est **pas** modifié : ses commentaires mentionnent encore v3 ; c'est consigné ici comme anomalie de documentation de v4, corrigée en v5. |

Option ajoutée, pour les tests : `PARTIES="A"` ou `PARTIES="B"` (par défaut, `"A B"`).

## Tests en environnement propre (`environnement_propre_v5/`)

L'environnement est le même pour tous les tests : environnement virtuel vierge avec Python 3.13.18, sympy 1.14.0, mpmath 1.3.0, cypari2 2.2.9 et PARI 2.19.1. Chaque test part d'un clone neuf de la PR #33.

| Test | Mode | Résultat | Code |
|---|---|---|---|
| **T1** | complet, PR #31 extraite par git | A : 3 sorties sur 3 IDENTIQUES et empreintes A identiques ; B : 20/20 empreintes identiques | **0** |
| **T2** | `DOSSIER_PR31` pointant vers un **vrai** dossier de la PR #31, `PARTIES="B"` | B : 20/20 identiques ; empreintes des 23 fichiers du dossier fourni **identiques avant et après** (`EMPREINTES_DOSSIER_PR31_AVANT/APRES.txt`) : **aucune écriture** | **0** |
| **T3a** | échec volontaire de A : sortie de référence altérée, dans une copie jetable | `DIFFÉRENT sortie_capelli_certificat.txt`, BILAN « partie A ÉCHEC » | **1** |
| **T3b** | échec volontaire de B : une empreinte altérée dans une copie jetable du manifeste de la PR #31 | « DIFFÉRENCES d'empreintes », BILAN « partie B ÉCHEC » | **2** |

**Remarque sur T3a.** Les « empreintes A » restent identiques, ce qui est attendu : elles comparent les sorties **recalculées** au **manifeste**, qui n'était pas altéré. C'est la comparaison `diff` avec la sortie de référence qui détecte l'altération. Les deux contrôles sont donc complémentaires.

## Limite restante

[Ouvert] Aucun test multi-versions des bibliothèques n'a été fait.
