# PR-16 — Cas extrémal, borne universelle, audit de la famille A, dynamique commune

**Statuts.**
- **[D]** démontré ici, preuve complète.
- **[Cl]** classique, cité.
- **[V]** calculé exactement sur un domaine fini. C'est un contrôle ou un contre-exemple, jamais un substitut de preuve.
- **[Conj]** conjecture.
- **[R]** énoncé réfuté.

---

## 0. Définitions et conventions

On travaille dans le modèle abstrait sur F_p, avec p premier, p ≥ 5.
- **Droites.** Une droite est x = a + wt. Les passives sont des horizontales h_v (v ∈ V, n = |V| ≥ 1). Les actifs sont des droites avec w ≠ 0, deux à deux distinctes.
- **Arrangement.** 𝒜(M) = {h_v : v ∈ V} ∪ M.
- **Témoins.** Une *paire témoin* à l'instant t est une paire de droites de 𝒜(M), de pentes différentes, qui se rencontrent à l'instant t. On note T(M) l'ensemble de ces instants.
- **Contacts et liberté.** On note D_Y les instants de visite de Y, et H_X(M) les contacts de X (ses visites et ses croisements avec M). X est *libre* sur M si H_X(M) ⊆ T(M).
- **Rang.** r = r(X, M) = min{|M′| : M′ ⊆ M, X libre sur M′}. On fixe un **support minimal** A = M′, avec |A| = r. On pose T′ = T(A) et **ℓ′ = |T′| − n**.
- **Épinglage.** Y ∈ A *épingle* t si t ∈ T′ et si **toutes** les paires témoins à l'instant t (dans 𝒜(A)) contiennent Y. On note Pin(t) l'ensemble des actifs qui épinglent t.
- **Partition des instants épinglés.** P1 = {t : |Pin(t)| = 1} et Q = {t : |Pin(t)| = 2}. On a toujours |Pin(t)| ≤ 2.
- **Partition des actifs.** A₁ est l'ensemble des actifs qui épinglent au moins un instant de P1, et A₂ = A \ A₁.
- **Graphe des doubles épinglages.** H a pour sommets A, et une arête Pin(t) pour chaque t ∈ Q.
- **Paramètre τ.** C'est le nombre de composantes connexes de H qui sont des **arbres dont tous les sommets sont dans A₂**. Ces composantes ont au moins 2 sommets.

**Conventions sur « |T| ».** Comme T(A) ⊆ T(M), une borne exprimée en |T′| est plus forte qu'une borne en |T(M)|. Toutes les bornes ci-dessous sont énoncées en |T′|.

---

## 1. Borne universelle : audit du théorème C

### 1.1 Lemmes de base [D]

- **(L1) Chaque Y ∈ A épingle au moins un instant.** Par minimalité, X n'est pas libre sur A \ Y, donc il existe t ∈ H_X(A \ Y) \ T(A \ Y). Or H_X(A \ Y) ⊆ H_X(A) ⊆ T′. Une paire témoin à l'instant t qui ne contiendrait pas Y serait dans 𝒜(A \ Y), et mettrait t dans T(A \ Y). Donc toutes les paires témoins contiennent Y.
- **(L2) |Pin(t)| ≤ 2.** Une paire ne peut pas contenir trois actifs.
- **(L3) Si |Pin(t)| = 2, l'instant t a une unique paire témoin.** Il s'agit des deux actifs, qui se croisent à l'instant t. Aucune visite n'a lieu à t, car une paire {Z, h} ne contient pas les deux. Deux instants de Q distincts donnent deux arêtes distinctes, puisque deux droites se rencontrent au plus une fois.
- **(L4) Un instant de D_Y n'est épinglé par aucun actif autre que Y.** La paire {Y, h_v} est témoin à cet instant.

### 1.2 Théorème C, re-démontré [D]

> **r ≤ ℓ′ + max(1, τ).**

