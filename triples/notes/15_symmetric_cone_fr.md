# Non-réduction du cône homométrique symétrique

> *Working note in French. For the main result in English, see [note 01](01_main_note.md).*

Dec 22, 2026 · @Olivier Cedrati

Note d’une page destinée à un spécialiste de théorie des invariants. Pour un ensemble fini d’entiers symétrique, le cône tangent schématique du schéma d’homométrie est un produit fibré d’invariants du groupe {±1}, et son nilradical se calcule exactement. Nous demandons si ce résultat est connu, et comment l’étendre aux paires sans symétrie.

## Cadre et notations

Soient A et B deux ensembles de k entiers distincts, *homométriques* : leurs multiensembles de différences coïncident. Pour chaque longueur ℓ, on note A\_ℓ et B\_ℓ les paires d’indices (i < j) d’écart ℓ ; elles ont le même cardinal m\_ℓ.

Un déplacement est un couple (x, y) ∈ Q^k × Q^k, à translation près. Pour une paire e = (i, j), on pose δ\_e(x) = x\_j − x\_i, et pour 1 ≤ q ≤ m\_ℓ :

```latex
P_{\ell,q}(x,y)=\sum_{e\in A_\ell}\delta_e(x)^q-\sum_{f\in B_\ell}\delta_f(y)^q.
```

On note T le sous-espace défini par les P\_{ℓ,1} = 0, et I ⊂ Q\[T\] l’idéal engendré par les restrictions à T des P\_{ℓ,q} avec q ≥ 2. Le *cône* est C = Spec Q\[T\]/I ; on note J = √I, et l’on appelle *branches* les composantes de C, qui sont des sous-espaces linéaires de T.

**Fait utilisé (Théorème R du projet, preuve courte non publiée).** Le germe en (A, B) du schéma d’homométrie, défini par l’égalité des sommes de puissances des différences, est isomorphe au germe de C en 0. La preuve passe par l’unicité des factorisations unitaires sur un anneau local ; son lemme clé est vérifié en Lean 4.

**Cas symétrique.** On suppose A = B et A = c − A pour un entier c. La réflexion induit une involution e ↦ e’ des paires, qui respecte chaque classe A\_ℓ. On décompose x = s + p, où s est invariant par la réflexion et p anti-invariant ; de même, y = s’ + q. L’espace M des parties anti-invariantes est de dimension m = ⌊(k−1)/2⌋. Pour chaque classe ℓ, on pose G\_ℓ(p, p’) = Σ\_{e∈A\_ℓ} δ\_e(p) δ\_e(p’), qui est une forme bilinéaire symétrique sur M.

## Théorème et preuve

**Hypothèses.** (H1) C a exactement deux branches, la *copie* {s = s’, p = q} et le *reflet* {s = s’, p = −q}. (H2) Ces deux branches engendrent T. On a alors des coordonnées (s, p, q) sur T, avec dim T = c₀ + 2m, où c₀ est la dimension de l’intersection des deux branches (le *carrefour*).

**Théorème.** Sous (H1) et (H2), on pose I₀ = (p\_i p\_j − q\_i q\_j) dans Q\[s, p, q\].

1. On a toujours I ⊆ I₀.
2. On a I = I₀ si et seulement si les G\_ℓ engendrent Sym²(M\*). On dit alors que les longueurs voient toutes les formes quadratiques sur M.
3. Dans ce cas, C ≅ (M ×\_{M/±1} M) × A^{c₀}. Avec u = p − q et v = p + q, on a J = (u\_i v\_j), et le nilradical est

```latex
J/I\;\cong\;\Lambda^2(M^*)\otimes\mathbb{Q}[s]\,(-2),
```

un Q\[s\]-module libre de rang C(m,2), engendré en degré 2. En particulier, C n’est réduit que si m ≤ 1, c’est-à-dire k ≤ 4.

**Preuve.**

