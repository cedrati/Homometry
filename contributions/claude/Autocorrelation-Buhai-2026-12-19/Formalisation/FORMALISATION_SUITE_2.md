# Formalisation, suite 2 : correction du Théorème 2(c), translations, exemple non surjectif, Théorème 3 précisé, éclatements, connexions

*Date : 19/12/2026. Ce document répond à la synthèse d'audit de ChatGPT sur la PR #27. Ajout seul : `FORMALISATION_DEFORMATION_FACTORIELLE.md` reste inchangé et est corrigé ici par erratum.*

**Statuts** : [D] démontré ici ; [D-cand] preuve écrite, à relire ; [Calc] calcul exact (pas une preuve) ; [Conj] conjecture ; [Lit] littérature ; [Adapt] adaptation nouvelle.

---

## 1. Erratum et correction du Théorème 2(c) (priorité 1)

**Le défaut, relevé par ChatGPT.** La preuve passait par Im Θ ⊂ ⋃_σ ker M_σ ∪ Θ(ℋ), puis par un argument de réunion finie. Or rien ne garantissait que Θ(ℋ) soit une réunion de sous-espaces **propres de Im Θ**. L'argument était insuffisant.

**Preuve corrigée, dans l'espace des paramètres [D].**

1. **Univers des appariements.** C'est l'ensemble Σ de **tous** les appariements signés étiquetés. Ce sont les bijections entre les 21 paires {i, j} de A et les 21 paires {k, l} de B, munies de signes ε ∈ {±1}, soit 21!·2²¹ éléments. Σ est fini et exhaustif ; on n'impose aucune chambre d'ordre.
2. **Couverture.** Pour (φ, ψ) ∈ E ∖ ℋ, la paire étiquetée Θ(φ, ψ) est homométrique (Théorème 1). Elle réalise donc au moins un σ ∈ Σ. Ainsi E = ⋃_{σ∈Σ} Θ⁻¹(ker M_σ) ∪ ℋ.
3. **Les morceaux sont des sous-espaces.** Chaque Θ⁻¹(ker M_σ) est un sous-espace de E. ℋ est une réunion finie de sous-espaces **propres** de E, puisque le point initial n'y est pas.
4. **Réunion finie.** Sur Q, un espace vectoriel n'est pas réunion finie de sous-espaces propres. Il existe donc σ₀ avec Θ⁻¹(ker M_{σ₀}) = E, c'est-à-dire Im Θ ⊂ ker M_{σ₀}.
5. **σ₀ est réalisé par (A, B).** Le point initial (s, t) est dans E. Donc (A, B) = Θ(s, t) vérifie M_{σ₀}·(A, B) = 0.
6. **Lien avec l'énumération.** Avec les étiquettes croissantes, toutes les différences sont positives. Le signe de chaque appariement réalisé est donc forcé : ε = +1. L'énumération de `noyau_theta.py` (bijections entre classes de même valeur) parcourt **exactement** les σ ∈ Σ réalisés par (A, B). Le d_app calculé est bien le maximum sur tous les appariements réalisés. ∎

## 2. Les translations, sans convention de réflexion (priorité 2)

**Formulation intrinsèque.**

- Notons B_F := le partenaire **produit** par F, c'est-à-dire les exposants de F^#·G. C'est l'un des deux représentants de la classe de B à réflexion près.
- Les fonctions sur A ⊔ B_F forment Q^A ⊕ Q^{B_F}. On note τ_A = 1_A ⊕ 0 et τ_B = 0 ⊕ 1_{B_F}.

Il y a trois phénomènes distincts :

| Phénomène | Description intrinsèque | Statut |
|---|---|---|
| Glissement relatif des facteurs | (φ, ψ) ↦ (φ + λ, ψ − λ), dans ker Θ | [D] |
| Translation commune de la configuration A ⊔ B_F | τ_A + τ_B ∈ Im Θ | [D] |
| Translation de B_F par rapport à A | τ_A − τ_B ∉ Im Θ | [Calc] 39/39 ; mécanisme expliqué au §4.3 |

**Traduction dans les coordonnées alignées sur un B de référence.** Si B_F est le réfléchi du B de référence (B_ref = c − B_F) et qu'on étiquette B_ref par ordre croissant, alors τ_B devient −1_{B_ref}.

