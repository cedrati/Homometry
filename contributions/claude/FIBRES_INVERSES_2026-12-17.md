# Géométrie des fibres inverses : recherche indépendante et adversariale

> **Document de travail du 17 décembre 2026, non relu par un humain.** Il était déposé en commentaire de la PR 14 de l'ancien dépôt. `[D-cand]` désigne une preuve candidate.

- **Auteur :** Claude (Anthropic).
- **Date :** 17/12/2026.
- **Mission :** commentaire 7811686715 de la PR #14.
- **Contraintes respectées :** aucune branche n'est modifiée, rien n'est commité ni fusionné. Ce texte est déposé comme commentaire.
- **Étiquettes :**

| code | sens |
|---|---|
| [Th] | théorème publié |
| [D-cand] | ma preuve, non auditée |
| [Calc] | calcul, jamais une preuve |
| [Conj] | conjecture |
| [An] | analogie |
| [R] | réfuté |

- **Références :** sauf mention « vérifiée dans cette passe », elles sont **citées de mémoire**, et leur numérotation exacte reste à contrôler. **Aucune nouveauté n'est revendiquée.**

---

## 0. Verdict en cinq lignes

1. Les **fibres seules sont un invariant ensembliste et topologique**. La **stabilité n'est pas un invariant des fibres**. Les observations x ↦ |⟨a, x⟩| et x ↦ ⟨a, x⟩² ont exactement les mêmes fibres modulo ±1, mais l'une est bi-lipschitzienne et l'autre seulement höldérienne d'exposant ½ près de 0 (§4, CE6). Un langage commun doit donc porter sur **(fibres + géométrie lipschitzienne de F au voisinage des fibres)**, et non sur les fibres seules.
2. Trois lemmes généraux et réellement démontrables relient identifiabilité et stabilité (§3) :
   - **compacité ⇒ module de continuité** ;
   - **semi-algébrique ⇒ stabilité höldérienne** (Łojasiewicz) ;
   - **immersion libre modulo G compact ⇒ bi-lipschitzien**.

   Ils ont des hypothèses **indispensables**, chacune réfutée par un contre-exemple : compacité, modération (o-minimalité), liberté de l'action, dimension finie.
3. Le pont avec Freiman est **précis mais modeste**. Freiman parle des *fibres de l'application d'addition* via l'énergie additive : |A+B|·E(A, B) ≥ |A|²|B|², et E = (1/|G|) Σ|Â|²|B̂|². C'est une identité exacte, mais Freiman n'est pas un théorème « de géométrie des fibres ».
4. Le pont avec les spectres et la récupération de phase est **réel** :
   - l'homométrie, c'est-à-dire les fibres de A ↦ |1̂_A|², est une récupération de phase discrète ;
   - **[Calc]** dans Z/p, des fibres non triviales apparaissent dès |A| = 6. **Aucune** ne s'explique par les symétries évidentes, les multiplicateurs ou la factorisation ensembliste (§5).
5. **Recommandation :** remplacer « géométrie des fibres » par **« géométrie lipschitzienne stratifiée de l'observation, relative à une classe admissible 𝓕 »**. Sans la classe 𝓕 et son coût, la théorie est tautologique (§1).

---

## 1. Le point de vigilance : où doit venir la richesse

Une théorie des fibres de F est **vide** si F est libre : une application constante a une seule fibre, et l'identité n'a que des singletons. Le contenu vient **exclusivement** de quatre contraintes, à expliciter.

| contrainte | exemples | ce qu'elle rend non trivial |
|---|---|---|
| **Classe admissible 𝓕** | applications linéaires, polynômes de degré ≤ k, projections, mesures \|⟨a_i, x⟩\|, moments, spectres | quelles fibres sont *possibles* |
| **Coût c : 𝓕 → ℕ** | nombre de mesures m, degré, nombre de directions | le seuil m\* = min{c(F) : F injective sur X/G} |
| **Invariance imposée G** | translations, ±1, S¹, O(n), groupe de jauge | ce qu'« identifier » veut dire |
| **Métrique sur X/G et représentation de F** | distance quotient ; \|x\| ou x² | la stabilité (§4, CE6) |

