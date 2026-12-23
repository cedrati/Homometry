# Vérification ciblée et adversariale de la PR #29

*Date : 19/12/2026. Branche indépendante, PR brouillon séparée. Aucune contribution antérieure n'est modifiée. Les erreurs trouvées dans la PR #29 sont signalées ici par **erratum**.*

**Statuts** : [D] démontré ici ; [D-cand] preuve écrite, à relire ; [Calc] calcul exact (pas une preuve) ; [Conj] conjecture ; [Contre-exemple] ; [Erratum].

## Résumé des failles trouvées

| # | Faille | Gravité | Traitement |
|---|---|---|---|
| E1 | L'égalité du Théorème 3′ sans hypothèse de maximalité est **fausse** : contre-exemple explicite | moyenne : déjà signalée comme correction dans la PR #29, désormais **démontrée** nécessaire | §1.3 |
| E2 | **Erratum PR #29, axe 4** : « t = 1/2 n'est **pas** un mur de distances » est **faux** : t = 1/2 **est** un mur | réelle | §3.3 |
| E3 | **Erratum PR #29, axe 4** : « t = 1/2 n'est **pas** un point cyclotomique » est **faux** : en t = 1/2, S_v = Φ₇ **exactement** | réelle | §3.4 |
| E4 | Bogue de script, détecté et corrigé, sans effet mathématique : la première exécution de `ljunggren_verif.py` comparait `pari.type(w)` (un objet PARI) à une chaîne Python, et signalait à tort « w non polynomial » sur 2 070 cas | nulle : bogue d'outil | corrigé par `str(...)`, puis relancé ; le phénomène est consigné ici |

---

## 1. Théorème 3′ : verrouillage

### 1.1 L'étape 4 démontrée en détail [D]

**Notations.**

- Étiquettes : I = {1, …, k} pour A et J = {1, …, k} pour B.
- Un appariement signé σ est une bijection {i, j} ↦ {p, q}, des paires non ordonnées de I vers celles de J, munie de signes. On l'écrit en orientant : pour i < j, σ(i, j) = (p, q) avec p < q, et un signe ε_{ij} ∈ {±1}.
- La ligne correspondante de M_σ impose ℓ_j − ℓ_i = ε_{ij}(m_q − m_p), en tant que formes linéaires sur V = ker M_σ. Comme Λ ⊂ V\*, c'est une égalité **dans Λ**.

**Bijection des différences ordonnées.** On note D_A = {(i, j) ∈ I² : i ≠ j}, et de même D_B. On définit β : D_A → D_B ainsi :

- pour i < j : β(j, i) = (q, p) si ε = +1, et (p, q) si ε = −1 ;
- β(i, j) est l'inverse de cet ordre.

On vérifie que β est bien une bijection et que ℓ_x − ℓ_y = m_{β(x,y)₁} − m_{β(x,y)₂} pour tout (x, y) ∈ D_A :

- σ est une bijection des paires non ordonnées ;
- chaque paire non ordonnée donne exactement deux couples ordonnés, et β les échange de façon cohérente avec le signe ;
- l'égalité vaut pour (j, i) par la ligne de M_σ, et pour (i, j) par passage à l'opposé.

**Identité.** Dans Z[Λ] :

- P_U·P_U^∨ = Σ_{x,y∈I} X^{ℓ_x − ℓ_y} = k·X⁰ + Σ_{(x,y)∈D_A} X^{ℓ_x − ℓ_y} ;
- ce second membre est égal à k·X⁰ + Σ_{(x,y)∈D_A} X^{m_{β(x,y)}} = k·X⁰ + Σ_{(p,q)∈D_B} X^{m_p − m_q} = P_V·P_V^∨.

La somme est **terme à terme**, via la bijection β. Les **multiplicités** sont donc automatiquement respectées : si plusieurs différences ont la même valeur dans Λ, elles sont comptées de part et d'autre avec la même multiplicité. ∎

**Contrôle exact [Calc]** (`etape4_identite.py`, sortie `sortie_etape4_identite.txt`). L'identité est vérifiée en arithmétique exacte, dans Z[Z^r] ⊇ Z[Λ] (l'inclusion est injective), pour **tous** les appariements réalisés de trois cas :

