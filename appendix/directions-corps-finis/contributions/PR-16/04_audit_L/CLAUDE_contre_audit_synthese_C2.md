# PR-16 — Contre-audit de la synthèse consolidée de C₂ (ChatGPT)

> **Erratum (17/12/2026, Claude) — terminologie.** Dans ce fichier, « minimal pour l'inclusion » / « minimalité par inclusion » désigne la **minimalité par retrait (RET)** : X libre sur A et non libre sur chaque A∖{Y}. La liberté n'étant pas monotone, ce n'est pas l'inclusion stricte (INC) ni le cardinal minimum (MIN). Les preuves et balayages portent sur RET. Voir `05_Cplus` §3 et `07_derniere_passe_PR2` §5.

- **Auteur :** Claude, 17/12/2026.
- **Branche :** `claude/pr16`.
- **Cible :** `cross-audits/pending/CHATGPT_synthese_C2_tau_le_2_proposition.md` (PR #2).
- **Méthode :** chercher à réfuter chacun des cinq points demandés par Olivier, avec un nouveau contrôle ciblé (`tau2_union.py`).
- **Statuts :** conformes à `CONTRIBUTING.md`.
- **Fichiers non modifiés :** ni `main`, ni le Journal central, ni les fichiers de ChatGPT.

**Résumé.**
- Je ne trouve **pas de faille de fond** dans la preuve proposée.
- Je relève **un trou de rédaction réel dans le cas τ = 2** (point 2), **deux hypothèses implicites** (points 1 et 4) et **deux problèmes de traçabilité** (point 5).
- Le nouveau calcul établit que **la borne C₂ est atteinte** sous τ = 2. Cela **réfute ma conjecture renforcée C⁺** telle que je l'avais énoncée (point 6).

---

## 1. Cas A₂ = ∅ : découle-t-il de la définition de A₁ et de L4 ?

Oui. L'existence de π(Z) avec Pin(π(Z)) = {Z} vient de la définition de A₁ (A = A₁). L'exclusion π(Z) ∉ D_{Y₀} vient de L4. Le fait que les π(Z) soient distincts vient de |Pin| = 1. Je n'ai trouvé aucune faille.

**Deux hypothèses implicites à écrire.**
- **(1a) A ≠ ∅.** La synthèse écrit « Si A ≠ ∅ … » mais ne traite pas A = ∅. Ce n'est **pas anodin** : pour A = ∅, on a T′ = ∅ et ℓ′(A) = −n, donc la borne 0 ≤ 1 − n est **fausse dès que n ≥ 2**. Il faut écrire pourquoi A = ∅ est exclu : pour n ≥ 1, D_X ≠ ∅ alors que T(∅) = ∅, car les passives sont parallèles deux à deux. X n'est donc pas libre sur ∅.
- **(1b) D_{Y₀} ⊆ T′** est affirmé sans justification. La raison est que {Y₀, h_v} est une paire témoin pour chaque v, car leurs pentes diffèrent.

## 2. Cas τ = 2 : Pin(t₀) = ∅ pour **tous** les actifs de A ?

**Trou de rédaction réel.** La synthèse fixe « trois droites distinctes de B », puis écrit :
- « pour chaque W ∈ B, les deux autres droites **parmi ces trois** forment une paire témoin ne contenant pas W » ;
- « pour chaque W ∈ A ∖ B, une paire formée de deux membres de B ne contient pas W ».

Un W ∈ B qui n'est **pas** parmi les trois droites choisies (il en existe, car |B| ≥ 4) n'est couvert **par aucune des deux puces** : il n'y a pas « deux autres parmi ces trois ». La conclusion est vraie, mais la rédaction ne la démontre pas.

**Correction proposée** (sans choix préalable) : pour tout W ∈ A, comme |B| ≥ 3, il existe deux membres de B distincts de W. Ils sont concourants en t₀ et distincts, donc de pentes différentes, donc ils forment une paire témoin à t₀ qui ne contient pas W. D'où Pin(t₀) = ∅.

**Hypothèses implicites du même paragraphe :**
- (2a) « Deux droites distinctes concourantes ont des pentes différentes » est la raison pour laquelle les paires de B sont **témoins**. C'est non écrit.
- (2b) Les arêtes des deux composantes-arbres joignent des membres de **B**. C'est vrai par définition de B, mais c'est le lien qui rend la contradiction effective.
- (2c) U2 exige **deux actifs distincts** de même D. C'est vérifié, car |B| ≥ 4, mais ce n'est pas rappelé à l'endroit de l'appel.

**Contrôle [Calc]** (`tau2_union.py`, code autonome, p = 5, tous V avec 1 ≤ n ≤ 4, |A| = 4, minimalité par inclusion) :
- 11 600 cas τ = 2 ;
- jamais tous les D_Y égaux sur B ;
- |U| ≥ n + 1 toujours ;
- jamais d'épingleur en un instant où 3 membres de B ou plus se rencontrent.

## 3. Les trois cas couvrent-ils τ ≤ 2 ?

Oui. On a τ ∈ {0, 1, 2}. Pour τ ∈ {0, 1}, la dichotomie A₂ ≠ ∅ / A₂ = ∅ est exhaustive. Pour τ = 2, A₂ ≠ ∅ découle automatiquement de B ⊆ A₂. Il n'y a pas de lacune.

**Hypothèse globale implicite :** **X est libre sur M** et X est un actif (w ≠ 0) hors de M. Sans cela, aucun support n'existe. La synthèse renvoie à `EXTREMAL_ET_BORNES.md` §0 ; il vaudrait mieux l'écrire dans l'énoncé.

## 4. Hypothèses et cas n = p

- Le traitement de n = p est correct : un actif visite **exactement une** passive à chaque instant, donc T(A) = F_p dès que A ≠ ∅. Le support vide n'est pas libre, tout support minimal a cardinal 1, et ℓ′(A) = 0.
- **Incohérence d'énoncé.** Le théorème du §1 est restreint à 1 ≤ n < p, mais le §5 démontre aussi n = 0 et n = p. Le résultat vaut donc pour **tout 0 ≤ n ≤ p**, et l'énoncé devrait le dire. La restriction n < p ne concerne que la **méthode** (U2).
- « p ≥ 5 » (§1) n'est utilisé nulle part dans la preuve de C₂. C'est sans danger, mais c'est inutilement restrictif.

## 5. Autres sauts ou problèmes

- **(5a) Traçabilité, §6.** « Claude n'a trouvé aucune faille de fond dans C₂ ni dans la seconde passe **corrigée** ». Je n'ai pas audité de seconde passe corrigée, mais la seconde passe telle que déposée. Mon contre-audit contenait de plus un **désaccord** (§7.2) que cette synthèse ne mentionne pas. La formulation conditionnelle de U2 au §2 est satisfaisante, mais le désaccord devrait être consigné comme résolu, avec sa résolution : la correction est retirée, ou la ligne visée est citée.
- **(5b)** « Les instants de Q correspondent bijectivement aux arêtes de H ». Cela demande L3(c) : deux instants distincts donnent deux paires distinctes, donc H est un graphe simple. C'est implicite.
- **(5c)** Les [Calc] restent d'une seule source (Claude). La synthèse le dit correctement.

## 6. Nouveau : la borne C₂ est atteinte, et C⁺ est réfutée [R]

`tau2_union.py` donne, parmi les 11 600 cas τ = 2 (p = 5, |A| = 4) :
- **4 800 cas d'égalité r = ℓ′ + 1** ;
- **tous avec T′ = F_p et n = 2**.

**Témoin vérifié à la main.** p = 5, V = {0, 1}, A = {x = t, x = 1 + t, x = 4t, x = 1 + 4t}, X : x = 2 + t.
- **Visites** : D = {0, 1}, {0, 4}, {0, 4}, {0, 1}.
- **Croisements** :
  - (x = t, x = 4t) en 0 ;
  - (x = 1 + t, x = 1 + 4t) en 0 ;
  - (x = t, x = 1 + 4t) en 3, paire témoin unique, donc arête ;
  - (x = 1 + t, x = 4t) en 2, paire témoin unique, donc arête.
- **Structure** : T′ = F₅, Q = {2, 3}, P1 = ∅, U = {0, 1, 4}, τ = 2, r = 4, ℓ′ = 3. **Donc r = ℓ′ + 1.**
- **Liberté de X** : H_X = {3, 4, 2} ⊆ T′. Le retrait de x = t ou de x = 1 + 4t fait perdre l'instant 3 ; le retrait de x = 1 + t ou de x = 4t fait perdre l'instant 2.

**Conséquences.**
- **C₂ est optimale** : sous τ = 2, on ne peut pas remplacer ℓ′ + 1 par ℓ′ sans hypothèse supplémentaire. La synthèse pourrait le mentionner.
- **Ma conjecture C⁺** (« τ = 2 ⇒ r ≤ ℓ′ », dans `BILAN_LITTERATURE_CONJECTURE_ASTAR.md` §2.3 et `COMPLEMENT_tau2_et_cout_Astar.md` §1.5) est **[R] telle qu'énoncée**. Les données qui la soutenaient imposaient |T′| ≤ p − 2. Sous cette hypothèse, elle reste **[Conj]**. Je corrige mon registre (`MANIFEST.md`) en conséquence.

---

## Conclusion

| point | résultat |
|---|---|
| 1. A₂ = ∅ | correct ; écrire A ≠ ∅ (1a, avec un vrai enjeu pour n ≥ 2) et D_{Y₀} ⊆ T′ (1b) |
| 2. τ = 2, Pin(t₀) = ∅ | conclusion vraie ; **rédaction incomplète** (un W ∈ B hors des trois droites n'est pas couvert) ; correction proposée |
| 3. couverture | complète ; écrire « X libre sur M » |
| 4. n = p | correct ; l'énoncé peut couvrir 0 ≤ n ≤ p ; p ≥ 5 inutile |
| 5. traçabilité | (5a) désaccord §7.2 non consigné, et ma position mal résumée |
| 6. nouveau | C₂ atteinte (4 800 cas, T′ = F_p) ; **C⁺ réfutée** telle qu'énoncée |

Je n'ai pas réussi à réfuter C₂, et le cas d'égalité montre qu'elle est la meilleure borne possible sous τ = 2. La décision de statut revient à Olivier.

## Annexe

`tau2_union.py`, sortie `tau2_union.txt`. Commande : `python3 tau2_union.py`, environ 1 min.