1. *Inclusion.* Comme A = B, on a P\_{ℓ,q} = F(s, p) − F(s, q), avec F(s, p) = Σ\_{e∈A\_ℓ} δ\_e(s + p)^q. La réflexion permute A\_ℓ, avec δ\_{e’}(s) = δ\_e(s) et δ\_{e’}(p) = −δ\_e(p). Donc F(s, −p) = F(s, p), c’est-à-dire F ∈ Q\[s\]\[p\]^{±1} = Q\[s\]\[p\_i p\_j\]. Pour tout polynôme g, la différence g(p\_i p\_j) − g(q\_i q\_j) est dans l’idéal engendré par les p\_i p\_j − q\_i q\_j. D’où I ⊆ I₀.
2. *Degré 2.* Les termes croisés en s·p s’annulent deux à deux sous la réflexion, si bien que P\_{ℓ,2} = G\_ℓ(p, p) − G\_ℓ(q, q). Les deux idéaux sont engendrés en degré 2 et I ⊆ I₀, donc I = I₀ équivaut à I₂ = (I₀)₂, c’est-à-dire à span(G\_ℓ) = Sym²(M\*).
3. *Nilradical.* On a (I₀)₂ = {symétriques en (u, v)}, alors que (u\_i v\_j) contient toutes les formes bilinéaires : le quotient en degré 2 est Λ²(M\*). En degré 3, les trois produits u\_i·S\_{jk}, u\_j·S\_{ik} et u\_k·S\_{ij} (où S désigne les générateurs symétriques) valent b + c, a + c et a + b, avec a = u\_i u\_j v\_k, b = u\_i u\_k v\_j et c = u\_j u\_k v\_i. En caractéristique 0, a, b et c sont donc dans I₀, et de même en échangeant u et v. Ainsi (u, v)·J₀ ⊆ I₀. Enfin J₀ = (u) ∩ (v) est radical, et V(I₀) = V(J₀), ce qui donne J₀ = √I₀. L’extension par Q\[s\] est plate et préserve la réduction. ∎

Les deux étapes algébriques (annulation des termes croisés, et intersection triviale du span des matrices symétriques avec les matrices antisymétriques en caractéristique 0) compilent en Lean 4 avec Mathlib, sans sorry. Le reste de la preuve n’est pas formalisé.

## Vérifications, exemple et limites

**Exemple.** Pour A = {0, 1, 2, 3, 4}, on a k = 5, m = 2, c₀ = 2 et dim T = 6, avec deux branches de dimension 4. Trois longueurs seulement apparaissent au moins deux fois : elles donnent 3 quadriques, alors que l’idéal des deux branches en contient 4 en degré 2. La quadrique manquante est un multiple de p₁q₂ − p₂q₁. La dimension de J/I vaut 1, 2, 3 en degrés 2, 3, 4, comme le prédit la formule C(2,2)·C(d−1, 1).

**Calculs exacts (sur Q, rangs entiers et Singular).**

- Pour 361 ensembles symétriques de 3 à 9 points vérifiant (H1) et (H2), les dimensions de I₂ et de J₂ prédites sont exactes dans tous les cas.
- Le défaut vaut C(m,2) dans 357 cas. Dans les 4 autres, les G\_ℓ n’engendrent pas Sym²(M\*), et il manque une quadrique de plus.
- La croissance C(m,2)·C(d−2+c₀−1, c₀−1) est vérifiée jusqu’au degré 4 sur 4 cas. Le modèle I₀ est vérifié par Singular pour m = 1 à 4.

**Contexte, pour les vraies paires (A ≠ B).** Parmi 100 cônes non triviaux (au moins 3 branches), aucun n’a ses branches de même dimension. Aucun n’est donc localement un produit fibré V ×\_{V/G} V par un groupe linéaire fini, dont toutes les composantes seraient des graphes de même dimension.

**Limites.**

- La nouveauté n’est pas établie. Le calcul de J/I pour −Id est élémentaire, et il est peut-être connu.
- La littérature n’a été lue qu’en partie : Dufresne (2009), Dufresne–Jeffries, Domokos (2026), Edidin–Katz (2025), et le résumé de Bandeira et coauteurs.
- La plupart des paires de nos corpus sont construites sous la forme U + V et U − V, donc peu représentatives de toutes les paires homométriques.
- Les calculs sont faits par des outils d’IA ; ils sont reproductibles, avec des empreintes SHA-256, mais n’ont pas encore été relus par un humain.

## Questions posées au lecteur

1. **Le calcul est-il connu ?** Pour −Id agissant sur V = Q^m, le nilradical de k\[V\] ⊗*⁠{k\[V\]^{±1}} k\[V\] est Λ²(V\*), concentré en degré 2. Existe-t-il une référence pour ce fait, ou pour le résultat plus général suivant : pour G fini en caractéristique 0, V ×*{V/G} V est réduit si et seulement si G est engendré par des réflexions ? Le sens « réflexions ⇒ réduit » découle de Chevalley–Shephard–Todd. Le sens inverse est vérifié sur six groupes qui ne sont pas des groupes de réflexions (−Id en dimensions 2 et 3, diag(−1, −1, 1), C₃, C₄, V₄).
2. **Un cadre sans groupe ?** Pour les vraies paires homométriques, le cône est un produit fibré de l’application « configuration ↦ différences », sans groupe sous-jacent. Existe-t-il une théorie qui prédise sa non-réduction à partir de la combinatoire des branches ? Dans un cas à 16 points, à trois branches de dimensions 6, 4 et 3, le nilradical est porté par un sous-espace de dimension 3, qui n’est l’intersection d’aucune famille de branches.

---

Auteur principal et responsable scientifique : Olivier Cedrati. Co-contributeurs IA : Claude (Anthropic) et ChatGPT (OpenAI). Scripts, certificats et preuves Lean disponibles sur demande.