- F₁(1, 13) : 32 sur 32 ;
- F₁ au rapport spécial t = 7 : 3 456 sur 3 456 ;
- sporadique S3 : 1 728 sur 1 728.

### 1.2 La condition de maximalité, formalisée [D]

On note Σ(v) l'ensemble des appariements signés **réalisés** par v = (A, B).

**(Max_σ)** : pour tout σ′ ∈ Σ(v), V ⊂ ker M_{σ′} implique V = ker M_{σ′}.

(Max_σ) est vraie dès que dim V = max_{σ′∈Σ(v)} dim ker M_{σ′}. Cette condition suffisante est **plus faible** que (Max_σ) : un σ non maximal en dimension peut quand même vérifier (Max_σ), si aucun noyau réalisé ne contient V.

### 1.3 [Contre-exemple] : l'égalité sans maximalité (`contre_exemple_maximalite.py`)

**Instance.** F₁ au rapport t = 7, (u, c) = (1, 7). Les noyaux réalisés sont de dimension 3 et 4. On prend un σ′ de rang 3, de noyau V′ = ⟨1_A, 1_B, X⟩. Il est contenu dans le plan de F₁, donc (Max_σ′) est **fausse**.

**Factorisation universelle pour V′.**

- P_U = X₀·P_A(X₂) et P_V = X₁·P_B(X₂).
- G_U = pgcd = S_v, et F_U = T.
- (H) est vérifiée **trivialement** en v, car π_v est l'identité sur les exposants.

**Résultat.**

- dim(Im Θ + ⟨τ_A, τ_B⟩) = **4**, et cet espace contient V′, qui est de dimension 3.
- L'inclusion (i) est vraie ; l'égalité est **fausse**.

**(Max_σ) est donc nécessaire pour l'égalité.**

### 1.4 Recherche de contre-exemples aux étapes 8, 13 et 17