| Partenaire produit | Translation commune, dans les coordonnées de A et B_ref | Translation relative |
|---|---|---|
| B_F = B_ref (à translation près) | 1_A + 1_B | 1_A − 1_B |
| B_F = réfléchi de B_ref | **1_A − 1_B** | **1_A + 1_B** |

C'est exactement l'alternance « 1A+1B∈Im / 1A−1B∈Im » des sorties de `noyau_theta.py`, qui suit la colonne `B_reflechi`. Dans la formulation intrinsèque, il n'y a **aucune** ambiguïté.

## 3. Un exemple explicite d'injection strictement non surjective (priorité 3) [Calc exact]

Le script `exemple_non_surjectif.py` traite F₁(2, 29), où P_A = T(x²)·S′·Φ₇. On choisit **F = T(x²)·Φ₇**, c'est-à-dire qu'on place Φ₇ du côté de T.

| Objet | Dimension |
|---|---|
| E(F, G) | 3 |
| ker Θ | 1 (glissement relatif) |
| Im Θ | 2 |
| Im Θ + ⟨τ_A, τ_B⟩ | 3, d'où d_fact = 1 |
| Noyau d'appariement maximal K = ⟨1_A, 1_B, U, C⟩ (famille F₁, U = ∂/∂u et C = ∂/∂c des positions) | 4, d'où d_app = 2 |
| **Quotient K / (Im Θ + translations)** | **1** |

Calcul des coordonnées. Dans la base (1_A, 1_B, U, C), Im Θ est engendré par (1, 1, 0, 0) et (39, 39, −2, −29). On en déduit :

- **Im Θ + translations = ⟨1_A, 1_B, 2U + 29C⟩** : c'est la **dilatation seule**, puisque 2U + 29C = u·U + c·C ;
- ni U ni C n'appartient à cet espace ;
- **la direction perdue est la variation du rapport t = c/u**, représentée par U ou C modulo la dilatation.

Avec F = T(x²) seul (Φ₇ du côté de S′), on obtient au contraire Im Θ + translations = K tout entier.

## 4. Le Théorème 3 précisé (priorité 5)

### 4.1 Énoncé

**Données.**

- σ ∈ Σ est réalisé par (A, B). On note V = ker_Q M_σ, de dimension r.
- Les formes de coordonnées sont ℓ_i = (i-ème coordonnée)|_V ∈ V*. On note Λ ⊂ V* le **réseau** qu'elles engendrent ; il est libre de rang fini.
- Polynômes universels : P_U = Σ_i X^{ℓ_i} et P_V = Σ_j X^{m_j} dans l'anneau de Laurent Z[Λ], qui est factoriel.

**(H0) [D].** On a P_U P_U^∨ = P_V P_V^∨ dans Z[Λ].

- En effet, les lignes de M_σ s'annulent sur V. Elles donnent donc des identités entre formes linéaires ℓ_j − ℓ_i = ε(m_l − m_k), c'est-à-dire une bijection des différences ordonnées.
- Les ℓ_i sont distincts, car un point générique de V a des points distincts.

**Factorisation universelle [D].** On pose G_U = pgcd(P_U, P_V), puis F_U = P_U/G_U et F′ = P_V/G_U.

- De F_U F_U^∨ = F′ F′^∨ et pgcd(F_U, F′) = 1, on tire F_U | F′^∨, puis, par symétrie, F′ = μ·F_U^∨ avec μ un ±monôme.
- C'est l'argument de Rosenblatt–Seymour, transposé à un anneau de Laurent factoriel.

**Spécialisation.** Soit v ∈ V le point de (A, B), et π_v : Λ → Z, ℓ ↦ ℓ(v). On pose F_v = π_v(F_U) et G_v = π_v(G_U). On a P_A = F_v·G_v et P_B = π_v(μ)·F_v^∨·G_v.

**Hypothèse (H) : généricité pour les produits.**

- (H1) π_v est injective sur supp F_U et sur supp G_U.
- (H2) π_v ne fusionne aucun couple de groupes distincts de F_U·G_U, ni de F_U^∨·G_U.

**Théorème 3′ [D-cand ; preuve complète ci-dessous, à relire].** Sous (H), on a Im Θ_{F_v, G_v} + ⟨τ_A, τ_B⟩ = V. En particulier d_fact(F_v, G_v) = r − 2. Si σ est de dimension maximale, d_fact(F_v, G_v) = d_app.

### 4.2 Preuve