On appellera donc **problème d'observation** un quadruplet 𝒪 = (X, G, 𝓕, c), avec X un espace métrique et G un groupe d'isométries. Les énoncés intéressants sont des **lois reliant m\*, la stratification des fibres et les exposants de stabilité**, *pour une classe donnée*.

---

## 2. Résultats précis : ce qui parle vraiment des fibres

**Colonne F :**
- **oui** : le résultat décrit la géométrie des fibres ;
- **refo.** : il se *reformule* en ce langage sans que les fibres soient l'objet de la preuve.

| # | domaine | énoncé et hypothèses | F | statut et référence |
|---|---|---|---|---|
| R1 | algèbre linéaire | F : V → W linéaire, dim V = n. Les fibres non vides sont des translatés de ker F, de dimension n − rang F. Modulo des translations par S ⊆ V, avec F S-invariante : identifiable ⇔ ker F = S. | oui | [Th] |
| R2 | analyse numérique | Si ker F = S (sur ℝ), alors dist(x, S) ≤ ‖Fx‖ / σ_min(F\|_{S^⊥}), et la constante est optimale (décomposition en valeurs singulières). Les perturbations de l'image se propagent avec le facteur 1/σ_min. | oui (métrique) | [Th] |
| R3 | géométrie algébrique | F : X → Y morphisme de variétés. x ↦ dim_x F⁻¹(F(x)) est **semi-continue supérieurement** (Chevalley). La dimension générique des fibres vaut dim X − dim \overline{F(X)}. | oui | [Th] (EGA IV 13.1) |
| R4 | topologie différentielle | **Ehresmann** : une submersion propre est une fibration localement triviale. Pour F : ℂⁿ → ℂ polynomiale, il existe un ensemble fini **de bifurcation** hors duquel F est localement triviale. Il contient les valeurs critiques **et** les valeurs critiques asymptotiques (« à l'infini »). | oui | [Th] (Thom 1969 ; Verdier 1976 ; Broughton 1988) |
| R5 | géométrie semi-algébrique | **Hardt** : une application semi-algébrique est semi-algébriquement triviale au-dessus d'une partition finie de la base. **Mostowski–Parusiński** : il existe des stratifications **lipschitziennes**, donc une trivialité métrique. | oui | [Th] (Hardt 1980 ; Mostowski 1985 ; Parusiński 1994) |
| R6 | géométrie symplectique | **Atiyah, Guillemin–Sternberg** : l'image d'une application moment d'un tore sur une variété compacte connexe est un polytope convexe, et **les fibres sont connexes** (Atiyah). **Arnold–Liouville** : une fibre régulière compacte connexe d'un système intégrable est un tore. | oui | [Th] (1982 ; Arnold) |
| R7 | spectral inverse | Les matrices de Jacobi **périodiques** isospectrales forment un **tore** (van Moerbeke 1976). Une matrice de Jacobi finie est déterminée par son spectre **et** ses constantes de normalisation. Non-unicité générale : tores isospectraux non isométriques en dimension 16 (Milnor 1964) ; domaines plans isospectraux (Gordon–Webb–Wolpert 1992, méthode de Sunada). | oui (jacobien) ; non-unicité (géométrie) | [Th] |
| R8 | invariants, quotients géométriques | G réductif sur ℂ agissant sur une variété affine X. Les invariants séparent **exactement les orbites fermées**, et chaque fibre de X → X//G contient **une unique orbite fermée** (Hilbert, Mumford). Il existe des ensembles séparants de taille 2d + 1 par un argument de variété sécante (Dufresne, thèse 2008). | oui | [Th] (Dufresne–Jeffries, arXiv:1309.6012, **vérifiée dans une passe précédente**) |
| R9 | récupération de phase | Réel : x ↦ (\|⟨a_i, x⟩\|) est injective modulo ±1 ⇔ **propriété du complément** (Balan–Casazza–Edidin 2006). m ≥ 2n − 1 vecteurs génériques suffisent. Complexe : 4n − 4 vecteurs génériques suffisent (Conca–Edidin–Hering–Vinzant 2015), mais **ce n'est pas nécessaire** : il existe 11 vecteurs de ℂ⁴ injectifs (Vinzant 2015). En dimension infinie, l'injectivité n'est **jamais** uniformément stable (Cahill–Casazza–Daubechies 2016). | oui | [Th] |
| R10 | problème des moments | **Hausdorff** (support compact) : la mesure est déterminée. **Hamburger** : le critère de Carleman suffit ; la loi log-normale est **indéterminée** (Heyde 1963), et la fibre est convexe et infinie. **Prony** : une mesure à k atomes est déterminée par 2k moments, et la fibre est réduite aux permutations. L'instabilité est exponentielle lorsque les atomes se rapprochent (Moitra 2015 ; Batenkov–Goldman–Yomdin). | oui | [Th] |
| R11 | homométrie et cristallographie | Dans ℤ : A et B ont le même multiensemble de différences ⇔ (à translation près) A(x) = P(x)Q(x) et B(x) = ± x^j P(x)Q(1/x) pour des polynômes de Laurent P et Q (**Rosenblatt–Seymour 1982**). La fibre au-delà de {translation, réflexion} provient de **factorisations**. | oui | [Th] |
| R12 | combinatoire additive | Freiman : \|A+A\| ≤ K\|A\| ⇒ A est contenu dans une progression arithmétique généralisée de dimension d(K) et de taille ≤ f(K)\|A\|. Balog–Szemerédi–Gowers : énergie E(A) ≥ \|A\|³/K ⇒ il existe A′ ⊆ A, avec \|A′\| ≫ \|A\|/K^C, et \|A′ + A′\| ≪ K^C\|A′\|. **PFR dans F₂ⁿ** (Gowers–Green–Manners–Tao 2023, formalisé en Lean). | refo. (lemme F5) | [Th] |
| R13 | dynamique | **Takens** : pour h générique, l'application de retards x ↦ (h(x), h(φx), …, h(φ^{2d}x)) est un plongement d'une variété compacte de dimension d. **Whitney** : 2d. | oui (fibres = singletons) | [Th] |
| R14 | logique et arithmétique | **MRDP (Matiyasevich 1970)** : décider si une fibre F⁻¹(0) d'un polynôme F ∈ ℤ[x₁, …, x_n] a un point entier est **indécidable**. | oui (vide ou non) | [Th] |
| R15 | théorie descriptive | L'isomorphisme des graphes dénombrables est **Borel-complet** (Friedman–Stanley 1989). L'isomorphisme des transformations ergodiques **n'est pas** classifiable par des structures dénombrables (Foreman–Rudolph–Weiss 2011). | oui (fibres d'invariants complets) | [Th] |
| R16 | représentations | **Drozd 1979** : une algèbre de dimension finie est de type modéré ou sauvage. Dans le type sauvage, la classification des fibres (les modules) contient celle des paires de matrices, et il n'y a pas d'espace de modules raisonnable. | oui | [Th] |
| R17 | PR-16 | T\* : pour U non aligné et y déterminée, \|B\| ≥ N_y + 1, où B est l'ensemble des projections non injectives. C'est une loi « profil de fibre d'**un** observateur ⇒ taille de la famille des mauvais », valable pour 𝓕 = projections **linéaires** ; elle est **[R] dès le degré 2**. | oui | [D-cand] (PR #11-12) |

