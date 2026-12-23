# Formalisation : déformation factorielle, application Θ et réseaux d'appariements (livrables L1 à L8)

*Date : 19/12/2026. Ce document répond au programme de ChatGPT (« Audit et programme de formalisation »). Il prolonge l'axe de la PR #27 et ne contient que des ajouts. Les définitions antérieures (`deformation_factorisation.py`, « d_fact = dim E − 2 ») sont **conservées** ; elles sont précisées ici par une définition intrinsèque (§1).*

**Codes de statut** : [D] démontré ici ; [D-cand] preuve écrite, à relire ; [Calc] calcul exact (pas une preuve) ; [Conj] conjecture ; [Lit] littérature ; [Adapt] adaptation nouvelle.

---

## Réponse courte à la question finale (§15)

**Il n'y a pas d'isomorphisme en général.** Il y a une **injection naturelle**, indépendante des étiquetages, et elle n'est surjective que sous une condition de compatibilité.

| Énoncé | Statut |
|---|---|
| L'espace de déformation factorielle, quotienté par son noyau, s'injecte dans le noyau d'un appariement réalisé, de façon compatible avec les translations (Théorème 2). | [D] |
| Dans le quotient « par deux directions triviales », ces deux directions ne sont **pas** les deux translations de positions. L'une est le noyau de Θ (une translation relative des facteurs, invisible sur les positions). L'autre est la translation commune de A et B. La translation **relative** de B par rapport à A n'est jamais atteinte : c'est une **direction perdue systématique** [Calc, 39/39]. Elle est compensée dans d_app, qui retire les deux translations. | Théorème 2 [D] ; non-atteinte [Calc] |
| L'injection est surjective quand le choix du facteur retourné est la spécialisation d'une factorisation « universelle » (Théorème 3). | [D-cand] |
| L'injection **n'est pas** surjective quand un facteur réciproque est placé du « mauvais » côté. C'est le cas de Φ₇ dans F₁, et de facteurs réciproques analogues dans la famille à 6 points. Ce sont les directions perdues de la question finale (§5). | [Calc] |

---

## 1. Définitions intrinsèques (L1)

**Facteurs.** On écrit P_A = F·G dans Z[x], où F est le facteur retourné et G le cofacteur. On suppose que P_B := F^#·G est un polynôme 0/1 à k termes (k = 7, ou 6 pour les contrôles).

- Toute unité ±1 est absorbée dans F.
- La réflexion F^# est **étiquetée** : le terme d'exposant s passe à l'exposant s_min + s_max − s.

**L'espace E(F, G).** Variables : φ ∈ Q^{S_F} et ψ ∈ Q^{S_G}, où S_F et S_G sont les supports de F et G.