*Preuve.*
1. **Choix de Y₀.** Si τ ≥ 1, on prend Y₀ dans l'une des composantes-arbres. Sinon Y₀ est quelconque.
2. **Construction d'une application f, définie sur A \ {Y₀}, avec f(Y) épinglé par Y.**
   - **Y ∈ A₁** : f(Y) est un instant de P1 épinglé par Y. Ces instants sont distincts, car chacun n'a qu'un épingleur.
   - **Y ∈ A₂** (qui épingle au moins un instant de Q, par L1) : f(Y) est une arête de Q incidente à Y. Pour l'injectivité, on traite chaque composante K de H séparément.
     - Si K contient un sommet z ∉ A₂, on prend un arbre couvrant enraciné en z, et chaque autre sommet reçoit l'arête qui le relie à son parent.
     - Si K contient un cycle, on prend un sous-graphe couvrant à un seul cycle, on oriente le cycle, et chaque sommet hors du cycle reçoit l'arête vers son parent.
     - Si K est un arbre contenu dans A₂, tous les sommets sauf un reçoivent une arête : il y a |K| − 1 arêtes. Le sommet sans arête est Y₀ dans sa composante, et un sommet quelconque dans les τ − 1 autres.
   - Les images dans P1 et dans Q sont disjointes. f est donc injective sur A privé de Y₀ et de (τ − 1)⁺ sommets.
3. **f évite D_{Y₀}.** Pour les valeurs dans P1, c'est (L4). Pour les valeurs dans Q, c'est (L3) : aucune visite à ces instants.
4. **Conclusion.** T′ ⊇ D_{Y₀} ⊔ image(f), avec |D_{Y₀}| = n. Donc |T′| ≥ n + r − 1 − (τ − 1)⁺, c'est-à-dire r ≤ ℓ′ + 1 + (τ − 1)⁺. ∎

**Vérification de chaque étape.** L'hypothèse n ≥ 1 sert à (L4) et à la taille de D_{Y₀}. Si n = 0, on a r = 0. Le rôle de τ est uniquement le déficit de l'étape 2 dans les composantes qui sont des arbres contenus dans A₂ : ni sommet de A₁, ni cycle pour absorber le sommet sans arête.

**Corollaire C′ [D].** Chaque composante-arbre a au moins 2 sommets, donc τ ≤ r/2. On en déduit :

> **r ≤ max(ℓ′ + 1, 2ℓ′)**, ce qui améliore r ≤ 2|T|.

**Corollaire C″ [D].**
- τ ≤ 1 ⇒ r ≤ ℓ′ + 1 ;
- τ ≤ n ⇒ r ≤ |T′| ;
- τ ≤ n + 1 ⇒ r ≤ |T′| + 1.

### 1.3 Ce qui n'est pas démontré

