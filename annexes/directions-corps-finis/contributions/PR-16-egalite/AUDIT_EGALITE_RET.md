# Cas d'égalité de la borne générale |A| ≤ ℓ′(A) + 1 : audit et classification

- **Auteur :** Claude (Anthropic).
- **Date :** 17/12/2026.
- **Branche :** `claude/egalite-RET`, empilée sur `claude/audit-Tstar-nouveaute` (PR #12), qui n'est pas modifiée.
- **Demande :** Olivier, 17/12, 16:04.

**Garde-fous.**
- Aucun identifiant H-PR n'est créé et aucun registre canonique ni aucune branche existante n'est modifié.
- **Aucune nouveauté n'est revendiquée.** La comparaison bibliographique (§6) est partielle.

**Statuts.**

| code | sens |
|---|---|
| [D-cand] | preuve candidate complète, non auditée de façon croisée |
| [Cl] | résultat classique |
| [Calc] | calcul sur le domaine indiqué ; **jamais une preuve** |
| [Conj] | conjecture |
| [R] | réfuté |

Les définitions sont celles de `04_audit_L` §0 (branche `claude/pr16`) : V, n, actifs, T(A), D_Y, Pin, P1, Q, U, A₁, A₂, H, τ. On note aussi :
- P la configuration duale : (w, a) pour un actif, (0, v) pour une passive ;
- « PU » l'existence d'un instant de T(A) qui n'a **qu'une seule** paire témoin.

---

## 0. Résumé

1. **Description unifiée [D-cand].** Pour un support RET avec |P| ≥ 3 :

   > **|A| = ℓ′(A) + 1 ⇔ |D(P)| = |P| et la verticale est déterminée.**

   La saturation géométrique (mécanisme A) **décrit donc tous les cas d'égalité**. La saturation combinatoire (mécanisme B) en est un **sous-cas**, et non une alternative disjointe. Les deux branches de la preuve se distinguent par Q = ∅ ou Q ≠ ∅, mais **une structure de la branche B admet toujours aussi la description A** (§5).

2. **Branche B, caractérisation exacte [D-cand].** Pour |A| ≥ 2, les conditions « Q = ∅ et égalité » équivalent à la structure suivante :
   - il existe U de taille n − 1 avec D_Y = U ⊔ {π(Y)} pour tout actif Y, où les π(Y) sont distincts ;
   - tous les croisements entre actifs ont lieu dans U.

   Conséquences : n ≥ 1, et pour n = 1 la classification est complète (famille F2, §4).

3. **INC et MIN [D-cand]** (§3).
   - **INC coïncide logiquement avec MIN_A**, c'est-à-dire MIN quand l'univers est A lui-même. Le « MIN » de `cplus.cpp` est donc INC, et les statuts antérieurs « C⁺ (MIN) » doivent se lire « C⁺ (INC) ».
   - Le MIN relatif à un univers M est intermédiaire : MINglob ⇒ MIN_M ⇒ INC ⇒ RET.
   - Avec M égal à toutes les droites actives (MINglob), le **rang global vaut au plus 2** sur tous les domaines testés ([Calc], p ≤ 13). MINglob réduit donc l'égalité à |A| ≤ 2, et rend C⁺ et Ég **vacuitaires**.

4. **Familles infinies [D-cand]** :
   - F1 : |A| = 1 ;
   - F2 : n = 1, actifs parallèles, |A| = 1 + m·d ;
   - F3 : n = p − 1, |A| = 2 ;
   - F6 : n = 2, faisceau complet, |A| = p − 1, INC.

5. **Contre-exemples** :
   - [R] : égalité ⇒ T = F_p ;
   - [R] : Ég sous RET ;
   - [R] : « les supports RET ont τ ≤ 2 ». Des supports avec τ = 3 existent à p = 7 et |A| = 6, ce qui **corrige mon document de la PR #12**.

6. **INC interdit** les cas d'égalité avec n = 0 et la famille F2. Sous INC, aucune violation de C⁺-INC ni de Ég-INC n'apparaît à p ≤ 7, |A| ≤ 6.

---

## 1. Vérification formelle des deux caractérisations

**(E0)** Pour tout couple (V, A) : |A| = ℓ′(A) + 1 ⇔ |T(A)| = n + |A| − 1 = |P| − 1. C'est la définition de ℓ′.

**Dictionnaire (rappel).** |T(A)| = |D(P)| − [verticale ∈ D(P)] (PR #12, §3.4). Les pentes finies déterminées correspondent aux instants de T, et la verticale correspond aux paires de même pente w. La verticale est déterminée ⇔ n ≥ 2 ou A contient deux actifs parallèles.

### 1.1 Mécanisme A (saturation géométrique) [D-cand]

> **Prop. EA.** Soit (V, A) avec |P| ≥ 3 et PU. Alors |T(A)| = |P| − 1 ⇔ (|D(P)| = |P| et verticale ∈ D(P)).

*Preuve.*
- Par T, |D(P)| ≥ |P|.
- Comme |T| = |D(P)| − [vert], on a |T| = |P| − 1 ⇔ (|D| = |P| et vert) ou (|D| = |P| − 1 et non vert). Le second cas est exclu par T. ∎

### 1.2 Mécanisme B (saturation combinatoire) [D-cand]

> **Prop. EB.** Soit A un support RET avec |A| ≥ 2. Les deux énoncés suivants sont équivalents :
> - **(a)** Q = ∅ et |T(A)| = n + |A| − 1 ;
> - **(b)** il existe U ⊆ F_p, avec |U| = n − 1, et une application injective π : A → F_p ∖ U tels que :
>   - (b1) D_Y = U ⊔ {π(Y)} pour tout Y ∈ A ;
>   - (b2) tout croisement entre deux actifs de pentes différentes a lieu dans U.
>
> Dans ce cas, U est exactement l'ensemble des instants non épinglés, P1 = π(A), Pin(π(Y)) = {Y}, et T(A) = U ⊔ π(A).

*Preuve de (a) ⇒ (b).*
- On note Π(Y) l'ensemble des instants de P1 épinglés par Y seul.
- Q = ∅ et L5 donnent A₂ = ∅. Avec L1, |Π(Y)| ≥ 1 pour tout Y.
- **Étape 1.** Pour Y₀ fixé, les Π(Y) (Y ≠ Y₀) sont disjoints deux à deux et disjoints de D_{Y₀} (par L4), et D_{Y₀} ⊆ T. Donc |T| ≥ n + Σ_{Y≠Y₀} |Π(Y)| ≥ n + |A| − 1.
- **Étape 2.** L'égalité force |Π(Y)| = 1 pour Y ≠ Y₀, et T = D_{Y₀} ⊔ ⋃_{Y≠Y₀} Π(Y). Comme |A| ≥ 2, en faisant varier Y₀, on obtient |Π(Y)| = 1 pour tout Y. On note Π(Y) = {π(Y)}.
- **Étape 3.** π(Y₀) ∈ T n'est pas un π(Y) pour Y ≠ Y₀, puisque l'épingleur est unique. Donc **π(Y₀) ∈ D_{Y₀}**.
- **Étape 4.** T = P1 ⊔ U, puisque Q = ∅, et P1 = π(A). Par l'étape 2, T ∖ D_{Y₀} ⊆ P1, donc U ⊆ D_{Y₀}. Par ailleurs, D_{Y₀} ∩ P1 = {π(Y₀)}, puisque les autres π(Y) ne sont pas dans D_{Y₀} (L4). D'où D_{Y₀} = U ⊔ {π(Y₀)} et |U| = n − 1.
- **Étape 5 (b2).** Soit c un croisement de Y et Z, avec c ∈ T.
  - Si c = π(W) avec W ∉ {Y, Z}, la paire {Y, Z} est une paire témoin qui ne contient pas W : contradiction.
  - Si c = π(Y), alors Z rencontre Y en un point de valeur Y(π(Y)) ∈ V. Donc Z visite V à cet instant, et {Z, h} est une paire témoin sans Y : contradiction.
  - Donc c ∈ U. ∎

*Preuve de (b) ⇒ (a).*
- On a T(A) = ⋃ D_Y ∪ {croisements} = U ∪ π(A), de taille n − 1 + |A| : c'est l'égalité.
- **Instants de U.** En u ∈ U, tous les actifs visitent V. Les paires {Y, h} et {Z, h′} ne partagent aucun actif, donc Pin(u) = ∅.
- **Instants π(Y).** En π(Y), aucun autre actif ne visite V, puisque π(Y) ∉ U ∪ {π(Z)}. Aucun croisement n'y a lieu, par (b2). La seule paire témoin est donc {Y, h_{Y(π(Y))}}, et Pin = {Y}.
- Il n'y a donc aucun instant épinglé par deux actifs : Q = ∅. ∎

*Remarque.* Le sens (b) ⇒ (a) n'utilise pas RET. Le sens (a) ⇒ (b) l'utilise via L1 (|Π(Y)| ≥ 1).

**Corollaires.**

| | énoncé | justification |
|---|---|---|
| **EB1** | Dans la branche B avec égalité et \|A\| ≥ 2, on a **n ≥ 1** | car π(Y) ∈ D_Y. Pour n = 0, l'égalité ne se produit que si Q ≠ ∅. |
| **EB2** | Chaque π(Y) n'a qu'une seule paire témoin : **PU est automatique** | preuve de (b) ⇒ (a) |
| **EB3** | Pour n = 1, U = ∅ : **tous les actifs sont deux à deux parallèles** | (b2) |
| **EB4** | Si \|A\| ≥ 2 et n = p, l'égalité est impossible | RET impose \|A\| = 1 pour n = p |

### 1.3 Description unifiée [D-cand]

> **Théorème EU.** Soit A un support RET avec |P| = n + |A| ≥ 3. Alors :
> |A| = ℓ′(A) + 1 ⇔ |D(P)| = |P| et verticale ∈ D(P).

*Preuve.*
- **(⇐)** Par le dictionnaire, |T| = |P| − 1.
- **(⇒)** Il suffit de montrer PU, puis d'appliquer EA.
  - Si Q ≠ ∅, PU découle de L3a.
  - Si Q = ∅ et |A| ≥ 2, PU découle de EB2.
  - Si |A| = 1, RET impose n ≥ 1 (pour n = 0, X serait libre sur ∅). Un instant de D_Y n'a alors qu'une paire témoin {Y, h}. ∎

**Cas |P| = 2, hors de l'énoncé.**
- (n, |A|) = (1, 1) : égalité, avec |D(P)| = 1 et la verticale non déterminée.
- (0, 2), pentes distinctes : égalité, avec |D(P)| = 1 et la verticale non déterminée.

Ce sont les deux seules exceptions.

### 1.4 Contrôle numérique des caractérisations [Calc]

L'énumérateur `egalite.cpp` est un **moteur neuf** (§2). Il compte comme échecs, avec 0 attendu :
- les violations de |T| = |D(P)| − [vert] ;
- les cas d'égalité avec PU mais sans saturation ;
- les échecs de la structure (b1), (b2), |U| = n − 1 et T = U ⊔ π(A) en branche B ;
- les violations de la borne générale.

**Résultat : 0 échec dans chacune des quatre catégories, sur tous les domaines du §2.** De plus, la catégorie « Q = ∅ sans PU » n'est **jamais** apparue parmi les cas d'égalité, comme le prévoit EB2.

---

## 2. Énumérateur

### 2.1 Audit de l'existant

`05_Cplus/cplus.cpp` (branche `claude/pr16`) définit :

| notion | définition dans le code |
|---|---|
| INC | « aucune partie propre de A n'est libre » |
| MIN | « aucune partie de cardinal < \|A\| n'est libre » |

**Ce sont deux formulations du même prédicat.** Une partie de A est propre si et seulement si son cardinal est < |A|. Le code calcule d'ailleurs `mn = (minfree == k)`, ce qui coïncide toujours avec `inc`.

Ce n'est pas un bogue de calcul, mais une **confusion de vocabulaire de ma part** : la hiérarchie « MIN ⇒ INC ⇒ RET » affichée dans l'en-tête n'est **pas stricte** dans ce code. La correction est au §3.

### 2.2 Nouvel énumérateur `egalite.cpp`

C'est un code neuf, qui ne reprend ni `cplus.cpp`, ni `general.py`, ni `premisses.py`.

**Normalisation (sans perte de généralité) :** (1, 0) ∈ A par affinité du temps ; 0 ∈ V, et 1 ∈ V si n ≥ 2, par affinité des valeurs.

**Pour chaque (V, A, X) avec X libre sur A et RET, il calcule :**
- la classe de minimalité : RET-seul, INC, ou MINglob (par le rang global) ;
- l'égalité, la branche (|A| = 1, Q ≠ ∅, Q = ∅ avec PU, Q = ∅ sans PU), τ, et si T = F_p ;
- les contrôles du §1.4.

Un utilitaire `rang_global.cpp` calcule le rang global.

| domaine | durée | supports RET (INC / RET-seul) |
|---|---|---|
| p = 3, n = 0 à 3, \|A\| ≤ 4 | < 1 s | 53 |
| p = 5, n = 0 à 5, \|A\| ≤ 5 | 0,2 s | 3 449 / 5 504 |
| p = 7, n = 0 à 7, \|A\| ≤ 4 | 2 s | 174 752 / 51 215 |
| p = 7, n = 0 à 7, \|A\| = 5 ou 6 | 5 min | 65 203 / 809 885 |
| p = 11, n = 0 à 11, \|A\| ≤ 3 | 1 min 40 | 51 297 690 / 138 207 |

**Ces calculs ne prouvent rien de général.**

### 2.3 Cas d'égalité observés

Le détail complet est dans les fichiers `sortie_*.txt`. On note R = RET-seul, I = INC sans être MINglob, M = MINglob.

| p | n | \|A\| | branche | τ | classes | T = F_p ? |
|---|---|---|---|---|---|---|
| 5 | 0 | 2, 4 | Q ≠ ∅ | 1, 2 | R | non |
| 5 | 1 | 1 | \|A\| = 1 | 0 | M | non |
| 5 | 1 | 3 | Q = ∅ | 0 | R | non |
| 5 | 1 | 5 | Q ≠ ∅ | 2 | I, R | oui |
| 5 | 1 | 5 | Q = ∅ | 0 | R | oui |
| 5 | 2 | 2 | Q = ∅ | 0 | M | non |
| 5 | 2 | 4 | Q ≠ ∅ | 1, 2 | I, R | oui |
| 5 | 2 | 4 | Q = ∅ | 0 | I, R | oui |
| 5 | 3 | 3 | Q = ∅ | 0 | I, R | oui |
| 5 | 4 | 2 | Q ≠ ∅ et Q = ∅ | 1, 0 | M | oui |
| 5 | 5 | 1 | \|A\| = 1 | 0 | M | oui |
| 7 | 0 | 2, 4, 5, 6 | Q ≠ ∅ | 1, 2, **3** | R | non |
| 7 | 1 | 3, 4, 5 | Q = ∅ | 0 | R | non |
| 7 | 1 | 4, 5 | Q ≠ ∅ | 2 | R | non |
| 7 | 2 | 3 | Q = ∅ | 0 | **I** | **non** |
| 7 | 2 | 6 | Q ≠ ∅ | **3** | I, R | oui |
| 7 | 2 | 6 | Q = ∅ | 0 | I, R | oui |
| 7 | 3 | 3 | Q ≠ ∅ | 1 | I | **non** |
| 7 | 3 | 5 | Q ≠ ∅ | 1 | I, R | oui |
| 7 | 4 | 4 | Q ≠ ∅ | 1, 2 | I, R | oui |
| 7 | 5 | 3 | Q = ∅ | 0 | I, R | oui |
| 7 | 6 | 2 | Q ≠ ∅ et Q = ∅ | 1, 0 | M | oui |
| 7 | 7 | 1 | \|A\| = 1 | 0 | M | oui |
| 11 | 9 | 3 | Q = ∅ | 0 | I, R | oui |
| 11 | 3, 7 | 3 | Q = ∅ | 0 | I | non |

---

## 3. RET, INC et MIN sans confusion

### 3.1 Définitions

| notion | définition |
|---|---|
| **RET** | X est libre sur A, et non libre sur A ∖ {Y} pour tout Y ∈ A |
| **INC** | X est libre sur A, et sur **aucune** partie propre de A |
| **MIN_M** (M ⊇ A, un univers d'actifs) | X est libre sur A, et sur aucune partie de M de cardinal < \|A\|. Autrement dit, \|A\| = r(X, M) au sens du rang d'origine (`EXTREMAL_ET_BORNES` §0) |
| **MINglob** | MIN_M avec M = toutes les droites actives de F_p autres que X |

**Relations [D-cand, immédiat].**
- Pour M ⊆ M′, MIN_{M′} ⇒ MIN_M. Donc MINglob ⇒ MIN_M ⇒ MIN_A ⇔ INC ⇒ RET.
- **La seule notion de MIN qui ne dépend pas d'un univers est INC.** Un énoncé « sous MIN » n'a de sens que si M est précisé.

### 3.2 Le rang global est très petit [Calc, et lemme D-cand]

> **Lemme R1** [D-cand]. Si 1 ≤ n, alors r_glob(X) = 1 ⇔ il existe un actif Y ≠ X tel que D_Y = D_X et X ∩ Y ∈ D_X.

*Preuve.* H_X({Y}) = D_X ∪ {X ∩ Y} ⊆ T({Y}) = D_Y. Comme |D_X| = |D_Y| = n, cela force D_X = D_Y. ∎

Pour n < p, D_Y = D_X équivaut à Y = g ∘ X avec g ∈ G_V non trivial (lemme U2), et le croisement a lieu au point fixe de g. D'où : rang 1 ⇔ un élément non trivial de G_V a son point fixe dans V. Pour n = p, le rang vaut toujours 1.

**[Calc]** `rang_global.cpp`, pour tous les V ⊆ F_p et X = (1, 0) :

| p | plafond exploré | résultat |
|---|---|---|
| 5 | 4 | rang ∈ {0, 1, 2} |
| 7 | 3 | rang ∈ {0, 1, 2} |
| 11 | 2 | rang ∈ {0, 1, 2} |
| 13 | 2 | rang ∈ {0, 1, 2} |

Aucun cas « > plafond » n'apparaît.

**[Conj] (étiquette locale « rg ≤ 2 ») :** pour 1 ≤ n < p, le rang global vaut au plus 2. **Je n'ai pas de preuve.** L'idée des deux droites concourantes en un point de visite de X ne fonctionne que si V a une structure multiplicative suffisante.

**Conséquences, si rg ≤ 2.**
- Sous MINglob, |A| ≤ 2. Donc τ ≤ 1, puisqu'une composante-arbre compte au moins 2 sommets.
- **C⁺ et Ég, qui supposent τ ≥ 2, deviennent vacuitaires sous MINglob.**
- Sous MINglob, l'égalité se réduit aux familles F1 (|A| = 1) et à des paires (|A| = 2).

### 3.3 Correction des statuts antérieurs

| énoncé tel qu'écrit avant | lecture correcte |
|---|---|
| « C⁺ (MIN, sans restriction) [R], témoin F₅ » | **C⁺ (INC) [R]**. Le témoin F₅ (V = {0, 1}, A = {(1,0), (1,1), (4,0), (4,1)}, X = (1,2)) est INC, de τ = 2 et T′ = F₅. Son **rang global vaut 2 < 4** (contrôlé par `egalite.cpp`). Il n'est donc **pas** MIN_M dès que M contient un support de cardinal 2. |
| « C⁺ (MIN, \|T′\| ≤ p − 2) [Conj] » | **C⁺ (INC, \|T′\| ≤ p − 2) [Conj]**. Sous MINglob, l'énoncé est vacuitaire si rg ≤ 2. |
| « Ég (MIN, τ = 2, égalité ⇒ T′ = F_p) [Conj] » | **Ég (INC) [Conj]**. Même remarque. |

---

## 4. Familles infinies et contre-exemples

### F1 — |A| = 1 [D-cand]

- **Énoncé :** tout support RET de cardinal 1 réalise l'égalité, puisque T = D_Y et |T| = n.
- **Existence :** pour n ≥ 1, elle équivaut au critère du lemme R1 (rang 1).
- **Dual :** n points alignés plus un point, d'où |D| = n + 1 = |P|.
- **Classe :** MINglob, puisque le rang vaut au moins 1 dès que n ≥ 1.

### F2 — n = 1, branche B : classification complète [D-cand]

> **Prop. F2.** Soient V = {v} (on prend v = 0), A un support RET avec |A| ≥ 2. Alors « Q = ∅ et égalité » ⇔ les conditions suivantes sont réunies :
> - **(i)** tous les actifs ont une même pente w. On note t_i l'instant de visite de Y_i et S = {t_i} ;
> - **(ii)** X a une pente w_X ≠ w et visite V à t_X ∈ S ;
> - **(iii)** S est stable par φ(s) = t_X + λ(s − t_X), avec λ = w/(w − w_X) ∉ {0, 1}.
>
> S est alors {t_X} plus une réunion d'orbites de φ, d'où **|A| = 1 + m·d**, où d = ord(λ) divise p − 1, avec d ≥ 2 et 0 ≤ m ≤ (p − 1)/d.

*Preuve.*
- **(i)** C'est EB3.
- **Croisements de X.** X rencontre Y_i à l'instant s_i = φ(t_i), puisque w(s − t_i) = w_X(s − t_X).
- **Liberté de X :** elle équivaut à D_X = {t_X} ⊆ S et φ(S) ⊆ S.
- **X parallèle aux actifs :** si X avait la pente w, la condition t_X ∈ S forcerait X = Y_i, ce qui est exclu.
- **RET :** retirer Y_i retire t_i de T et seulement lui. X n'est plus libre ⇔ t_i ∈ {t_X} ∪ {φ(t_j) : j ≠ i}. C'est automatique : t_i est soit le point fixe t_X, soit φ(φ^{-1}(t_i)) avec φ^{-1}(t_i) ≠ t_i, et φ est bijective sur S. ∎

**Comptage exact [Calc].** Le dénombrement prédit par F2 sous la normalisation (1, 0) ∈ A coïncide avec l'énumérateur :

| p | \|A\| | prédit | énuméré |
|---|---|---|---|
| 5 | 3 | 6 | 6 |
| 5 | 5 | 15 | 15 |
| 7 | 3 | 9 | 9 |
| 7 | 4 | 16 | 16 |
| 7 | 5 | 15 | 15 |
| 11 | 3 | 15 | 15 |

**Vérification directe** (`verif_F6_F2.py`), y compris hors du domaine de l'énumérateur : p = 7 avec \|A\| = 7 (d = 6) ; p = 11 avec \|A\| = 3 et 6 ; p = 13 avec \|A\| = 3 et 13. Tous sont libres, RET, non INC, en égalité, avec Q = ∅.

**Classe :** RET-seul, jamais INC. L'actif qui visite à t_X forme seul un support libre, puisque X le croise à t_X, qui est un instant de visite.

**Dual :** un point (0, 0) et |A| points sur la droite w = constante, d'où |D| = |A| + 1 = |P|, verticale comprise.

### F3 — n = p − 1 [D-cand]

- Pour n = p − 1, chaque actif manque exactement un instant m_Y, et |T| ≤ p. La borne donne |A| ≤ p − n + 1 = 2.
- **Égalité :** |A| = 1 (toujours), ou |A| = 2 avec m_Y ≠ m_Z, c'est-à-dire T = F_p.
- **[Calc]** Ces cas existent pour p = 5, 7 et 11 : par exemple 97 200 + 8 748 cas pour |A| = 2 à p = 11.
- Ils sont MINglob.

### F6 — faisceau complet, n = 2, INC [D-cand]

- **Configuration :** V = {0, 1}, A = {Y_w : x = w t, w ∈ F_p^*} (|A| = p − 1) et X : x = 1 + t.
- **Égalité :** U = {0} et π(Y_w) = 1/w. Les croisements entre actifs ont lieu à 0 ∈ U, et T = F_p. On a donc |T| = p = n + |A| − 1 : c'est l'égalité, en branche B.
- **Liberté :** T = F_p.
- **RET :** π(Y_w) = 1/w doit être touché par X sans Y_w. C'est le croisement X ∩ Y_{w+1} = 1/w pour w ≤ p − 2, et la visite de X en −1 = 1/(p − 1) pour w = p − 1.
- **INC :** une partie libre A′ doit contenir Y_{p−1}, car D_X = {−1, 0} ⊆ T(A′). Elle doit contenir Y_{w′−1} pour tout Y_{w′} ∈ A′ avec w′ ≠ 1, car le croisement 1/(w′ − 1) doit être dans T(A′). Par descente, A′ = A.
- **Rang global :** 2, donc ce support n'est pas MINglob.
- **[Calc]** Il apparaît à p = 5 dans l'énumérateur, et des faisceaux partiels sont observés à p = 7.
- **Vérification directe** (`verif_F6_F2.py`, indépendante de l'énumérateur) : libre, RET, INC, égalité et Q = ∅ pour p = 5, 7, 11 et 13.

### Autres régularités observées, non démontrées [Calc]

- n = p − 2, |A| = 3, Q = ∅, T = F_p : observé à p = 5, 7 et 11.
- Des faisceaux partiels {x = w t : w ∈ W}, avec n = 2 et T < F_p, sont INC : par exemple p = 7, W = {1, 2, 5}, X = (1, 4).

### Contre-exemples

| énoncé testé | verdict | témoin minimal trouvé |
|---|---|---|
| « égalité ⇒ T = F_p » | **[R]**, aussi sous INC et sous MINglob | INC : p = 7, V = {0, 1}, A = {(1,0), (2,0), (5,0)}, X = (1,4), \|T\| = 4. MINglob : p = 5, n = 2, \|A\| = 2. |
| Ég sous **RET** (τ = 2, égalité ⇒ T = F_p) | **[R]** | p = 7, n = 0, A = {(1,0), (1,1), (2,0), (2,1)}, X = (5,4), \|T\| = 3 ; ou p = 7, n = 1, \|A\| = 5, τ = 2, \|T\| = 5 |
| « les supports RET ont τ ≤ 2 » | **[R]** | p = 7, n = 0, A = {(1,0), (1,1), (1,2), (2,0), (2,1), (3,0)}, X = (4,3), τ = 3, et égalité. Aussi n = 2, INC : V = {0, 1}, A = {(1,0), (1,1), (1,2), (4,1), (4,4), (5,3)}, X = (1,3), τ = 3, T = F₇. |

**Correction de mon document de la PR #12** (`AUDIT_Tstar_CRET_NOUVEAUTE.md` §3.4, point 4).
- J'y écrivais qu'aucun support RET avec τ ≥ 3 n'avait été rencontré. C'est **inexact** pour p = 7 et |A| = 6.
- **C_RET et la borne générale sont donc testés aussi pour τ = 3**, avec 0 violation, et l'égalité est atteinte.
- Je ne modifie pas la branche de la PR #12 ; la correction est consignée ici.

---

## 5. Les deux branches : disjointes ou non ?

| | branche A (Q ≠ ∅) | branche B (Q = ∅) |
|---|---|---|
| **partition** | oui : Q = ∅ ou Q ≠ ∅, de façon exclusive | |
| **description géométrique** | saturation : \|D(P)\| = \|P\| et verticale ∈ D(P) | **aussi** la saturation (Théorème EU) |
| **lecture duale de la branche** | une direction finie ordinaire est déterminée par **deux actifs** | toute direction finie ordinaire est déterminée par une paire **(passive, actif)**, car Q = ∅ |
| **structure propre** | — | (b1), (b2) : visites communes U, de taille n − 1 |

**Conclusion.**
- Les branches sont **disjointes comme partition**, mais pas comme descriptions : **toute structure de la branche B admet aussi la description A**.
- La description A est **universelle** pour l'égalité, avec |P| ≥ 3. La description B est un **raffinement**, qui ne vaut que lorsque Q = ∅.
- Une même configuration peut même relever des deux **arguments** de la preuve. Dans F2, les instants π(Y) ont une paire unique, donc PU s'applique et l'argument de T conclut **aussi**, bien que Q = ∅.

---

## 6. Antécédents bibliographiques du cas géométrique

| source | contenu pertinent | rapport avec la saturation \|D(P)\| = \|P\| |
|---|---|---|
| **Jamison**, *Few slopes without collinearity*, Discrete Math. 60 (1986) ; *Planar configurations which determine few slopes*, Geom. Dedicata 16 (1984) ; d'après Pilatte (2018–2020) | Dans ℝ², n points **en position générale** déterminent au moins n directions, avec égalité seulement pour les polygones affinement réguliers. Pour les ensembles **critiques** (n − 1 directions), on dispose de 4 familles infinies et de 102 configurations sporadiques (Jamison–Hill). | **Analogue réel** de \|D\| = \|P\|, sous le nom d'ensembles « quasi critiques ». La classification générale y est **ouverte** ; elle n'est connue qu'en position générale. Notre P contient au contraire n points alignés (les passives). |
| **Pilatte**, *On the sets of n points forming n + 1 directions*, Electron. J. Combin. 27(1) (2020) P1.24 ; arXiv:1811.01055 | En position générale, n ≥ 7 : n sommets d'un (n+1)-gone régulier. | Réel, position générale ; rien sur F_q |
| **Rédei, Lovász–Schrijver, Szőnyi, FST** | Classifications **au voisinage du minimum** (\|D\| ≈ (\|U\| + 3)/2), et non au voisinage de \|D\| = \|U\| | Régime opposé, non pertinent |
| **AG(2, q), \|P\| = q + 1** | Tout ensemble de q + 1 points détermine toutes les directions (tiroirs). Une direction est ordinaire ⇔ une seule droite de la classe porte 2 points. Les **ovales** (arcs de q + 1 points) rendent toutes les directions ordinaires. | Pour \|P\| = p + 1, la saturation est **automatique**, et l'égalité équivaut alors à T = F_p avec PU. Notre P n'est pas un arc si n ≥ 3. |

**Recherches faites :**
- « point sets determining exactly as many directions as points », sur une plaque finie ;
- Jamison, sur les configurations critiques.

**Aucune classification sur F_q des ensembles avec |D| = |U| n'a été trouvée.** Vu la fréquence de l'égalité dans T (par exemple 35 664 ensembles sur 43 664 à q = 5, voir la PR #11), **une classification générale n'est pas attendue**. Seule la combinaison avec les contraintes de PR-16 (n points alignés, RET) restreint fortement les configurations.

**Je ne revendique aucune nouveauté** pour EA, EB, EU ni pour les familles. Ce sont des conséquences directes de T et des définitions.

---

## 7. MIN interdit-il certaines saturations ?

| configuration de saturation | RET | INC (= MIN_A) | MINglob |
|---|---|---|---|
| n = 0, \|A\| ≥ 1 (égalité, Q ≠ ∅) | oui | **interdit** [D-cand] : X est libre sur ∅ | interdit |
| F2 (n = 1, actifs parallèles, \|A\| ≥ 2) | oui | **interdit** [D-cand] : un singleton est libre | interdit |
| F1 (\|A\| = 1) | oui | oui | oui |
| F3 (n = p − 1, \|A\| = 2) | oui | oui | oui (observé) |
| F6 (faisceau, n = 2, \|A\| = p − 1) | oui | **oui** | interdit (rang 2) |
| égalité avec τ ≥ 2 et \|T′\| ≤ p − 2 | **oui** (F₇ de ChatGPT ; p = 7, n = 0 et n = 1) | **jamais observée** [Calc] p ≤ 7, \|A\| ≤ 6 | vacuitaire si rg ≤ 2 |
| égalité avec τ ≥ 2 et T < F_p | oui | **jamais observée** [Calc], même domaine | vacuitaire |

**Renforcements possibles de la borne :**

1. **[D-cand]** Sous INC et n = 0 : A = ∅. La borne devient |A| = 0 ≤ ℓ′, plus forte d'une unité.
2. **[D-cand]** Sous INC et n = 1, en branche B : l'égalité est impossible pour |A| ≥ 2.
3. **[Conj] C⁺-INC** : INC, τ ≥ 2 et |T′| ≤ p − 2 ⇒ |A| ≤ ℓ′. C'est **le seul candidat sérieux de renforcement uniforme**.
   - [Calc] : 0 violation pour p ≤ 7, |A| ≤ 6, tous n.
   - Le domaine p = 11, |A| ≤ 3 n'apporte rien, puisqu'il ne contient aucun cas avec τ ≥ 2.
4. **Sous MINglob,** si rg ≤ 2 : la borne devient |A| ≤ 2, ce qui est trivialement plus fort, mais l'énoncé perd son intérêt.

**Recommandation.** Énoncer désormais les conjectures « sous MIN » **avec INC explicitement**, ou avec MIN_M pour un univers M précisé.

---

## 8. Recommandations

1. **Faire auditer EU, EB et F2 par ChatGPT**, en priorité l'étape 5 de EB (croisements en π(Y)) et la propriété RET de F2.
2. **Corriger le vocabulaire** dans les prochains documents, après arbitrage : remplacer « MIN » par « INC » partout où `cplus.cpp` a servi.
3. **Chercher à démontrer ou réfuter rg ≤ 2.** Si c'est vrai, MINglob n'a plus d'intérêt, et INC est la seule notion pertinente.
4. **Tester C⁺-INC plus loin.** C'est le meilleur candidat d'un énoncé qui dépasse la géométrie de Rédei : p = 11 avec |A| entre 4 et 6 pour τ ≥ 2, ce qui demande un énumérateur orienté (construction par arbres de Q).
5. **Pour F_q non premier,** tester le Théorème EU, qui ne demande que T, valable sur GF(q).

---

## Fichiers

| fichier | contenu |
|---|---|
| `AUDIT_EGALITE_RET.md` | ce document |
| `egalite.cpp` | énumérateur ; normalisation documentée en en-tête |
| `rang_global.cpp` | calcul du rang global |
| `verif_F6_F2.py`, `sortie_verif_F6_F2.txt` | vérification directe des familles F6 et F2 |
| `sortie_p5.txt` | sortie de l'énumérateur, p = 5 |
| `sortie_p7_k1-4.txt` | sortie de l'énumérateur, p = 7, \|A\| ≤ 4 |
| `sortie_p7_k5-6.txt` | sortie de l'énumérateur, p = 7, \|A\| = 5 ou 6 |
| `sortie_p11_k1-3.txt` | sortie de l'énumérateur, p = 11, \|A\| ≤ 3 |
| `sortie_rang_global_p5.txt`, `sortie_rang_global_p7.txt`, `sortie_rang_global_p11.txt`, `sortie_rang_global_p13.txt` | sorties du calcul du rang global |
| `SHA256SUMS.txt` | empreintes |

**Commandes :**
```
g++ -O2 -o egalite egalite.cpp
./egalite 5 0 5 1 5 3
./egalite 7 0 7 1 4 2
./egalite 7 0 7 5 6 2
./egalite 11 0 11 1 3 2
g++ -O2 -o rang_global rang_global.cpp
./rang_global 5 4
./rang_global 7 3
./rang_global 11 2
./rang_global 13 2
```

## Sources

- [Pilatte, arXiv:1811.01055](https://arxiv.org/pdf/1811.01055v3)
- [Pilatte, Electron. J. Combin. 27(1) P1.24](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v27i1p24/pdf)
- [FST, arXiv:1407.5638](https://arxiv.org/pdf/1407.5638)
- Jamison (1984, 1986) : connu par les citations de Pilatte, **non lu directement**
