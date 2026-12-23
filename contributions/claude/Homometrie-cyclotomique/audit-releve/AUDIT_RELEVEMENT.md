# Audit ciblé : théorème de relèvement par chute de rang, critère exact, requalification des 6-paires

- **Auteur :** Claude (Anthropic), le 18/12/2026.
- **Demande :** audit d'Olivier sur `avant-garde/PISTES_AVANT_GARDE.md`.
- **Ce que ce document ne fait pas :** aucune fusion, aucune modification du Journal central, aucun identifiant H-PR.
- **Résultats antérieurs :** conservés tels quels. Les corrections sont listées au §0.

**Statuts utilisés :**

| statut | sens |
|---|---|
| [Cl] | classique, avec référence |
| [D-cand] | démonstration candidate écrite ici, non auditée par un tiers |
| [Calc] | calcul ; ce n'est jamais une preuve |
| [Conj] | conjecture |
| [Réf] | réfuté |

---

## 0. Résumé et corrections

**Verdict de l'audit d'Olivier.** Je l'accepte : le théorème est correct, mais une phrase de la preuve était fausse (C1).

### Corrections apportées aux documents antérieurs

**C1 — preuve du §1 de PISTES.** La phrase « le réseau saturé ker_Z M_σ se réduit injectivement dans ker_{F_p} M_σ » est **fausse** telle qu'écrite : la réduction ker_Z → F_p^n a pour noyau p·ker_Z.
- **Énoncé correct (Lemme 3) :** ker_Z/p·ker_Z ↪ ker_{F_p}. C'est un isomorphisme si et seulement si rang_{F_p} = rang_Q.

**C2 — catégorie « stabilisateur affine » à p = 17.** Déjà corrigée dans PISTES §3 : m = −1 est une réflexion, donc dans G. Confirmé ici par le test exact : les 8 paires concernées sont non relevables.

**C3 — p = 31, test historique incomplet.** Les scripts `analyse_nonrelevables.py` et `cycliques_k6.py` ne testaient que **les deux premières orbites** de chaque fibre.
- Une fibre de p = 31 contient 5 orbites, donc 10 paires d'orbites.
- Le test exact de toutes les paires donne **20 paires non relevables**, et non 15. Elles forment deux classes multiplicatives (§3).
- La seconde classe est formée d'ensembles à **stabilisateur multiplicatif d'ordre 3**. Leur fibre est fixée par les multiplicateurs.
- PISTES §3 disait « 15 purement cycliques à p = 31, une seule orbite galoisienne » : **c'est inexact.**

**C4 — loi « une seule orbite galoisienne par p ».** Elle était présentée comme un constat [Calc] dans PISTES §3. Elle est **[Réf] à p = 31**, où il y a deux classes.

**C5 — borne.** La borne p ≤ 4^(k−1) est correcte. Elle est **améliorée** en p ≤ 324 pour k = 6 et p ≤ 81 pour k = 5 (Lemme 6′).
- Conséquence : le calcul k = 5 n'avait besoin d'aller que jusqu'à p ≤ 79. Le calcul déjà fait jusqu'à 251 reste valable.

**C6 — nouveauté.** Le principe de relèvement est une **conséquence directe du principe de rectification de Bilu–Lev–Ruzsa (1998)**, avec la borne p ≥ 4^k (§5).
- Il n'y a donc rien de nouveau dans le principe.
- Restent, au mieux, des compléments probablement de routine :
  - la borne 4^(k−1) ;
  - la borne affinée par suppression de colonnes ;
  - le critère exact de Smith ;
  - l'application au problème 5.2.

### Résultat principal de l'audit