- **[Conj] r ≤ ℓ′ + 1**, ce qui donne r ≤ |T′| − n + 1 ≤ |T′|. La forme « r ≤ |T| + 1 » est plus faible. Toutes trois ne sont **démontrées** que sous les hypothèses de C″.
- **Contre-exemple.** Aucun connu.
- **[V] Données.**
  - Domaine exhaustif (p = 5 tous V et |M| ≤ 4 ; p = 7 avec V = {0} et |M| ≤ 4 ; p = 7 tous V et |M| ≤ 3) : 18 595 supports minimaux, dont τ = 0 pour 18 402 et τ = 1 pour 193. **Aucun cas τ ≥ 2.**
  - Recherche dirigée (graine 20261217, p ∈ {11, 13, 17}, paires d'actifs croisées aux contacts de X) : 12 134 supports, dont **2 avec τ = 2**. Tous deux vérifient r ≤ ℓ′ + 1, avec une marge de 3.
- **L'obstruction exacte.** Il faudrait montrer que chaque composante-arbre supplémentaire contenue dans A₂ crée un instant non épinglé hors de D_{Y₀}. Ce que l'on sait de ces composantes :
  - leurs membres visitent V à des instants non épinglés, car un membre de A₂ n'épingle rien dans P1 (L4) ;
  - les croisements entre membres de composantes différentes sont non épinglés (même argument que L3) ;
  - pour n = 1, les deux extrémités d'une arête visitent 0 à des instants distincts (sinon elles se croiseraient deux fois).

  Ce qui manque est un argument de type Hall, qui empêcherait τ composantes de partager trop peu d'instants de visite et de croisement.

---

## 2. Classification du cas extrémal r = ℓ′ + 1

Pour n = 2, c'est le cas « r = |T| − 1 » de la question.

### 2.1 Théorème E1 — structure de l'égalité, sans double épinglage [D]

**Hypothèses.** n ≥ 1, r ≥ 2, **Q = ∅**, donc τ = 0.

**Énoncé.** r = ℓ′ + 1 **si et seulement si** il existe K ⊆ T′ avec |K| = n − 1 tel que :
1. **Étoile de Johnson** : D_Y = K ⊔ {π_Y} pour tout Y ∈ A, avec des « pétales » π_Y deux à deux distincts ;
2. **T′ = K ⊔ {π_Y : Y ∈ A}** ;
3. chaque π_Y est épinglé par Y. De façon équivalente, **tout croisement entre deux actifs a lieu sur V, à un instant de K**.

*Preuve du sens ⇒.*
1. **Bijection.** Comme τ = 0, la preuve du §1.2 vaut **pour tout choix de Y₀**. L'égalité force f à être une bijection de A \ {Y₀} sur T′ \ D_{Y₀}.
2. **Y₀ n'épingle rien hors de D_{Y₀}.** Un tel instant t serait f(Y) avec Y ≠ Y₀, donc épinglé par Y₀ et Y, c'est-à-dire dans Q = ∅.
3. **Chaque Y épingle exactement un instant π_Y, et π_Y ∈ D_Y.** On applique l'étape 2 à tous les Y₀. Si Y épinglait deux instants, on prend Y₀ ≠ Y : ces deux instants sont hors de D_{Y₀} (L4), donc tous deux égaux à f(Y).
4. **Les instants non épinglés sont dans K := ⋂_Y D_Y.** Pour tout Y₀, tout instant hors de D_{Y₀} est dans l'image de f, donc épinglé. Réciproquement, un instant de K est visité par au moins deux actifs, donc épinglé par aucun.
5. **Taille du cœur.** On obtient T′ = K ⊔ Π et |T′| = |K| + r. L'égalité donne |K| = n − 1.
6. **Visites.** D_Y ∩ Π = {π_Y} par (L4), d'où D_Y = K ⊔ {π_Y}.
7. **Croisements.** À l'instant π_Y, toutes les paires témoins contiennent Y.
   - Une droite qui rencontrerait Y en ce point serait sur V à l'instant π_Y : π_Y serait alors dans son propre D, ce qui est exclu.
   - Aucune autre coïncidence n'a lieu à cet instant.
   - Les croisements entre actifs n'ont donc lieu qu'aux instants de K, où tous les actifs sont sur V.

*Preuve du sens ⇐.* On a |T′| = (n − 1) + r. ∎

### 2.2 Corollaire E2 — n = 1 [D]

Pour n = 1, r ≥ 2 et Q = ∅ : **r ≤ ℓ′ = |T′| − 1**. L'égalité est impossible.

*Preuve.* On aurait K = ∅. Il n'y aurait donc aucun croisement entre actifs : ils seraient tous parallèles, et T′ = Π. La visite de X serait un pétale π_Z, si bien que X rencontrerait Z sur V. Alors X serait libre sur {Z}, et r = 1. ∎

*Cohérence avec la famille A* : r = k ≤ ℓ′ = 3k − 4.

### 2.3 Théorème E3 — n = 2 : l'égalité équivaut à une orbite de Möbius [D]

**Hypothèses.** n = 2, r ≥ 3, Q = ∅.

**Énoncé.** r = ℓ′ + 1 **si et seulement si**, à une transformation affine près en t et en x (équivariance), V = {0, 1} et la configuration est de l'un des deux types suivants :
- **hyperbolique** : la famille B(a, w) de `AUDIT_RANG.md`. On a a ∉ {0, 1}, r = ord(a) et |T′| = r + 1 ;
- **parabolique** : a = 1. Les actifs sont les droites Y_τ : x = t/τ pour tout τ ∈ F_p*, et X : x = 1 + wt. On a r = p − 1 et T′ = F_p (cas dégénéré).

*Preuve.*
1. **Un seul faisceau.** Par E1, K = {κ}. À l'instant κ, tous les actifs sont en v₀ ou en v₁, et tous les croisements ont lieu à κ.
   - Deux actifs placés en v₀ et en v₁ ne se rencontrent pas à κ, donc ils sont parallèles.
   - Si les deux groupes sont non vides et que l'un d'eux contient deux droites, celles-ci ont des pentes distinctes. Une droite de l'autre groupe ne peut pas être parallèle aux deux : contradiction. Cela donnerait r ≤ 2.
   - Comme r ≥ 3, tous les actifs passent par O = (κ, v₀).
2. **Normalisation.** Par équivariance, on se ramène à κ = 0, v₀ = 0 et v₁ = 1. Les actifs s'écrivent Y_τ : x = t/τ, où τ ≠ 0 est l'instant de visite de 1, et Π = {τ}.
3. **X ne passe pas par O.** Écrivons X : x = a + wt.
   - Si a = 0, X visite 1 en 1/w ∈ Π. Il passerait alors par (1/w, 1) et par O, comme le Y correspondant, donc il serait égal à ce Y. Contradiction. Donc a ≠ 0.
4. **Liberté et orbites.** Les croisements de X avec les actifs ont lieu en ψ(τ) = aτ/(1 − wτ) ≠ 0. La liberté de X équivaut à trois conditions :
   - ψ(Π \ {1/w}) ⊆ Π ;
   - ψ(∞) = −a/w ∈ Π (visite de 0) ;
   - d₁ = (1 − a)/w ∈ Π ∪ {0} (visite de 1, point fixe de ψ).

   Comme ψ est une bijection de P¹, Π ∪ {∞} est une réunion de ψ-orbites qui contient l'orbite de ∞, et {d₁} si d₁ ≠ 0.
5. **Minimalité.** Si Π contenait une autre orbite, on pourrait retirer ses droites : X resterait libre, ce qui contredit la minimalité. Donc Π = (orbite de ∞ \ {∞}) ∪ ({d₁} si a ≠ 1).
6. **Taille de l'orbite.** Elle vaut ord(a) si a ≠ 1, et p si a = 1 (ψ est alors parabolique).
7. **Réciproque.** Le théorème B de `AUDIT_RANG.md` traite le cas hyperbolique. Pour le cas parabolique, chaque τ ∈ F_p* est épinglé par Y_τ (seul événement à l'instant τ), et la chaîne part de ψ(∞) = −1/w, qui est la visite de 0 par X, puis s'arrête en 1/w (actif parallèle à X). La visite de 1 par X a lieu à l'instant 0 ∈ T′. ∎

**[V] Contrôle.** Les 12 égalités observées avec n = 2, r ≥ 3 et Q = ∅ sont toutes des faisceaux concurrents en un point de V.

### 2.4 Contre-exemples hors des hypothèses

**[R] Sans l'hypothèse Q = ∅, E1 est faux.** Contre-exemple minimal [V], vérifiable à la main :
- p = 7, V = {0, 1, 3}, A = {x = t, x = 1 + 2t}, X : x = 3 + 4t.
- Les trois droites ont les mêmes visites, {0, 1, 3}. Elles forment la classe de l'élément d'ordre 3 de G_V, à savoir **g(x) = 2x + 1**, de centre **6 ∉ V**.
- Elles sont concurrentes en (6, 6).
- On a T′ = {0, 1, 3, 6} et r = 2 = ℓ′ + 1. L'instant 6 est doublement épinglé, et il n'y a pas d'étoile.

**Proposition E4 [D].** Supposons l'égalité, τ = 0 et Q ≠ ∅. Alors les deux extrémités Y, Y′ de chaque arête de Q ont **les mêmes visites**. L'élément Y′ ∘ Y⁻¹ appartient donc à G_V \ {id}, avec un centre hors de V, et son ordre divise n.

*Preuve.* On prend Y₀ = Y. L'instant de l'arête est alors f(Y′). Une visite de Y′ hors de D_Y ne pourrait être épinglée que par Y′, donc vaudrait f(Y′) : contradiction. Les deux ensembles de visites ont même taille, donc D_{Y′} = D_Y. L'ordre divise n par le lemme 4 de `THEOREME_actif_libre.md` (c ∉ V). ∎

[V] Les 22 égalités observées avec Q ≠ ∅ (n = 3) vérifient toutes cette conclusion.

**[R] Pour n ≥ 3, l'égalité n'impose pas un faisceau.** Contre-exemple [V], vérifiable à la main :
- p = 7, V = {0, 1, 2}, A = {x = t, x = 1 + t, x = 2t}, X : x = 3 + 3t.
- Les visites sont {0, 1, 2}, {6, 0, 1} et {4, 0, 1} : le cœur est K = {0, 1} et les pétales sont 2, 6 et 4.
- On a T′ = {0, 1, 2, 4, 6} et r = 3 = ℓ′ + 1.
- Les croisements ont lieu en (0, 0) et (1, 2), aux instants du cœur et sur V, mais les deux premières droites sont parallèles. Aucun point commun, et donc aucune dynamique de Möbius unique.
- X passe par les trois pétales : c'est le type « points triples » du théorème 1 de `RANG_DE_SUPPORT.md`.

**Conclusion sur la question 1.**
- **Démontré.** La classe naturelle est « n = 2, r ≥ 3, sans double épinglage ». Dans cette classe, toute configuration extrémale est une **orbite de Möbius** (E3).
- **Faux en dehors.** Sans l'hypothèse Q = ∅, apparaît l'orbite d'un stabilisateur centré hors de V (E4). Pour n ≥ 3, apparaissent des étoiles non concurrentes.
- **Ouvert.** La classification complète pour n ≥ 3.

---

## 3. Audit de la famille A

### 3.1 Ce que Π_k garantit

Les définitions et les identités (I0) à (I8) sont celles de `AUDIT_RANG.md`, §1.

**Ce qui est nécessaire pour r = k.** D'après le lemme de la forêt, seuls comptent :
- l'épinglage de l'instant **0** par Y_1 et Y_k ;
- l'épinglage de **c_j par Y_{j+1}**, pour 1 ≤ j ≤ **k − 2** ;
- la liberté de X.

Les conditions (E0) à (E5) codées dans Π_k suffisent [D, AUDIT_RANG §1.3–1.4].
- **Degré** : D_k = (k − 1)(10(k − 2)² − 7(k − 2) + 6)/3.
- **Coefficients dominants** : dans {−2, −1, 1, 3}.

[V] Contrôle indépendant au niveau des événements (`audit_A.py`, p ≤ 43, k ≤ 6, tous les ρ) :
- Π_k(ρ) ≠ 0 entraîne les épinglages requis et la liberté dans **632 cas sur 632** ;
- Π_k(ρ) = 0 entraîne un échec dans **246 cas sur 246**. Aucune exclusion n'est superflue dans ce domaine, mais ce n'est pas démontré en général : les conditions H deviennent sans objet quand un bouchon est parallèle à la chaîne.

### 3.2 Les instants c_k et c_{k−1}, traités séparément [D]

- **c_k**, la visite de Y_1, est **automatiquement épinglé par Y_1** dès que Π_k ≠ 0.
  - Les seules paires témoins qui ne contiennent pas Y_1 et qui pourraient tomber en c_k sont les visites (exclues par (E1) et (E2)) et les croisements Y_k ∩ Y_a.
  - Calcul : τᵏ_a = c_k équivaut à (ρ − 1 + c_a)(C + 1) = ρC + ρ − 2, soit c_a(C + 1) = C − 1, c'est-à-dire **c_a = c_k**. Ce cas est exclu par F_a si a ≤ k − 2, et par C ≠ 1 si a = k − 1.
- **c_{k−1}**, la visite de Y_k, est épinglé par Y_k **si et seulement si** τ¹_a ≠ c_{k−1} pour 2 ≤ a ≤ k − 2.
  - Calcul : τ¹_a = Δ/2 équivaut à −2c_a = Δ(1 − 2ρ), donc à ρ^{a−1} = C(2ρ − 1). On pose **J_a(ρ) = 2ρ^{m+1} − ρ^m − ρ^{a−1}**. Pour a = k − 1, on a J = 2ρ^m(ρ − 1), qui est automatiquement non nul.
  - **J_a n'est pas un facteur de Π_k.**
  - [V] Équivalence confirmée : 596 cas avec J ≠ 0, tous épinglés, et 36 cas avec J = 0, tous non épinglés, parmi les cas où Π_k ≠ 0.

### 3.3 τ = 0 pour la famille A [D]

- Les actifs Y_2, …, Y_{k−1} épinglent les instants c_1, …, c_{k−2}. Ces instants sont dans P1 : la paire {Y_{j+1}, h₀} est témoin, donc il n'y a pas de double épinglage.
- Y_1 épingle c_k, qui est dans P1 (§3.2). Donc Y_1 ∈ A₁.
- Y_k est relié à Y_1 par l'arête de l'instant 0. Sa composante contient donc un sommet de A₁.
- Il n'y a donc **aucune composante-arbre contenue dans A₂** : τ = 0, dès que Π_k ≠ 0.

[V] τ = 0 dans les 632 cas.

**Correction de la note précédente.** `AUDIT_RANG.md` justifiait τ = 0 par « Y_1 et Y_k épinglent aussi c_k et c_{k−1} ». La seconde moitié de cette phrase n'est **pas** garantie par Π_k : elle exige J_a ≠ 0. La conclusion τ = 0 reste vraie, mais pour la raison donnée ici (Y_1 seul suffit).

---

## 4. Structure dynamique commune

### 4.1 Lemme de propagation [D]

Soit O un point du plan, éventuellement à l'infini (c'est-à-dire une classe de parallèles), qui n'est ni sur X ni sur h_v. Pour toute droite L du faisceau de O, on note τ_v(L) l'instant où L rencontre h_v et c_X(L) l'instant où L rencontre X (∞ si L ∥ X). Alors **c_X(L) = ψ_O(τ_v(L))**, où ψ_O ∈ PGL(2, F_p) **fixe d_v**, l'instant où X rencontre h_v, **et κ_O**, l'instant de O (∞ si O est à l'infini).

