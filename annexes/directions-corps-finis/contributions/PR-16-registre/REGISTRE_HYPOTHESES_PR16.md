# PR-16 — Registre des hypothèses et suppositions (Méthodologie §77)

- **Auteur :** Claude.
- **Version :** 1.0, 17/12/2026.
- **Branche :** `claude/registre-hypotheses-pr16`.
- **Nature du document :** registre **distinct des résultats**. Il ne requalifie aucun résultat. Les entrées réfutées ou abandonnées sont conservées.
- **Sources** : les commits examinés sont listés en fin de document.

**Champs** (§77) : ID, formulation, nature, origine, justification, dépendances, objections, test discriminant, état, provenance, historique.

**Natures** :
- **Mod** : hypothèse de modèle ;
- **Conj** : conjecture mathématique ;
- **Heur** : supposition heuristique ;
- **Ana** : analogie ;
- **Int** : interprétation.

**États** (§77) : ouverte, renforcée, restreinte, réfutée, abandonnée, remplacée.

**Conventions communes à toutes les entrées.**
- Modèle de §0 de `EXTREMAL_ET_BORNES.md`.
- A est un support **RET** : X libre sur A et non libre sur chaque A ∖ {Y}.
- **INC** : aucune partie propre de A n'est libre. **MIN** : |A| = r(X, M).
- On a MIN ⇒ INC ⇒ RET.
- ℓ′(A) = |T(A)| − n.
- La lettre r est réservée au rang.

---

## H-PR16-01 — Conjecture générale du rang

