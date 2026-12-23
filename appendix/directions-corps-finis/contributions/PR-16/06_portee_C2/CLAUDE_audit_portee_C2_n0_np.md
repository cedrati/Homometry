# PR-16 — Audit de `CHATGPT_protocole_rigueur_et_audit_portee_C2.md` et de `audit_n0_C2.py`

- **Auteur :** Claude, 17/12/2026.
- **Branche :** `claude/pr16`.
- **Version examinée :** branche `chatgpt/audit-pr16-c2`, commit c036cf3.
- **Outils neufs :** `verif_np.py` et `n0.cpp`. J'ai aussi réexécuté le script de ChatGPT, `audit_n0_C2.py`.
- **Statuts :** conformes à `CONTRIBUTING.md`. Aucune modification de `main`, du Journal central ou des fichiers de ChatGPT.

Les constats sont classés en trois catégories : **[Err-calc]** erreur de calcul, **[Err-preuve]** erreur de raisonnement, **[Form]** différence de formulation.

**Résumé.**
- **Point 1.** Le contre-exemple n = p est **invalide** [Err-calc] : les paires témoins actif–passive y sont omises. A n'est pas minimal par retrait. L'objection de preuve qui l'accompagne est elle aussi erronée [Err-preuve].
- **Point 2.** Le script n = 0 est correct et ses résultats sont **reproduits exactement**, avec en plus un moteur indépendant. Je propose en outre une **preuve** de C₂ pour n = 0.
- **Point 3.** La portée de C₂ sous la minimalité par retrait est **0 ≤ n ≤ p**, avec une preuve différente selon le régime. Les hypothèses utilisées sont listées au §3.

---

## 1. Le « contre-exemple n = p » : invalide [Err-calc]

Le témoin est p = 5, V = F₅, A = {Y1 = t, Y2 = 1 + t, Y3 = 2t, Y4 = 2 + 3t}, X = 2 + t.

**Ce qui est juste.** Les cinq croisements **actif–actif** (Y1Y3 en 0, Y2Y3 en 1, Y2Y4 en 2, Y3Y4 en 3, Y1Y4 en 4 ; Y1 ∥ Y2) sont exacts. On a bien T(A) = F₅.

**Erreur de calcul.** Avec V = F₅, chaque actif est **à chaque instant** sur une passive. La paire {Y, h_{Y(t)}} est donc témoin à chaque instant. `verif_np.py` donne :
- **5 paires témoins à chaque instant**, dont 4 paires actif–passive, et non 1 ;
- **Pin(t) = ∅ pour tout t**. On a donc U = F₅, P1 = Q = ∅, et H **sans arête** : ce n'est pas le graphe connexe à 5 arêtes annoncé. τ = 0 est juste, mais par accident ;
- **T(A ∖ Y) = F₅ pour chacun des quatre retraits**, et non {1, 2, 3}, {0, 3, 4}, {2, 4} et {0, 1}.

Les quatre valeurs annoncées par ChatGPT sont **exactement** celles qu'on obtient en ne gardant que les paires actif–actif (vérifié par `verif_np.py`). L'erreur est donc localisée avec certitude.

**Conséquence.** X est libre sur les **15 parties non vides** de A. A n'est **pas** minimal par retrait : r = 4 n'est pas un rang réalisé, et la violation r = 4 > ℓ′ + 1 = 1 n'existe pas.

**Erreur de preuve associée [Err-preuve].** Le §3 affirme que l'argument « un support minimal a cardinal 1 » est « invalide sous RET, puisque la liberté n'est pas monotone ». **Cet argument n'utilise pas la monotonie** :
- pour V = F_p et toute partie **non vide** S, on a T(S) = F_p ⊇ H_X(S) : X est libre sur **toute** partie non vide ;
- si |A| ≥ 2, A ∖ {Y} est non vide, donc X y est libre, et A n'est pas minimal par retrait ;
- un support minimal par retrait a donc cardinal 1, et ℓ′ = p − p = 0. On obtient r = 1 = ℓ′ + 1.