*Preuve.* L'application est la perspective de centre O de h_v vers X, lue dans les coordonnées de temps, qui sont affines sur ces deux droites.
- Si O = (κ, y_O) et X : x = a + wt, la droite par O et (τ, v) a pour pente m = (v − y_O)/(τ − κ), et elle rencontre X en t = (a − y_O + mκ)/(m − w). C'est une homographie en τ.
- Le point (d_v, v) est envoyé sur lui-même. La « droite » de τ = κ est la verticale, qui donne t = κ.
- Pour O à l'infini de pente s : t = (a − v + sτ)/(s − w), une application affine qui fixe ∞. ∎

### 4.2 Théorème P — chaînes autonomes [D|Cl]

**Définition.** Une *chaîne de visites* sur h_v est une suite d'actifs Y_1, …, Y_L telle que Y_{j+1} visite v à l'instant c_X(Y_j). On note τ_j = τ_v(Y_j). Chaque Y_j est donc la droite qui joint (τ_j, v) au point de X à l'instant τ_{j+1}.

**Énoncé.** Soit une chaîne avec au moins 3 droites. Ses droites sont concurrentes, éventuellement à l'infini, **si et seulement si** il existe ψ ∈ PGL(2, F_p) **fixant d_v** avec τ_{j+1} = ψ(τ_j) pour tout j.

