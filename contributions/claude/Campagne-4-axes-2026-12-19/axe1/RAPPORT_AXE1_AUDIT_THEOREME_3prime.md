# Axe 1 : audit contradictoire du Théorème 3′

*Date : 19/12/2026. Rapport indépendant. Les preuves antérieures (PR #27 : `FORMALISATION_SUITE_2/3/4.md`) restent inchangées. Ici, la preuve est reconstruite **de zéro**, puis attaquée.*

**Étiquettes de classement** : [D] démontré ici ; [D-cand] preuve écrite, à relire ; [À vérifier] ; [Contre-exemple] ; [Correction] point corrigé.

---

## 0. Énoncé audité (version corrigée)

**Données.**

- (A, B) est une paire homométrique **non triviale** de k points de Z, étiquetée par ordre croissant.
- σ est un appariement signé réalisé par (A, B).
- On note V = ker_Q M_σ (dim V = r), ℓ_i et m_j les formes de coordonnées sur V, et Λ = ⟨ℓ_1, …, ℓ_k, m_1, …, m_k⟩_Z.
- Polynômes universels : P_U = Σ X^{ℓ_i} et P_V = Σ X^{m_j}, dans Z[Λ].
- G_U = pgcd(P_U, P_V), F_U = P_U/G_U, F_v = π_v(F_U), G_v = π_v(G_U).

**Hypothèses.**

- (H1) π_v est injective sur supp F_U et sur supp G_U.
- (H2) π_v ne fusionne aucun couple de groupes distincts de F_U·G_U, ni de F_U^∨·G_U.

**Conclusion.**

- (i) V ⊂ Im Θ_{F_v,G_v} + ⟨τ_A, τ_B⟩.
- (ii) Si de plus aucun appariement réalisé n'a un noyau contenant strictement V, **en particulier si σ est de dimension maximale**, il y a égalité, et d_fact(F_v, G_v) = r − 2.

**[Correction]** La version de la PR #27 affirmait l'égalité sans l'hypothèse de maximalité de (ii). Sans elle, on n'a que l'inclusion (i), puisque le Théorème 2(c) place Im Θ dans ker M_{σ₀} pour un σ₀ qui peut différer de σ. Les énoncés déjà appliqués (F₁, et les instances k = 6) utilisent un σ maximal : ils ne sont pas affectés.

## 1. Preuve annotée, étape par étape

| # | Étape | Justification | Classement |
|---|---|---|---|
| 1 | V contient le point v = (A, B). Ses coordonnées sont distinctes, donc les ℓ_i sont deux à deux distincts dans Λ, et de même les m_j. | Deux formes égales sur V seraient égales en v. | [D] |
| 2 | Λ est libre de rang fini, et Λ ⊗ Q = V*. | Sous-groupe de type fini d'un Q-espace de dimension finie ; les 2k coordonnées séparent V. | [D] |
| 3 | Z[Λ] est un anneau de Laurent en rang(Λ) variables, factoriel ; ses unités sont les ±X^λ. | Standard. | [D] |
| 4 | **(H0)** P_U P_U^∨ = P_V P_V^∨. | Chaque ligne de M_σ, nulle sur V, donne l'identité de formes ℓ_j − ℓ_i = ε(m_l − m_k). σ est une bijection des paires non ordonnées ; avec ε, elle induit une bijection des différences **ordonnées**, et les k termes diagonaux correspondent. | [D] |
| 5 | F_U F_U^∨ = F′ F′^∨, avec F′ := P_V/G_U. | On divise (H0) par G_U G_U^∨ ≠ 0 dans un anneau intègre. | [D] |
| 6 | pgcd(F_U, F′) = 1. | Par définition de G_U. | [D] |
| 7 | F_U \| F′^∨ et F′ \| F_U^∨. | Par 5 et 6, F_U \| F′ F′^∨ et F_U est premier à F′ ; anneau factoriel. Symétrique pour F′. | [D] |
| 8 | F′ = u·F_U^∨, avec u = ±X^μ. | On écrit F′^∨ = F_U α et F_U^∨ = F′ β. Alors F′^∨ = F′^∨ β^∨ α, d'où β^∨ α = 1. | [D] |
| 9 | **Unités.** Si F_U ou G_U est une unité, la paire donnée est triviale. | Si F_U = ±X^λ, alors P_V = ±X^ν P_U, et en v, B = A + t. Si G_U = ±X^λ, alors P_V = ±X^{ν′} P_U^∨, et en v, B = −A + t. Seule l'hypothèse « non triviale en v » est utilisée : pas de circularité. | [D] |
| 10 | **Facteurs associés, facteurs réciproques.** Si F_U est associé à F_U^∨, alors F′ est associé à F_U, donc P_V est associé à P_U, et la paire est triviale. Les facteurs réciproques peuvent figurer dans F_U ou dans G_U ; la preuve n'utilise ni irréductibilité ni absence de multiplicités. | Même argument qu'en 9. | [D] |
| 11 | π_v : Λ → Z, λ ↦ λ(v), est un morphisme de groupes, d'où un morphisme d'anneaux Z[Λ] → Z[x^{±1}]. On a P_A = π(F_U)π(G_U) et P_B = ±x^{μ(v)} π(F_U)^∨ π(G_U). | v est entier et les générateurs de Λ sont des coordonnées. | [D] |
| 12 | Par (H1), supp F_v = π(supp F_U), avec les mêmes coefficients ; de même pour G_v. | Injectivité. | [D] |
| 13 | Par (H2), les groupes de F_v·G_v sont exactement les images des groupes universels ; de même pour le produit réfléchi. | Aucune fusion, et un groupe universel a une seule valeur. | [D] |
| 14 | Pour w ∈ V, (φ_s, ψ_t) = (s(w), t(w)) appartient à E(F_v, G_v). | Dans un groupe, s + t est le même élément de Λ. Côté réfléchi : écart constant δ(w) = μ(w) − s_min(w) − s_max(w). | [D] |
| 15 | Θ(φ, ψ) = w − δ(w)·τ_B. | Les points de A correspondent aux groupes universels de valeur ℓ_i, de coefficient 1 ; de même pour B, avec m_j − δ(w). | [D] |
| 16 | V ⊂ Im Θ + ⟨τ_B⟩ ⊂ Im Θ + ⟨τ_A, τ_B⟩. | Par 15, puisque w est arbitraire. | [D] |
| 17 | Égalité si V est maximal. | Théorème 2(c) : Im Θ ⊂ ker M_{σ₀}, et τ_A, τ_B ∈ ker M_{σ₀}. Par 16, V ⊂ ker M_{σ₀}, et la maximalité donne l'égalité. | [D] **avec** l'hypothèse de maximalité ([Correction]) |

**Verdict de l'audit.** La chaîne est complète. Je classe désormais le Théorème 3′ en **[D]**, sous réserve de la [Correction] (maximalité de σ dans (ii)). Ce classement reste soumis à la relecture indépendante de ChatGPT, comme convenu : un auteur qui audite sa propre preuve ne remplace pas un contre-audit.

## 2. Hypothèses nécessaires ou seulement suffisantes

| Hypothèse | Nécessaire ? | Élément |
|---|---|---|
| **F = π_v(F_U)**, c'est-à-dire un choix compatible avec la factorisation universelle | **Oui** : on ne peut pas la remplacer par « un facteur quelconque qui produit B » | **[Contre-exemple]** F₁(2, 29) avec F = T(x²)·Φ₇ : d_fact = 1 < d_app = 2 (PR #27, `exemple_non_surjectif.py`). Φ₇ provient de G_U = S, et le placer dans F casse la compatibilité. |
| Non-trivialité de la paire | Oui | Si elle manque, F_U ou G_U est une unité (étape 9) et la conclusion n'a plus de sens. |
| Maximalité de σ (pour l'égalité) | Oui pour l'égalité, non pour l'inclusion | [Correction] du §0. |
| (H1), (H2) | **Non tranché** : suffisantes ; nécessité **non testable** sur les familles connues | Sur F₁, **aucun** point admissible ne viole (H) (axe 2). Sur la famille k = 6, on a parcouru ξ ∈ [−10, 10]⁴ (194 481 points, dont 150 822 admissibles) : **aucun** ne viole (H) (`H_k6.py`). Il n'existe donc aucun point où (H) échoue et où l'on pourrait tester la conclusion. |
| Irréductibilité de F_U | Non nécessaire | La preuve ne l'utilise pas. En revanche, l'invariant **actuel** D_fact (F = f·R) ne couvre F_v que si F_v a un seul facteur non réciproque. |

**Observation [Conj] : (H) est « automatique » sur le lieu admissible.**

- Une fusion de deux groupes **non nuls** produit un coefficient 2, donc une collision de points : le point est hors du lieu admissible.
- Restent les fusions impliquant un groupe de coefficient nul. Ni pour F₁, ni pour k = 6, elles ne surviennent sur le lieu admissible.
- Si cela était vrai en général, (H) serait superflue. Ce n'est **pas** démontré : une fusion « groupe nul + groupe non nul » ne change pas les coefficients, et rien n'exclut a priori qu'elle survienne en un point admissible d'une autre famille.

## 3. Recherche de contre-exemples à la conclusion [Calc]

| Test | Résultat |
|---|---|
| Famille k = 6 (Bown), factorisation universelle calculée de zéro dans Z[Λ] (`univ_k6.py`) : F_U = X1²X2 + X1X2X3 + X3³ (3 termes, coefficients positifs), G_U à 4 termes avec un −1 | C'est la structure miroir de F₁, où le −1 est dans F_U = T. |
| 40 points admissibles aléatoires de la famille k = 6 (graine 20261219) | D_fact = d_app = 2 dans **40/40** ; m = 2 et 2 classes partout. |
| 34 instances k = 7 et 5 instances k = 6 (PR #27) | égalité 39/39 |
| Petites dimensions : k = 4 et 5 | aucune famille admissible (moteur d'appariements, PR #23) ; rien à tester. |

**Aucun contre-exemple à la conclusion n'a été trouvé.** Le seul contre-exemple obtenu porte sur une **hypothèse** : le choix compatible est nécessaire.

## 4. Ce qui reste à faire

- Une relecture indépendante par ChatGPT, de l'étape 4 notamment : la bijection des différences ordonnées avec les signes.
- La nécessité de (H) : il faudrait une famille où (H) échoue en un point admissible. Une piste est de construire des familles à facteur G_U riche en annulations, comme dans F₁.
- Étendre D_fact aux F réductibles, pour que le corollaire « D_fact = d_app » couvre les éclatements éventuels.
