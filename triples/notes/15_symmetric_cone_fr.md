# Non-réduction du cône homométrique symétrique

> *Working note in French. For the main result in English, see [note 01](01_main_note.md).*

Dec 22, 2026 · @Olivier Cedrati

Note d’une page destinée à un spécialiste de théorie des invariants. Pour un ensemble fini d’entiers symétrique, le cône tangent schématique du schéma d’homométrie est un produit fibré d’invariants du groupe $\lbrace\pm1\rbrace$, et son nilradical se calcule exactement. Nous demandons si ce résultat est connu, et comment l’étendre aux paires sans symétrie.

## Cadre et notations

Soient $A$ et $B$ deux ensembles de $k$ entiers distincts, *homométriques* : leurs multiensembles de différences coïncident. Pour chaque longueur $\ell$, on note $A_{\ell}$ et $B_{\ell}$ les paires d’indices $(i \lt j)$ d’écart $\ell$ ; elles ont le même cardinal $m_{\ell}$.

Un déplacement est un couple $(x, y) \in Q^{k} \times Q^{k}$, à translation près. Pour une paire $e = (i, j)$, on pose $\delta_{e}(x) = x_{j} - x_{i}$, et pour $1 \le q \le m_{\ell}$ :

```math
P_{\ell,q}(x,y)=\sum_{e\in A_\ell}\delta_e(x)^q-\sum_{f\in B_\ell}\delta_f(y)^q.
```

On note $T$ le sous-espace défini par les $P_{\ell,1} = 0$, et $I \subset Q[T]$ l’idéal engendré par les restrictions à $T$ des $P_{\ell,q}$ avec $q \ge 2$. Le *cône* est $C = \mathrm{Spec} Q[T]/I$ ; on note $J = \surd I$, et l’on appelle *branches* les composantes de $C$, qui sont des sous-espaces linéaires de $T$.

**Fait utilisé (Théorème R du projet, preuve courte non publiée).** Le germe en $(A, B)$ du schéma d’homométrie, défini par l’égalité des sommes de puissances des différences, est isomorphe au germe de $C$ en 0. La preuve passe par l’unicité des factorisations unitaires sur un anneau local ; son lemme clé est vérifié en Lean 4.

**Cas symétrique.** On suppose $A = B$ et $A = c - A$ pour un entier $c$. La réflexion induit une involution $e \mapsto e'$ des paires, qui respecte chaque classe $A_{\ell}$. On décompose $x = s + p$, où $s$ est invariant par la réflexion et $p$ anti-invariant ; de même, $y = s' + q$. L’espace $M$ des parties anti-invariantes est de dimension $m = \lfloor(k-1)/2\rfloor$. Pour chaque classe $\ell$, on pose $G_{\ell}(p, p') = \sum_{e\in A_{\ell}} \delta_{e}(p) \delta_{e}(p')$, qui est une forme bilinéaire symétrique sur $M$.

## Théorème et preuve

**Hypothèses.** (H1) $C$ a exactement deux branches, la *copie* $\lbrace s = s', p = q\rbrace$ et le *reflet* $\lbrace s = s', p = -q\rbrace$. (H2) Ces deux branches engendrent $T$. On a alors des coordonnées $(s, p, q)$ sur $T$, avec $\dim T = c_{0} + 2m$, où $c_{0}$ est la dimension de l’intersection des deux branches (le *carrefour*).

**Théorème.** Sous (H1) et (H2), on pose $I_{0} = (p_{i} p_{j} - q_{i} q_{j})$ dans $Q[s, p, q]$.

1. On a toujours $I \subseteq I_{0}$.
2. On a $I = I_{0}$ si et seulement si les $G_{\ell}$ engendrent $\mathrm{Sym}^{2}(M^{\ast})$. On dit alors que les longueurs voient toutes les formes quadratiques sur $M$.
3. Dans ce cas, $C \cong (M \times_{M/\pm1} M) \times A^{c_{0}}$. Avec $u = p - q$ et $v = p + q$, on a $J = (u_{i} v_{j})$, et le nilradical est

```math
J/I\;\cong\;\Lambda^2(M^*)\otimes\mathbb{Q}[s]\,(-2),
```

un $Q[s]$-module libre de rang $C(m,2)$, engendré en degré 2. En particulier, $C$ n’est réduit que si $m \le 1$, c’est-à-dire $k \le 4$.

**Preuve.**