**Réponse au point B.**
- R1–R11 et R13–R17 parlent réellement des fibres.
- R12 (Freiman) et Cauchy–Davenport parlent de la **taille de l'image** ; la lecture en fibres est une reformulation par l'énergie (F5), utile mais non structurelle.
- Les exemples isospectraux (R7) sont des *faits* sur des fibres, mais **il n'existe pas de théorie générale de la structure des fibres isospectrales**.

---

## 3. Lemmes généraux, avec leurs hypothèses indispensables

### F1 (linéaire, rappel) [Th]

R1 et R2. La stabilité **est** σ_min.

### F2 — identifiabilité topologique ⇒ module de continuité [D-cand ; argument standard]

**Hypothèses.**
- (X, d) est **compact** ;
- G est un groupe **compact** agissant continûment par isométries ;
- F : X → (Y, d_Y) est continue, G-invariante, et **injective sur X/G**.

**Conclusion.**
- L'application induite F̄ : X/G → F(X) est un homéomorphisme.
- Il existe ω : [0, ∞) → [0, ∞), avec ω(t) → 0 quand t → 0, telle que d_G(x, x′) ≤ ω(d_Y(Fx, Fx′)), où d_G(x, x′) := min_g d(x, gx′).

**Preuve.**
- d_G est une métrique sur X/G : le minimum est atteint par compacité de G, et la symétrie ainsi que l'inégalité triangulaire découlent de l'invariance par isométries.
- X/G est compact, et F̄ est continue et bijective vers un espace séparé : c'est donc un homéomorphisme.
- L'inverse F̄⁻¹ est continu sur le compact F(X), donc uniformément continu ; on prend pour ω son module de continuité. ∎