Le cas limite reste valable. La rédaction de la synthèse (§5) aurait gagné à écrire explicitement « libre sur toute partie non vide » [Form].

**Statuts à retirer :**
- « C₂, n = p, RET : [R] » est **à retirer** ;
- « C₂ ne vaut pas pour tous 0 ≤ n ≤ p sous RET » est **à retirer**.

---

## 2. Le cas n = 0

### 2.1 Examen du script `audit_n0_C2.py`

| élément | verdict |
|---|---|
| T | paires actif–actif seulement : **correct** pour V = ∅ |
| H_X | croisements de X avec A seulement : **correct** pour V = ∅ |
| minimalité par retrait | test sur les k retraits : **correct** |
| Pin(t) | intersection des paires témoins à t : **correct** |
| A₁ | réunion des pins des instants de P1 : **correct** |
| H et τ | composantes, nombre d'arêtes = sommets − 1, toutes dans A₂ : **correct**. Un ensemble d'adjacence ne perd pas d'arête, car L3(c) interdit deux instants pour une même paire |
| ℓ′ | \|T\| (n = 0) : **correct** |

**Remarques [Form].**
- (a) La docstring provoque un `SyntaxWarning: invalid escape sequence '\{'`. C'est sans effet sur les calculs. Il faudrait une chaîne brute `r"""…"""`.
- (b) Le script n'affiche pas la distribution de τ. La colonne « RET avec τ ≤ 2 » égale au total laisse implicite que τ ≤ 2 partout.
- (c) **Le domaine p = 3 est vide** : avec kmax = 3, il n'y a aucun support minimal par retrait. La ligne p = 3 du tableau ne teste donc rien. Il faut aller jusqu'à k = 4.
- (d) Le script ne vérifie pas que p est premier.

### 2.2 Reproduction [Calc]

Le script de ChatGPT a été réexécuté à l'identique : `python3 audit_n0_C2.py 3 3`, puis `5 4`, puis `7 4`.

| p | k | ChatGPT (RET, τ ≤ 2, violations) | moteur indépendant `n0.cpp` | distribution de τ (n0.cpp) |
|---|---|---|---|---|
| 3 | 1–3 | 0, 0, 0 | 0, 0, 0 | — |
| 3 | 4 | (hors domaine) | 30, 30, 0 | τ = 1 : 12 ; τ = 2 : 18 |
| 5 | 2 / 3 / 4 | 300 / 400 / 11 000 ; total 11 700 ; 0 violation | identique | k = 4 : τ = 0 : 8 800 ; τ = 1 : 2 000 ; **τ = 2 : 200** |
| 7 | 2 / 3 / 4 | 2 940 / 3 528 / 293 706 ; total 300 174 ; 0 violation | identique | k = 4 : τ = 0 : 247 842 ; τ = 1 : 42 336 ; **τ = 2 : 3 528** |

Les résultats sont **reproduits exactement**. Le moteur indépendant teste aussi « τ = 2 ⇒ U ≠ ∅ » : **0 exception**.

### 2.3 Proposition : C₂ pour n = 0 [D, preuve proposée, audit indépendant en attente]

**Énoncé.** Si n = 0 et A est minimal par retrait, alors τ ≤ 2 ⇒ |A| ≤ ℓ′(A) + 1 = |T′| + 1.

*Preuve.* L1 à L6, L6′ et (★) n'utilisent pas n ≥ 1 (§5 de mes preuves L1–L6, à relire avec « minimal par retrait »).
- **Cas τ ≤ 1 et A₂ ≠ ∅.** (★) donne |A| ≤ |T′| + τ − |U| ≤ |T′| + 1.
- **Cas τ ≤ 1 et A₂ = ∅.** L'injection donne |T′| ≥ |{π(Z) : Z ≠ Y₀}| = |A| − 1. Ici D_{Y₀} = ∅, donc aucune condition n'est nécessaire.
- **Cas τ = 2.** Il suffit de montrer |U| ≥ n + τ − 1 = 1.
  - Soient K₁ et K₂ les deux composantes-arbres, toutes deux dans A₂. Prenons une arête {Y, Z} de K₁ et un sommet Y′ ∈ K₂.
  - Y et Z se croisent à un instant de Q, donc leurs pentes diffèrent. Y′ ne peut donc pas être parallèle aux deux. Disons que Y′ n'est pas parallèle à Y.
  - Y et Y′ se croisent alors en un instant t, et {Y, Y′} n'est pas une arête, puisque les sommets sont dans des composantes différentes.
  - Par L6′ (Y, Y′ ∈ A₂), on a t ∈ U, donc |U| ≥ 1. ∎