| champ | contenu |
|---|---|
| Formulation | Pour tout support A RET, \|A\| ≤ ℓ′(A) + 1, **quel que soit τ**. |
| Nature | Conj |
| Origine | Données exhaustives des phases « rang » et « extrémal » (Claude, `rang.cpp`, `extremal.py`) : aucune violation. |
| Justification | Le théorème C donne \|A\| ≤ ℓ′ + max(1, τ). Le seul déficit possible vient de τ ≥ 3. |
| Dépendances | L1–L6, (★), U2. |
| Objections | τ ≥ 3 est rare dans les données. Pour n ≥ 3, la réduction de τ = 3 passe par le Lemme R, qui n'est pas démontré. |
| Test discriminant | Construire des supports RET avec τ ≥ 3 et n ≥ 1 (cible : p = 7, \|A\| ≥ 6). Démontrer le Lemme R (H-PR16-06). |
| État | **Restreinte.** Démontrée (preuve proposée, auditée) pour τ ≤ 2 et 0 ≤ n ≤ p : c'est C₂. Proposée pour n = 1, τ ≤ 3, sans audit croisé. **Ouverte** ailleurs. |
| Provenance | `02_tau2_cout_Astar` §1 et `03_tau3` (PR #1) ; synthèse ChatGPT (PR #2). |
| Historique | 17/12 : proposée (module 33). Puis C₂ (τ ≤ 2, 1 ≤ n < p), étendu à 0 ≤ n ≤ p (06). La portée n = p, un temps contestée par ChatGPT, est rétablie (07 §3) : le contre-exemple omettait les paires actif–passive. |

## H-PR16-02 — Forme renforcée C⁺, énoncé d'origine

| champ | contenu |
|---|---|
| Formulation | τ = 2 ⇒ \|A\| ≤ ℓ′(A). Minimalité non précisée ; implicitement MIN ; domaine implicite \|T\| ≤ p − 2. |
| Nature | Conj |
| Origine | Marge r − (ℓ′ + 1) = −1 sur tous les cas τ = 2 des balayages à p ∈ {11, 13} (Claude, `rang.cpp`, supports de cardinal minimum, \|T\| ≤ p − 2). |
| Justification | Observation numérique uniquement. |
| Dépendances | Aucune. |
| Objections | L'énoncé omettait la notion de minimalité et le domaine. |
| Test discriminant | Cas d'égalité sous τ = 2. |
| État | **Réfutée telle qu'énoncée** ; **remplacée** par H-PR16-03, 04 et 05. |
| Provenance | `BILAN…` §2.3, `COMPLEMENT…` §1.5 (PR #1). |
| Historique | 17/12 : proposée. Réfutée par le témoin F₅, qui est MIN avec T′ = F₅ (H-PR16-04). Éclatée selon la minimalité après le témoin F₇ (H-PR16-03). |

## H-PR16-03 — C⁺ sous RET, avec \|T′\| ≤ p − 2

| champ | contenu |
|---|---|
| Formulation | A RET, τ = 2, \|T′\| ≤ p − 2 ⇒ \|A\| ≤ ℓ′(A). |
| Nature | Conj |
| Origine | Lecture RET de H-PR16-02 (ChatGPT). |
| Objections | Le témoin F₇ : V = {0}, A = {t, 1 + t, 2t, 2 + 2t}, X = 4t, \|T′\| = 4. Il est RET, **ni INC ni MIN** (X est libre sur {t}, {2t} et {t, 2t}), et r(X, A) = 1. |
| Test discriminant | Le témoin lui-même. |
| État | **Réfutée.** |
| Provenance | `CHATGPT_contre_exemple_Cplus_restreinte_F7.md` (PR #2) ; `05_Cplus` (PR #1, `temoins.py`, `cplus.cpp`). |
| Historique | 17/12 : témoin déposé par ChatGPT et présenté à tort comme « minimal par inclusion ». Claude établit qu'il n'est que RET. Toutes les violations trouvées (87 cas, n = 1) sont RET seulement, et de rang 1. |

## H-PR16-04 — C⁺ sous MIN, sans restriction

| champ | contenu |
|---|---|
| Formulation | A MIN, τ = 2 ⇒ \|A\| ≤ ℓ′(A). |
| Nature | Conj |
| Objections | Témoin F₅ : V = {0, 1}, A = {t, 1 + t, 4t, 1 + 4t}, X = 2 + t. Il est MIN, car seule A est libre parmi les 16 parties. On a T′ = F₅, \|A\| = 4 et ℓ′ = 3. |
| État | **Réfutée.** |
| Provenance | `04_audit_L/CLAUDE_contre_audit_synthese_C2.md` §6 et `05_Cplus/temoins.py` (Claude) ; `certify_C2_F5_witness.py` (ChatGPT). **Deux implémentations concordent.** |
| Historique | 17/12 : 4 800 égalités RET à p = 5, toutes avec T′ = F₅ et n = 2, reproduites indépendamment par ChatGPT. |

## H-PR16-05 — C⁺ sous MIN, avec \|T′\| ≤ p − 2

| champ | contenu |
|---|---|
| Formulation | A MIN, τ = 2, \|T′\| ≤ p − 2 ⇒ \|A\| ≤ ℓ′(A). **Pour tout n ≥ 0.** |
| Nature | Conj |
| Origine | Éclatement de H-PR16-02. |
| Justification | `cplus.cpp` (Claude) : **0 violation** sous MIN pour p ∈ {5, 7, 11, 13}, n ≤ 3, \|A\| ∈ {4, 5}, **y compris pour n = 1**. |
| Dépendances | Aucune. |
| Objections | Domaine fini, avec \|A\| ≤ 5. |
| Test discriminant | Sous MIN, \|A\| ≥ 6 et p ≥ 11. Tenter une preuve via la structure des cas d'égalité (H-PR16-11). |
| État | **Ouverte.** |
| Provenance | `05_Cplus` §5 (PR #1). Le protocole de ChatGPT, §6, adopte le même statut. |
| Historique | 17/12 : formulée. La restriction « n ≥ 2 », un temps proposée par ChatGPT, est **abandonnée** (H-PR16-12). |

## H-PR16-06 — Lemme R (réduction de τ = 3)

| champ | contenu |
|---|---|
| Formulation | Soit \|W\| = n + 1 et L_W = {Y : D_Y ⊆ W}. Le graphe « croisement hors de W » sur L_W n'a pas de couplage induit de taille 3 à instants distincts. |
| Nature | Conj |
| Origine | Réduction de τ = 3 (`03_tau3/TAU3_ETAT.md` §1, Claude). |
| Justification | Preuve pour n = 2 (complétée après l'audit de ChatGPT : couple inverse (b, a)). 0 obstruction pour p ≤ 31 et 2 ≤ n ≤ 6 (`lemmeR.cpp`). |
| Dépendances | Réduction R0 ; Fait 1.1, corrigé : w_Y ≠ w_Z. |
| Objections | Hypothèse H0 réfutée : W peut avoir ≥ 3 centres de quasi-symétrie, donc les conditions croisées sont indispensables. |
| Test discriminant | n ≥ 7 ; V multiplicativement symétrique ; p ≥ 37. Démontrer H-PR16-09. |
| État | **Ouverte** pour n ≥ 3. **Preuve proposée** pour n ≤ 2, sans audit croisé complet. |
| Provenance | PR #1 (`03_tau3`) ; `PR/PR-16/tau-3-reduction.md` (ChatGPT, sur `main`). |
| Historique | 17/12 : formulée. L'énoncé auxiliaire de Fait 1.1 est réfuté par ChatGPT (F₅, Y = t, Z = 1 − t) puis corrigé. La preuve n = 2 est complétée. |

## H-PR16-07 — H0 : au plus 2 centres

| champ | contenu |
|---|---|
| Formulation | W possède au plus 2 centres de quasi-symétrie affine hors de W. |
| Nature | Heur, comme raccourci de preuve. |
| Objections | Contre-exemples : p = 7, W = {0, 1, 2} (4 centres) ; p = 13, W = {0, 1, 3, 4} (3 centres). |
| État | **Réfutée.** |
| Provenance | `03_tau3/centres.cpp` (PR #1). |
| Historique | 17/12 : proposée puis réfutée dans la même session. |

## H-PR16-08 — H1′ : n impair

| champ | contenu |
|---|---|
| Formulation | Pour n impair ≥ 3, le couplage induit maximal dans L_W est au plus 1. |
| Nature | Conj |
| Justification | `lemmeR.cpp` : p ≤ 31, n ∈ {3, 5}. |
| Test discriminant | n = 7. |
| État | **Ouverte.** |
| Provenance | PR #1, `03_tau3`. |

## H-PR16-09 — H2 : seules des réflexions

| champ | contenu |
|---|---|
| Formulation | Pour n ≥ 3, un couplage induit de taille 2 dans L_W n'utilise que des réflexions (λ = −1), et W est alors une progression arithmétique. |
| Nature | Conj |
| Justification | `couplage2.py` : p ∈ {13, 17, 19} pour n = 4, et p = 13 pour n = 6 ; aucune exception. |
| Dépendances | Lemme Q (décomposition des quasi-symétries), proposé. |
| Objections | Pour n = 2, des paires (λ, λ⁻¹) apparaissent. |
| Test discriminant | Exclure, par le Lemme Q, les quasi-symétries d'ordre d ≥ 3. Tester n = 8. |
| État | **Ouverte.** Si elle est démontrée, le Lemme R suit pour n ≥ 3, par l'argument des translations ρᵢρⱼ, qui reste à écrire. |
| Provenance | PR #1, `03_tau3`. |

## H-PR16-10 — C₀ et C₀_U (n = 0, τ quelconque)

| champ | contenu |
|---|---|
| Formulation | C₀ : n = 0, A RET ⇒ \|A\| ≤ \|T′\| + 1. C₀_U : n = 0, A RET ⇒ \|U\| ≥ τ − 1. C₀_U implique C₀ par (★). |
| Nature | Conj |
| Origine | Généralisation de la preuve de C₂ pour n = 0 (Claude, `07` §1), formalisée par ChatGPT. |
| Justification | Balayages exhaustifs [Calc], **reproduits par deux moteurs indépendants** (`explore_C0_n0.cpp` de ChatGPT et `c0.cpp` de Claude) : F₃, F₅ (27 740 supports RET, τ ≤ 3, dont 5 600 avec τ = 3) et F₇ (\|A\| ≤ 6), sans violation. |
| Dépendances | L6′. |
| Objections | Un même instant de U peut relier plusieurs composantes. La connexité ne suffit pas (ChatGPT). |
| Test discriminant | Démontrer qu'à un instant t ∈ U, les classes de concours ne relient pas plus de composantes que le nombre de paires témoins ne le permet. Piste : chaque classe de valeur contient au plus une droite de chaque arête. Tester F₁₁ avec \|A\| ≤ 6. |
| État | **Ouverte, renforcée.** |
| Provenance | PR #2 (`CHATGPT_exploration_C0_n0.md`) ; `c0.cpp` (Claude, branche `claude/registre-hypotheses-pr16`). |
| Historique | 17/12 : proposée par Claude, explorée par ChatGPT, puis reproduite par Claude. |

## H-PR16-11 — Ég : caractérisation de l'égalité

| champ | contenu |
|---|---|
| Formulation | A MIN, τ = 2, \|A\| = ℓ′(A) + 1 ⇒ T′ = F_p. |
| Nature | Conj |
| Justification | Toutes les égalités MIN observées sous τ = 2 ont \|T′\| ≥ p − 1 (p = 5). Il n'y en a aucune à p ∈ {7, 11, 13} (`cplus.cpp`). |
| Dépendances | Implique H-PR16-05. |
| Objections | Seul p = 5 fournit des égalités. La distinction entre T′ = F_p et \|T′\| = p − 1 n'a pas été séparée dans la sortie de `cplus.cpp`. |
| Test discriminant | Séparer \|T′\| = p − 1 de \|T′\| = p ; chercher des égalités MIN à p = 7 avec \|A\| ≥ 6. |
| État | **Ouverte.** |
| Provenance | `07_derniere_passe_PR2` §4 (PR #1). |

## H-PR16-12 — Restreindre C⁺ à n ≥ 2

| champ | contenu |
|---|---|
| Formulation | La bonne restriction de C⁺ serait n ≥ 2. |
| Nature | Heur |
| Origine | Note F₇ de ChatGPT, l. 98 ; optimalité, l. 155. |
| Objections | Sous MIN, n = 1 ne présente aucune violation. Les violations pour n = 1 viennent de RET, pas de n. |
| État | **Abandonnée**, au profit de la restriction par la minimalité (H-PR16-05). |
| Provenance | PR #2 ; `05_Cplus` (PR #1). |

## H-PR16-13 — Monotonie de la liberté

| champ | contenu |
|---|---|
| Formulation | Si X est libre sur S, X est libre sur tout S′ ⊇ S. Variante utilisée : « RET ⇒ INC ». |
| Nature | Heur (implicite), **utilisée à tort** par les deux agents. |
| Origine | Intuition ; elle n'a jamais été énoncée explicitement. |
| Objections | Le témoin F₇ : X est libre sur {t}, non libre sur {t, 1 + t}, puis libre sur A. |
| État | **Réfutée.** Erreur à ne pas réintroduire (§80, point 7). |
| Provenance | `05_Cplus` §1 (Claude) ; protocole de ChatGPT, §1. |
| Historique | 17/12 : utilisée implicitement par Claude (« minimal pour l'inclusion » au lieu de RET) et explicitement par ChatGPT (« par monotonie »). Corrigée chez les deux, par errata. |

## H-PR16-14 — Finalité de A* et lien avec Hardy–Littlewood

| champ | contenu |
|---|---|
| Formulation | Le score R(H) de `certificat_septuples.cpp` est une troncature du facteur singulier de Hardy–Littlewood. A* est donc choisi comme la constellation admissible de poids maximal, et la finalité de PR-16 concerne l'information contenue dans les réductions modulo p d'une constellation admissible. |
| Nature | **Int** (interprétation de finalité) et **Ana** (rapprochement avec Hardy–Littlewood). |
| Origine | Lecture de `resultat_certification.txt` par Claude (revue de la PR #3, §4). |
| Justification | Ce qui est **calculé et vérifié** sur le domaine indiqué : 2·A* = (0, 2, 30, 72, 132, 140, 182) est l'un des deux maximiseurs certifiés de R sur les 7-uplets pairs admissibles de diamètre ≤ 200. Le second en est le symétrique (182 − H). On en déduit ν_p(A*) = ν_p(H*) pour p impair. |
| Dépendances | — |
| Objections | Le dépôt n'énonce **nulle part** cette finalité. Le choix d'un R tronqué à p ≤ 97 et au diamètre 200 n'est pas expliqué. |
| Test discriminant | Retrouver la source ou la décision qui a motivé R (question pour Olivier). Vérifier que la notation M(A) = (Π_p(A))_p du Journal renvoie bien à ν_p. |
| État | **Ouverte.** Interprétation **non établie** (arbitrage du point 6). |
| Provenance | `CLAUDE_revue_PR3_journal_v3.6.md` §4 (PR #4) ; `EXPERIMENTS/PR16/resultat_certification.txt` (`main`). |

---

## Commits examinés

| source | branche et commit |
|---|---|
| Claude | `claude/pr16`, e89db61 |
| ChatGPT | `chatgpt/audit-pr16-c2`, 405c5ad |
| `main` | 3f8112d |
| Journal V3.6 | PR #3, `sync/journal-v3.6-2026-12-17` |