1. *Inclusion.* Comme $A = B$, on a $P_{\ell,q} = F(s, p) - F(s, q)$, avec $F(s, p) = \sum_{e\in A_{\ell}} \delta_{e}(s + p)^{q}$. La réflexion permute $A_{\ell}$, avec $\delta_{e'}(s) = \delta_{e}(s)$ et $\delta_{e'}(p) = -\delta_{e}(p)$. Donc $F(s, -p) = F(s, p)$, c’est-à-dire $F \in Q[s][p]^{\pm1} = Q[s][p_{i} p_{j}]$. Pour tout polynôme $g$, la différence $g(p_{i} p_{j}) - g(q_{i} q_{j})$ est dans l’idéal engendré par les $p_{i} p_{j} - q_{i} q_{j}$. D’où $I \subseteq I_{0}$.
2. *Degré 2.* Les termes croisés en $s\cdot p$ s’annulent deux à deux sous la réflexion, si bien que $P_{\ell,2} = G_{\ell}(p, p) - G_{\ell}(q, q)$. Les deux idéaux sont engendrés en degré 2 et $I \subseteq I_{0}$, donc $I = I_{0}$ équivaut à $`I_{2} = (I_{0})_{2}`$, c’est-à-dire à $\mathrm{span}(G_{\ell}) = \mathrm{Sym}^{2}(M^{\ast})$.
3. *Nilradical.* On a $`(I_{0})_{2}`$ = {symétriques en $(u, v)$}, alors que $(u_{i} v_{j})$ contient toutes les formes bilinéaires : le quotient en degré 2 est $\Lambda^{2}(M^{\ast})$. En degré 3, les trois produits $u_{i}\cdot S_{jk}$, $u_{j}\cdot S_{ik}$ et $u_{k}\cdot S_{ij}$ (où $S$ désigne les générateurs symétriques) valent $b + c$, $a + c$ et $a + b$, avec $a = u_{i} u_{j} v_{k}$, $b = u_{i} u_{k} v_{j}$ et $c = u_{j} u_{k} v_{i}$. En caractéristique 0, $a$, $b$ et $c$ sont donc dans $I_{0}$, et de même en échangeant $u$ et $v$. Ainsi $(u, v)\cdot J_{0} \subseteq I_{0}$. Enfin $J_{0} = (u) \cap (v)$ est radical, et $V(I_{0}) = V(J_{0})$, ce qui donne $J_{0} = \surd I_{0}$. L’extension par $Q[s]$ est plate et préserve la réduction. ∎

Les deux étapes algébriques (annulation des termes croisés, et intersection triviale du span des matrices symétriques avec les matrices antisymétriques en caractéristique 0) compilent en Lean 4 avec Mathlib, sans sorry. Le reste de la preuve n’est pas formalisé.

## Vérifications, exemple et limites

**Exemple.** Pour $A = \lbrace0, 1, 2, 3, 4\rbrace$, on a $k = 5$, $m = 2$, $c_{0} = 2$ et $\dim T = 6$, avec deux branches de dimension 4. Trois longueurs seulement apparaissent au moins deux fois : elles donnent 3 quadriques, alors que l’idéal des deux branches en contient 4 en degré 2. La quadrique manquante est un multiple de $p_{1}q_{2} - p_{2}q_{1}$. La dimension de $J/I$ vaut 1, 2, 3 en degrés 2, 3, 4, comme le prédit la formule $C(2,2)\cdot C(d-1, 1)$.

**Calculs exacts (sur $Q$, rangs entiers et Singular).**

- Pour 361 ensembles symétriques de 3 à 9 points vérifiant (H1) et (H2), les dimensions de $I_{2}$ et de $J_{2}$ prédites sont exactes dans tous les cas.
- Le défaut vaut $C(m,2)$ dans 357 cas. Dans les 4 autres, les $G_{\ell}$ n’engendrent pas $\mathrm{Sym}^{2}(M^{\ast})$, et il manque une quadrique de plus.
- La croissance $C(m,2)\cdot C(d-2+c_{0}-1, c_{0}-1)$ est vérifiée jusqu’au degré 4 sur 4 cas. Le modèle $I_{0}$ est vérifié par Singular pour $m = 1$ à 4.

**Contexte, pour les vraies paires $(A \ne B)$.** Parmi 100 cônes non triviaux (au moins 3 branches), aucun n’a ses branches de même dimension. Aucun n’est donc localement un produit fibré $V \times_{V/G} V$ par un groupe linéaire fini, dont toutes les composantes seraient des graphes de même dimension.

**Limites.**

- La nouveauté n’est pas établie. Le calcul de $J/I$ pour −Id est élémentaire, et il est peut-être connu.
- La littérature n’a été lue qu’en partie : Dufresne (2009), Dufresne–Jeffries, Domokos (2026), Edidin–Katz (2025), et le résumé de Bandeira et coauteurs.
- La plupart des paires de nos corpus sont construites sous la forme $U + V$ et $U - V$, donc peu représentatives de toutes les paires homométriques.
- Les calculs sont faits par des outils d’IA ; ils sont reproductibles, avec des empreintes SHA-256, mais n’ont pas encore été relus par un humain.

## Questions posées au lecteur

1. **Le calcul est-il connu ?** Pour −Id agissant sur $V = Q^{m}$, le nilradical de $k[V] \otimes_{k[V]^{\pm1}} k[V]$ est $\Lambda^{2}(V^{\ast})$, concentré en degré 2. Existe-t-il une référence pour ce fait, ou pour le résultat plus général suivant : pour $G$ fini en caractéristique 0, $V \times_{V/G} V$ est réduit si et seulement si $G$ est engendré par des réflexions ? Le sens « réflexions ⇒ réduit » découle de Chevalley–Shephard–Todd. Le sens inverse est vérifié sur six groupes qui ne sont pas des groupes de réflexions (−Id en dimensions 2 et 3, diag($-1$, $-1$, 1), $C_{3}$, $C_{4}$, $V_{4}$).
2. **Un cadre sans groupe ?** Pour les vraies paires homométriques, le cône est un produit fibré de l’application « configuration ↦ différences », sans groupe sous-jacent. Existe-t-il une théorie qui prédise sa non-réduction à partir de la combinatoire des branches ? Dans un cas à 16 points, à trois branches de dimensions 6, 4 et 3, le nilradical est porté par un sous-espace de dimension 3, qui n’est l’intersection d’aucune famille de branches.

---

Auteur principal et responsable scientifique : Olivier Cedrati. Co-contributeurs IA : Claude (Anthropic) et ChatGPT (OpenAI). Scripts, certificats et preuves Lean disponibles sur demande.
