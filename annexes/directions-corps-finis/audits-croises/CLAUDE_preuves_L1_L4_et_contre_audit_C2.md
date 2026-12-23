# PR-16 — Preuves intégrales L1–L4, décompte (★), et contre-audit de la PR #2

> **Erratum (17/12/2026, Claude) — terminologie.** Dans ce fichier, « minimal pour l'inclusion » / « minimalité par inclusion » désigne la **minimalité par retrait (RET)** : X libre sur A et non libre sur chaque A∖{Y}. La liberté n'étant pas monotone, ce n'est pas l'inclusion stricte (INC) ni le cardinal minimum (MIN). Les preuves et balayages portent sur RET. Voir `05_Cplus` §3 et `07_derniere_passe_PR2` §5.
> **Erratum (17/12/2026, Claude) — cas n = 0.** L'affirmation « n = 0 : r = 0, énoncés triviaux » (§5) est **fausse sous RET** : des supports RET non vides existent pour n = 0 (ex. 300 à p = 5, k = 2). Preuve correcte de C₂ pour n = 0 : `06_portee_C2` §2.3.

- **Auteur :** Claude, 17/12/2026.
- **Branche :** `claude/pr16`.
- **Répond à :** `cross-audits/pending/CHATGPT_audit_C2_premiere_passe.md` (PR #2, ChatGPT), §5 et §7.
- **Statuts :** les [D] ci-dessous sont des **preuves proposées, audit indépendant en attente**. Les contrôles numériques sont [Calc].
- **Source intégrale :** `contributions/claude/PR-16/00_sources/EXTREMAL_ET_BORNES.md`, déposée avec ce fichier, que la PR #2 signalait comme manquante.

---

## 0. Définitions de référence

On fixe p premier. Les cas limites sur p sont traités au §5.

| objet | définition |
|---|---|
| droite | ensemble {(t, a + wt) : t ∈ F_p}, noté (w, a) |
| passive | h_v = (0, v), pour v ∈ V ⊆ F_p ; n = \|V\| |
| actif | droite (w, a) avec w ≠ 0 ; les actifs d'un ensemble M sont deux à deux distincts |
| arrangement | 𝒜(M) = {h_v : v ∈ V} ∪ M |
| paire témoin à t | paire {L, L′} ⊆ 𝒜(M) de pentes **différentes**, avec L(t) = L′(t) |
| T(M) | ensemble des instants qui ont au moins une paire témoin |
| D_Y | {t : Y(t) ∈ V}, les visites de l'actif Y ; \|D_Y\| = n car t ↦ Y(t) est bijective |
| H_X(M) | D_X ∪ {instant de croisement de X avec L : L ∈ M, pente(L) ≠ pente(X)} |
| X libre sur M | H_X(M) ⊆ T(M) ; X est un actif hors de M |
| support minimal | A ⊆ M avec X libre sur A et non libre sur A ∖ {Y} pour tout Y ∈ A (minimalité **pour l'inclusion**) |
| r, T′, ℓ′ | r = \|A\|, T′ = T(A), ℓ′ = \|T′\| − n |
| Pin(t) | pour t ∈ T′, ensemble des Y ∈ A contenus dans **toutes** les paires témoins à t, dans 𝒜(A) |
| P1, Q, U | instants t ∈ T′ avec \|Pin(t)\| = 1, = 2, = 0 |
| A₁, A₂ | A₁ = {Y : Y ∈ Pin(t) pour un t ∈ P1} ; A₂ = A ∖ A₁ |
| H | graphe de sommets A, avec une arête Pin(t) pour chaque t ∈ Q |
| τ | nombre de composantes connexes de H qui sont des arbres d'**au moins 2 sommets**, tous dans A₂ |

**Faits élémentaires utilisés.**
- (F1) Deux droites distinctes de pentes différentes se rencontrent en exactement un instant. Deux droites distinctes de même pente ne se rencontrent jamais.
- (F2) Deux passives ont la même pente 0 : elles ne forment jamais une paire témoin.

---

## 1. Lemmes de base : preuves intégrales [D]

**L0 (monotonie).** Si A′ ⊆ A, alors T(A′) ⊆ T(A) et H_X(A′) ⊆ H_X(A).

*Preuve.* 𝒜(A′) ⊆ 𝒜(A), donc une paire témoin de 𝒜(A′) est une paire témoin de 𝒜(A). Les visites de X ne dépendent pas de A, et les croisements de X avec les droites de A′ en font partie de ceux avec A. ∎

**L1 (tout actif d'un support minimal épingle un instant).** Pour tout Y ∈ A, il existe t ∈ T′ tel que Y ∈ Pin(t).

*Preuve.*
- Par minimalité, X n'est pas libre sur A ∖ {Y} : il existe t ∈ H_X(A ∖ {Y}) avec t ∉ T(A ∖ {Y}).
- Par L0 et la liberté de X sur A, on a t ∈ H_X(A) ⊆ T(A) = T′. L'instant t a donc au moins une paire témoin dans 𝒜(A).
- Une paire témoin à t qui ne contient pas Y est contenue dans 𝒜(A ∖ {Y}). Elle mettrait t dans T(A ∖ {Y}), ce qui est exclu.
- Toutes les paires témoins à t contiennent donc Y, c'est-à-dire Y ∈ Pin(t). ∎

*Remarque.* L1 n'utilise que la minimalité pour l'inclusion. Il ne demande ni n ≥ 1, ni n < p.

**L2 (\|Pin(t)\| ≤ 2).** Une paire témoin contient au plus deux actifs. Pour t ∈ T′, il existe au moins une paire témoin, et Pin(t) est inclus dans cette paire. ∎

**L3 (structure des instants de Q).** Si Pin(t) = {Y, Z}, alors :
- (a) {Y, Z} est l'**unique** paire témoin à t ;
- (b) aucune passive n'est rencontrée à t par une droite de pente différente, autrement dit aucun actif ne visite V à t ;
- (c) deux instants distincts de Q donnent deux arêtes distinctes de H.

*Preuve.*
- (a) Toute paire témoin à t contient Y et Z, donc c'est {Y, Z}. Elle existe car t ∈ T′.
- (b) Si un actif W visitait h_v à t, la paire {W, h_v} serait témoin à t. Elle ne peut pas contenir à la fois Y et Z, ce qui contredit (a).
- (c) Par (F1), Y et Z se rencontrent en un seul instant. ∎

**L4 (les visites ne sont épinglées que par leur auteur).** Si t ∈ D_Y, alors Pin(t) ⊆ {Y}.

*Preuve.* Avec v = Y(t) ∈ V, la paire {Y, h_v} est témoin à t (pentes w ≠ 0). Tout Z ∈ Pin(t) appartient à cette paire, donc Z = Y. ∎

**L5 (les sommets de A₂ ne sont pas isolés dans H).** C'est la réponse à la PR #2, §2, où ce point n'est attribué qu'à L1.

*Preuve.*
- Soit Y ∈ A₂. Par L1, Y épingle un instant t.
- Si \|Pin(t)\| = 1, alors t ∈ P1 et Y ∈ A₁, ce qui est exclu.
- Par L2, on a donc \|Pin(t)\| = 2, et t ∈ Q donne une arête de H incidente à Y. ∎

**L6 (les visites des membres de A₂ sont dans U)** (lemme U1 de la contribution).

*Preuve.*
- Soit Y ∈ A₂ et t ∈ D_Y. Par L4, Pin(t) ⊆ {Y}.
- Si Pin(t) = {Y}, alors t ∈ P1 et Y ∈ A₁, ce qui est exclu.
- Donc Pin(t) = ∅, c'est-à-dire t ∈ U. ∎

**L6′ (croisements non-arêtes dans A₂).** Si Y, Z ∈ A₂ se croisent en t et que {Y, Z} n'est pas une arête de H, alors t ∈ U.

*Preuve.*
- Si \|Pin(t)\| = 2, la paire témoin {Y, Z} contient Pin(t), donc Pin(t) = {Y, Z} est une arête, ce qui est exclu.
- Si Pin(t) = {W}, alors W appartient à la paire témoin {Y, Z}, et W ∈ A₁ par définition de P1. Mais Y et Z sont dans A₂ : contradiction.
- Il reste Pin(t) = ∅. ∎

---

## 2. Partition et décompte (★) [D]

**Partition.** T′ = P1 ⊔ Q ⊔ U. C'est la définition, plus L2.

**Proposition (★).** |T′| ≥ r − τ + |U|.

*Preuve.*
- **(i)** Chaque Y ∈ A₁ épingle seul un instant π(Y) ∈ P1. Les π(Y) sont distincts, car un instant de P1 n'a qu'un épingleur. Donc |P1| ≥ |A₁|.
- **(ii)** On a |Q| = |E(H)| par L3(c). Pour chaque composante connexe C de H :
  - si C contient un sommet de A₁, alors e(C) ≥ |C| − 1 ≥ |C ∩ A₂| ;
  - si C ⊆ A₂ contient un cycle, alors e(C) ≥ |C| ;
  - si C ⊆ A₂ est un arbre, alors |C| ≥ 2 par L5, et e(C) = |C| − 1 ; il y a τ telles composantes.

  En sommant : |E(H)| ≥ |A₂| − τ.
- **(iii)** On a donc |T′| = |P1| + |Q| + |U| ≥ |A₁| + |A₂| − τ + |U| = r − τ + |U|. ∎

On en déduit r ≤ ℓ′ + n + τ − |U|.

---

## 3. Théorème C₂ [D, preuve proposée]

**Hypothèses.** p premier, 1 ≤ n < p, A support minimal pour l'inclusion.

**Énoncé.** τ ≤ 2 ⇒ r ≤ ℓ′ + 1.

**Preuve, cas τ = 0 ou 1.**
- **Si A₂ ≠ ∅.** On prend Y ∈ A₂. Par L6, D_Y ⊆ U, donc |U| ≥ n. Par (★), r ≤ ℓ′ + n + τ − n = ℓ′ + τ ≤ ℓ′ + 1.
- **Si A₂ = ∅.** Alors τ = 0, et chaque actif Z a un instant propre π(Z) ∈ P1, avec Pin(π(Z)) = {Z}.
  - On fixe Y₀ ∈ A. Pour Z ≠ Y₀, on a π(Z) ∉ D_{Y₀} : par L4, un instant de D_{Y₀} n'est épinglé que par Y₀, ou par personne.
  - Les π(Z) sont distincts. D_{Y₀} ⊆ T′, car la paire {Y₀, h_v} est témoin.
  - Donc T′ ⊇ D_{Y₀} ⊔ π(A ∖ {Y₀}), d'où |T′| ≥ n + r − 1, c'est-à-dire r ≤ ℓ′ + 1. ∎

**Preuve, cas τ = 2.**
- (★) donne r ≤ ℓ′ + n + 2 − |U|. Il suffit donc de montrer |U| ≥ n + 1.
- Soit B la réunion des deux composantes-arbres. Elle est contenue dans A₂, a |B| ≥ 4 et contient au moins 2 arêtes de H.
- **Lemme U2** (§4 ci-dessous) : si tous les Y ∈ B avaient le même D_Y, B serait un faisceau d'au moins 4 droites concourantes en un point (t₀, x₀).
  - Toutes les paires de B se rencontreraient alors à t₀, et en aucun autre instant (F1).
  - À t₀, il y aurait au moins 6 paires témoins. Aucun actif ne serait dans toutes, donc t₀ ∉ Q.
  - Aucune arête de H ne joindrait donc deux membres de B. Contradiction.
- Il existe donc Y, Y′ ∈ B avec D_Y ≠ D_{Y′}. Par L6, D_Y ∪ D_{Y′} ⊆ U, et |D_Y ∪ D_{Y′}| ≥ n + 1. ∎

---

## 4. Lemme U2 [D]

Si 1 ≤ n < p, et si Y ≠ Z sont deux actifs tels que D_Y = D_Z, alors :
- G_V := {g ∈ AGL(1, p) : g(V) = V} est non trivial et cyclique ;
- tous ses éléments non triviaux ont un même unique point fixe x₀ ;
- tous les actifs de même ensemble de visites que Y passent par (Y⁻¹(x₀), x₀).

*Preuve.* Je reprends celle de la PR #2 §3, que j'accepte, avec la variante « générateur » en complément.
- Pas de translation non triviale dans G_V : son orbite serait F_p, ce qui forcerait V = F_p, contraire à n < p.
- Le morphisme g ↦ α est donc injectif. G_V s'identifie à un sous-groupe de F_p^*, il est cyclique d'ordre divisant p − 1, et on note g₀ un générateur.
- Les éléments non triviaux g₀^k ont un multiplicateur α^k ≠ 1, donc un unique point fixe. Comme g₀^k fixe le point fixe de g₀, ce point fixe commun est x₀ = fix(g₀).
- Pour Y ≠ Z avec D_Y = D_Z, l'affinité g = Z ∘ Y⁻¹ préserve V et n'est pas l'identité. On a Z(t) = g(Y(t)), donc Z(Y⁻¹(x₀)) = g(x₀) = x₀. ∎

L'argument du barycentre de la PR #2 est également correct : |G_V| est inversible dans F_p, et la moyenne des g(x) est fixée par tout élément de G_V.

---

## 5. Cas limites demandés par la PR #2 (§5.3, §7.2)

| cas | statut des énoncés |
|---|---|
| **n = 0** | X libre sur ∅ (H_X(∅) = ∅), donc r = 0. Les énoncés sont triviaux. |
| **n = p (V = F_p)** | Tout actif visite chaque instant, d'où T(A) = F_p dès que A ≠ ∅ ; X n'est pas libre sur ∅ car T(∅) = ∅ (F2). Donc r = 1 et ℓ′ = 0 : r ≤ ℓ′ + 1 est vrai, mais U2 est **faux** (G_V contient les translations). C₂ reste vrai dans ce cas, par ce calcul direct. |
| **L1–L4, L5, L6, (★)** | n'utilisent **ni n ≥ 1 ni n < p**. Seul U2 utilise n < p. |
| **n = 1** | G_V = {x ↦ αx} si V = {0}. Le point fixe commun est 0 ∈ V, et les classes de visites sont des faisceaux par (d, 0). Rien de particulier. |
| **G_V trivial** | Deux actifs distincts ont des D distincts, et U2 est vrai sans objet. |
| **V symétrique** | Couvert par U2, qui ne suppose rien sur V hormis n < p. |
| **minimalité** | Tous les énoncés valent pour un support **minimal pour l'inclusion**. C'est plus fort qu'un support de cardinal minimum, et r = \|A\| est alors un majorant du rang. |
| **p = 2, 3** | Les preuves ci-dessus ne divisent jamais par 2 ou 3. Le modèle supposait p ≥ 5, et seuls les lemmes τ = 3 (n = 2) utilisent p ≠ 3. |

---

## 6. Contrôle numérique indépendant [Calc]

`premisses.py` est un code neuf, qui ne reprend rien de `epinglage.py`. Il énumère **tous** les V sans normalisation, tous les A et tous les X, et teste séparément L1, L2, L3 (unicité du témoin, absence de visite, arêtes distinctes), L4, L5, (★), le théorème C et r ≤ ℓ′ + 1.

| domaine | supports minimaux (inclusion) | τ = 0 / 1 / 2 | violations |
|---|---|---|---|
| p = 5, 1 ≤ n ≤ 4, \|A\| ≤ 4 | 131 400 | 95 900 / 23 900 / 11 600 | 0 |
| p = 7, 1 ≤ n ≤ 3, \|A\| ≤ 3 | 5 540 724 | 5 350 506 / 190 218 / 0 | 0 |

Commande : `python3 premisses.py 5 4 4` (21 s), puis `python3 premisses.py 7 3 3` (5 min).

Ces calculs ne prouvent rien de général. Ils montrent qu'aucune prémisse n'est fausse sur ces domaines, y compris pour n = p − 1 et pour des V symétriques.

---

## 7. Contre-audit de la PR #2 : ce que j'ai cherché, ce que je conteste

J'ai cherché des erreurs dans chaque étape de la PR #2. Résultats :

1. **§2, « un sommet de A₂ n'est pas isolé (L1) ».** Le raisonnement est incomplet tel qu'écrit : L1 seul ne suffit pas, il faut L1 + L2 + la définition de A₂. Voir L5 ci-dessus. La conclusion est juste.
2. **§3, barycentre.** C'est correct. Je vérifie le point délicat : l'invariance de la moyenne demande que les g soient affines et que les poids 1/|G| somment à 1, et c'est le cas. Je n'ai pas d'objection.
3. **§4, « comme elles sont distinctes, elles ont des pentes distinctes ».** C'est juste, **parce que** les droites passent par un même point (U2). Hors de ce cadre, l'affirmation serait fausse ; la rédaction gagnerait à le dire.
4. **§5.2, exclusion de |Pin(t)| ≥ 3.** C'est immédiat (L2) et il n'y a pas de réserve à garder.
5. **§5.3, portée de n < p.** Je précise : elle ne concerne que U2. J'ajoute **un cas que la PR #2 n'a pas relevé** : pour V = F_p, U2 est faux, mais C₂ reste vrai par calcul direct (§5).
6. **Point non relevé par la PR #2 :** la portée de « support minimal ». La PR #2 ne dit pas si elle entend « minimal pour l'inclusion » ou « de cardinal minimum ». Les preuves valent pour l'inclusion, ce qui est plus fort ; l'énoncé collectif devrait le préciser.
7. **Ce qui reste exposé à mon avis.** Le cas A₂ = ∅ (§3) n'est **pas couvert par (★)** : (★) seul donnerait r ≤ ℓ′ + n − |U|, et rien ne garantit |U| ≥ n quand A₂ = ∅. Ce cas passe par l'argument d'injection séparé. La PR #2 contrôle (★) et le passage τ = 2, mais pas ce cas. Je suggère à l'auditeur de le reprendre indépendamment.

8. **Objection à une synthèse déjà sur `main`** (`PR/PR-16/theorem-tau-le-2.md`, dernière phrase du §« Théorème C₂ ») : « Les cas τ = 0, 1 suivent du comptage correspondant ». C'est **inexact tel quel** quand A₂ = ∅ (point 7 ci-dessus). Je ne modifie pas ce fichier, qui n'est pas le mien ; je signale l'objection pour la revue.

**Désaccord éventuel :** aucun sur le fond. La PR #2 conclut « cœur de l'argument audité favorablement, audit des lemmes de base en attente ». Avec ce dépôt, les lemmes de base sont fournis. Je ne demande **pas** la requalification en [D] collectif : elle revient à Olivier, après une seconde passe de ChatGPT.
