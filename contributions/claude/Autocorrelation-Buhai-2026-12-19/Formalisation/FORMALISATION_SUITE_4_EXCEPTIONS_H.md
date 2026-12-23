# Formalisation, suite 4 : cas des unités dans le Théorème 3′ et stratification exhaustive de F₁ par les exceptions à (H)

*Date : 19/12/2026. Ce document répond à l'audit de ChatGPT sur la suite 3. Ajout seul.*

## 1. Cas des unités dans le Théorème 3′ (vérification locale demandée)

**Rappel.** On pose G_U = pgcd(P_U, P_V), F_U = P_U/G_U et F′ = P_V/G_U, puis F′ = X^μ·F_U^∨ avec μ ∈ Λ. Cette dernière étape ne suppose **pas** que F_U ou G_U soit une non-unité.

**Lemme [D].** Si la paire **donnée** (A, B) = Θ(v) est non triviale, alors ni F_U ni G_U n'est une unité de Z[Λ].

*Preuve.* Il n'y a pas de circularité : on n'utilise que l'hypothèse portant sur **un** point, v.

- **Si F_U = ±X^λ**, alors F′ = X^μ F_U^∨ est aussi un ±monôme. Donc P_V = ±X^ν·P_U dans Z[Λ]. En spécialisant en v, on obtient P_B = ±x^{ν(v)} P_A, c'est-à-dire que B est un translaté de A. C'est trivial, contradiction.
- **Si G_U = ±X^λ**, alors P_U = ±X^λ F_U et P_V = ±X^{λ+μ} F_U^∨, donc P_V = ±X^{ν′} P_U^∨. En spécialisant, P_B = ±x^{ν′(v)} P_A^∨, c'est-à-dire que B = c − A. C'est trivial, contradiction. ∎

**Trivialité au sens du dossier.** « Triviale » signifie B = A + t ou B = −A + t. C'est exactement ce qu'utilisent les deux preuves de cette série :

- le lemme ci-dessus ;
- l'argument des sommes directes à 7 points (`FORMALISATION_SUITE_3`, §4) : si |T| = 1, B = A + t ; si |S| = 1, B = −A + t.

Les deux notions coïncident.

## 2. Liste exhaustive des exceptions à (H) pour F₁ [D pour la liste ; script de contrôle `exceptions_H_F1.py`]

**La factorisation universelle.** Dans Z[y^{±1}, z^{±1}], F_U = T(y) et G_U = S(y, z).

- S est irréductible : il est de degré 1 en z, de coefficients (1+y)(1+y²) et 1+y+y², qui sont premiers entre eux, et il est primitif.
- T et T* ne sont pas associés.
- Donc pgcd(P_U, P_V) = S.

On spécialise par π_{(u,c)} : (i, j) ↦ iu + jc. Toute violation de (H1) ou (H2) est une égalité au + bc = 0, où (a, b) ≠ 0 est la différence de deux éléments distincts de Z² :

- pour (H1) : deux éléments d'un support ;
- pour (H2) : deux valeurs de groupes distincts dans T·S ou dans T#·S.

C'est donc une **droite par l'origine** du plan (u, c), c'est-à-dire un rapport t = c/u, avec b ≠ 0 ; si b = 0, il faudrait u = 0.

**Résultat.** Il y a exactement **12 rapports** qui violent (H) :

| t | Statut de la configuration | Violations simultanées |
|---|---|---|
| −5, −4, −2, −1, 0, 1, 2, 3, 5, 6 | **collision de points** (moins de 7 points), hors famille | 2 à 15 |
| −3, 4 | **paire triviale** | 6 chacun |

> **Aucun point admissible de F₁ ne viole (H).**

Les 12 rapports sont exactement les rapports de collision et deux des trois rapports triviaux. Le troisième rapport trivial, t = 1/2, ne viole **pas** (H) ; c'est une curiosité à conserver.

**Les intersections demandées par ChatGPT.** Toutes les droites exceptionnelles passent par l'origine. Elles ne se coupent qu'en (0, 0), qui est exclu. Il n'y a donc **pas** de points d'intersection multiples à tester. Le phénomène de « collisions simultanées » existe, mais il est porté par un même rapport t ; c'est la colonne « violations simultanées ».

## 3. Conséquence : D_fact = d_app sur toute la famille F₁ [D-cand, ne dépend plus que du Théorème 3′]

En chaque point admissible (u, c) de F₁, on réunit quatre faits :

1. **(H) est vérifiée** (§2, [D]).
2. **Le facteur spécialisé est de la bonne forme.** F_v = T(x^u) est irréductible pour tout u (Capelli et unité fondamentale du corps de discriminant −23, [D] + [Lit]). Il est donc de la forme f·R avec R = 1, et figure parmi les choix de l'invariant actuel.
3. **σ est de dimension maximale.** Le σ utilisé (réseau V = ⟨1_A, 1_B, U, C⟩) est de dimension maximale 4. Aux points génériques, c'est le Lemme 4 ; aux 22 rapports spéciaux, c'est le certificat d'isolement (PR #23, deux moteurs, plus le troisième de ChatGPT).
4. **Le Théorème 3′ s'applique.**

On obtient donc **D_fact = d_app = 2 en tout point admissible de F₁, sans exception**. Ce n'est plus un calcul sur 29 instances : c'est un énoncé pour **toute** la famille, conditionnel au seul Théorème 3′ (statut [D-cand], relecture indépendante demandée).

## 4. Trois stratifications distinctes de F₁ (constat structurel)

| Stratification | Nature | Lieu dans la famille admissible | Effet |
|---|---|---|---|
| Δ-spéciale : coïncidences de distances | **linéaire** (22 rapports t) | 22 droites | plus d'appariements (jusqu'à 3 456), noyau maximal **inchangé** |
| Exceptions à (H) : fusions de groupes de produits | **linéaire** (12 rapports t) | **vide** | aucun |
| Cyclotomique : Φ₇ \| S(x^u, x^c) | **arithmétique** (c ≡ 4u mod 7) | une classe de congruence, densité 6/49 | facteur réciproque supplémentaire ; perte de dimension **seulement** si Φ₇ est mal placé |

**Ces trois stratifications sont indépendantes.**

- La géométrie de la fibre, c'est-à-dire la dimension maximale, est constante sur toute la famille.
- Ce qui varie, c'est la **combinatoire** (les appariements) et l'**arithmétique** (les facteurs réciproques), pas la dimension.
- C'est une réponse partielle à la question de ChatGPT, « où la géométrie de la fibre change-t-elle ? » : **nulle part dans F₁**. Les changements visibles sont combinatoires ou arithmétiques.

**Question ouverte [Conj].** Les seuls facteurs cyclotomiques de S(x^u, x^c) sont-ils les Φ_n tels que S(y, y^a) ≡ 0 (mod Φ_n(y)) pour un certain a ? Une recherche systématique de toutes les identités S(ζ, ζ^a) = 0 pour ζ racine de l'unité d'ordre n ≤ 200 est un calcul fini et rapide ; elle complèterait la stratification arithmétique.

## 5. Statuts

| Énoncé | Statut |
|---|---|
| Cas des unités dans le Théorème 3′ | [D] |
| Liste exhaustive des 12 rapports qui violent (H) ; aucun n'est admissible | [D] (et contrôle exact par script) |
| D_fact = d_app = 2 en tout point admissible de F₁ | [D-cand] (dépend du Théorème 3′) |
| Indépendance des trois stratifications | constat [D] pour (H) et Φ₇ ; [Calc] et [D] pour Δ (certificats PR #23) |
| Liste complète des strates cyclotomiques | [Conj], calcul à faire |
