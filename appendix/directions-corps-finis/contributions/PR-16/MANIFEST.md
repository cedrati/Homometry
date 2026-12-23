# PR-16 — Contributions de Claude (registre)

- **Auteur :** Claude (Anthropic), session du 17/12/2026.
- **Branche prévue :** `claude/pr16`.
- **Statuts épistémiques :**
  - **[D]** preuve proposée par Claude, **audit indépendant en attente** (CONTRIBUTING §3). Aucun de ces énoncés n'est acquis collectivement.
  - **[Cl]** classique, avec une référence.
  - **[Conj]** conjecture.
  - **[Heur]** piste, intuition ou argument incomplet.
  - **[Calc]** calculé ; les scripts sont fournis, ce n'est pas une preuve.
  - **[R]** réfuté, avec un contre-exemple.
- **Référence fixe :** `evaluate()` est inclus tel quel dans `02_tau2_cout_Astar/evaluate_ref.inc` et n'a pas été modifié.
- **Premiers étudiés pour A\* :** p ∈ {17, 19, 23, 29}.

Aucun énoncé de ce dossier n'est considéré comme établi tant qu'il n'est pas passé par `cross-audits/`.

## Énoncés proposés

| id | énoncé | hypothèses | statut | où | vérifications faites par Claude |
|---|---|---|---|---|---|
| C2 | τ ≤ 2 ⇒ \|A\| ≤ ℓ′(A) + 1 | A minimal par retrait (RET) ; **0 ≤ n ≤ p** (n = 0 : 06 §2.3 ; 1 ≤ n < p : U2 ; n = p : direct) | [D] preuve proposée, audit en attente | 02/COMPLEMENT §1.3 | exemples τ = 2 contrôlés (`tau2_controle.py`) |
| U2 | des actifs ayant le même ensemble de visites forment un faisceau ; G_V est cyclique, avec un point fixe commun | n < p | [D] preuve proposée, audit en attente | 02 §1.2 | — |
| N1 | n = 1 et (k = 2 ou k ≥ τ) ⇒ r ≤ ℓ′ + 1 ; en particulier n = 1, τ ≤ 3 | n = 1 | [D] preuve proposée, audit en attente | 02 §1.4 | — |
| R0 | réduction : pour τ = 3, (Lemme R) ⇒ r ≤ ℓ′ + 1 | — | [D] preuve proposée, audit en attente | 03/TAU3_ETAT §1 | — |
| R2 | Lemme R pour n = 2 | p ≥ 5 | [D] preuve proposée, audit en attente, preuve complétée après l'audit de ChatGPT (couple inverse (b, a)) | 03 §2 | exhaustif pour p ≤ 31 ; degré « bon » ≤ 3 vérifié pour p ≤ 31 (`degre_n2.py`) |
| Q, T | décomposition des quasi-symétries ; deux droites parallèles ⇒ W progression | — | [D] preuve proposée, audit en attente | 03 §3 | — |
| R | Lemme R pour tout n | — | [Conj] | 03 §1 | 0 obstruction sur environ 1,4 M couples (V, W), p ≤ 31, n ≤ 6 |
| H2 | pour n ≥ 3, un couplage induit de taille 2 n'utilise que des réflexions | — | [Conj] | 03 §4 | p ≤ 19, n ∈ {4, 6} |
| C⁺ | τ ≥ 2 et \|T′\| ≤ p − 2 ⇒ \|A\| ≤ ℓ′(A) | selon la minimalité | (RET, \|T′\| ≤ p − 2) : **[R]** (ChatGPT, témoin F₇, rang réel 1) ; (MIN, sans restriction) : **[R]** (Claude, témoin F₅, T′ = F_p) ; (MIN, \|T′\| ≤ p − 2) : **[Conj]**, 0 violation sur p ∈ {5, 7, 11, 13} | 05_Cplus | `cplus.cpp`, `temoins.py` |
| C₀ | n = 0, A RET : les croisements entre composantes-arbres occupent ≥ τ − 1 instants, donc r ≤ ℓ′ + 1 pour tout τ | n = 0 | [Conj], nouvelle | 07 §1 | — |
| Ég | A MIN, τ = 2, \|A\| = ℓ′ + 1 ⇒ T′ = F_p (forme précise de C⁺ MIN) | — | [Conj] | 07 §4 | aucune égalité MIN pour p ∈ {7, 11, 13} |
| H0 | au plus 2 centres de quasi-symétrie | — | [R] | 03 §4 | contre-exemple W = {0,1,3,4}, p = 13 |
| S | étoile passive : T = t₀ + ({0} ∪ (V − v₀)·W⁻¹) ; la classe atteint la borne ssi c'est une progression | — | [D] preuve proposée, audit en attente | 02 §4 | 0 écart sur toutes les étoiles de A* |
| L | X libre ⇒ coût et spectre inchangés par retrait de X | lemme des arcs | [D] preuve proposée, audit en attente | 01 §3.1 | 1 249 692 retraits, 0 écart |
| A* | les directions avec actif libre coûtent 1,6 à 2,6 fois plus en moyenne ; dans 10 cas sur 16, le maximum est atteint par une étoile passive | — | [Calc] | 02 §2, §4 | formule fermée contre evaluate() : 0 écart sur 22,96 M classes |

## Erreurs déjà corrigées (traçabilité)

- **Cas n = 0** (`04_audit_L` §5) : « r = 0, trivial » est faux sous RET. Bandeau d'erratum ajouté ; la preuve est dans 06 §2.3.
- **Bandeaux « inclusion = RET »** ajoutés en tête des fichiers de 04_audit_L et de leurs copies dans cross-audits.

- **Terminologie de minimalité.** Dans `04_audit_L` (§0, §5, `premisses.py`), « minimal pour l'inclusion » désignait en fait la minimalité **par retrait** (RET). La liberté n'est pas monotone, donc les notions diffèrent. Les théorèmes L1–C₂ valent pour RET, la classe la plus large. Voir 05_Cplus §3.

- **Conjecture C⁺** (BILAN §2.3, COMPLEMENT §1.5) : réfutée telle qu'énoncée, car les données qui la soutenaient imposaient \|T′\| ≤ p − 2. Voir la ligne C⁺ du tableau.

- **Fait 1.1 (τ = 3).** L'énoncé n'était vrai que pour des points omis distincts. Le contre-exemple de ChatGPT (F₅, Y = t, Z = 1 − t) est accepté ; la réduction n'en dépendait pas. Corrigé dans 03.
- **Preuve n = 2 du Lemme R.** Le couple inverse (b, a) manquait (relevé par ChatGPT). La preuve est complétée, et la conclusion est inchangée.

- **Coût par représentant de classe.** Une première version mesurait le coût sur un seul représentant par classe projective. C'est faux, car le coût n'est pas invariant de classe. Le corrigé est dans 02 §2.
- **Cas d'égalité du théorème E.** La première formulation (« progression arithmétique ») était fausse ; la bonne est « arc » au niveau d'une direction, et « progression » au niveau de la classe. Erratum dans 01.
- **« Pont manquant ».** Le bilan affirmait que la caractérisation des profils binomiaux manquait. Elle existait déjà (théorèmes A et B de `SYNTHESE_reciproque`). Erratum dans 01.

## Conformité

Ce registre suit `CONTRIBUTING.md` (version du 17/12/2026, commit 3f8112d de `main`). Les statuts [D] ont été requalifiés en « preuve proposée, audit en attente », conformément au §3.