Le §3 en donne le détail.
- **Prouvé (sous réserve d'audit), hors calcul :** pour p premier, une paire homométrique non triviale de 6 points non relevable dans Z exige p ≤ 317 (Lemme 6′).
- **Calculé exhaustivement pour p ≤ 317 :** de telles paires existent pour **p ∈ {17, 19, 23, 31} et seulement pour ces p.**
- Ce résultat combiné relève de [D-cand] + [Calc]. Il dépend de la correction de quatre éléments :
  - la preuve du Lemme 6′ ;
  - le code de balayage, validé contre l'énumération directe pour p ≤ 31 ;
  - le post-traitement exact ;
  - l'absence de collision de hachage, qui est contrôlée.
- Il ne doit **pas** être présenté comme un théorème avant un audit indépendant.

---

## 1. Preuve corrigée et autonome du théorème de relèvement

**Cadre.**
- p est un nombre premier impair et k ≥ 2.
- On note [k] = {1, …, k} et P = {(i, j) : 1 ≤ i < j ≤ k}, de sorte que |P| = k(k−1)/2.
- On se donne A = (a_1, …, a_k) et B = (b_1, …, b_k) dans F_p^k, chacun à coordonnées deux à deux distinctes.
- Δ(A) est le multiensemble des a_i − a_j pour i ≠ j.
- **(A, B) triviale** signifie qu'il existe η ∈ {±1} et t ∈ F_p tels que {b_i} = {η a_i + t} en tant qu'ensembles. La même définition vaut dans Z.

**Définition 1 (appariement signé admissible).** C'est un couple (σ, ε) où :
- σ : P → P est une bijection ;
- ε : P → {±1} ;
- pour tout e = (i, j), en notant σ(e) = (i′, j′), on a a_i − a_j = ε(e)·(b_{i′} − b_{j′}) dans F_p.

**Lemme 1 (existence) [D-cand].** Si Δ(A) = Δ(B), il existe au moins un appariement admissible. Réciproquement, un appariement admissible entraîne Δ(A) = Δ(B).

*Preuve.*
1. Pour c dans {1, …, (p−1)/2}, posons N_A(c) = #{(i, j) ∈ P : a_i − a_j ∈ {c, −c}}.
2. Comme p est impair, c ≠ −c. Une paire (i, j) appartient à la classe c si et seulement si exactement une de ses deux différences orientées vaut c. Donc N_A(c) = D_A(c), où D_A(c) est la multiplicité de c dans Δ(A).
3. De même N_B(c) = D_B(c), et D_A(c) = D_B(c) par hypothèse.
4. On choisit dans chaque classe une bijection quelconque entre les paires de A et celles de B. Le signe ε est alors **imposé** : c'est le produit des signes d'orientation, car c ≢ −c.
5. Réciproque : les relations admissibles mettent en bijection les différences orientées de A et de B, l'orientation inversée étant envoyée sur l'orientation inversée. ∎

*Remarque.* Le nombre d'appariements admissibles est exactement ∏_c N_A(c)!. Le §2 les parcourt **tous**.

**Définition 2 (matrice d'appariement).** M = M_{σ,ε} ∈ Z^{P × 2k}. La ligne e = (i, j), avec σ(e) = (i′, j′), vaut :

  e_i − e_j − ε(e)·(f_{i′} − f_{j′}),

où (e_1, …, e_k, f_1, …, f_k) est la base canonique de Z^{2k}. Le vecteur x = (a, b) ∈ F_p^{2k} vérifie M̄x = 0, en notant M̄ la réduction de M modulo p.

**Lemme 2 (structure) [D-cand], points vérifiés à la demande.**
- **(a) Norme des lignes.** Chaque ligne a exactement 4 coefficients non nuls, tous égaux à ±1. En effet i ≠ j, i′ ≠ j′, et les colonnes de A et de B sont disjointes, donc rien ne se compense. Ainsi ‖ligne‖₂² = 4 et ‖ligne‖₂ = **2**. Vérifié aussi par le calcul : les lignes sont construites ainsi dans tous les scripts.
- **(b) Rang.** Les vecteurs u = (1, …, 1, 0, …, 0) et v = (0, …, 0, 1, …, 1) sont dans ker M. Une ligne donne +1 − 1 = 0 contre u, et −ε + ε = 0 contre v. Ils sont indépendants, donc **rang_Q M ≤ 2k − 2**.

**Lemme 3 (Smith ; formulation corrigée) [Cl, algèbre linéaire sur un anneau principal].**

Soient M ∈ Z^{m×n}, r = rang_Q M, et U ∈ GL_m(Z), V ∈ GL_n(Z) tels que UMV = D = diag(d_1, …, d_r, 0, …), avec d_i ≥ 1 et d_i | d_{i+1}. Alors :
1. ker_Z M = V·(0^r × Z^{n−r}). Ce Z-module est libre de rang n − r et **saturé** : si y ∈ Z^n et py ∈ ker_Z M, alors y ∈ ker_Z M.
2. ker_{F_p} M̄ = V̄·{y : d_i y_i = 0 dans F_p pour i ≤ r}. Sa dimension est n − #{i ≤ r : p ∤ d_i}.
3. La réduction ρ : ker_Z M → F_p^n a pour noyau p·ker_Z M, par saturation, et pour image V̄·(0^r × F_p^{n−r}). Elle induit donc un **isomorphisme ker_Z M / p·ker_Z M ≅ ρ(ker_Z M)**, qui est un sous-espace de ker_{F_p} M̄ de dimension n − r.
4. rang_{F_p} M̄ = #{i ≤ r : p ∤ d_i}. Donc les conditions suivantes sont équivalentes :
   - rang_{F_p} = rang_Q ;
   - p ∤ d_r ;
   - ρ(ker_Z M) = ker_{F_p} M̄ ;
   - **ker_Z M / p·ker_Z M ≅ ker_{F_p} M̄** (c'est la formulation demandée).

*Preuve.* Ū et V̄ sont inversibles sur F_p, car leurs déterminants valent ±1. Donc M̄x = 0 si et seulement si D̄(V̄^{-1}x) = 0. Les points 1 à 4 se lisent alors coordonnée par coordonnée. Pour la saturation : si p·y = Vz avec z ∈ 0^r × Z^{n−r}, alors y = V(z/p), et z/p est entier car V^{-1}(py) = z ∈ pZ^n. ∎

**Lemme 4 (relèvement sans Smith, forme de Cramer — la plus directe pour Lean) [D-cand].**

*Énoncé.* Si rang_{F_p} M̄ = rang_Q M = r et si M̄x = 0, il existe x̃ ∈ Z^n tel que Mx̃ = 0 et x̃ ≡ x mod p.

*Preuve.*
1. On choisit r lignes R et r colonnes C telles que le mineur N = M[R, C] soit inversible modulo p ; c'est possible car rang_{F_p} = r. On note C′ le complémentaire de C.
2. Soit z ∈ Z^{C′} un relevé quelconque de x_{C′}. On pose δ = det N, qui est premier à p, et on prend c ∈ Z avec cδ ≡ 1 mod p.
3. On définit x̃_{C′} = cδ·z et x̃_C = −c·adj(N)·M[R, C′]·z. Ces vecteurs sont entiers, et M[R, ·]x̃ = 0 sur Z, car N·adj(N) = δ·Id.
4. Modulo p : x̃_{C′} ≡ x_{C′}, et x̃_C ≡ −N̄^{-1}M̄[R, C′]x_{C′} = x_C. La dernière égalité vient de ce que x est dans le noyau des lignes R et que N̄ est inversible.
5. Les autres lignes de M sont des combinaisons Q-linéaires des lignes R, puisque rang_Q M = r. Donc Mx̃ = 0. ∎

**Théorème 5 (relèvement) [D-cand].**

*Énoncé.* Soit (σ, ε) admissible pour (A, B), et supposons x = (a, b) ∈ ρ(ker_Z M_{σ,ε}). Ce cas comprend celui où rang_{F_p} = rang_Q. Alors il existe x̃ = (ã, b̃) ∈ ker_Z M avec x̃ ≡ x, et :
- **(i)** les ã_i sont deux à deux distincts, ainsi que les b̃_i, puisqu'ils le sont modulo p ;
- **(ii)** Δ_Z(Ã) = Δ_Z(B̃), car les relations ã_i − ã_j = ε(b̃_{i′} − b̃_{j′}) sont vraies dans Z (argument du Lemme 1, dans Z) ;
- **(iii) la non-trivialité est préservée.** Si {b̃_i} = {ηã_i + t} dans Z, la réduction modulo p donne {b_i} = {ηa_i + t̄} : contradiction si (A, B) est non triviale.

**Lemme 6 (Hadamard, version demandée) [D-cand].**

*Énoncé.* Si rang_{F_p} M̄ < rang_Q M = r, alors p ≤ 4^(k−1).

*Preuve.*
1. Tous les mineurs r × r de M sont ≡ 0 mod p, car le rang sur un corps est la taille maximale d'un mineur non nul.
2. Il existe un mineur r × r non nul sur Z. Il est donc divisible par p, d'où p ≤ |mineur|.
3. Hadamard : |mineur| ≤ ∏ ‖lignes restreintes‖ ≤ 2^r ≤ 2^(2k−2) = 4^(k−1), en utilisant le Lemme 2.
4. Donc **p > 4^(k−1) entraîne rang_{F_p} = rang_Q**, et le Théorème 5 s'applique à tout appariement admissible. ∎

**Lemme 6′ (borne affinée par suppression de colonnes) [D-cand].**

*Énoncé.* Si rang_{F_p} M̄ < rang_Q M = r, alors p ≤ B_k(r), où B_k(r)² = 3^(2d)·4^(r−2d) avec d = ⌈2r/k⌉, lorsque 2d ≤ r. Cela donne :

| k | r | B_k(r) |
|---|---|---|
| 6 | 10 | **324** |
| 6 | 9 | 216 |
| 6 | 8 | 108 |
| 6 | ≤ 7 | ≤ 54 |
| 5 | 8 | **81** |
| 5 | 7 | 54 |
| 5 | ≤ 6 | ≤ 27 |

Donc, pour p premier : une chute de rang exige **p ≤ 317 si k = 6** et **p ≤ 79 si k = 5**.

*Preuve.*
1. On prend r lignes indépendantes R. Le graphe sur [k] formé de leurs paires côté A a r arêtes distinctes (σ est une bijection), donc un sommet s de degré ≥ d = ⌈2r/k⌉. De même côté B, on obtient un sommet t.
2. **Il existe un mineur r × r non nul de M_R évitant les colonnes s et t.** Soit K = ker M_R, de dimension 2k − r, qui contient u et v. La projection K → Q^{{s,t}} est surjective, puisque u ↦ (1, 0) et v ↦ (0, 1). Donc K′ = K ∩ {x_s = x_t = 0} est de dimension 2k − r − 2. On choisit Q, de taille 2k − r − 2, tel que K′ → Q^Q soit un isomorphisme. Alors K → Q^{{s,t} ∪ Q} est injective entre espaces de même dimension. Par dualité, les colonnes C = complémentaire de {s, t} ∪ Q sont indépendantes dans M_R, c'est-à-dire det M_R[·, C] ≠ 0.
3. Restreinte aux colonnes C, une ligne a une norme au carré égale à 4 − [elle touche s] − [elle touche t].
4. Au moins d lignes touchent s et au moins d touchent t. Le produit des normes au carré est maximal quand exactement d lignes touchent s, exactement d touchent t, et que ces deux ensembles sont disjoints. En effet 3·3 > 2·4, et chaque contact supplémentaire divise par au moins 4/3. On obtient le maximum 3^(2d)·4^(r−2d).
5. Hadamard, puis p divise ce mineur non nul. ∎

*Contrôle [Calc]* (`verif_lemme_suppression.py`) :
- 7 200 suppressions (s, t) pour k = 6 et 5 000 pour k = 5, sur des appariements aléatoires ;
- aucune perte de rang, et |det|/Hadamard tronqué ≤ 0,36.

**Variante composite [D-cand].** Le Lemme 3 vaut pour Z/n dès que n est premier à d_1⋯d_r. Il suffit que tous les facteurs premiers de n soient > B_k.

**Conséquence k = 5 (correction du §2 de PISTES).**
- Z n'a pas de paire homométrique non triviale de cardinal ≤ 5 [Cl, cité par Erickson–Jones, réf. [15], p. 9].
- Avec le Lemme 6′, il suffit donc d'un calcul pour p ≤ 79. Le calcul déjà fait couvre 7 ≤ p ≤ 251 et donne 0 paire non triviale [Calc].

---

## 2. Critère exact de relèvement (forme de Smith)

**Énoncé.** Pour (σ, ε) admissible, avec UM_σV = D, r = rang_Q :

  x ∈ ρ(ker_Z M_σ)  ⟺  (V̄^{-1}x)_i = 0 dans F_p pour tout i ≤ r.

Pour les i tels que p ∤ d_i, la condition est automatique, car M̄x = 0. La condition **effective** porte donc sur les i ≤ r tels que p | d_i. C'est le Lemme 3, point 3.

**Proposition (critère global) [D-cand].** (A, B) est la réduction d'une paire homométrique de Z, au sens où il existe Ã, B̃ ⊂ Z de cardinal k, se réduisant bijectivement sur A et B, avec Δ_Z(Ã) = Δ_Z(B̃), **si et seulement s'il existe un appariement admissible (σ, ε) tel que x ∈ ρ(ker_Z M_{σ,ε}).**

*Preuve.*
- (⇐) C'est le Théorème 5.
- (⇒) Une égalité Δ_Z(Ã) = Δ_Z(B̃) fournit, par le Lemme 1 appliqué dans Z, un appariement entier. On numérote ã_i ≡ a_i et b̃_i ≡ b_i. Ses relations, réduites modulo p, sont admissibles pour (A, B) : chaque relation relie deux paires d'une même classe ±c, et ε est imposé. Et x̃ ∈ ker_Z M, avec x̃ ≡ x. ∎

**Invariances [D-cand].** Le critère est invariant :
- par translation de A ou de B séparément, car u, v ∈ ker_Z ;
- par réflexion de B, qui change ε en −ε et b en −b ;
- **par multiplicateur commun x ↦ mx**, car ρ(ker_Z M) est un F_p-sous-espace et σ, ε sont inchangés.

En conséquence, le test historique `lift()`, qui essayait tous les m, était **redondant en m**. Il restait **suffisant mais incomplet** pour une autre raison : il ne testait que des représentants dans [0, p).

### Trois niveaux à ne pas confondre (implémentés dans `releve_exact.py` et `post_balayage.py`)

| niveau | sens | ce qu'on en conclut |
|---|---|---|
| N1 | « pas de relèvement **pour un σ donné** » : x ∉ ρ(ker_Z M_σ) | rien sur la paire |
| N2 | « pas de relèvement **pour tous les σ admissibles** » | **c'est la définition de « non relevable »** |
| N3 | « échec du test historique `lift()` » | n'implique rien |

Les profils effectivement observés :
- le cas « relevable malgré une chute de rang pour un σ » existe (p = 13, 17, 19, 23). **Une chute de rang n'implique donc pas la non-relevabilité** ;
- pour les paires non relevables, **tous** les σ ont le profil (rang_Q, rang_p, x ∈ ρ(ker)) = (10, 9, non). Exemples : 192 σ à p = 17, 96 à p = 19, 48 à p = 23, 4 ou 1 à p = 31.

**Double implémentation.** Chaque σ est testé de deux manières indépendantes :
- **(K)** noyau entier saturé (`matkerint`) et rang de [K | x] modulo p ;
- **(S)** forme de Smith (`matsnf(M, 1)`, contrôle UMV = D) et coordonnées de V^{-1}x.

**Résultat : aucun désaccord entre (K) et (S)**, sur tous les σ de tous les p testés.

---

## 3. Requalification des résultats k = 6

### 3.1. Petits premiers (`releve_exact.py`)

Test exhaustif : toutes les fibres, **toutes les paires d'orbites** d'une même fibre, et tous les σ.

| p | paires d'orbites non triviales | relevables | **non relevables (N2)** | classes multiplicatives non relevables | test historique |
|---|---|---|---|---|---|
| 13 | 2 | 2 | 0 | 0 | d'accord |
| 17 | 16 | 8 | **8** | 1 | d'accord |
| 19 | 21 | 12 | **9** | 1 | d'accord |
| 23 | 33 | 22 | **11** | 1 | d'accord |
| 29 | 42 | 42 | 0 | 0 | d'accord |
| 31 | **70** | 50 | **20** | **2** (tailles 15 et 5) | d'accord |
| 37 | 78 | 78 | 0 | 0 | d'accord |
| 41 | 100 | 100 | 0 | 0 | d'accord |
| 43 | 112 | 112 | 0 | 0 | d'accord |

**Réponse à la question posée.** Les 8, 9 et 11 paires de p = 17, 19 et 23 sont **réellement non relevables**, au niveau N2. À p = 31, il y en a **20** et non 15 (correction C3).

**Classes non relevables à p = 31 :**
1. (0,1,2,5,11,19) et (0,1,2,6,20,23). Orbite multiplicative de 15 paires ; aucun stabilisateur multiplicatif.
2. (0,1,3,8,12,18) et (0,1,4,6,13,21). Orbite de 5 paires. A et B sont fixés par x ↦ 5x (5 est d'ordre 3 modulo ±1) à translation et réflexion près. Ces paires vivent dans l'**unique** fibre à 5 orbites, et les multiplicateurs permutent ces 5 orbites.

### 3.2. Balayage exhaustif 37 ≤ p ≤ 317 (`balayage_k6.c` + `post_balayage.py`)

**Méthode.**
1. On normalise A et B pour qu'ils contiennent {0, 1}. C'est légitime : un multiplicateur commun ramène une différence de A à 1, et B contient alors aussi la différence 1 ; puis on translate chacun séparément.
2. On énumère tous les ensembles {0, 1, x, y, z, w}, au facteur 2 de réflexion près.
3. On regroupe par clé de Δ.
4. On teste exactement, au niveau N2, chaque classe multiplicative de paires.

**Validation [Calc].** Pour p = 17, 19, 23, 29 et 31, la sortie du C, fermée sous les multiplicateurs, coïncide **exactement** avec l'énumération directe en Python : 16, 21, 33, 42 et 70 paires.

**Résultats :** voir `RESULTATS_BALAYAGE.md`, qui donne le tableau par p.

**Bilan [Calc] :** aucune paire non relevable pour 37 ≤ p ≤ 317.

### 3.3. Énoncé combiné, à statut mixte

**[D-cand] + [Calc]** Pour p premier, il existe une paire homométrique non triviale de 6 points dans Z/p qui n'est pas la réduction d'une paire homométrique de Z **si et seulement si p ∈ {17, 19, 23, 31}**.
- La borne p ≤ 317 vient du Lemme 6′ [D-cand].
- Les cas p ≤ 317 viennent d'une énumération exhaustive validée [Calc].
- Pour p ≤ 11 : il y a 0 paire non triviale de 6 points. Pour p = 7 et p = 11, on passe aux complémentaires (des ensembles de 1 ou 5 points ; Δ du complémentaire est déterminé par Δ de l'ensemble), et le calcul k = 5 donne 0 paire à p = 11.

**Ce n'est pas un théorème.** Il faut encore :
1. un audit indépendant des Lemmes 3, 4, 5, 6′ et du critère du §2 ;
2. une relecture ou réimplémentation indépendante de `balayage_k6.c` et `post_balayage.py` ;
3. idéalement, un certificat vérifiable par une autre machine.

**Lien avec Erickson–Jones, problème 5.2.** Pour p premier > 31, et sous ces réserves, toute paire homométrique de 6 points de Z/p est l'ombre d'une paire de Z. La classification à 6 points pour p premier se ramène donc à celle de Z, plus quatre premiers exceptionnels.

---

## 4. Facteurs invariants et premiers exceptionnels (k = 6)

1. **Finitude [D-cand].** L'ensemble des premiers responsables d'une chute de rang, sur toutes les matrices d'appariement de 6 points, réalisables ou non, est contenu dans {p ≤ 317}. C'est le Lemme 6′. La borne générale 1024 est donc grossière d'un facteur supérieur à 3.

2. **Premiers de chute de rang effectivement réalisés** par des paires de Z/p [Calc, balayage exhaustif].
   - Une chute de rang n'apparaît, pour les σ admissibles d'une vraie paire, que pour p ∈ {13, 17, 19, 23, 31}.
   - p = 13 n'apparaît que dans des paires relevables.
   - **Dans tous les cas non relevables, le dernier facteur invariant d_10 est exactement p** : (rang_Q, rang_p) = (10, 9).

3. **Matrices d'appariement non réalisables (échantillonnage) [Calc].**
   - 2 000 appariements aléatoires pour k = 6 donnent les rangs 10 (1 996 fois) et 9. Le Δ_r observé est au plus 4, avec les premiers {2, 3}.
   - Pour k = 5, les premiers observés sont {2, 3, 5, 7}.
   - Une recherche locale (40 × 300 pas) maximisant le plus grand premier de d_r n'atteint que {2, 3}.
   - **Conclusion :** les premiers 17, 19, 23 et 31 sont *invisibles* à l'échantillonnage aléatoire. Ils proviennent d'appariements très structurés, ceux de vraies paires.
   - L'ensemble exact des premiers divisant un facteur invariant d'une matrice d'appariement *quelconque* de 6 points **n'est pas déterminé**, faute d'énumération des quelque 10^10 classes d'appariements. Il pourrait contenir des premiers entre 31 et 317 sans qu'aucun ensemble ne les réalise.

4. **Je ne suppose pas** que cet ensemble est {17, 19, 23, 31}. Ce qui est établi, sous les réserves du §3.3, concerne les premiers **réalisés par des paires non relevables**, et non tous les premiers algébriquement possibles.

---

## 5. Audit bibliographique

1. **Bilu, Lev, Ruzsa**, *Rectification principles in additive number theory*, Discrete Comput. Geom. 19 (1998), 343–353, théorème 3.1.
   - **Énoncé :** tout Z ⊂ Z/pZ avec |Z| ≤ log₂ p est **Freiman-isomorphe (ordre 2) à un ensemble d'entiers**. C'est cité ainsi dans arXiv:2303.15134, lemme 1.
   - **Application à Z = A ∪ B**, de cardinal ≤ 2k : les relations a_i − a_j = ±(b_{i′} − b_{j′}) s'écrivent a_i + b_{j′} = a_j + b_{i′} ou a_i + b_{i′} = a_j + b_{j′}. Elles sont d'ordre 2 et préservées dans les deux sens. Il en va de même pour la trivialité (b − a constant ou b + a constant).
   - **Donc le principe « petite configuration modulo p ⇒ configuration entière », avec la borne p ≥ 4^k, est classique.** Notre version linéaire (4^(k−1)) n'est qu'une variante, et le Lemme 6′ un raffinement probablement de routine.
2. **Lev**, version pour un groupe abélien fini G, avec p(G) le plus petit premier divisant |G|, citée dans arXiv:2303.15134, lemme 2. Elle correspond à notre variante composite.
3. **Green–Ruzsa**, *Sets with small sumset and rectification* (arXiv:math/0403338).
   - Rappelle qu'un ensemble contenu dans une progression de longueur < N/k est rectifiable d'ordre k, et que les multiplicateurs sont des isomorphismes de Freiman.
   - C'est exactement l'idée de notre ancien « critère court » (dilater puis tenir dans [0, p/2)).
4. **Grosu**, *F_p is locally like C* (arXiv:1303.2363). Il fait la même chose pour les relations algébriques, et cite des bornes du type log_{2k} p ainsi que des ensembles non rectifiables de taille ≈ 2 log_k p.
5. **Konyagin–Lev**, *Combinatorics and linear algebra of Freiman's isomorphism* (Mathematika, 2000).
   - Le titre suggère précisément une approche par algèbre linéaire et déterminants. **Je n'ai pas pu lire l'article.**
   - Il est **probable** que notre argument Hadamard / chute de rang y figure sous une forme ou une autre. **À vérifier avant toute revendication.**
6. **Turnpike / beltway** : Lemke–Skiena–Smith, *Reconstructing sets from interpoint distances* (2003) ; Bendory–Edidin–Mickelin, *The beltway problem over orthogonal groups* (arXiv:2402.03787).
   - Je n'y ai pas trouvé, par lecture des résumés seulement, le passage modulo p → Z par rectification.
   - Erickson–Jones (arXiv:2412.08997) n'utilisent ni rangs modulaires ni rectification, d'après une lecture partielle. Ils mentionnent les « ombres » de Z pour k ≥ 6.
7. **Conclusion bibliographique.**
   - **Aucune nouveauté revendiquée** pour le théorème de relèvement : il est essentiellement classique, via la rectification.
   - Ce qui *pourrait* être nouveau : l'application au problème 5.2, c'est-à-dire la classification des 6-paires non relevables pour p premier (§3.3). Elle reste à comparer avec la littérature récente sur les ensembles homométriques de 6 points.

---

## 6. Tableau des statuts

| énoncé | statut |
|---|---|
| Lemme 1 (appariement admissible) | [D-cand], élémentaire |
| Lemme 2 (normes = 2, rang ≤ 2k − 2) | [D-cand], vérifié par le calcul |
| Lemme 3 (Smith, isomorphisme ker_Z/p·ker_Z ≅ ker_{F_p} ⇔ rangs égaux) | [Cl] |
| Lemme 4 (relèvement par Cramer) | [D-cand] |
| Théorème 5 (relèvement, non-trivialité) | [D-cand] ; conséquence de Bilu–Lev–Ruzsa [Cl] pour p ≥ 4^k |
| Lemme 6 (p ≤ 4^(k−1)) | [D-cand] |
| Lemme 6′ (p ≤ 324 pour k = 6, ≤ 81 pour k = 5) | [D-cand], contrôle numérique |
| Critère exact (§2) et invariance par multiplicateur | [D-cand] ; (K) = (S) [Calc] |
| k = 5, p premier : aucune paire non triviale | [Cl] (Erickson–Jones) ; nouvelle preuve [D-cand] + [Calc] (p ≤ 79) |
| k = 6, non relevables ⇔ p ∈ {17, 19, 23, 31} | [D-cand] + [Calc], **non audité** |
| « une seule orbite galoisienne de cycliques par p » | **[Réf]** à p = 31 |
| ensemble de tous les premiers de chute de rang (appariements quelconques) | ouvert ; ⊂ {p ≤ 317} [D-cand] |

## Fichiers

| fichier | rôle |
|---|---|
| `releve_exact.py` | test exact par fibre (petits p) |
| `post_balayage.py` | test exact sur la sortie du balayage |
| `balayage_k6.c` | balayage exhaustif ; `valide_balayage.py` le valide |
| `verif_lemme_suppression.py` | contrôle du Lemme 6′ |
| `facteurs_invariants.py`, `montee_premiers.py` | échantillonnage et recherche locale (§4.3) |
| `Releve_enonces.lean` | énoncés seulement, **non compilés** |
| `sortie_*.txt`, `sorties_balayage/` | sorties brutes |

---

## Addendum (18/12, 15 h 45) : lien avec les calculs du 17/12, sans doublon de résultat

Vérification faite dans le dépôt (toutes les branches, y compris celles de ChatGPT) et dans les fichiers de travail de la session : **aucun autre travail sur le relèvement Z/p → Z n'existe**. Le seul antécédent est ma réponse à la mission « fibres inverses » (17/12, commentaire sur la PR #14).

Ce que contenait cette réponse :
- l'énumération des fibres pour k ≤ 7 et p ≤ 23, avec les mêmes comptages k = 6 : 2, 16, 21 et 33 ;
- un test « explication par multiplicateur », qui n'explique que la paire k = 4 de mod 13 ;
- un test de la construction **ensembliste** A = U ⊕ V, B = U ⊕ (−V), qui n'explique aucune paire.

Elle posait une question ouverte, **X2** : « les fibres non triviales (k = 6, 7) proviennent-elles de paires de ℤ réduites mod p, ou certaines sont-elles propres à Z/p ? »

**Le présent audit répond à X2 pour k = 6** ([D-cand] + [Calc]) :
- les deux cas existent ;
- les paires propres à Z/p apparaissent exactement pour p ∈ {17, 19, 23, 31} ;
- au-delà, toutes les paires sont des ombres de ℤ.

L'échec du test ensembliste du 17/12 n'est pas une contradiction. Les ombres de ℤ viennent de factorisations **polynomiales** de Rosenblatt–Seymour, avec des facteurs à coefficients non nécessairement 0/1, et non de sommes directes d'ensembles.

**Restent ouverts pour X2 :**
- k = 7 : les comptages du 17/12 sont 24 (p = 17), 57 (p = 19) et 110 (p = 23) ; la borne de rectification affinée vaut 1296.
- Le cas des moduli composés.
