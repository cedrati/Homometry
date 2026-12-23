# PR-16 — État de continuité comparé (Méthodologie §81 ; arbitrage, point 5)

- **Auteur :** Claude, 17/12/2026.
- **Objet :** comparer explicitement ce que disent le Journal V3.6 (PR #3), les contributions de Claude (PR #1), les audits de ChatGPT (PR #2) et les audits antérieurs (dossiers 33 à 36 sur `main`). Le but est de préparer une mise à jour du Journal **sans la faire**. Aucun statut n'est requalifié ici.

**Colonnes du tableau :**
- **Journal V3.6** : ce qu'enregistre le Journal ;
- **PR #1** : position de Claude ;
- **PR #2** : position de ChatGPT ;
- **Repro** : reproduction par un second moteur ou une seconde preuve ;
- **Statut actuel proposé** : marqueurs existants seulement ; aucune requalification.

## 1. Résultats

| énoncé | Journal V3.6 | PR #1 (Claude) | PR #2 (ChatGPT) | Repro | Statut actuel proposé |
|---|---|---|---|---|---|
| Théorème C : \|A\| ≤ ℓ′ + max(1, τ) | module 33 : [D] rapporté | preuve dans `00_sources/EXTREMAL…` §1.2 ; L1–L6 dans `04_audit_L` | L1–L6 et (★) audités favorablement (2 passes) | preuves lues par les deux agents | [D], preuve proposée ; audits favorables |
| **C₂ : τ ≤ 2 ⇒ \|A\| ≤ ℓ′(A) + 1** | **absent** : le module 33 ne mentionne que « r ≤ ℓ + 1 » en conjecture | RET, 0 ≤ n ≤ p, trois régimes | synthèse consolidée : même portée ; erratum n = p | les deux preuves concordent | [D], preuve proposée ; audits favorables ; validation en attente |
| Cas n = p de C₂ | absent | direct : \|A\| = 1 | d'abord déclaré [R], puis **erratum** (paires actif–passive omises) | `np_ret.py` (Claude) ; recalcul ChatGPT | [D] ; **correction étayée par les artefacts** |
| Cas n = 0 de C₂ | absent | preuve par L6′ (`06` §2.3) | reprise dans la synthèse §5 | `n0.cpp` et `audit_n0_C2.py` concordent | [D], preuve proposée |
| Optimalité de C₂ (témoin F₅, MIN) | absent | `temoins.py` | `certify_C2_F5_witness.py` | **2 implémentations** | [Calc]/[V] |
| 4 800 égalités RET à p = 5 | absent | `tau2_union.py` | `reproduce_tau2_union_p5_chatgpt.py` | **2 implémentations** | [Calc]/[V], RET seulement |
| Lien entre `evaluate()` et la liberté (X libre ⇒ coût et spectre inchangés) | §26, raccordement (b) : « à reconstituer » | BILAN §3.1 [D] via le lemme des arcs ; 1 249 692 retraits | — | non reproduit par ChatGPT | [D] proposée et [Calc] ; **audit à faire** |
| Sélection de A* (2·A* = maximiseur de R) | §26, raccordement (a) : « à retrouver » | revue de la PR #3, §4 | — | calcul simple ; artefact sur `main` | [Calc], vérifié sur le domaine indiqué |
| Théorème S (étoiles passives) | absent | `02` §4 | — | non reproduit | [D], preuve proposée ; audit en attente |
| Lemme R pour n = 2 | absent | preuve complétée après l'audit de ChatGPT | objection (b, a) levée | non reproduit | [D], preuve proposée ; audit en attente |

## 2. Conjectures et hypothèses

Le détail est dans `REGISTRE_HYPOTHESES_PR16.md`.

| ID | énoncé court | état |
|---|---|---|
| 01 | r ≤ ℓ′ + 1 pour tout τ | restreinte (vraie pour τ ≤ 2) ; ouverte ailleurs |
| 02 → 03, 04, 05 | C⁺ | 03 (RET) réfutée ; 04 (MIN, quelconque) réfutée ; **05 (MIN, \|T′\| ≤ p − 2) ouverte** |
| 06 | Lemme R | ouverte pour n ≥ 3 |
| 07 | H0 | réfutée |
| 08, 09 | H1′, H2 | ouvertes |
| 10 | C₀, C₀_U | ouvertes ; renforcées, avec 2 moteurs concordants |
| 11 | Ég | ouverte |
| 12 | C⁺ restreinte à n ≥ 2 | abandonnée |
| 13 | monotonie de la liberté | **réfutée ; erreur à ne pas réintroduire** |
| 14 | finalité de A* et Hardy–Littlewood | interprétation ouverte, non établie |

## 3. Terminologie à reporter dans le Journal

- **RET** : X libre sur A et non libre sur chaque A ∖ {Y}. C'est la notion utilisée par toutes les preuves et par tous les balayages, sauf `cplus.cpp` et `temoins.py`.
- **INC** : aucune partie propre libre.
- **MIN** : \|A\| = r(X, M).
- On a MIN ⇒ INC ⇒ RET. Les réciproques sont fausses, à cause du témoin F₇.
- **Notation** : r désigne uniquement le rang ; \|A\| désigne la taille d'un support.

## 4. Points en attente (non vérifiés)

1. Audit croisé du lien entre `evaluate()` et la liberté (§26 b).
2. Audit croisé du Théorème S et du Lemme R pour n = 2.
3. **`run_all.sh` de la PR #2 échoue** : `audit_n0_C2.py` est appelé sans ses arguments `p kmax` (constat de Claude, 17/12). C'est à corriger par ChatGPT.
4. Index rapide V1.9 et connexions V2.8 cités dans le Journal mais introuvables dans le dépôt : **références manquantes**.
5. Double section « 24 » dans le Journal.
6. Source ou décision à l'origine du score R(H) : la question est posée à Olivier.

## 5. Prochain test et raison de sa priorité

**C₀_U (n = 0).** C'est la seule conjecture à la fois :
- (i) soutenue par deux moteurs indépendants ;
- (ii) assortie d'une piste de preuve locale (classes de valeur à un instant de U) ;
- (iii) capable de clore entièrement un régime (n = 0) de la conjecture générale.

**Ce qui changerait le plan :** un contre-exemple à C₀_U avec C₀ vraie. Il faudrait alors abandonner la stratégie par U au profit d'un décompte plus fin de P1 et Q.
