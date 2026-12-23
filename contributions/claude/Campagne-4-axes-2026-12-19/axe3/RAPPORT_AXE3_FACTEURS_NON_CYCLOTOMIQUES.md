# Axe 3 : facteurs non cyclotomiques de S(x^u, x^c), avec pgcd(u, c) = 1

*Date : 19/12/2026. Rapport indépendant.*

**Notations.** a(y) = (1 + y)(1 + y²) et b(y) = 1 + y + y², de sorte que S(y, z) = a(y) + z·b(y). On pose S_v(x) = S(x^u, x^c).

## 1. Facteurs réciproques non cyclotomiques : il n'y en a **aucun** [D, élémentaire]

**Lemme R.** Pour (u, c) admissible, tout facteur irréductible réciproque de S_v (autre que x) est cyclotomique.

*Preuve.*

1. Les polynômes a et b sont réciproques : a(1/y) = y⁻³ a(y) et b(1/y) = y⁻² b(y). Ils sont premiers entre eux. (Vérifié exactement, `reciproques_cyclotomiques.py`.)
2. Soit α une racine d'un facteur réciproque. Alors 1/α est aussi racine. On a donc a(α^u) + α^c b(α^u) = 0. En multipliant la relation en 1/α par α^{3u}, on obtient aussi a(α^u) + α^{u−c} b(α^u) = 0.
3. Par soustraction : (α^c − α^{u−c})·b(α^u) = 0.
4. Si b(α^u) = 0, la première relation donne a(α^u) = 0, ce qui contredit pgcd(a, b) = 1. Donc **α^{2c−u} = 1**.
5. On a 2c ≠ u, sauf pour (u, c) = (2, 1), qui est le rapport **trivial** t = 1/2, exclu. α est donc une racine de l'unité. ∎

**Lemme T (points de torsion) [D, élémentaire ; remplace le recours à Beukers–Smyth de la suite 4b].**

*Énoncé.* Les points de torsion (y, w) de S = 0 sont exactement (ζ, ζ⁴), pour ζ racine primitive 7-ième.

*Preuve.*

1. Si y et w sont des racines de l'unité, alors |w| = 1, donc |a(y)| = |b(y)|.
2. Pour |y| = 1, on a |a(y)|² = a(y) a(1/y) = y⁻³ a(y)² et |b(y)|² = y⁻² b(y)². La condition équivaut donc à **a(y)² − y·b(y)² = 0**.
3. Or **a² − y b² = Φ₇(y)** (identité exacte, vérifiée). Donc y est une racine primitive 7-ième.
4. On a alors w = −a(y)/b(y) = y⁴, puisque S(y, y⁴) = Φ₇(y). ∎

**Corollaire [D].** Pour (u, c) admissible avec pgcd(u, c) = 1, la partie réciproque de S_v est **Φ₇ si c ≡ 4u (mod 7), et 1 sinon**.