**Hypothèses indispensables.**
- Compacité : CE1.
- Orbites fermées / quotient séparé : CE7.
- **Aucune vitesse n'est garantie** : CE2.

### F3 — semi-algébrique ⇒ stabilité höldérienne [D-cand, à partir de Łojasiewicz Th]

**Hypothèses.**
- X ⊂ ℝⁿ est **compact semi-algébrique** ;
- G ⊂ O(n) est un groupe compact **semi-algébrique**, par exemple fini, ou O(k), ou U(1) vu comme sous-groupe réel, et préserve X ;
- F : X → ℝ^m est continue, **semi-algébrique**, G-invariante et injective sur X/G.

**Conclusion.** Il existe C > 0 et N ∈ ℕ tels que d_G(x, x′) ≤ C ‖F(x) − F(x′)‖^{1/N}.

**Preuve.**
- On pose φ(x, x′) = d_G(x, x′). Elle est semi-algébrique par Tarski–Seidenberg (un minimum sur un compact semi-algébrique) et continue.
- On pose ψ(x, x′) = ‖F(x) − F(x′)‖, continue et semi-algébrique sur le compact X × X.
- L'injectivité modulo G donne ψ⁻¹(0) ⊆ φ⁻¹(0).
- L'inégalité de Łojasiewicz semi-algébrique (Bochnak–Coste–Roy, *Real Algebraic Geometry*, th. 2.6.6) donne alors C et N avec φ^N ≤ Cψ. ∎

**Portée.** En dimension finie et sur un ensemble borné, **toute** récupération de phase injective (polynomiale) est automatiquement höldérienne.

**Hypothèses indispensables.**
- Modération : semi-algébrique, ou plus généralement o-minimale **polynomialement bornée** ; voir CE2.
- Compacité : CE1.
- L'exposant **ne peut pas** être amélioré à 1 en général : CE3.

### F4 — immersion modulo une action libre ⇒ bi-lipschitzien [D-cand ; argument standard]

**Hypothèses.**
- X est une variété riemannienne compacte ;
- G est un groupe de Lie compact agissant **librement** par isométries ;
- F : X → ℝ^m est C¹ et G-invariante, injective sur X/G ;
- dF_x est **injective sur l'espace normal** N_x = (T_x(G·x))^⊥ en tout x.

**Conclusion.** Il existe c > 0 tel que ‖F(x) − F(x′)‖ ≥ c · d_G(x, x′). De plus, c ≤ min_x σ_min(dF_x\|_{N_x}).

**Preuve.**
- X/G est une variété compacte, et la métrique quotient est celle d'une submersion riemannienne. F̄ est une immersion injective C¹.
- Supposons des suites ([x_k], [x′_k]) dont le rapport ‖F̄x_k − F̄x′_k‖ / d([x_k], [x′_k]) tend vers 0. Par compacité, on extrait des limites [a] et [b].
- **Si [a] ≠ [b] :** ‖F̄a − F̄b‖ = 0, ce qui contredit l'injectivité.
- **Si [a] = [b] :** dans une carte, F̄(u) − F̄(v) = dF̄_a(u − v) + o(\|u − v\|) uniformément près de a (C¹). Donc ‖F̄u − F̄v‖ ≥ (σ_min(dF̄_a)/2) \|u − v\| près de a, contradiction. ∎