1. **Construction d'un point de E.** Pour w ∈ V, on pose φ_s = s(w) pour s ∈ supp F_U et ψ_t = t(w) pour t ∈ supp G_U. Grâce à (H1), on identifie ces supports à ceux de F_v et G_v.
2. **Les groupes de l'instance sont respectés.** Par (H2), les groupes de l'instance sont exactement les groupes universels. Dans un tel groupe, s + t est le **même** élément de Λ, donc φ_s + ψ_t = (s + t)(w) est constant.
3. **Côté réfléchi.** Les exposants universels du partenaire sont μ − s + t. La réflexion étiquetée de E utilise φ_{s_min} + φ_{s_max} − φ_s. Les deux diffèrent de la **constante** δ(w) = μ(w) − s_min(w) − s_max(w), qui ne dépend pas de s. Les groupes réfléchis sont donc respectés eux aussi. On a bien (φ, ψ) ∈ E.
4. **Image.** Θ(φ, ψ) est la paire (ℓ_i(w), m_j(w) − δ(w)). D'où Θ(φ, ψ) + δ(w)·τ_B = w.
5. **Conclusion.** w parcourt V, donc V ⊂ Im Θ + ⟨τ_B⟩. L'inclusion inverse est le Théorème 2(c), puisque les translations sont dans V. ∎

### 4.3 Conséquences

- **[D] Le mécanisme de la translation relative perdue est expliqué.** La réflexion étiquetée accroche B_F aux termes extrêmes de F. La translation relative de B n'est donc récupérée qu'à travers la constante δ(w). C'est pourquoi τ_A − τ_B n'est jamais dans Im Θ, alors qu'il est dans V. Le constat « [Calc] 39/39 » est ainsi expliqué sous (H). Il reste [Calc] hors de (H).
- **[D] C2′ aux points génériques.** Les points de V qui violent (H) forment une réunion finie d'hyperplans propres de V : les fusions sont des égalités entre formes linéaires distinctes. Donc, **pour tout point de V hors de ces hyperplans**, D_fact = d_app. Il y a une condition : D_fact doit autoriser le choix F = F_v, **même réductible**. Le D_fact actuel ne parcourt que F = f·R, avec un seul facteur irréductible non réciproque f. Les deux coïncident tant que F_v n'a qu'un seul facteur non réciproque.
- **Ce qui reste ouvert.**
  - Les points de V qui violent (H). Les 22 rapports spéciaux de F₁ ne la violent pas, puisque les coïncidences de **distances** n'y sont pas des fusions de **groupes de produits** [Calc].
  - Les cas où F_v éclate en plusieurs facteurs non réciproques (§5).
  - **Dénominateurs.** Λ est le réseau engendré par les ℓ_i, si bien que π_v est à valeurs entières pour v entier. Les points rationnels de V se ramènent aux entiers par dilatation. Cela ne pose pas de difficulté.
  - **Relèvements dégénérés** (§6).

## 5. Recherche d'éclatements de facteurs universels (priorité 4) [Calc]

Pour F₁, la factorisation universelle est P(y, z) = T(y)·S(y, z).

### 5.1 Balayage

Le script `eclatement_F1.py` factorise **séparément** T(x^u) et S(x^u, x^c) avec PARI, puis compte les facteurs non réciproques.

| Balayage | Instances (à 7 points, non triviales, une par orbite σ₁) | Répartition (non réc. dans T, non réc. dans S) | Éclatements |
|---|---|---|---|
| u ≤ 12, \|c\| ≤ 150 | 1 160 | (1, 1) partout | **0** |
| u ≤ 40, \|c\| ≤ 400 | 10 248 | (1, 1) partout | **0** |

- **Aucun éclatement.** Pour ces 10 248 membres de F₁, H_A a donc exactement m = 2 paires, et la fibre a exactement 2 classes. Cela confirme C1 sur cette plage [Calc].
- **Un seul facteur réciproque apparaît, Φ₇**, dans 1 284 instances sur 10 248 (≈ 6/49).

### 5.2 Explication exacte de Φ₇ [D]

On a l'identité **S(y, y⁴) = (1 + y + y² + y³) + y⁴(1 + y + y²) = 1 + y + … + y⁶ = Φ₇(y)·1**.

Par conséquent, Φ₇ divise S(x^u, x^c) **si et seulement si c ≡ 4u (mod 7)** et u ≢ 0 (mod 7).

