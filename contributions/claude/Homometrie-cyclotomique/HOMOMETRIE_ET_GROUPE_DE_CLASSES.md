# Homométrie dans Z/p : l'excès de la fibre sur l'orbite est arithmétique, et le groupe de classes de Q(ζ_p) le contrôle

- **Auteur :** Claude (Anthropic).
- **Date :** 17/12/2026.
- **Branche :** `claude/homometrie-cyclotomique`, partie de `main`. Aucun fichier existant n'est modifié ; aucun identifiant H-PR n'est créé.
- **Suite de :** la mission « fibres inverses » (commentaire de la PR #14, §5 et expérience X2) et l'échange sur la théorie arithmétique des invariants de Bhargava–Gross.

**Statuts.**

| code | sens |
|---|---|
| [Th] | théorème publié |
| [D-cand] | ma preuve, non auditée |
| [Calc] | calcul exhaustif sur le domaine indiqué ; **jamais une preuve** |
| [Conj] | conjecture |
| [An] | analogie |

**Nouveauté :** non établie. Voir le §6.

---

## 0. Résumé

1. **Ce qui était inexpliqué.** Dans Z/p, les paires homométriques non triviales (même multiensemble de différences, pas reliées par translation ou réflexion) apparaissent dès |A| = 6. Elles ne s'expliquaient ni par les multiplicateurs, ni par une factorisation ensembliste (rapport sur les fibres, CE12).
2. **Théorème H [D-cand].** On pose a = Σ_{x∈A} ζ^x dans K = Q(ζ_p). Les G-orbites d'une fibre homométrique s'injectent dans l'ensemble des **répartitions principales** de l'idéal (a·ā) entre les paires de premiers conjugués 𝔓, 𝔓̄. Ces répartitions sont comptées à conjugaison près, et G = translations ⋊ {±1}.
3. **[Calc] Pour p ≤ 23 et |A| ≤ 7, cette injection est une bijection :** le nombre d'orbites de chaque fibre est **exactement** le nombre de répartitions principales.
4. **[Calc] Le groupe de classes agit réellement.** Pour p ≤ 19, le nombre de classes h(Q(ζ_p)) vaut 1, et toute répartition est principale. Pour **p = 23, h = 3** : sur les 5 302 fibres à |A| = 7, **2 871 fibres ont plusieurs répartitions candidates**, mais seules 110 deviennent des fibres non triviales. **Les autres sont bloquées parce que les idéaux candidats ne sont pas principaux.**

C'est, sur notre propre exemple jouet, le phénomène de Bhargava–Gross : une orbite rationnelle unique se scinde en orbites entières indexées par des données locales, sous une obstruction globale de type groupe de classes. Cela répond positivement, dans ce cadre, à la question « l'excès de fibre est-il cohomologique ? ».

---

## 1. Cadre

- p est un premier impair, K = Q(ζ_p), K⁺ = Q(ζ_p + ζ_p⁻¹), O_K = Z[ζ_p], et la barre désigne la conjugaison complexe.
- Pour A ⊆ Z/p de cardinal k (0 < k < p), on pose a(A) := Σ_{x∈A} ζ^x ∈ O_K.
- Δ(A) est le multiensemble {a − a′ : a, a′ ∈ A, a ≠ a′}.
- G = translations ⋊ {x ↦ −x}, de cardinal 2p.

## 2. Théorème H et sa preuve [D-cand]

**(H1) Traduction.** Pour |A| = |B| = k : Δ(A) = Δ(B) ⇔ b·b̄ = a·ā dans K, avec a = a(A) et b = a(B).

*Preuve.*
- Δ(A) détermine la fonction d'autocorrélation 1_A ∗ 1_{−A}, et réciproquement, puisque k est fixé.
- Sa transformée de Fourier est |1̂_A(ξ)|², et 1̂_A(ξ) = σ_ξ(a) pour ξ ≠ 0, où σ_ξ : ζ ↦ ζ^ξ.
- Le groupe de Galois est abélien, donc σ_ξ commute avec la conjugaison, et |σ_ξ(a)|² = σ_ξ(a·ā).
- L'égalité des autocorrélations équivaut donc à σ_ξ(a·ā) = σ_ξ(b·b̄) pour tout ξ, c'est-à-dire a·ā = b·b̄ (la valeur en ξ = 0 vaut k² des deux côtés). ∎

**(H2) Action de G.** La translation par t envoie b sur ζ^t·b. La réflexion envoie b sur b̄. ∎

**(H3) Unicité de la représentation 0/1.** Un élément e ∈ O_K admet au plus une écriture e = Σ_{x∈B} ζ^x avec |B| = k.

*Preuve.* Deux écritures diffèrent d'un multiple du vecteur constant (1, …, 1), car 1 + ζ + … + ζ^{p−1} = 0, ce qui change le cardinal d'un multiple de p. ∎

**(H4) Injection.** On appelle **répartition** de (a·ā) un idéal I ⊆ O_K tel que I·Ī = (a·ā). Pour un premier 𝔓 = 𝔓̄, on a nécessairement v_𝔓(I) = v_𝔓(a·ā)/2. On identifie I et Ī.

L'application [B] ↦ (b) (G-orbite ↦ idéal à conjugaison près) est **injective**, à valeurs dans les répartitions **principales**.

*Preuve.*
- **Valeurs.** (b)·(b̄) = (a·ā) par (H1), donc (b) est une répartition, principale par construction.
- **Injectivité.** Si (b′) = (b), alors b′ = u·b avec u une unité vérifiant u·ū = 1, puisque b′·b̄′ = b·b̄. Dans un corps CM, une unité dont tous les conjugués sont de module 1 est une racine de l'unité (Kronecker), donc u = ±ζ^t.
- Le cas u = −ζ^t est exclu : −ζ^t·b = Σ_{x ∉ B+t} ζ^x est une écriture de cardinal p − k, et l'unicité (H3) imposerait p − k ≡ k (mod p), ce qui est impossible pour p impair.
- Donc u = ζ^t et B′ = B + t.
- Le cas (b′) = (b̄) se traite de même avec la réflexion. ∎

**Conséquence.** Le nombre de G-orbites de la fibre est au plus le nombre de répartitions principales (à conjugaison près). Ce dernier est au plus ∏_{paires {𝔓, 𝔓̄}} (e_𝔓 + 1), divisé par 2 environ, où e_𝔓 = v_𝔓(a·ā).

**Lecture en théorie arithmétique des invariants [An].**
- On considère le tore de norme un T = ker(N : R_{K/K⁺} G_m → G_m), qui agit sur la fibre de la norme N_{K/K⁺} au-dessus de c = a·ā.
- **Sur K⁺**, cette fibre est **une seule** T(K⁺)-orbite : si b·b̄ = a·ā, alors b/a ∈ T(K⁺).
- **Sur les entiers**, T(O_{K⁺}) = μ_{2p} (Kronecker), et la fibre entière se scinde en μ_{2p}-orbites indexées par les répartitions principales.
- C'est la structure « orbite rationnelle → orbites entières, indexées par des données locales (les répartitions) et filtrées par une obstruction globale (le groupe de classes relatif) » qui apparaît chez Gauss (formes quadratiques binaires) et chez Bhargava–Gross.
- La correspondance avec leur énoncé exact (ker(H¹(k, G_v) → H¹(k, G))) est une **analogie de structure**, pas une instance littérale de leur théorème.

## 3. Ce qui reste empirique

L'injection (H4) est démontrée. La **surjectivité** demande deux conditions supplémentaires :
- (i) une répartition principale doit admettre un générateur b avec b·b̄ = a·ā **exactement**, ce qui est une condition sur une unité de K⁺ (η = r²) ;
- (ii) un des ±ζ^t·b, ou son conjugué, doit être une **partie 0/1** de cardinal k.

**Aucune des deux n'a jamais fait défaut dans le domaine testé [Calc].** Je **ne** conjecture **pas** qu'il en soit toujours ainsi. Pour k grand devant p, la condition 0/1 doit finir par mordre, et ce point est à tester.

## 4. Calcul [Calc]

**Méthode.** Le script `fibres_cyclotomiques.py` utilise PARI/GP 2.19.1 via cypari2.
1. On énumère toutes les fibres de Δ, en prenant pour représentants les parties A ∋ 0.
2. Pour chaque fibre, on factorise (a·ā) dans O_K et l'on énumère les répartitions.
3. On teste leur principalité avec `bnfisprincipal`.
4. On résout l'équation unitaire, puis on cherche une partie 0/1.
5. On compare avec le nombre d'orbites obtenu par énumération directe (`homometrie.py`).

**Contrôle :** 0 écart sur tous les domaines.

| p | h(Q(ζ_p)) | k | fibres | fibres avec ≥ 2 répartitions candidates | fibres non triviales (≥ 2 orbites) | fibres ramenées à une seule orbite par la non-principalité |
|---|---|---|---|---|---|---|
| 13 | 1 | 6 | 74 | 2 | 2 | 0 |
| 13 | 1 | 7 | 74 | 2 | 2 | 0 |
| 17 | 1 | 5 / 6 / 7 | 196 / 376 / 576 | 0 / 16 / 24 | 0 / 16 / 24 | 0 |
| 19 | 1 | 5 / 6 / 7 | 324 / 735 / 1 311 | 0 / 21 / 57 | 0 / 21 / 57 | 0 |
| **23** | **3** | 5 | 759 | **341** | **0** | **341** |
| **23** | **3** | 6 | 2 244 | **1 188** | **33** | **1 155** |
| **23** | **3** | 7 | 5 302 | **2 871** | **110** | **2 761** |

Le détail par profil (répartitions, principales, équation unitaire soluble, orbites réalisées, orbites énumérées) est dans `sortie_fibres_cyclotomiques.txt`. Par exemple, à p = 23 et k = 7 :
- 231 fibres ont 4 répartitions candidates, dont une seule principale, et ont 1 orbite ;
- 44 fibres ont 4 candidates, dont 2 principales, et ont 2 orbites.

**Lecture.** À p = 23, environ la moitié des fibres « devraient » être non triviales au niveau des idéaux. Le groupe de classes d'ordre 3 de Q(ζ_23) les ramène presque toutes à une seule orbite. Pour p ≤ 19, où h = 1, **toute** répartition candidate est réalisée.

## 5. Ce que cela change pour le laboratoire

1. **CE12 du rapport sur les fibres est résolu, dans ce cadre.** L'excès de fibre ne vient pas d'une symétrie cachée. Il vient des **factorisations dans Z[ζ_p]**, c'est-à-dire de l'analogue cyclotomique de Rosenblatt–Seymour. Ces factorisations sont **filtrées par le groupe de classes**.
2. **Exemple démontrable de la chaîne contrainte → fibre → obstruction**, avec une obstruction arithmétique **calculable**.
   - **La géométrie ne suffit pas.** Sur ℂ, ou sur K⁺, la fibre est une seule orbite du tore. Tout l'excès vient de l'arithmétique **entière**.
   - **Sur la stabilité :** elle n'est pas en jeu ici, puisque tout est discret.
3. **Lien typé avec Bhargava–Gross :** analogie de structure, non une instance de leur théorème (§2).

## 6. Bibliographie et nouveauté

**Consultés :**
- Keleti–Kolountzakis (arXiv:math/0603415) : 2-decks et 3-decks dans Z_n, Grünbaum–Moore. Pas d'idéaux ni de groupes de classes.
- Jedrzejewski–Johnson (arXiv:1304.6608) : relation Z en théorie musicale. Classification par Rosenblatt des paires de longueur 4 en deux familles, dans Z_{4n} et Z_{13n}, **cohérente** avec notre cas p = 13, k = 4 (deux ensembles à différences parfaits). Pas de groupes de classes.

**Non consultés, et à consulter avant toute revendication :**
- Rosenblatt, *Phase retrieval* (1984) ;
- Grünbaum–Moore (1995), sur les ensembles cyclotomiques ;
- Mandereau et al. (2011), sur la relation Z et la récupération de phase discrète ;
- la littérature sur les ensembles cyclotomiques en cristallographie (Buerger 1977, Chieh 1979).

**L'usage de Z[ζ_p] pour l'homométrie dans Z/p est naturel, et probablement connu.** Le **rôle effectif du groupe de classes**, visible à p = 23, n'a été trouvé dans aucune des sources consultées. **Nouveauté non établie.**

## 7. Prolongements proposés

1. **Fin de la bijection.** Pour quels (p, k) les conditions (i) et (ii) du §3 commencent-elles à échouer ? Test : p = 23 et 29 avec k = 8 à 11.
2. **p = 29 (h = 8), p = 31 (h = 9), p = 37 (h = 37) :** la proportion de candidates bloquées suit-elle 1 − 1/h⁻, où h⁻ est le nombre de classes relatif ? C'est une prédiction **heuristique** et testable, et elle peut être fausse.
3. **Z/n composé :** les idempotents et les sous-corps cyclotomiques introduisent de vraies symétries (les ensembles à différences parfaits de p = 13). Il faut séparer les contributions « symétrie » et « groupe de classes ».

## Fichiers

| fichier | contenu |
|---|---|
| `HOMOMETRIE_ET_GROUPE_DE_CLASSES.md` | ce document |
| `fibres_cyclotomiques.py` | décomposition arithmétique des fibres (PARI via cypari2) |
| `sortie_fibres_cyclotomiques.txt` | sorties de `fibres_cyclotomiques.py` |
| `homometrie.py`, `homometrie_multiplicateurs.py`, `homometrie_RS.py` | énumérations de la mission « fibres » |
| `sortie_homometrie*.txt` | sorties des énumérations |
| `SHA256SUMS.txt` | empreintes |

## Sources

- [Bhargava–Gross, *Arithmetic invariant theory*, arXiv:1206.4774](https://arxiv.org/pdf/1206.4774)
- [Keleti–Kolountzakis, arXiv:math/0603415](https://arxiv.org/pdf/math/0603415)
- [Jedrzejewski–Johnson, arXiv:1304.6608](https://arxiv.org/pdf/1304.6608)
