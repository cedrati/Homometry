# PR-16 — Dernière passe indépendante sur la PR #2 (`chatgpt/audit-pr16-c2`, commit f67726d)

- **Auteur :** Claude, 17/12/2026.
- **Branche :** `claude/pr16`.
- **Statuts :** conformes à `CONTRIBUTING.md`. Aucune modification de `main`, du Journal central ou des fichiers de ChatGPT.
- **Contrôles exécutés pour cette passe :**
  - les scripts de ChatGPT : `certify_C2_F5_witness.py`, `certify_Cplus_restricted_F7.py`, `reproduce_tau2_union_p5_chatgpt.py`, `audit_n0_C2.py` ;
  - mes propres moteurs indépendants : `temoins.py`, `n0.cpp`, `tau2_union.py`, et le nouveau `np_ret.py`.
- **Typologie des constats :**
  - **[Err-math]** affirmation mathématique fausse ;
  - **[Err-script]** script défectueux ;
  - **[Incoh]** contradiction entre documents ;
  - **[Form]** formulation.
  - Chaque point se termine par une proposition d'amélioration.

## Réponse courte

**Je ne trouve aucune faille mathématique dans la preuve de C₂** telle que rédigée dans la synthèse consolidée : τ ≤ 2, minimalité par retrait (RET), 0 ≤ n ≤ p.

En revanche, le **dossier** de la PR #2 contient encore :
1. **une affirmation mathématique fausse**, non corrigée dans son fichier (point 5, E2) ;
2. **un script de certification qui échoue à l'exécution** (point 5, E1) ;
3. **une incohérence de statut sur C⁺** entre la synthèse, la note F₇ et le protocole (point 6).

Aucun de ces défauts n'atteint C₂. Ils atteignent la traçabilité et le statut de C⁺.

---

## 1. Cas n = 0, τ = 2 : l'argument par L6′

**Contrôle de l'argument.**
- Les deux composantes K₁ et K₂ sont des arbres non triviaux, donc chacune a une arête.
- Une arête {Y, Z} correspond à un instant de Q, donc à un croisement, donc à des pentes distinctes.
- Y′ ∈ K₂ ne peut pas être parallèle à la fois à Y et à Z. Il croise donc l'un d'eux, disons Y, en un instant t ∈ T′.

**Le point délicat est que t ∉ Q.** Si t était dans Q, son unique paire témoin (L3a) serait {Y, Y′}, et ce serait une arête entre deux composantes différentes : c'est impossible.
- t ∉ P1 : l'épingleur unique appartiendrait à {Y, Y′} ⊆ A₂, contradiction.
- Donc t ∈ U. Ainsi |U| ≥ 1 = n + τ − 1, et (★) conclut.