*Preuve.*
- **⇒** C'est le lemme 4.1.
- **⇐** ψ définit une projectivité de h_v vers X qui fixe leur point commun. Une telle projectivité entre deux droites distinctes est une **perspective** (critère classique de géométrie projective [Cl], valable sur tout corps). Les droites qui joignent un point à son image passent donc par le centre O, et ce sont exactement les Y_j. ∎

**Remarque.** Avec seulement deux pas, ψ existe toujours : une homographie fixant d_v est déterminée par deux couples. Le critère n'a de contenu qu'à partir de trois pas.

### 4.3 Comparaison des familles A et B [D]

| | Famille A (n = 1) | Famille B (n = 2) |
|---|---|---|
| horizontale des épinglages | h₀ | h₁ |
| centre O | à l'infini, pente s (chaîne parallèle) | (0, 0) ∈ h₀ |
| points fixes de ψ | d₀ = 0 et κ = ∞ | d₁ = (1 − a)/w et κ = 0 |
| ψ et multiplicateur λ | ψ(τ) = ρτ, λ = ρ | ψ(τ) = aτ/(1 − wτ), λ = a |
| **invariant** | birapport [κ, d_v ; τ_j, τ_{j+1}] = λ, **constant le long de la chaîne** | idem |
| ∞ dans l'orbite ? | non (∞ est fixe) : ni racine ni fin naturelles, **d'où les deux bouchons** | oui : ψ(∞) = visite de X sur l'horizontale **passant par O** (racine gratuite), ψ⁻¹(∞) = actif ∥ X (fin gratuite) |
| fermeture | orbite c_1ρ^j, fermée si ρ^L = 1, mais elle tuerait les racines | groupe cyclique ⟨ψ⟩, ordre ord(a), ou p si parabolique |
| symétrie dans G × G (affine temps × affine position) | l'homothétie (ρt, ρx) ∈ Stab(X, {0}) ≅ F_p*, qui induit ψ | Stab(X, {0, 1}) = {id, σ}, avec σ(t, x) = (−t + (1 − 2a)/w, 1 − x). **ψ n'est pas induite** (ord(a) peut être grand) : la symétrie est projective, propre au faisceau |