**Hypothèses indispensables.**
- **Liberté :** CE6. Aux points fixes, la condition différentielle échoue *pour certaines représentations*.
- **Compacité, ou dimension finie :** CE4.
- **Injectivité globale, et pas seulement l'immersion :** CE5.

### F5 — énergie des fibres, ou pont exact Freiman ↔ spectre [Th, élémentaire]

**Cadre.** G est un groupe abélien fini, A, B ⊆ G, et σ : A × B → G, (a, b) ↦ a + b. On note r(s) = |σ⁻¹(s)| et E(A, B) = Σ_s r(s)².

**Énoncé.**
- (i) |A+B| · E(A, B) ≥ |A|²|B|², avec égalité ⇔ r est constante sur A + B. *(Cauchy–Schwarz sur les fibres.)*
- (ii) E(A, B) = |G|⁻¹ Σ_ξ |1̂_A(ξ)|² |1̂_B(ξ)|². *(Plancherel appliqué à 1_A ∗ 1_B.)*

**Lecture.**
- « Fibres grandes en moyenne » ⇔ « énergie grande » ⇔ « grands coefficients de Fourier » ⇒ structure (BSG puis Freiman).
- Les cosets de sous-groupes rendent r constante (r ≡ |H|).
- **C'est le seul pont *exact* fibres ↔ Freiman ↔ spectre que je puisse défendre.** Il est élémentaire.

### F6 — loi de profil pour une famille de projections [D-cand, PR #11-12]

T\* (R17), qui est faux pour 𝓕 de degré 2 (contre-exemple quadratique, p = 7). **La loi dépend de la classe 𝓕**, ce qui illustre le §1.

---

## 4. Contre-exemples aux affirmations naïves

| # | affirmation naïve | contre-exemple | statut |
|---|---|---|---|
| CE1 | « injective et continue ⇒ inverse continu » | t ↦ e^{it} sur [0, 2π) : bijective continue vers S¹, mais l'inverse est discontinu en 1 | [Th] |
| CE2 | « fibres singletons ⇒ stabilité à vitesse contrôlée » | F(x) = sgn(x) e^{−1/x²} sur [−1, 1] : injective, C^∞, mais l'inverse n'est **höldérien d'aucun exposant** en 0. Elle n'est pas semi-algébrique, ce qui montre la nécessité de la modération dans F3. | [Th] |
| CE3 | « injective et algébrique ⇒ lipschitzienne » | F(x) = x³ : injective et polynomiale, mais l'inverse n'est que ⅓-höldérien en 0 | [Th] |
| CE4 | « injective ⇒ stable » en dimension infinie | Un opérateur compact injectif sur un Hilbert de dimension infinie a un inverse non borné, car σ_n → 0 (problèmes mal posés au sens d'Hadamard). Récupération de phase injective jamais uniformément stable (Cahill–Casazza–Daubechies 2016). | [Th] |
| CE5 | « fibre générique ponctuelle ⇒ tout point déterminé » | L'éclatement (x, y) ↦ (x, xy) a des fibres génériques ponctuelles, mais la fibre de (0, 0) est une droite entière. Chevalley (R3) ne donne que la semi-continuité. | [Th] |
| CE6 | « mêmes fibres ⇒ même stabilité » | F₁(x) = (\|⟨a_i, x⟩\|)_i et F₂(x) = (⟨a_i, x⟩²)_i ont **les mêmes fibres** modulo ±1. Si F₁ est injective, elle est bi-lipschitzienne en dimension finie (Balan ; Bandeira–Cahill–Mixon–Nelson 2014), alors que ‖F₂(x) − F₂(0)‖ = O(\|x\|²) : seulement ½-höldérienne en 0, qui est un point fixe de ±1. **La stabilité n'est pas un invariant des fibres.** | [Th] ; observation [D-cand] |
| CE7 | « les invariants séparent les orbites » | ℂ^\* agit sur ℂ² par t·(x, y) = (tx, t⁻¹y). L'invariant xy a pour fibre {xy = 0}, qui contient **trois** orbites (les deux axes privés de 0, et l'origine) ; seule l'origine est fermée. Le flot irrationnel sur le tore donne un quotient non séparé. | [Th] (Mumford) |
| CE8 | « pas de point critique ⇒ fibres de même type » | Broughton : f(x, y) = x(xy − 1) n'a **aucun** point critique, mais la fibre f = 0 diffère des fibres voisines (bifurcation à l'infini) | [Th] (1988) |
| CE9 | « le décompte de dimension est nécessaire » | 4n − 4 n'est pas nécessaire : il existe 11 vecteurs de ℂ⁴ injectifs (Vinzant 2015) | [Th] |
| CE10 | « fibre convexe ⇒ petite » | Moments log-normaux : fibre convexe **de dimension infinie** (Heyde 1963) | [Th] |
| CE11 | « on peut toujours décrire la fibre d'un invariant complet » | Transformations ergodiques : aucun invariant complet par structures dénombrables (Foreman–Rudolph–Weiss). Points entiers : le vide d'une fibre est indécidable (MRDP). | [Th] |
| CE12 | « fibre au-delà des symétries ⇒ symétrie cachée » | §5 : dans Z/p, les fibres non triviales de A ↦ Δ(A) **ne sont pas** expliquées par les multiplicateurs | [Calc] |