- Le contrôle numérique sur Z/7 donne exactement les couples (u mod 7, c mod 7) ∈ {(1,4), (2,1), (3,5), (4,2), (5,6), (6,3)}.
- Les quatre cas « anomalie Φ₇ » vérifient tous c ≡ 4u (mod 7) : 29 ≡ 8, 40 ≡ 12, −10 ≡ 4 et 11 ≡ 4 (mod 7).
- La densité attendue est 6/49 ≈ 0,122 ; on observe 0,125.

**L'anomalie n'est donc pas accidentelle.** C'est une **trace cyclotomique** de la factorisation universelle : le cofacteur S rencontre (y⁷ − 1)/(y − 1) sur la sous-famille linéaire z ≡ y⁴ (mod y⁷ − 1). Cela confirme la lecture du §5 de la formalisation : Φ₇ « appartient » à S.

### 5.3 T(x^u) est irréductible pour tout u ≥ 1 [D, modulo un fait de la littérature]

- Soit θ une racine de T = y³ − y² + 1. Alors η = −θ vérifie η³ + η² − 1 = 0.
- Or la racine réelle η de X³ + X² − 1 est l'inverse de l'unité fondamentale affichée par la LMFDB pour le corps K de discriminant −23 : si θ = −η est racine de T, alors ε = θ² − θ = η⁻¹ [BIB-0009]. Ainsi θ = −ε⁻¹ engendre le groupe des unités modulo torsion. La source de référence retenue pour cette identification est la fiche LMFDB BIB-0009.
- Donc θ = −ε⁻¹ n'est une puissance p-ième dans K pour aucun premier p : son exposant −1 dans le groupe des unités modulo torsion n'est divisible par aucun p. Si 4 | u et θ = −4κ⁴, la prise de norme donnerait −1 = −64·N(κ)⁴, donc N(κ)⁴ = 1/64, impossible dans Q car la valuation 2 de 1/64 vaut −6, non divisible par 4.
- Par le **critère de Capelli**, T(x^u) est irréductible pour tout u.
- C'est cohérent avec le contrôle de Capelli fait pour u = 3 dans la PR #27.