**Proposition P2 [D].** Une chaîne autonome de centre O fini a une racine gratuite en ψ(∞) si et seulement si l'horizontale qui passe par O est dans V, autre que h_v.
- ψ(∞) est l'instant où X rencontre la droite horizontale du faisceau de O. Ce n'est une visite de X que si cette horizontale est une passive.
- **Conséquence : n ≥ 2 est nécessaire pour une chaîne autonome sans bouchon.** C'est l'obstruction qui empêche de transposer la famille B à n = 1.

**Toute chaîne n'est pas projective.** Une chaîne de visites est déterminée par sa suite d'instants (τ_j), qui est arbitraire. Elle est autonome si et seulement si cette suite est une ψ-orbite (théorème P). Les deux contre-exemples du §2.4 montrent d'ailleurs des supports de rang ≥ 2 dont les droites ne sont pas concurrentes. L'invariant commun aux familles A et B est donc **la constance du birapport de propagation**, et non une propriété de toutes les chaînes.

---

## 5. Bilan

**Meilleur théorème réellement démontré.** Pour tout support minimal avec n ≥ 1 :

> r ≤ ℓ′ + max(1, τ) ;

en particulier r ≤ ℓ′ + 1 dès que τ ≤ 1. De plus, en l'absence de double épinglage (Q = ∅) :
- l'égalité r = ℓ′ + 1 équivaut à une étoile de Johnson, avec un cœur de n − 1 instants et des pétales auto-épinglés ;
- elle est impossible pour n = 1 dès que r ≥ 2 ;
- **pour n = 2 et r ≥ 3, elle caractérise exactement les orbites de Möbius** (famille B, hyperbolique ou parabolique).