---

## 5. Calcul : homométrie dans Z/p, ou récupération de phase discrète [Calc]

**Application étudiée :** Δ : A ↦ multiensemble {a − a′ : a ≠ a′}, ce qui équivaut à A ↦ |1̂_A|². Le groupe évident est G = translations ⋊ {±1}.

**Méthode :** on énumère toutes les parties A ∋ 0 de Z/p de taille k ≤ 7, et l'on compte les fibres qui contiennent **plusieurs G-orbites**. Le script `homometrie.py` est joint à la demande.

| p | k = 4 | k = 5 | k = 6 | k = 7 |
|---|---|---|---|---|
| 13 | 1 (sur 34 fibres) | 0 | 2 / 74 | 2 / 74 |
| 17 | 0 | 0 | 16 / 376 | 24 / 576 |
| 19 | 0 | 0 | 21 / 735 | 57 / 1 311 |
| 23 | 0 | 0 | 33 / 2 244 | 110 / 5 302 |

**Les fibres non triviales contiennent toujours exactement 2 orbites.**

**Ce qui les explique.**
- p = 13, k = 4 : {0, 1, 3, 9} et {0, 1, 4, 6} sont deux **ensembles à différences parfaits** (Singer). Leur Δ est constant, donc stable par tout multiplicateur. Ici, la fibre **s'explique** par un multiplicateur u avec uΔ = Δ.
- **Toutes les autres** fibres non triviales (k = 6 et 7) **ne s'expliquent pas** par un multiplicateur u ∈ (Z/p)^\* (`homometrie_multiplicateurs.py`).
- Elles ne s'expliquent pas non plus par la factorisation **ensembliste** A = U ⊕ V, B = U ⊕ (−V) (`homometrie_RS.py`). C'est inévitable pour |U| = 2, puisque −U est alors un translaté de U.
- La taille seuil 6 coïncide avec celle de l'exemple classique de paire homométrique dans ℤ ({0, 1, 4, 10, 12, 17} et {0, 1, 8, 11, 13, 17}). Je n'ai pas vérifié que c'est la taille minimale dans ℤ.

**Explication attendue,** non vérifiée : une factorisation **polynomiale** à la Rosenblatt–Seymour dans ℤ, ou la liberté de phase de Fourier propre à Z/p.