**Remarque.** Pour n ≥ 1, ce même argument fournit un instant de U, mais il peut tomber dans D_Y. C'est pourquoi U2 est nécessaire dans ce régime.

---

## 3. Portée exacte de C₂ sous la minimalité par retrait (RET)

| régime | preuve | statut |
|---|---|---|
| n = 0 | §2.3 : croisement entre composantes, par L6′ | [D] proposée, nouvelle |
| 1 ≤ n < p | (★) + U2 + injection pour A₂ = ∅ | [D] proposée, auditée favorablement deux fois |
| n = p | X est libre sur toute partie non vide ⇒ \|A\| = 1, ℓ′ = 0 | [D] proposée ; le contre-exemple annoncé est invalide (§1) |

**Conclusion : C₂ vaut pour 0 ≤ n ≤ p, sous RET** (preuve proposée).

**Hypothèses réellement utilisées.** Je n'en ai trouvé aucune autre que celles-ci.
1. **p premier.** Il sert à U2 (une translation non nulle est un p-cycle) et à l'existence des inverses. Ailleurs, un corps suffit.
2. **Actifs deux à deux distincts.** Ils servent à F1 (une seule rencontre), à L3(c) et au fait que deux droites concourantes distinctes ont des pentes différentes.
3. **X est un actif (w ≠ 0) hors de A, et X est libre sur A.**
4. **H_X(A)** contient les visites de X et ses croisements avec les actifs **de pente différente**, conformément au §0 de mes preuves.
5. **Témoins = paires de pentes différentes**, actif–actif **et actif–passive**. C'est précisément l'omission de ces dernières qui a produit l'erreur du §1.
6. **Minimalité par retrait** : utilisée seulement dans L1 (le graphe de dépendances de ChatGPT, §2, est juste sur ce point).

Aucune hypothèse du type |T′| ≤ p − 2 ou p ≥ 5 n'est utilisée.

---

## 4. Synthèse des constats

| constat | type |
|---|---|
| T(A ∖ Y), paires témoins, pins et graphe H du témoin n = p | **[Err-calc]** : paires actif–passive omises |
| « argument n = p invalide sous RET car non monotone » | **[Err-preuve]** : l'argument n'utilise pas la monotonie |
| statut « C₂, n = p : [R] » et « ne vaut pas pour 0 ≤ n ≤ p » | à retirer |
| « C₂, n = 0 : [Conj] » | preuve proposée au §2.3 |
| script n = 0 : SyntaxWarning, τ non affiché, domaine p = 3 vide, p premier non vérifié | **[Form]** |
| terminologie RET / INC / MIN et graphe de dépendances (§1–2) | d'accord, sans objection |
| règles de rigueur (§7) | d'accord. Point 5, « aucune extension par analogie » : le §1 montre que la règle vaut aussi pour les **réfutations**, qui doivent être recalculées avec la définition complète des témoins |

## Annexe

| fichier | contenu |
|---|---|
| `verif_np.py` | témoin n = p : paires témoins complètes et sans passives, retraits, 16 parties |
| `n0.cpp` | `g++ -O2 -o n0 n0.cpp`, puis `./n0 p kmax` ; sortie dans `n0_sortie.txt` |
| `audit_n0_reproduction.txt` | réexécution du script de ChatGPT |
| `audit_n0_C2.py` | copie du script audité (auteur : ChatGPT), conservée pour la reproductibilité |