Cette borne est atteinte pour tout L par la famille B, ce qui donne au passage R(p) ≥ (p − 1)/2.

**Question ouverte principale.** Le cas **τ ≥ 2** : a-t-on toujours r ≤ ℓ′ + 1, donc r ≤ |T′| ? Cela revient à montrer que plusieurs composantes-arbres de doubles épinglages, contenues dans A₂, forcent autant d'instants non épinglés hors de D_{Y₀} (un énoncé de type Hall).

**Prochain calcul minimal.** Une énumération **exhaustive** à p = 11, n = 1, |M| = 4. C'est le plus petit domaine où τ = 2 est géométriquement possible (deux composantes de deux sommets), et il n'est pas apparu à p ≤ 7.
- **Taille** : environ 2,3·10⁵ configurations normalisées × 110 trajectoires X.
- **Calcul demandé** : pour chaque support minimal, τ et r − ℓ′ − 1.
- **Issue** : soit un contre-exemple minimal à r ≤ ℓ′ + 1, soit une liste complète des cas τ = 2 à analyser à la main pour la preuve de type Hall.

---

## Annexe — Scripts (contrôles uniquement)

| script | contenu | statut |
|---|---|---|
| `epinglage.py` | événements, épinglages, A₁, A₂, Q, τ (moteur neuf) | — |
| `extremal.py` | §1.3 et §2 sur le domaine exhaustif décrit | ~3 s |
| `tau2.py` | recherche dirigée de τ ≥ 2 | graine 20261217, ~6 s |
| `audit_A.py` | §3, au niveau des événements | < 1 s |

Les empreintes SHA-256 sont dans `SHA256SUMS_extremal.txt`.