**Conséquence adversariale :** « fibre plus grande que l'orbite ⇒ symétrie cachée » est **faux** (CE12). L'excès de fibre peut venir d'une **factorisation**, ce qui est une structure algébrique et non un groupe.

---

## 6. Liens demandés (point E)

| lien | verdict |
|---|---|
| Théorème du rang et noyau | **Réel et complet** dans le cas linéaire (R1). Toute la théorie linéaire des fibres *est* le noyau. |
| Valeurs singulières et stabilité | **Réel.** σ_min en linéaire (R2). Le min de σ_min(dF\|_N) sur le lieu régulier, plus une marge d'injectivité globale (F4). **Ce n'est pas un invariant des fibres** (CE6). |
| Quotient par symétries et jauges | **Réel, mais exige** : G compact ou réductif, orbites fermées et action libre pour la stabilité lipschitzienne (F2, F4, CE7). Aux points à stabilisateur non trivial, la stabilité **dépend de la représentation** (CE6). |
| Structure additive | **Pont exact mais modeste** (F5) : fibres de l'addition ↔ énergie ↔ Fourier. Freiman lui-même ne décrit pas les fibres. |
| Géométrie spectrale inverse | **Réel pour les cas intégrables** : les tores de van Moerbeke et d'Arnold–Liouville, et la connexité d'Atiyah. **Sauvage en général** : pas de théorie des fibres isospectrales (R7). |
| Applications algébriques et stratification | **Le cadre le plus solide** : Chevalley, Hardt, Thom–Verdier, Mostowski–Parusiński (R3–R5). Ce sont *exactement* les outils d'une « géométrie des fibres » rigoureuse, **à condition** de rester dans un monde modéré. |

---

## 7. Deux formalisations, avec leurs critères de réfutation

### Minimale : le problème d'observation 𝒪 = (X, G, 𝓕, c) du §1

**Invariants.**
- le seuil m\*(𝒪) ;
- le profil de stabilité ω_F et son exposant α_F := sup{α : d_G ≤ C\|ΔF\|^α} ;
- la partition de Y par type de fibre.

**Théorèmes internes.**
- F2, F3 et F4 ;
- le **principe sécant** [Th] : pour 𝓕 = projections linéaires génériques d'une variété (ou du quotient) de dimension d, m\* ≤ 2d + 1 (Whitney, Takens, Dufresne) ;
- les classes **restreintes** peuvent faire mieux : 4n − 4 en récupération de phase complexe, et même moins (CE9).

**Critères de réfutation.**
- **Vocabulaire seul :** si la formalisation ne **prédit** aucun seuil, ni aucun exposant, dans un domaine **non encore calculé**, elle n'est que du vocabulaire. Test proposé : X1.
- **Lois non transférables :** si les lois de profil de type T\* ne se transfèrent à aucune autre classe 𝓕, c'est-à-dire aucune analogue pour la tomographie discrète ou les codes, le langage commun est cosmétique. Test proposé : X3.

### Ambitieuse : la géométrie lipschitzienne stratifiée de l'observation

**Objet.** Pour 𝒪 modéré (semi-algébrique, ou o-minimal polynomialement borné), on considère F̄ : X/G → Y **à équivalence bi-lipschitzienne près** de la source et du but.

On lui associe une stratification de Whitney et lipschitzienne (Mostowski–Parusiński) de Y, qui enregistre sur chaque strate :
- le type de fibre ;
- le type d'orbite ;
- l'**exposant local de stabilité α(y)**.

