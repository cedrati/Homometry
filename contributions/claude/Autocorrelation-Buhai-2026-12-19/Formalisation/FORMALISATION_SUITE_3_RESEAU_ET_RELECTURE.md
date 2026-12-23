# Formalisation, suite 3 : réseau Λ corrigé, relecture ligne par ligne du Théorème 3′, décompositions directes, antériorité

*Date : 19/12/2026. Ce document répond à la passe ciblée de ChatGPT. Ajout seul : `FORMALISATION_SUITE_2.md` reste inchangé et est corrigé ici par erratum.*

## 1. Erratum sur le réseau Λ : l'objection est juste, et même plus forte qu'annoncé

**Le défaut.** Dans `FORMALISATION_SUITE_2.md` §4.1, Λ était engendré par les seuls ℓ_i. Or les m_j n'y appartiennent pas en général, et pas même rationnellement.

**Contre-exemple immédiat.** La translation τ_B appartient à V. On a ℓ_i(τ_B) = 0 pour tout i, mais m_j(τ_B) = 1. Donc m_j ∉ ⟨ℓ_1, …, ℓ_7⟩ ⊗ Q, et P_V n'est pas un élément de Z[⟨ℓ⟩]. Les relations ℓ_j − ℓ_i = ±(m_l − m_k) ne relient que des **différences**, comme le soulignait ChatGPT.

**Correction.** On pose **Λ := ⟨ℓ_1, …, ℓ_k, m_1, …, m_k⟩_Z ⊂ V\***.

- C'est un groupe abélien libre de rang fini, sous-groupe de type fini d'un Q-espace de dimension finie, sans torsion.
- On a même Λ ⊗ Q = V\*, car les 2k coordonnées séparent les points de V.
- Z[Λ] est un anneau de Laurent en rang Λ variables, donc factoriel.

## 2. Relecture ligne par ligne du Théorème 3′ avec ce Λ

| Étape | Contenu | Effet du nouveau Λ | Verdict |
|---|---|---|---|
| (H0) | P_U P_U^∨ = P_V P_V^∨ dans Z[Λ] : les lignes de M_σ s'annulent sur V, d'où ℓ_j − ℓ_i = ε(m_l − m_k) dans V\*, donc dans Λ ; bijection des différences ordonnées | P_U et P_V sont désormais tous deux dans Z[Λ] | ✔ |
| Distinction | les ℓ_i sont deux à deux distincts, de même les m_j (point générique de V à points distincts) | aucun | ✔ |
| Pgcd | G_U = pgcd(P_U, P_V), F_U = P_U/G_U, F′ = P_V/G_U ; F_U F_U^∨ = F′F′^∨ en divisant par G_U G_U^∨ (intègre) | aucun | ✔ |
| Retournement | pgcd(F_U, F′) = 1 ⇒ F_U \| F′^∨ et F′ \| F_U^∨ ; en écrivant F′^∨ = F_U α et F_U^∨ = F′ β, on obtient F′ = F′ β α^∨, donc α est une unité, c'est-à-dire un ±monôme X^μ avec μ ∈ Λ | μ est dans Λ, pas nécessairement dans ⟨ℓ⟩ | ✔ |
| Non-trivialité | si F_U était une unité, P_V serait égal à P_U^∨ ou P_U à monôme près, partout sur V, donc la paire serait triviale | aucun | ✔ |
| Spécialisation | π_v : Λ → Z, λ ↦ λ(v) est un morphisme de groupes, d'où un morphisme d'anneaux Z[Λ] → Z[x^{±1}] ; P_A = π(F_U)π(G_U) et P_B = x^{π(μ)} π(F_U)^∨ π(G_U) | π_v est à valeurs entières sur tout Λ, puisque v est entier et que tous les générateurs sont des coordonnées | ✔ |
| (H1), (H2) | injectivité sur les supports ; pas de fusion de groupes universels distincts dans F_U G_U ni dans F_U^∨ G_U | énoncés inchangés : ce sont des conditions sur v | ✔ |
| Étape 1 de la preuve | φ_s = s(w), ψ_t = t(w) pour w ∈ V : bien défini, puisque tout élément de Λ est une forme linéaire sur V | aucun | ✔ |
| Étape 2 | un groupe de l'instance est un groupe universel (H2), sur lequel s + t est constant dans Λ | aucun | ✔ |
| Étape 3 | côté réfléchi : exposants universels μ − s + t ; écart avec la réflexion étiquetée δ(w) = μ(w) − s_min(w) − s_max(w), indépendant de (s, t) | μ ∈ Λ, donc μ(w) est bien défini | ✔ |
| Point de contrôle ajouté | B_F := F_v^# G_v est le translaté de P_B par x^{−δ(v)} ; c'est bien le partenaire que voit E | aucun | ✔ |
| Étape 4 | Θ(φ, ψ) = (ℓ_i(w), m_j(w) − δ(w)) = w − δ(w)·τ_B dans Q^{2k}, car ℓ_i(w) et m_j(w) sont les coordonnées de w | aucun | ✔ |
| Étape 5 | V ⊂ Im Θ + ⟨τ_B⟩ ; l'inclusion inverse vient du Théorème 2(c) | aucun | ✔ |

**Conclusion.** Avec Λ = ⟨ℓ, m⟩, la preuve passe sans autre changement. Je la maintiens au statut **[D-cand]** en attendant une relecture indépendante, comme le demande ChatGPT.

## 3. Portée exacte du Théorème 3′ (pas plus)

**Ce que le théorème donne.** Sous (H), Im Θ_{F_v,G_v} + ⟨τ_A, τ_B⟩ = V, avec F_v = π_v(F_U), **éventuellement réductible**.

**Pour l'invariant actuel** (F = f·R, un seul facteur irréductible non réciproque) :