- **Démonstration.** Une racine α d'ordre n donne le point de torsion (α^u, α^c). Il est d'ordre 7 sur chaque coordonnée. Si n = 7m, alors m divise u et m divise c, donc m = 1.
- **Contrôle [Calc].** gcd(S_v, S_v^#) a été calculé avec PARI sur 11 022 couples admissibles (u ≤ 30, |c| ≤ 300) : **0 écart**. La multiplicité de Φ₇ y vaut 1 ; elle n'est pas démontrée en général.

## 2. Éclatement de la partie non réciproque : réduction exacte à un problème d'homométrie [D]

**Proposition L (astuce de Ljunggren).** Soit f un polynôme 0/1 à k termes. Les deux énoncés suivants sont équivalents :

- la partie non réciproque de f est réductible ;
- supp f possède un partenaire homométrique **non trivial**.

*Preuve.*

- **(⇐)** C'est Rosenblatt–Seymour : si la partie non réciproque n'avait qu'un facteur, le partenaire serait trivial (Lemme 1, PR #23).
- **(⇒)** Notons N la partie non réciproque.
  1. **Choix d'un facteur.** Il existe un facteur irréductible h de N tel que N/h ne soit pas réciproque. En effet, si N/h était réciproque pour tout h, l'unicité de la factorisation forcerait N = h^m, avec m ≥ 2, et alors N/h = h^{m−1} ne serait pas réciproque, contradiction.
  2. **Le candidat.** On pose w = f·h^#/h. Alors w w^# = f f^#, donc ‖w‖² = ‖f‖² = k. De plus, w(1) = f(1) = k.
  3. **w est 0/1 à k termes.** On a Σ w_i = Σ w_i² = k avec des w_i entiers, ce qui force w_i ∈ {0, 1}.
  4. **Le partenaire est non trivial.** w ≠ ±x^j f, car h n'est pas réciproque. Et w ≠ ±x^j f^#, car N/h n'est pas réciproque. ∎

**Statut bibliographique.** C'est l'idée de Ljunggren (1960, Math. Scand. 8, 65–70 ; référence vérifiée sur la notice de l'éditeur, contenu non relu). Elle est reprise sous diverses formes par Filaseta et coauteurs (Filaseta–Kalogirou, arXiv:2508.12242, Lemme 2, consulté). L'équivalence est vraisemblablement connue : **aucune nouveauté revendiquée**.

**Application.** On applique la Proposition L à f = S_v, dont le support est

**Q(u, c) = u{0, 1, 2, 3} ∪ (c + u{0, 1, 2})**.

On obtient :

> **la partie non réciproque de S(x^u, x^c) éclate ⇔ Q(u, c) est non trivialement homométrique.**

## 3. Conséquences effectives

| Résultat | Statut | Source |
|---|---|---|
| Il n'y a jamais d'éclatement pour diam Q(u, c) ≤ 112 (2 981 couples) | **[D]** : Proposition L, plus la liste z7b, **exhaustive** jusqu'au diamètre 112 (PR #21) | `Q_vs_z7b.py` |
| Q(u, c) n'est **jamais** un ensemble de F₁ (A ou B, à translation et réflexion près) ni une dilatation d'un des 5 sporadiques | [D] : systèmes linéaires exacts sur les 7! bijections × 2 signes × 2 (ou × 10 formes sporadiques) ; aucune solution avec u ≠ 0. Contrôles positifs : F₁A contre F₁A et F₁A contre F₁B retrouvent les identités, avec des espaces de dimension 2 | `ljunggren_Q.py` |
| **Si** toute paire non triviale à 7 points de Z est dans F₁ ou est une dilatation d'un sporadique (conjecture de classification), **alors** la partie non réciproque de S(x^u, x^c) est irréductible pour **tous** les (u, c) admissibles | [D] conditionnel à la classification [Conj] | Proposition L + ligne précédente |
| Aucun éclatement pour u ≤ 40, \|c\| ≤ 400 | [Calc] | PR #27 |

**Remarque structurelle.** La paire universelle de Q(u, c) dans Z² n'est pas homométrique, car S est irréductible dans Z[y, z]. Un éclatement ne pourrait donc se produire qu'en des points **isolés** du plan (u, c). Ce serait une nouvelle paire homométrique rigide (une nouvelle « sporadique »), ou un point d'une autre famille.

**Le problème de l'éclatement de S et celui de la classification des paires à 7 points sont donc équivalents sur cette famille.** C'est la réponse précise à la question « peut-on obtenir des critères effectifs en fonction de (u, c) ? ».

## 4. Les théorèmes de Schinzel : énoncé exact et hypothèses

**Théorème (Schinzel, 1969, Th. 2 ; Schinzel, 2000, Th. 74 ; forme citée par Sawin–Shusterman–Stoll, Th. 1.2) [Lit : vérifié sur l'article de Sawin–Shusterman–Stoll ; Schinzel non relu directement].**

*Cadre.* Soient c, d ∈ Z[x] avec c(0), d(0) ≠ 0, et f_N = x^N c(x⁻¹) + d(x), pour N > deg c + deg d.

*Hypothèses.*

- pgcd(c, d̃) = 1 ;
- c ≠ ±d ;
- le couple (c, d) n'est pas « capellien ».

*Conclusion.* Il existe N₀(c, d) tel que, pour N > N₀, la partie non réciproque de f_N soit irréductible. Les auteurs mentionnent aussi des corollaires : partie non cyclotomique irréductible pour N grand, et ensemble des N exceptionnels effectivement calculable (fini, plus des progressions arithmétiques).

**Vérification des hypothèses dans notre cas (u fixé).** On a S_v = x^c b(x^u) + a(x^u) = x^N c₀(x⁻¹) + d₀(x), avec N = c + 2u, c₀(x) = b(x^u) (réciproque) et d₀(x) = a(x^u).

| Hypothèse | Vérification | Statut |
|---|---|---|
| c₀(0) = d₀(0) = 1 | immédiat | ✔ |
| pgcd(c₀, d̃₀) = pgcd(b(x^u), a(x^u)) = 1 | une racine commune donnerait une racine commune de a et b | ✔ [D] |
| c₀ ≠ ±d₀ | degrés 2u et 3u | ✔ |
| non capellien | −d₀/c₀(x⁻¹) est, à un monôme près, −a(x^u)/b(x^u) ; numérateur et dénominateur sont sans facteur carré et premiers entre eux, donc ce n'est ni une puissance p-ième, ni 4 fois une puissance quatrième | ✔ [D, à relire] |
| N > deg c₀ + deg d₀ | c > 3u, c'est-à-dire t > 3 ; le cas t < −2 s'y ramène par la symétrie σ₁ (t ↦ 1 − t) | ✔ hors d'une bande |

**Ce que cela donne.** Pour **chaque u fixé**, la partie non réciproque de S_v est irréductible pour c > N₀(u). Les c exceptionnels forment un ensemble fini, plus des progressions arithmétiques. Les progressions correspondent au facteur cyclotomique, ce qui est **cohérent** avec c ≡ 4u (mod 7).

**Ce que cela ne donne pas.**

- Aucune uniformité en u : N₀ dépend de u.
- La bande −2u < c < 3u n'est pas couverte.
- Les bornes explicites de Schinzel (1969) sont astronomiques : on ne les a **pas** évaluées.

## 5. Bilan

| Question | Réponse | Statut |
|---|---|---|
| Facteurs réciproques non cyclotomiques ? | **Aucun** | [D] |
| Facteurs cyclotomiques ? | Φ₇ ⇔ c ≡ 4u (mod 7) | [D] (élémentaire) |
| Quand la partie non réciproque éclate-t-elle ? | ⇔ Q(u, c) non trivialement homométrique | [D] |
| Éclatement pour diam ≤ 112 ? | Jamais | [D] (avec z7b) |
| Éclatement en général ? | Jamais, **si** la classification des paires à 7 points est vraie | [D] conditionnel |
| Inconditionnel pour c grand, u fixé | Oui (Schinzel) | [Lit], hypothèses vérifiées |
| Inconditionnel et uniforme | **ouvert** | — |