- Pour chacun des deux produits (non réfléchi et réfléchi), les couples (s, t) de même exposant initial forment un **groupe**.
- On garde **tous** les groupes, y compris ceux de coefficient total nul (termes qui s'annulent).
- E(F, G) est le sous-espace où les exposants déformés restent égaux à l'intérieur de chaque groupe : φ_s + ψ_t pour le produit F·G, et φ^#_s + ψ_t pour le produit F^#·G, avec φ^#_s = φ_{s_min} + φ_{s_max} − φ_s.

**L'application Θ : E → Q^A × Q^B.**

- On indexe les points de A par leurs valeurs, c'est-à-dire par les groupes de coefficient 1 dans F·G. De même pour B dans F^#·G.
- Pour un point a de A, Θ(φ, ψ)_a vaut φ_s + ψ_t pour n'importe quel couple (s, t) du groupe de a. C'est bien défini, puisque les valeurs sont égales dans un groupe sur E. De même pour B.
- Θ ne dépend d'**aucun** étiquetage : ses coordonnées sont indexées par les points eux-mêmes.

**Dimension factorielle intrinsèque.**

- **d_fact(F, G) := dim(Im Θ + ⟨1_A, 1_B⟩) − 2.**
- L'ancienne quantité dim E − 2 vaut (dim Im Θ − 1) + (dim ker Θ − 1).
- Les deux coïncident dès que dim ker Θ = 1 et que Im Θ ne contient qu'une seule translation. C'est le cas des 39 instances calculées (§4).

**Autres notations.**

- **D_fact(A, B)** := le maximum de d_fact(F, G) sur les choix admissibles.
- Un choix admissible est : F = ±f·R, où f est un facteur irréductible non réciproque de P_A et R le produit de n'importe quelle sous-famille (avec multiplicités) des facteurs réciproques de P_A, tel que F^#·G soit 0/1 à k termes.
- Les choix F et ±F sont confondus, car ils donnent le même produit.
- **d_app** := max_σ (dim ker M_σ) − 2, sur les appariements σ réalisés par (A, B), avec étiquettes croissantes.

## 2. Conservation des coefficients et de l'homométrie (L2) [D]

**Théorème 1.** Il existe une réunion finie ℋ de sous-espaces propres de E(F, G) telle que, pour tout (φ, ψ) ∈ E ∖ ℋ :

- (i) les produits déformés P̃_A = Σ f_s g_t x^{φ_s+ψ_t} et P̃_B = Σ f_s g_t x^{φ^#_s+ψ_t} ont, groupe par groupe, les mêmes coefficients que P_A et P_B ; ce sont donc des sommes 0/1 à k termes ;
- (ii) les ensembles Ã et B̃ correspondants (dans Q) sont homométriques.

*Preuve.*

1. **Cadre.** On calcule dans l'algèbre de groupe Q[Q] (« polynômes » à exposants rationnels). Les deux produits sont indexés par S_F × S_G.
2. **Les groupes restent soudés.** Sur E, tous les couples d'un même groupe prennent la même valeur. Le coefficient de cette valeur dans le produit déformé est donc au moins la somme du groupe.
3. **Les groupes ne fusionnent pas.** Deux groupes distincts G₁ ≠ G₂ fusionnent sur l'hyperplan {valeur(G₁) = valeur(G₂)} ∩ E. Cet hyperplan est **propre** : il ne contient pas le point initial (φ, ψ) = (s, t), où les deux valeurs diffèrent. On prend pour ℋ la réunion de ces hyperplans, pour les deux produits. Hors de ℋ, le coefficient de chaque valeur est **exactement** la somme de son groupe, ce qui donne (i). Les groupes de somme nulle restent nuls.
4. **L'homométrie.** On note F^∨(x) = F(x⁻¹) et c = (φ_{s_min} + φ_{s_max})/2. La réflexion étiquetée s'écrit F̃^# = x^{2c} F̃^∨. Alors :
   - P̃_B·P̃_B^∨ = x^{2c} F̃^∨ G̃ · x^{−2c} F̃ G̃^∨ = F̃ F̃^∨ G̃ G̃^∨ = P̃_A·P̃_A^∨.
   - C'est l'identité (FG)(FG)^∨ = (F^#G)(F^#G)^∨, qui vaut ici pour **tout** (φ, ψ), comme identité formelle.
5. **Conclusion.** Avec des coefficients 0/1, l'égalité des autocorrélations équivaut à Δ(Ã) = Δ(B̃). ∎

**Remarques.**

- Les signes sont traités sans convention arbitraire : l'unité est dans F, et l'identité du point 4 est insensible au signe.
- Un point de E ∖ ℋ à coordonnées entières donne des parties de Z. On les ramène à Z par dilatation si les coordonnées sont rationnelles.

## 3. Relation avec les réseaux d'appariements (L3)

**Théorème 2 [D].**

- (a) **Noyau.** ker Θ ⊇ ⟨(1_{S_F}, −1_{S_G})⟩. Il y a égalité dès que le graphe biparti suivant est **connexe** : ses sommets sont S_F ⊔ S_G, et ses arêtes sont les couples (s, t) d'un groupe de coefficient 1, dans l'un des deux produits.
- (b) **Translation commune.** Im Θ contient 1_A + 1_B : c'est l'image de (1_{S_F}, 0).
- (c) **Inclusion dans un noyau d'appariement.** Il existe un appariement σ₀, réalisé par (A, B), tel que Im Θ ⊂ ker M_{σ₀}.
- (d) **Inégalité.** d_fact(F, G) ≤ dim ker M_{σ₀} − 2 ≤ d_app.

*Preuve.*

- **(a)** Un élément du noyau annule toutes les sommes φ_s + ψ_t le long des arêtes du graphe. Si le graphe est connexe, φ est constant égal à λ et ψ constant égal à −λ.
- **(b)** Calcul direct : φ_s ↦ φ_s + 1 décale toutes les valeurs de A et de B de 1. Côté B, la réflexion étiquetée ajoute 1 + 1 − 1 = 1.
- **(c)** On procède en trois temps.
  1. Hors de ℋ, chaque point de Im Θ est une paire homométrique **étiquetée** (Théorème 1). Il réalise donc au moins un des appariements σ, qui sont en nombre fini.
  2. Un espace vectoriel sur un corps infini n'est pas réunion finie de sous-espaces propres. Comme Im Θ ⊂ ⋃_σ ker M_σ ∪ Θ(ℋ), il existe σ₀ avec Im Θ ⊂ ker M_{σ₀}. Le point initial étant dans Im Θ, il réalise σ₀.
  3. Les translations sont toujours dans ker M_σ.
- **(d)** Im Θ + ⟨1_A, 1_B⟩ ⊂ ker M_{σ₀}, puis on prend les dimensions. ∎

**Indépendance des étiquetages.** Θ est intrinsèque (§1). L'appariement σ₀ ne sert qu'à **nommer** un sous-espace de Q^A × Q^B qui contient Im Θ. Changer l'étiquetage revient à permuter les coordonnées des deux côtés, ce qui ne change pas les dimensions.

**Théorème 3 [D-cand] (surjectivité sous compatibilité universelle).**

*Hypothèses.*

- (A, B) réalise σ, et L_σ ⊗ Q a pour dimension r. La paire universelle (U, V) ⊂ Z^{r−2} est celle du Lemme 2′ (PR #23).
- Dans l'anneau de Laurent Z[Z^{r−2}], qui est factoriel, l'argument de Rosenblatt–Seymour donne P_U = F_U·G_U et P_V = (unité)·F_U^∨·G_U. Posons G_U = pgcd(P_U, P_V) ; l'argument est le même que dans Z[x].
- Soit π la projection qui donne (A, B). Posons F_π = π(F_U) et G_π = π(G_U).

*Énoncé.* Supposons π **générique pour les produits** : π ne crée aucune coïncidence d'exposants entre des groupes distincts de F_U·G_U ou de F_U^∨·G_U. Alors d_fact(F_π, G_π) = d_app.

*Esquisse.* Les exposants φ = π(supp F_U) et ψ = π(supp G_U) dépendent linéairement de π. Toute projection voisine préserve les groupes universels, et donc les groupes de l'instance, grâce à la généricité. On obtient ainsi une application linéaire de l'espace des projections vers E(F_π, G_π). Son image par Θ est la famille entière (L_σ ⊗ Q), translations comprises. On conclut avec le Théorème 2(d).

*Points à vérifier pour passer en [D].*

- F_π peut être **réductible** : la spécialisation casse des facteurs. Il faut donc autoriser F réductible dans D_fact. C'est déjà le cas via les sous-familles R, mais un F_π possédant plusieurs facteurs non réciproques n'est pas couvert.
- La généricité « pour les produits » n'est **pas** la généricité « pour les distances ». Aux 22 rapports spéciaux de F₁, les distances coïncident davantage, mais les exposants des produits restent séparés. C'est pourquoi l'égalité y tient [Calc].

## 4. Reproduction (L4) [Calc]

**Moteur.** `noyau_theta.py`, en arithmétique rationnelle **Python pure** (fractions). Les rangs et les noyaux sont exacts, sans SymPy, PARI ni Sage.

- Les facteurs sont relus depuis `sortie_campagne.json` (PR #27) par un évaluateur polynomial maison. Leur produit est **revérifié égal à H_A**.
- Le script parcourt **chaque** choix admissible de facteur retourné, et pas seulement celui qui réalise le maximum.

| Corpus | Instances | Choix analysés | Résultat |
|---|---|---|---|
| k = 7 : F₁ génériques (7), F₁ spéciaux (22), sporadiques (5) | 34 | 152 lignes (chaque choix ± compté deux fois) | **max d_fact = d_app** dans 34/34 ; dim ker Θ = 1 partout ; une seule translation dans Im Θ ; Im Θ ⊂ ker M_σ pour au moins un σ réalisé, partout |
| k = 6 : famille de Bown (2 génériques, 3 feuilles spéciales), hors corpus F₁ et sporadiques | 5 | 44 lignes | **max d_fact = d_app = 2** dans 5/5 ; mêmes propriétés |

**Détail des grandeurs.**

- F₁ : dim E = 4, dim Im Θ = 3, d_fact = 2.
- Sporadiques : dim E = 3, dim Im Θ = 2, d_fact = 1.
- Quand d_fact = d_app, Im Θ + ⟨1_A, 1_B⟩ est **égal** au noyau d'un appariement de dimension maximale.

**Fichiers de sortie.**

- `sortie_noyau_theta_k7_v2.*` et `sortie_noyau_theta_k6_v2.*`.
- La v2 ne diffère de la v1 que par un **ordre de parcours déterministe**. En v1, l'ordre des lignes variait d'une exécution à l'autre ; le contenu était identique à l'ordre près, ce qui a été vérifié par `diff` sur les lignes triées.
- Les empreintes SHA-256 sont dans `EMPREINTES_SHA256.txt`.

**Note de transparence.** Deux copies locales mal nommées (`sortie_noyau_theta_k7.*`, qui contenaient en fait les résultats k = 6) ont été effacées **avant** tout versionnement. Elles n'ont jamais été dans le dépôt.

## 5. Les cas avec facteur réciproque : les directions perdues (L5) [Calc]

Pour chaque instance contenant un facteur réciproque, on obtient 4 choix non équivalents.

**Cas F₁ avec Φ₇** : (2, 29), (3, 40), t = −10 et t = 11. Ici P_A = T(x^u) · S′ · Φ₇.

| F retourné | Φ₇ placé dans | d_fact | Im Θ égal au noyau maximal ? |
|---|---|---|---|
| T(x^u) | G (avec S′) | **2** | oui |
| T(x^u)·Φ₇ | F | 1 | non |
| S′ | G (avec T) | 1 | non |
| S′·Φ₇ | F | **2** | oui |

**Interprétation [D-cand, via le Théorème 3].**

- Φ₇ provient de la **spécialisation** du facteur bivarié S(y, z) : S(x^u, x^c) = S′·Φ₇.
- Les deux choix qui donnent 2 sont exactement ceux qui gardent Φ₇ **du côté de S**, c'est-à-dire la spécialisation de la factorisation universelle (T | S).
- Déplacer Φ₇ crée des groupes de produit qui ne proviennent d'aucun groupe universel. Ils figent une direction.

**Ce n'est pas propre à 7 points.** La famille à 6 points (W1, W2, L1, L2, L3) présente le même phénomène avec ses propres facteurs réciproques. Selon leur placement, d_fact vaut 2 ou 1, et le maximum vaut toujours d_app.

**C5, reformulée [Conj] :** les pertes de dimension correspondent exactement aux placements de facteurs réciproques non compatibles avec la factorisation universelle.

## 6. Relèvement bivarié (L6)

**Définition [Adapt].** Un **relèvement compatible de rang ρ** de (A, B, F, G) est la donnée de :

- polynômes de Laurent F_U et G_U dans Z[Z^ρ], avec P_U = F_U·G_U et P_V = F_U^#·G_U, tous deux 0/1 à k termes ;
- un morphisme π : Z^ρ → Z, générique pour les produits (§3), avec π(F_U) = F et π(G_U) = G.

La réciprocité en ρ variables est l'involution m ↦ −m sur Z^ρ, à unité monomiale près. Les unités de l'anneau sont les ±monômes.

**Lien avec la déformation.** Un relèvement compatible de rang ρ fournit un sous-espace de dimension ρ dans E(F, G). Réciproquement, un point générique de E(F, G) **est** un tel relèvement : il suffit de prendre les coordonnées dans une base de E. Deux directions y sont des **unités** de l'anneau de Laurent, et non des variables : le noyau de Θ (on multiplie F par x^λ et G par x^{−λ}) et la translation commune (on multiplie par un monôme). Il reste donc ρ = dim E − 2 variables [D, par construction, lorsque dim ker Θ = 1 et que la translation commune est dans Im Θ, ce qui est le cas des 39 instances]. On a donc :

> **rang maximal de relèvement compatible = d_fact(F, G).**

**Application.**

- **F₁** : ρ = 2, en (y, z) = (x^u, x^c). C'est l'identité de la PR #23.
- **Sporadiques** : pour **tous** leurs choix de facteur retourné, dim E = 3, donc ρ = 1 (la dilatation seule). Il n'existe donc **aucun** relèvement compatible de rang 2 [Calc exact, sur tous les choix admissibles].
- **Statut.** L'obstruction est démontrée pour la notion **compatible** (générique pour les produits). Pour un relèvement **dégénéré** (non générique, qui crée des coïncidences), la question reste **ouverte**, comme le demandait ChatGPT.

## 7. Tableau des statuts (L7)

| Énoncé | Statut |
|---|---|
| Exhaustivité factorielle de la fibre (Lemme 6, PR #27) | [D] |
| Théorème 1 (conservation 0/1 et homométrie) | [D] |
| Théorème 2 (noyau, translation commune, inclusion, d_fact ≤ d_app) | [D] |
| Non-atteinte de la translation relative 1_A − 1_B | [Calc] 39/39, preuve générale manquante |
| Théorème 3 (surjectivité sous compatibilité universelle) | [D-cand] |
| D_fact = d_app sur 34 instances à 7 points et 5 à 6 points | [Calc] |
| Pertes de dimension = placements incompatibles de facteurs réciproques (C5) | [Conj], appuyée par 4 + 5 cas |
| Rang maximal de relèvement compatible = d_fact (sous dim ker Θ = 1) | [D] (définitionnel) |
| Aucun relèvement compatible de rang 2 pour les sporadiques | [Calc exact] |
| Relèvement dégénéré des sporadiques | ouvert |
| C1 (m = 2), C2′ (D_fact = d_app en général), C3 | [Conj] |
| W effectif de Buhai, et non seulement W_min | non calculé |

## 8. Rapport de contre-vérification (L8)

**Ce qui pourrait tomber.**

- C2′ pourrait échouer en un point non générique pour les produits **et** où aucun choix de F ne serait compatible. Cela exige qu'un facteur universel se scinde en facteurs **non réciproques** à la spécialisation : F_π aurait alors deux facteurs non réciproques, cas que le D_fact actuel ne parcourt pas. Aucun exemple n'est connu. C'est la **cible prioritaire** pour un contre-exemple.

**Non couvert.**

- Les facteurs de multiplicité > 1 : aucune instance n'en a, et la Priorité 6 reste à faire.
- Les paires hors F₁, hors sporadiques et hors k = 6 : la Priorité 4 n'est que partiellement faite, via k = 6.
- Le relèvement dégénéré.

**Hypothèses utilisées.**

- La factorisation de H_A, produite par sympy dans la PR #27, est relue et **revérifiée par produit**. L'irréductibilité, établie dans la PR #27 par PARI et par les degrés modulo p, n'est pas refaite ici.

**Aucune absence de contre-exemple n'est présentée comme une preuve.**