- **Corollaire [D-cand].** Si σ est de dimension maximale et que F_v est de la forme f·R, alors D_fact = d_app.
- Cette condition tombe en défaut **exactement** quand F_v contient au moins deux facteurs non réciproques, c'est-à-dire en cas d'éclatement.

**Pour F₁ :**

- F_U = T(y) (à unité près), et T(x^u) est irréductible pour tout u ([D] + [Lit], `FORMALISATION_SUITE_2.md` §5.3).
- Donc F_v = T(x^u) est toujours de la forme f·R.
- Par conséquent, **D_fact = d_app en tout point de F₁ vérifiant (H)** [D-cand].
- Les seuls points qui restent à vérifier pour F₁ sont ceux qui violent (H) : une réunion finie d'hyperplans du plan (u, c), dont la liste est calculable.

**Ce que le théorème ne donne pas :**

- l'égalité en dehors de (H) ;
- l'égalité pour une autre famille où F_v éclaterait ;
- une borne sur les éclatements de S(x^u, x^c). Le résultat « aucun éclatement » reste [Calc], sur le domaine parcouru.

**Schinzel et Bombieri–Zannier : précision demandée.** Je n'ai **pas** appliqué de théorème précis. L'énoncé qui serait utile est de la forme suivante [Lit, non vérifié ligne à ligne] : pour un polynôme f(y, z) fixé, la partie non cyclotomique de f(x^u, x^c) est irréductible, ou bien égale à 1, sauf si (u, c) appartient à une réunion finie de sous-réseaux propres déterminés par f. C'est le type de résultat de Schinzel sur les polynômes lacunaires, rendu effectif dans certains cas par Bombieri, Masser et Zannier. Il faudrait :

- identifier l'énoncé exact et ses hypothèses (f irréductible dans Q[y^{±1}, z^{±1}], non de la forme g(y^a z^b), etc.) ;
- vérifier que S les satisfait ;
- obtenir les sous-réseaux exceptionnels **effectivement**.

Tant que ce n'est pas fait, aucune conclusion n'est tirée de cette piste.

## 4. Décomposition directe : l'argument correct, et ses limites

**Le défaut.** L'argument « T a un coefficient −1, donc pas de décomposition directe » était **insuffisant**, comme le note ChatGPT : il n'exclut que la factorisation examinée.

**Argument correct [D].** Une décomposition directe s'écrit A = S ⊕ T et B = S ⊕ (−T), avec |A| = |S|·|T|.

- Pour |A| = 7, qui est premier, on a |S| = 1 ou |T| = 1.
- Si |T| = 1, alors B est un translaté de A.
- Si |S| = 1, alors B = s − T est le réfléchi de A à translation près.
- Dans les deux cas, la paire est triviale.

**Donc aucune paire homométrique non triviale à 7 points, dans aucun Z^d, n'est de type somme directe.** Cela vaut pour F₁ (y compris sa paire universelle de Z²) et pour les 5 sporadiques, quelle que soit la décomposition envisagée.

**Limites.**

- L'argument ne dit rien des tailles composées : le premier cas où une somme directe peut produire une paire non triviale est |S| = |T| = 3, soit 9 points.
- L'argument ne transpose **pas** les résultats d'Averkov–Langfeld, qui portent sur des ensembles lattice-convexes. Je n'ai pas vérifié si la paire universelle de F₁ est lattice-convexe ; elle ne l'est très probablement pas, mais ce point n'est pas démontré.

## 5. Antériorité et récupération de phase : mise au point

**Ce que dit la littérature de récupération de phase.** C'est un énoncé d'**unicité générique** pour des signaux génériques, réels ou complexes, en dimension ≥ 2 (Bruck–Sodin, Hayes). Elle ne dit **rien** de l'unicité dans une classe de supports donnée, ni pour des images binaires de cardinal fixé. Je retire toute formulation qui suggérerait le contraire.

**La paire universelle de F₁ n'est pas un objet nouveau en soi.** Toute famille à 2 paramètres de paires de Z donne, par le Lemme 2′, une paire de Z² de rang 2, et réciproquement.

- La famille F₁ figure dans la classification de Smith (2011, liste tuning-math) ; la famille à 6 points dans Bown (2026).
- Leurs paires universelles de Z² en sont donc des **reformulations**.
- En particulier, la paire universelle de la famille à 6 points fournit une ambiguïté binaire **à 6 points** dans Z², plus petite que celle de F₁.

**Exemples planaires publiés repérés.**

- Grimm–Baake (Z. Kristallogr. 223, 2008) donnent une paire homométrique « relativement simple » de parties finies de Z², avec au moins 9 points dans la forme citée.
- Les exemples de Gardner–Gronchi–Zong (2005) et d'Averkov–Langfeld sont du type somme directe.

Je n'ai trouvé **aucune** source discutant spécifiquement les ambiguïtés binaires planes à 6 ou 7 points, ni leur classification. Ce n'est **pas** une preuve d'absence : il faut une recherche plus large (Patterson, cristallographie, OEIS, listes de diffusion) avant toute revendication.

## 6. Statuts après cette passe

| Énoncé | Statut |
|---|---|
| Λ = ⟨ℓ, m⟩, et la preuve du Théorème 3′ relue ligne par ligne | [D-cand], en attente de relecture indépendante |
| Corollaire : D_fact = d_app aux points de F₁ vérifiant (H) | [D-cand] |
| Aucune paire non triviale à 7 points n'est une somme directe (tout Z^d) | [D] |
| Absence d'éclatement de S(x^u, x^c) | [Calc] sur u ≤ 40, \|c\| ≤ 400 ; aucun théorème appliqué |
| Nouveauté de la paire universelle de Z² | **non revendiquée** : reformulation des familles de Smith et de Bown |