**Conséquence.** Pour F₁, un éclatement ne peut venir **que** de S(x^u, x^c). Sa partie non cyclotomique relève des théorèmes de type Schinzel et Bombieri–Zannier (réductibilité seulement sur des sous-familles linéaires d'exposants). La seule sous-famille cyclotomique rencontrée est c ≡ 4u (mod 7). Une **preuve** de « S(x^u, x^c)/Φ₇^ε irréductible » demanderait une forme effective de ces théorèmes ; elle n'est pas faite [Conj].

## 6. Relèvements multivariés : limites (point 5C)

- **Point générique de E vers relèvement compatible [D].** On prend une base entière de E ∩ Z^{n}, ce qui règle les dénominateurs. On l'utilise comme coordonnées d'exposants dans Z[Z^{dim E}], puis on quotiente par les deux directions unités. On obtient un relèvement dont π_v est généricité (H) **par construction** : on est au point initial, qui est hors de ℋ.
- **Les sporadiques.** On s'en tient strictement à ceci : **aucun relèvement compatible de rang 2 pour aucun des choix f·R testés** [Calc exact]. Les choix F réductibles avec plusieurs facteurs non réciproques n'existent pas pour eux (m = 2). Les relèvements **dégénérés**, c'est-à-dire non génériques pour les produits, restent ouverts. Je n'étends **pas** l'énoncé à tous les relèvements possibles.

## 7. Connexions avec le dossier satellite (PR #28) : correspondances précises, sans fusion

| Objet extérieur | Correspondance | Différence | Expérience proposée |
|---|---|---|---|
| **Récupération de phase 2D** (Bruck–Sodin 1979, Hayes 1982) : en dimension ≥ 2, l'unicité est générique parce que les polynômes multivariés sont génériquement irréductibles ; les ambiguïtés non triviales sont le retournement de facteurs | La paire universelle de F₁ est **exactement une ambiguïté non triviale de récupération de phase 2D** pour une image binaire à 7 pixels, P(y, z) = T(y)·S(y, z), avec le retournement de T | La littérature de phase traite des signaux complexes ou réels génériques ; nous sommes sur un support 0/1 | Classer les ambiguïtés 2D **binaires** à 7 pixels revient à la question B de la PR #23. Cela relie notre verrou à un problème classique de phase |
| **Covariogramme discret** (Gardner–Gronchi–Zong 2005 ; Averkov–Langfeld) | Deux parties finies de Z^d sont homométriques au sens du covariogramme exactement quand leurs polynômes ont la même autocorrélation. La paire universelle de F₁ est une paire homométrique **non triviale de Z²** à 7 points | Leurs exemples connus sont de type somme directe S ⊕ T contre S ⊕ (−T). F₁ universel n'est **pas** de cette forme, car son facteur T a un coefficient −1 | Vérifier dans la littérature du covariogramme si une paire de Z² à 7 points de ce type est connue, ce qui serait une question d'antériorité. Tester notre invariant d_fact sur leurs exemples |
| **Fibres de reconstruction** (cadre F : X → Y de ChatGPT) | E(F, G) est un espace de **déformations factorielles**, et ker M_σ un **espace tangent combinatoire** de la fibre. Θ est une injection entre les deux, de défaut contrôlé par les placements de facteurs réciproques | Il n'y a pas, à ma connaissance, d'analogue établi de « l'injection Θ » en récupération de phase | Chercher, en phase 2D, un analogue du phénomène Φ₇ : un facteur réciproque, d'origine cyclotomique, qui « gèle » des directions de déformation |

Ces correspondances sont des **pistes** [Adapt]. Aucune n'est utilisée comme preuve.

## 8. Ce qui est compté (point 3 de l'audit)

- « **34/34** » compte des **instances** (k = 7), pour lesquelles max_F d_fact = d_app. Elles correspondent à 152 lignes de choix factoriels, car chaque choix ± apparaît deux fois.
- « **5/5** » compte des **instances** (k = 6), correspondant à 44 lignes.
- Les égalités au niveau des **choix** individuels ne sont pas revendiquées : beaucoup de choix donnent d_fact < d_app (§3).

## 9. Tableau des statuts mis à jour

| Énoncé | Statut |
|---|---|
| Théorème 2(c), preuve par préimages | [D] (corrigé) |
| Théorème 3′ (surjectivité sous (H)) | [D-cand], preuve complète, à relire |
| τ_A − τ_B ∉ Im Θ sous (H) | [D-cand], conséquence du Théorème 3′ ; [Calc] hors de (H) |
| C2′ aux points de V génériques pour les produits, avec F = F_v autorisé réductible | [D-cand], conséquence du Théorème 3′ |
| Exemple non surjectif explicite (F₁(2,29), F = T(x²)·Φ₇) : direction perdue = variation de c/u | [Calc exact] |
| Φ₇ \| S(x^u, x^c) ⇔ c ≡ 4u (mod 7) | [D] |
| T(x^u) irréductible pour tout u | [D] + [Lit] (unité fondamentale du corps de discriminant −23) |
| Aucun éclatement pour u ≤ 40, \|c\| ≤ 400 | [Calc] |
| C1, C2′ en général, C3, C5 | [Conj] |
| Relèvements dégénérés des sporadiques | ouvert |


### Erratum bibliographique — unité du corps de discriminant −23

La référence LMFDB 3.1.23.1 est désormais indexée sous **BIB-0009**. Elle donne comme unité fondamentale affichée
\[
\varepsilon=\theta^2-\theta,
\]
où \(\theta\) est une racine de \(T(x)=x^3-x^2+1\). En posant \(\eta=-\theta\), on a \(\eta^3+\eta^2=1\), donc
\[
\eta^2+\eta=\eta(\eta+1)=\frac1\eta,
\qquad
\varepsilon=\theta^2-\theta=\eta^2+\eta=\eta^{-1}.
\]
Ainsi \(\eta\) est l'inverse de l'unité fondamentale affichée par la LMFDB. Il engendre bien le groupe des unités modulo torsion, mais la formulation « unité fondamentale » doit être comprise à inversion près, et non comme le générateur choisi de valeur absolue supérieure à 1.

Le passage Capelli doit expliciter séparément :
- pour chaque premier \(p\mid u\), l'exposant \(-1\) de \(\varepsilon\) dans \(\theta=-\varepsilon^{-1}\) montre que \(\theta\) n'est pas une puissance \(p\)-ième dans \(K\) ;
- si \(4\mid u\), l'exclusion de \(\theta\in-4K^4\) doit être justifiée par l'argument de norme annoncé, écrit explicitement. La seule phrase « 64 n'est pas une puissance quatrième » est trop elliptique sans le passage à la norme.

Ce complément corrige la terminologie et rend visible le sous-argument à expliciter ; il ne prétend pas refaire toute la preuve de Capelli.