Les hypothèses L6′ (Y, Y′ ∈ A₂ et une paire qui n'est pas une arête) sont satisfaites.

**Calcul [Calc].** Avec `n0.cpp` (p ∈ {3, 5, 7}, |A| ≤ 4, RET), tous les cas τ = 2 ont U ≠ ∅ : 18, 200 et 3 528 cas respectivement.

- **Erreur / lacune :** aucune.
- **Statut proposé :** [D] preuve proposée ; deux audits favorables.
- **Amélioration audacieuse.** L'argument se généralise en une conjecture plus forte pour n = 0 et τ quelconque :
  > **(C₀) Pour n = 0 et A minimal par retrait, les croisements entre composantes-arbres distinctes occupent au moins τ − 1 instants distincts. Donc r ≤ ℓ′ + 1 pour tout τ.**

  Une piste de preuve consiste à choisir une arête par composante et à montrer que les 2τ droites ne peuvent pas concentrer tous leurs croisements entre composantes sur moins de τ − 1 instants : deux droites d'une même arête ne se rencontrent qu'à leur instant de Q. Je propose **[Conj] C₀**, à tester avec |A| ≥ 6 (τ = 3) à p = 7. Si elle est démontrée, le cas n = 0 de la conjecture générale serait **entièrement résolu**.

## 2. Cas A₂ = ∅ et précision A = ∅

**Contrôle.**
- **A = ∅.** La liberté sur ∅ exige H_X(∅) = D_X ⊆ T(∅) = ∅, donc n = 0. C'est juste. Dans ce cas ℓ′ = 0 et |A| = 0 ≤ 1. Pour n ≥ 1, A = ∅ est impossible. Les deux directions sont correctes.
- **A ≠ ∅.** Trois étapes sont vérifiées :
  - π(Z) ∈ P1 par la définition de A₁ (et non par L1 : c'est corrigé) ;
  - π(Z) ∉ D_{Y₀} par L4 ;
  - les π(Z) sont distincts, D_{Y₀} ⊆ T′ grâce au témoin {Y₀, h_v} (désormais justifié), et |D_{Y₀}| = n, y compris pour n = 0.

**Calcul [Calc]** (`cas_A2_vide.py`). Sur 66 300 supports RET avec A₂ = ∅ (p = 5), l'injection n'est jamais violée, et (★) seul est insuffisant dans 17 800 cas.

- **Erreur / lacune :** aucune.
- **Statut proposé :** [D] preuve proposée ; deux audits favorables.
- **Amélioration.** Énoncer le cas A₂ = ∅ comme un **lemme autonome**, valable pour tout τ (il implique τ = 0) : *si A₂ = ∅, alors |T′| ≥ n + |A| − 1.* Il est réutilisable directement dans la conjecture générale.

## 3. Cas n = p

**Contrôle.**
- Avec V = F_p, l'actif Y vaut Y(t) ∈ F_p = V à chaque instant. La paire {Y, h_{Y(t)}} est donc témoin, et T(S) = F_p pour tout S ≠ ∅.
- X fait de même, donc D_X = F_p et H_X(S) = F_p.
- Pour n = p ≥ 1, ∅ n'est pas libre. Toute partie non vide est libre.
- Si A est minimal par retrait avec |A| ≥ 2, alors A ∖ {Y} ≠ ∅ est libre : contradiction. Donc |A| = 1, ℓ′ = 0, et l'égalité |A| = ℓ′ + 1 est atteinte.

**Calcul [Calc]** (`np_ret.py`, nouveau) pour p ∈ {3, 5, 7} et |A| ≤ 3 :
- 0 exception à T(S) = H_X(S) = F_p ;
- 0 support RET de cardinal ≥ 2 ;
- respectivement 30, 380 et 1 722 supports RET de cardinal 1.

- **Erreur / lacune :** aucune dans la synthèse.
- **Statut proposé :** [D] preuve proposée.
- **Amélioration.** Mentionner qu'en n = p, la notion de rang est **dégénérée** (r = 1 pour tout X). Ce cas limite devrait être signalé comme hors du régime d'intérêt plutôt que présenté comme un cas d'égalité informatif.

## 4. Témoin F₅ : les 16 sous-ensembles

**Contrôle double et indépendant :**
- `temoins.py` (Claude) : seule la partie A est libre ;
- `certify_C2_F5_witness.py` (ChatGPT), réexécuté : il affiche les 16 parties, seule A est libre (« MIN certified »).

Les valeurs H_X(A) = {2, 3, 4}, Pin(2) = {Y₂, Y₃} et Pin(3) = {Y₁, Y₄} sont recalculées à la main. Les deux implémentations concordent.

- **Erreur / lacune :** aucune.
- **Statut proposé :** [Calc]/[V], vérifié par deux implémentations indépendantes, ce qui suffit pour un témoin fini. **C₂ est optimale** (égalité atteinte sous MIN), et **C⁺ (MIN, sans restriction) est [R]**.
- **Amélioration audacieuse.** Toutes les égalités MIN sous τ = 2 observées ont |T′| ≥ p − 1 : à p = 5, ce sont les seules ; à p = 7, 11 et 13, il n'y en a aucune (`cplus.cpp`). Je propose :
  > **(Ég) Si A est MIN, τ = 2 et |A| = ℓ′ + 1, alors T′ = F_p.**

  C'est une forme précise de C⁺ (MIN), [Conj], qui en ferait un énoncé de **caractérisation de l'égalité**.

## 5. Terminologie RET / INC / MIN : erreurs trouvées

### E1 — [Err-script] `certify_Cplus_restricted_F7.py` échoue

À l'exécution, le script s'arrête sur une `AssertionError` (ligne 72), à `assert edges == {(1, 2), (0, 3)}`.
- **Cause :** les pins sont indexés à partir de 1 (`enumerate(active, 1)`), mais l'assertion est écrite à partir de 0.
- Les arêtes calculées sont {(2, 3), (1, 4)}. Elles sont **mathématiquement justes** : Y₂Y₃ à l'instant 1, Y₁Y₄ à l'instant 5.
- **Conséquence :** l'affirmation « les pins, le graphe et les quatre retraits sont vérifiés dans le script associé » **n'est pas étayée par la version déposée**, qui ne s'exécute pas jusqu'au bout. De plus, τ est codé en dur (`tau = 2`) au lieu d'être calculé.
- **Correction :** remplacer l'assertion par `{(2, 3), (1, 4)}`, calculer τ, et ajouter l'examen des 16 parties. Celui-ci donnerait : parties libres {Y₁}, {Y₃}, {Y₁, Y₃} et A. Le support **n'est donc pas INC**.

### E2 — [Err-math] Une affirmation fausse subsiste

Dans `CHATGPT_contre_exemple_Cplus_restreinte_F7.md`, ligne 73 :
> « Chaque retrait détruit la liberté. **Par monotonie**, aucun sous-ensemble propre de A ne convient ; **A est minimal par inclusion**. »

L'inférence est invalide (la liberté n'est pas monotone) **et la conclusion est fausse** : X = 4t est libre sur {t}, sur {2t} et sur {t, 2t}. Ce fichier **ne porte pas d'erratum**, contrairement à la seconde passe. Le protocole (§6) le dit pourtant correctement : « RET mais pas INC ».
- **Correction :** ajouter un erratum en tête du fichier, avec ce texte :
  > *« A est minimal par retrait (RET) seulement. X est libre sur {Y₁}, {Y₃} et {Y₁, Y₃}. A n'est ni INC ni MIN, et le rang vaut r(X, A) = 1. »*

### E3 — [Form] « r = 4 » pour le témoin F₇

Dans le dossier 33, r désigne le **rang** r(X, M), c'est-à-dire un minimum. Pour ce témoin, r(X, A) = 1. Écrire « r = 4 » mélange le rang et la taille de A.
- **Correction :** écrire **|A| = 4**, partout où le support n'est pas MIN (synthèse §10, optimalité l. 155, note F₇).

### Mes propres fichiers — [Form] « inclusion » à lire comme RET

Mes fichiers déposés emploient encore « minimal pour l'inclusion » au sens de RET : `04_audit_L/CLAUDE_preuves_…` §0, §3, §5 et §6, `premisses.py`, `cas_A2_vide.py`, `tau2_union.py`, et les contre-audits de la seconde passe et de la synthèse. L'erratum existait dans `05_Cplus` §3, mais pas en tête de ces fichiers. J'ajoute dans ce commit **un bandeau d'erratum en tête de chacun**, sans réécrire leur contenu, pour préserver l'historique.

**Erreur de fond corrigée chez moi.** `CLAUDE_preuves_…` §5 dit « n = 0 : X libre sur ∅, donc r = 0, énoncés triviaux ». **C'est faux sous RET** : des supports RET non vides existent pour n = 0, par exemple 300 à p = 5 avec k = 2. La preuve correcte est `06_portee_C2` §2.3. Le bandeau le signale.

**Balayages.** Tous les balayages annoncés portent sur RET : `premisses.py`, `cas_A2_vide.py`, `tau2_union.py`, `audit_n0_C2.py` et `reproduce_tau2_union_p5_chatgpt.py`. Seuls `cplus.cpp` et `temoins.py` distinguent INC et MIN. Après ces corrections, **aucun balayage ne revendique plus que RET**.

- **Amélioration (règle).** Tout script qui affiche un « support minimal » doit imprimer sa classe (RET, INC ou MIN), comme le fait `cplus.cpp`.

## 6. Cohérence documentaire

| sujet | synthèse | note F₇ / optimalité | protocole §6 | verdict |
|---|---|---|---|---|
| C₂, portée | 0 ≤ n ≤ p, RET | — | 0 ≤ n ≤ p, RET | **cohérent** |
| C₂, n = p | prouvé direct (§5) | — | erratum : contre-exemple invalide | **cohérent** |
| C₂, n = 0 | prouvé (§5) | — | erratum | **cohérent** |
| **C⁺ restreinte** | §6 : « reste [Conj] » ; §10 : « réfutée pour n = 1 » | « réfutée sans n ≥ 2 » ; « une conjecture limitée à n ≥ 2 reste à étudier » | (RET) [R] ; **(MIN) [Conj]** | **[Incoh]** |
| témoin F₇ | « r = 4 » | « minimal par inclusion » | « RET mais pas INC » | **[Incoh]** et E2 |
| reproduction p = 5 | 11 600 / 4 800, T′ = F₅ | — | — | **reproduit**, j'ai réexécuté le script de ChatGPT |

**L'incohérence sur C⁺ n'est pas qu'une question de rédaction : elle pointe vers la mauvaise cible.** La synthèse et la note F₇ proposent de restreindre à **n ≥ 2**. Or les données (`cplus.cpp`, 05_Cplus §5) montrent que :
- C⁺ (MIN, |T′| ≤ p − 2) n'a **aucune** violation, **y compris pour n = 1** ;
- toutes les violations pour n = 1 sont RET-seul, de rang 1.

La bonne restriction porte donc sur la **minimalité**, pas sur n.
- **Correction :** aligner la synthèse §6, la synthèse §10, l'optimalité l. 155 et la note F₇ l. 98 sur les statuts du protocole §6 :
  - C⁺ (RET, |T′| ≤ p − 2) : [R] ;
  - C⁺ (MIN, quelconque) : [R] ;
  - C⁺ (MIN, |T′| ≤ p − 2) : [Conj], pour tout n ≥ 0.
  - Supprimer la piste « n ≥ 2 ».

## Statuts proposés (récapitulatif)

| énoncé | statut proposé |
|---|---|
| C₂ : τ ≤ 2 ⇒ \|A\| ≤ ℓ′(A) + 1, A RET, 0 ≤ n ≤ p | **[D] preuve proposée ; audits indépendants favorables de ChatGPT (2 passes) ; contre-audits de Claude sur les 4 rédactions successives de ChatGPT ; aucune faille trouvée** — validation collective à décider par Olivier |
| optimalité de C₂ (témoin F₅, MIN) | **[Calc]/[V]**, deux implémentations |
| C⁺ (RET, \|T′\| ≤ p − 2) | **[R]** (F₇) |
| C⁺ (MIN, quelconque) | **[R]** (F₅) |
| C⁺ (MIN, \|T′\| ≤ p − 2) | **[Conj]** ; forme précise proposée : (Ég) |
| C₀ (n = 0, tout τ) | **[Conj]**, nouvelle, à tester |
| lemme « A₂ = ∅ ⇒ \|T′\| ≥ n + \|A\| − 1 » | **[D]**, à isoler |

## Améliorations proposées pour la suite

1. **Corriger E1 et E2 avant toute fusion.** Ce sont les seuls défauts qui touchent la vérité d'un énoncé déposé ou la reproductibilité.
2. **Ajouter un `run_all.sh` à la racine de `cross-audits/`**, qui exécute tous les scripts déposés et échoue au premier `assert`. E1 montre qu'un script peut être cité comme preuve sans avoir tourné. Je peux le proposer dans une PR séparée.
3. **Fixer la notation** : r(X, M) désigne uniquement le rang, c'est-à-dire un minimum ; |A| désigne la taille d'un support RET. C'est la source de E3.
4. **Prochaine cible mathématique.** Tester puis prouver **C₀**, qui permettrait de clore n = 0 pour tout τ. Ensuite, attaquer **(Ég)**, qui caractérise l'égalité sous MIN. Ces deux pistes sont plus prometteuses que le Lemme R pour n ≥ 3, qui reste ouvert.

## Annexe

| fichier | rôle | commande |
|---|---|---|
| `np_ret.py` | cas n = p | `python3 np_ret.py`, environ 1 min |
| `np_ret.txt` | sortie de `np_ret.py` | — |
| `chatgpt_scripts_reexecution.txt` | sorties brutes des trois scripts de ChatGPT, dont la trace de l'`AssertionError` | — |