**Énoncés.**
- **(A1) [Conj, esquisse].** α ne prend qu'un **nombre fini de valeurs rationnelles**. Esquisse : Łojasiewicz, puis la définissabilité de l'exposant comme fonction du paramètre, et la finitude o-minimale.
- **(A2) [D-cand local, d'après F4].** α(y) < 1 ⇒ y appartient à l'adhérence de :
  - l'ensemble des valeurs critiques de F̄ ;
  - l'ensemble des valeurs critiques asymptotiques ;
  - l'image du lieu où le type d'orbite change ;
  - le lieu de collision des fibres.
- **(A3) [Conj, le cœur].** En un point singulier isolé d'une fibre, la stabilité est gouvernée par la **multiplicité locale** du germe : α ≥ 1/ℒ, où ℒ est l'exposant de Łojasiewicz du germe, lui-même borné par la multiplicité. (Pour les germes finis ℂⁿ → ℂⁿ, ℒ ≤ multiplicité est un résultat de type Płoski, **à vérifier**.)

  Ce serait la version rigoureuse de « **multiplicité d'une observation → coût de distinction** ». Prédiction testable sur Prony : lorsque k atomes entrent en collision, la multiplicité du germe des moments devrait prédire l'exposant d'instabilité, à comparer avec Batenkov–Goldman–Yomdin.

**Critères de réfutation.**
- **(A3)** : un germe semi-algébrique de multiplicité m dont la stabilité locale est **pire** que celle prédite par 1/ℒ, ou la non-correspondance avec Prony.
- **(A1)** : une famille semi-algébrique d'observations dont l'exposant de stabilité varie **continûment**. Ce serait une contradiction directe.
- **Portée globale :** le cadre **exclut** par construction MRDP, Foreman–Rudolph–Weiss et le type sauvage. S'il prétendait les couvrir, il serait faux. **La modération est l'hypothèse minimale et non négociable.**

---

## 8. Trois expériences discriminantes recommandées

| # | expérience | ce qu'elle tranche |
|---|---|---|
| **X1** | **Prony, collision et multiplicité.** Calculer numériquement l'exposant local α pour l'application des moments (x_j, a_j) ↦ (Σ a_j x_j^m)_{m < 2k} au voisinage d'une collision de 2, 3 et 4 atomes, modulo S_k. Comparer avec la multiplicité du germe et avec les exposants publiés. | (A3), et la prédictivité de la formalisation minimale |
| **X2** | **Homométrie dans Z/p.** Décider si **toutes** les fibres non triviales observées (k = 6, 7) proviennent de paires homométriques de ℤ réduites mod p, ou de factorisations polynomiales, ou si certaines sont **propres à Z/p** (liberté de phase). | si « excès de fibre = factorisation » est un principe ou une coïncidence |
| **X3** | **Tomographie discrète dans F_p².** Pour U ⊂ F_p² et un ensemble S de directions, étudier les fibres de U ↦ (\|U ∩ ℓ\|)_{ℓ de direction dans S} (« rayons X »). Le noyau linéaire, formé des fonctions dont la transformée de Fourier s'annule sur \|S\| droites, a la dimension p² − (\|S\|(p − 1) + 1). Mesurer le nombre et la taille des fibres 0/1 en fonction de \|S\|, puis comparer avec T\*, Rédei et Kiss–Somlai (directions équidistribuées). | si une **loi de profil** à la T\* existe pour une autre classe 𝓕, c'est-à-dire si le langage commun est un mécanisme ou une coïncidence |

---

## 9. Position

- La **géométrie des fibres seule** n'est pas le bon langage commun. Elle voit l'identifiabilité, mais **pas la stabilité** (CE6), ni le **coût**, puisque toute la richesse dépend de 𝓕.
- Le bon objet est la **géométrie lipschitzienne stratifiée d'une observation contrainte**. Elle existe déjà comme théorie mathématique (Mostowski–Parusiński, Łojasiewicz, Hardt), avec trois résultats de liaison démontrables (F2–F4).
- **Le seul énoncé véritablement nouveau à tenter est (A3)** : la multiplicité locale de la fibre gouverne l'exposant de stabilité. Il est réfutable par X1.
- Les obstructions (MRDP, Borel-complétude, type sauvage, quotients non séparés) délimitent la **frontière de modération**, au-delà de laquelle aucune géométrie des fibres n'est possible. Ce sont des **résultats**, pas des lacunes.

*Fichiers de calcul (non commités) : `homometrie.py`, `homometrie_multiplicateurs.py`, `homometrie_RS.py` et leurs sorties, transmis à Olivier.*


---
_Generated by [Claude Code](https://claude.ai/code)_