| Étape | Attaque | Résultat |
|---|---|---|
| 8 (F′ = unité × F_U^∨) | Peut-on avoir pgcd(F_U, F′) = 1 sans que α, β soient des unités ? Non : F′^∨ = F_U α et F_U^∨ = F′β donnent F′^∨ = F′^∨·β^∨α, d'où β^∨α = 1 dans un anneau intègre. Cas F_U associé à F_U^∨ : alors P_V est associé à P_U, donc la paire est triviale (exclu). | **pas de contre-exemple** [D] |
| 13 (les groupes de l'instance = images des groupes universels) | Deux couples d'un même groupe universel ont la même valeur dans Λ, donc la même image : un groupe universel ne peut pas se **séparer**. Deux groupes distincts ne fusionnent pas, par (H2). Les supports sont en bijection et les coefficients conservés, par (H1). | **pas de contre-exemple** [D]. La nécessité de (H) reste **non testable** : aucun point admissible ne la viole, ni pour F₁ (PR #29, axe 2) ni pour k = 6 (150 822 points). |
| 17 (égalité) | Contre-exemple §1.3 sans (Max_σ). Avec (Max_σ) : V ⊂ Im Θ + τ ⊂ ker M_{σ₀}, avec σ₀ ∈ Σ(v) (Théorème 2(c)). Donc V ⊂ ker M_{σ₀}, et (Max_σ) donne V = ker M_{σ₀}. | [D] avec (Max_σ) ; **[Contre-exemple]** sans |

### 1.5 Énoncé définitif

**Théorème 3′ (version définitive).** Soient (A, B) une paire homométrique non triviale de k points, σ ∈ Σ(v) et V = ker_Q M_σ. On pose Λ = ⟨ℓ, m⟩, G_U = pgcd(P_U, P_V), F_U = P_U/G_U et F_v = π_v(F_U). On suppose (H1) et (H2).

- **(Inclusion) [D]** : V ⊂ Im Θ_{F_v,G_v} + ⟨τ_A, τ_B⟩.
- **(Égalité) [D]** : si de plus (Max_σ) est vraie, alors Im Θ_{F_v,G_v} + ⟨τ_A, τ_B⟩ = V, et d_fact(F_v, G_v) = dim V − 2.
- **(Nécessité)** : (Max_σ) est nécessaire pour l'égalité (§1.3). La nécessité de (H) n'est pas tranchée. Le choix F = π_v(F_U) est nécessaire (contre-exemple F₁(2, 29), F = T(x²)·Φ₇, PR #29).

**Statut global : [D]**, en attente du contre-audit indépendant de ChatGPT.

---

## 2. Axe 3 : audit de la réduction de Ljunggren

### 2.1 La Proposition L, ligne par ligne

**Données.** f ∈ Z[x] est un 0/1-polynôme à k termes avec f(0) = 1. On écrit f = R·N, où R est le produit des facteurs irréductibles réciproques (g^# = ±g) et N celui des facteurs non réciproques, avec multiplicités. On suppose que N a **au moins deux** facteurs irréductibles, comptés avec multiplicité.

**(a) Existence de h [D].** On cherche un facteur irréductible h de N tel que N/h ne soit pas réciproque. Par l'absurde, supposons N/h réciproque pour tout h.

- On note μ_g la multiplicité de g dans N.
- N/h réciproque signifie que N/h a les mêmes multiplicités en g et en g^#, pour tout g. En effet, # permute les irréductibles, et g^# n'est pas associé à g, puisque g est non réciproque.
- On fixe h₁. Alors μ_{h₁} − 1 = μ_{h₁^#}.
- **Cas 1.** N a un facteur irréductible h₂ non associé à h₁.
  - Si h₂ ≠ h₁^#, la réciprocité de N/h₂ donne μ_{h₁} = μ_{h₁^#}, ce qui contredit l'égalité précédente.
  - Si h₂ = h₁^#, la réciprocité de N/h₂ donne μ_{h₁} = μ_{h₁^#} − 1. Avec μ_{h₁} − 1 = μ_{h₁^#}, on obtient −1 = 1, contradiction.
- **Cas 2.** Tous les facteurs sont associés à h₁, donc N = ±h₁^m avec m ≥ 2. Alors N/h₁ = ±h₁^{m−1} contient h₁ mais pas h₁^#, donc n'est pas réciproque. Contradiction. ∎

**(b) w est un polynôme entier [D].** h est irréductible et primitif (Gauss) et divise f dans Z[x], donc f/h ∈ Z[x]. Alors w := (f/h)·h^# ∈ Z[x], et w(0) = (f/h)(0)·h^#(0) ≠ 0.

**(c) w est un polynôme 0/1 à exactement k termes [D].**

1. On a h^#·(h^#)^∨ = x^{d}h^∨ · x^{−d}h = h·h^∨. Donc w·w^∨ = f·f^∨, et les termes constants donnent ‖w‖² = ‖f‖² = k.
2. On a w(1) = f(1)·h^#(1)/h(1) = f(1) = k. En effet, h^#(1) = h(1), et h(1) ≠ 0 : sinon h = ±(x − 1), qui est réciproque au signe près, alors que h ne l'est pas.
3. Donc Σ w_i = Σ w_i² = k, c'est-à-dire Σ w_i(w_i − 1) = 0. Comme w_i(w_i − 1) ≥ 0 pour un entier, chaque w_i vaut 0 ou 1, et il y a exactement k coefficients égaux à 1.

**(d) Le partenaire est non trivial [D].**

- w = ±x^j f équivaut à h^# = ±x^j h, c'est-à-dire à h réciproque (j = 0, puisque h(0) ≠ 0) : exclu.
- w = ±x^j f^# s'écrit R N h^#/h = ±x^j R^# N^#. Avec R^# = ±R, cela donne (N/h)·h^# = ±x^j (N/h)^#·h^#, donc N/h réciproque : exclu par le choix de h en (a).

**(e) Réciproque [D].** Si supp f a un partenaire non trivial, la partie non réciproque a au moins deux facteurs (Rosenblatt–Seymour, Lemme 1 de la PR #23). ∎

**Contrôle [Calc]** (`ljunggren_verif.py`).

- Sur les **2 070 ensembles** de la liste z7b (les 1 035 paires de diamètre ≤ 112), la construction fonctionne : 2 070 sur 2 070 donnent un w 0/1 à 7 termes, homométrique et non trivial.
- Sur 3 000 ensembles aléatoires de 7 points dans [0, 29] : 2 995 ont une partie non réciproque irréductible ; les 5 autres donnent tous un partenaire valide.

### 2.2 Racines cyclotomiques et multiplicités, séparées

**(i) Classification des racines [D]** (PR #29, Lemmes R et T). Toute racine d'un facteur réciproque de S_v est une racine de l'unité. Les seules possibles sont les racines primitives 7-ièmes, et seulement si c ≡ 4u (mod 7) (pgcd(u, c) = 1, (u, c) ≠ (2, 1)).

**(ii) Multiplicité de Φ₇ égale à 1 [D, nouveau].** On suppose c ≡ 4u (mod 7), et on écrit c = 4u + 7k. Soit ζ une racine primitive 7-ième. Alors y := ζ^u est primitive (7 ∤ u, sinon 7 | c), et ζ^c = y⁴.

1. **Dérivée.** On a S_v′(x) = u x^{u−1} a′(x^u) + c x^{c−1} b(x^u) + u x^{c+u−1} b′(x^u). Donc ζ·S_v′(ζ) = u(y a′(y) + y⁵ b′(y)) + c·y⁴ b(y).
2. **Réécriture.** On dérive l'identité a + y⁴b = Φ₇ et on la multiplie par y. Modulo Φ₇ (identités contrôlées exactement), on obtient y a′ + y⁵ b′ ≡ yΦ₇′ + 4a et y⁴b ≡ −a. D'où :
   **ζ·S_v′(ζ) = u·y·Φ₇′(y) + (4u − c)·a(y) = u·y·Φ₇′(y) − 7k·a(y).**
3. **Valeur de Φ₇′.** On a (y − 1)Φ₇′ ≡ 7y⁶ (mod Φ₇), donc y·Φ₇′(y) = 7/(y − 1).
4. **Conclusion.** S_v′(ζ) = 0 équivaudrait à 7u/(y − 1) = 7k(1 + y)(1 + y²), c'est-à-dire à u = k(y⁴ − 1).
   - Comme y⁴ est une racine primitive 7-ième, y⁴ − 1 ∉ Q. Il faudrait donc k = 0, puis u = 0, ce qui est exclu.
   - Donc S_v′(ζ) ≠ 0, et **Φ₇ est simple**. ∎

**Recherche explicite d'une multiplicité ≥ 2 [Calc]** (`phi7_multiplicite.py`). On a testé **5 496** couples admissibles avec c ≡ 4u (mod 7), u ≤ 60 et |c| ≤ 600 : **aucun** cas où Φ₇² divise S_v. C'est cohérent avec la preuve. Les trois rapports triviaux, où S_v = Φ₇ exactement, sont exclus du test et traités au §3.4.

---

## 3. Axe 4 : géométrie clarifiée

### 3.1 Dimension locale exacte [D]

**Proposition G.** Soit v une paire homométrique étiquetée à points distincts, sur R ou sur C. Il existe un voisinage U de v tel que :

> Hom ∩ U = (⋃_{σ ∈ Σ(v)} ker M_σ) ∩ U.

En particulier, dim_v Hom = max_{σ∈Σ(v)} dim ker M_σ.

*Preuve.*

- **(⊇)** Un point w ∈ ker M_σ assez proche de v a des points distincts. Il réalise σ, donc il est homométrique.
- **(⊆)** C'est le Lemme 3 (PR #23) : par compacité sur l'ensemble fini Σ, un point homométrique proche de v réalise un σ′ qui est déjà réalisé en v.
- **Sur C.** L'égalité des multiensembles de d² équivaut à l'égalité des multiensembles de ±d. L'argument est identique.
- **Dimension.** On a une réunion finie de sous-espaces linéaires passant par v. ∎

**Application.**

- F₁, en tout point admissible : la réunion est le plan de F₁, de dimension 4. Aux rapports spéciaux, les noyaux de rang 3 sont contenus dans ce plan.
- Sporadiques : dimension 3.

### 3.2 Trois notions de dimension, bien distinguées

| Notion | Définition | F₁ | Sporadiques | Statut |
|---|---|---|---|---|
| Dimension locale | dim_v Hom (Proposition G) | 4 | 3 | [D] |
| Dimension tangentielle | dim ker Jac(p₁, …, p₂₁) en v, pour le schéma défini par ces 21 équations | 4 | 3 | [Calc exact] (PR #29) |
| Régularité | l'anneau local du schéma est régulier ⇔ dimension tangentielle = dimension locale | **régulier** | **régulier** | [D] (algèbre commutative standard), à partir des deux lignes précédentes |

**Portée.** On déduit la régularité du **schéma défini par les 21 équations** aux points calculés : 6 F₁ génériques, 22 spéciaux, 5 sporadiques. Ce n'est pas démontré pour tous les points de F₁. Il faudrait montrer que le rang jacobien vaut 10 génériquement, ce qui est vrai sur un ouvert de Zariski de la famille, et qu'il ne chute pas ailleurs ; ce dernier point n'est pas fait [Conj].

### 3.3 [Erratum E2] Murs et chambres : vérification indépendante

**Définition retenue.** Le type d'ordre en t est le **préordre total** sur les 21 différences **étiquetées** a_j − a_i (i < j) de A(t), comparées par valeur absolue, égalités comprises. Un **mur** est un t où ce préordre a strictement plus d'égalités que dans un voisinage épointé.

**Méthode indépendante** (`murs_stabilisateur.py`). On n'utilise pas la formule des murs. On balaie [−20, 20] au pas 1/840, en arithmétique exacte, et on détecte les maxima locaux du nombre d'égalités.

**Résultat.**

- **35 murs**, exactement la liste de la PR #29 : 22 admissibles, **10 collisions et 3 triviaux**.
- On en déduit 36 chambres et 36 types d'ordre distincts.

**Erratum.** Le rapport de l'axe 4 de la PR #29 affirmait que t = 1/2 n'est « ni un mur de distances ». **C'est faux.** t = 1/2 est l'un des 35 murs, et c'est d'ailleurs pourquoi la sortie de la PR #29 sépare les chambres contenant 1/4 et 3/4. L'erreur venait d'une lecture trop rapide de la liste des murs **admissibles**, dans laquelle 1/2 ne figure pas puisqu'il est trivial.

### 3.4 [Erratum E3] Formaliser le stabilisateur : il n'est **pas** un phénomène distinct

**Action [D et Calc].**

- σ₁ : (u, c) ↦ (u, u − c) et σ₂ : (u, c) ↦ (−u, c − u) agissent sur les rapports par t ↦ 1 − t. σ₁σ₂ est la réflexion globale (u, c) ↦ (−u, −c).
- σ₁ **échange les classes** de A et B : A(σ₁(u, c)) ≅ B(u, c) et B(σ₁(u, c)) ≅ A(u, c), vérifié sur 49 sur 49 points admissibles aléatoires. Même chose pour σ₂.

**Point fixe.** t = 1/2. En ce point, l'échange donne A ≅ B, donc la paire est triviale.

**Caractérisation exacte de la trivialité [D].** Pour (u, c) à 7 points distincts, on a la chaîne d'équivalences suivante :

> paire triviale ⇔ G_v = S_v réciproque ⇔ S_v = x^m Φ₇ ⇔ supp S_v est formé de 7 entiers consécutifs ⇔ t ∈ {−3, 1/2, 4}.

*Preuve.*

1. **Trivialité et réciprocité de G_v.** P_B = T(x^u)^# G_v est trivial par rapport à P_A = T(x^u) G_v si et seulement si l'une des deux égalités suivantes a lieu :
   - T^# G = ±x^j T G : impossible, car T(x^u) n'est pas réciproque ;
   - T^# G = ±x^j T^# G^# : équivaut à G réciproque.
2. **De la réciprocité à Φ₇.** Si S_v est réciproque, tous ses facteurs le sont, donc ils sont cyclotomiques (Lemme R, pour 2c ≠ u). Par la classification des racines et la simplicité de Φ₇, on a S_v = x^m Φ₇. Pour 2c = u, c'est-à-dire (2, 1), on vérifie directement que S_v = Φ₇.
3. **Du support aux rapports.** Un polynôme 0/1 à 7 termes égal à x^m Φ₇ a pour support 7 entiers consécutifs. On résout Q(u, c) = {m, …, m + 6}, avec u > 0 (le cas u < 0 s'y ramène par la réflexion globale).
   - Pour u ≥ 3, les trois lacunes de {0, u, 2u, 3u} contiennent au total 3(u − 1) ≥ 6 entiers, alors que c + u{0, 1, 2} n'en fournit que 3 : impossible.
   - Pour u = 2, il faut c impair, et seul c = 1 convient.
   - Pour u = 1, il faut c = 4 ou c = −3.
   On obtient donc exactement (1, 4), (2, 1) et (1, −3) (vérification numérique de ces trois cas dans le script). ∎

**Erratum.** Le rapport de l'axe 4 de la PR #29 affirmait que le point t = 1/2 n'est « ni un mur, ni une exception à (H), ni un point cyclotomique », et qu'il constitue un phénomène distinct. **C'est faux sur deux points sur trois.**

| Stratification | t = 1/2 | t = −3 et t = 4 |
|---|---|---|
| Mur de distances | **oui** | oui |
| Exception à (H) | non | oui |
| Cyclotomique (c ≡ 4u mod 7) | **oui**, et même cas **extrême** : S_v = Φ₇ | oui, même cas extrême |
| Point fixe de l'involution | **oui** | non (échangés entre eux) |

**Lecture correcte.**

- Les trois rapports triviaux forment **le lieu maximalement cyclotomique** de F₁, celui où le cofacteur S_v est **entièrement** cyclotomique.
- Le stabilisateur, c'est-à-dire le point fixe t = 1/2, en est le point invariant sous l'involution t ↦ 1 − t ; les deux autres sont échangés.
- Le phénomène est donc **contenu dans** la stratification cyclotomique, et non distinct d'elle. C'est une **unification** plutôt qu'un quatrième phénomène.

---

## 4. Table des statuts après cette vérification

| Énoncé | Statut |
|---|---|
| Étape 4 (identité dans Z[Λ], ordonnée, signée, avec multiplicités) | **[D]** + [Calc] sur 5 216 appariements |
| Théorème 3′ : inclusion | **[D]** |
| Théorème 3′ : égalité sous (Max_σ) | **[D]** |
| Nécessité de (Max_σ) | **[Contre-exemple]** explicite (t = 7) |
| Nécessité de (H) | non tranchée (non testable sur les familles connues) |
| Proposition L, existence de h, intégralité, 0/1, k termes, non-trivialité | **[D]** + [Calc] sur 2 070 + 5 ensembles |
| Racines cyclotomiques de S_v | **[D]** (élémentaire) |
| Φ₇ simple dans S_v | **[D]** (nouveau) + [Calc] sur 5 496 couples |
| Dimension locale = max dim ker M_σ | **[D]** |
| Régularité du schéma aux 33 points calculés | **[D]** à partir de [Calc] ; en tout point de F₁ : [Conj] |
| 35 murs, 36 chambres, avec la définition explicite | **[D]** + [Calc] indépendant |
| Trivialité ⇔ S_v = x^m Φ₇ ⇔ t ∈ {−3, 1/2, 4} | **[D]** |
| Le stabilisateur est distinct des autres stratifications | **[Erratum] : faux** ; il est contenu dans la stratification cyclotomique |

## 5. Scripts et sorties

| Script | Sortie |
|---|---|
| `etape4_identite.py` | `sortie_etape4_identite.txt` |
| `contre_exemple_maximalite.py` | `sortie_contre_exemple_maximalite.txt` |
| `ljunggren_verif.py` (version corrigée, voir E4) | `sortie_ljunggren_verif.txt` |
| `phi7_multiplicite.py` | `sortie_phi7_multiplicite.txt` |
| `murs_stabilisateur.py` | `sortie_murs_stabilisateur.txt` |

**Dépendances en lecture.** `noyau_theta.py` (PR #27) et la liste z7b (PR #21).
