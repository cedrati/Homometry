# Produit fibré réduit et groupes de réflexions

> *Working note in French. For the main result in English, see [note 01](01_main_note.md).*

Dec 22, 2026 · @Olivier Cedrati

Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).

**Statut.** Preuve rédigée par Claude, non relue par un humain. Elle utilise trois résultats classiques cités de mémoire. Le cas SL(2,5) est vérifié par calcul exact, et le noyau algébrique de l’étape 3 est vérifié en Lean, hors de la CI du dépôt. Aucun énoncé antérieur identique n’a été trouvé, mais la recherche s’est limitée à quelques requêtes et à des extraits.

## Énoncé

Soit $k$ un corps algébriquement clos de caractéristique 0, $G$ un sous-groupe fini de GL($V$), $S = k[V]$ et $B = S^{G}$ l’anneau des invariants. On note $A$ l’anneau du produit fibré de $V$ avec lui-même au-dessus de $V/G$ :

```math
A=S\otimes_B S=k[V\times_{V/G}V]
```

**Théorème.** $A$ est réduit si et seulement si $G$ est engendré par des réflexions (éléments fixant un hyperplan).

**Corollaire (support de la boue).** $A$ est non réduit au point $(p, gp)$ si et seulement si le stabilisateur $G_{p}$ n’est pas engendré par des réflexions.

Le corollaire corrige une conjecture antérieure, qui plaçait la boue sur les points fixes des éléments qui ne sont pas des réflexions. Dans $S_{3}$, un 3-cycle n’est pas une réflexion, et pourtant il n’y a aucune boue.

## Deux faits préliminaires

- L’ensemble sous-jacent est la réunion des graphes $y = gx$. Un élément de $A$ est donc nilpotent si et seulement s’il s’annule sur tous ces graphes.
- Si $M$ est un facteur direct de $S$ comme $B$-module, alors $M \otimes_{B} M$ est un facteur direct de $A$.

## Sens facile

Si $G$ est engendré par des réflexions, $B$ est un anneau de polynômes et $S$ est libre sur $B$ (Chevalley–Shephard–Todd). Alors $A$ est de Cohen–Macaulay et génériquement réduit, donc réduit.

## Réciproque

On suppose que $G$ n’est pas engendré par des réflexions et on construit un nilpotent non nul.

### Étape 1 : éliminer les réflexions

Soit $H$ le sous-groupe engendré par les réflexions de $G$. Il est normal et distinct de $G$. L’anneau $P = S^{H}$ est un anneau de polynômes, sur lequel $\Gamma = G/H$ agit linéairement pour un bon choix de générateurs homogènes.

- $S$ est libre sur $P$, donc $A$ est fidèlement plat sur $P \otimes_{B} P$. Si $P \otimes_{B} P$ n’est pas réduit, $A$ ne l’est pas non plus.
- $\Gamma$ ne contient aucune réflexion. Si $gH \ne H$ fixait un diviseur de $V/H$, un élément $h^{-1}g$ fixerait un hyperplan de $V$. Ce serait une réflexion, donc un élément de $H$, ce qui est contradictoire.

### Étape 2 : se ramener à une action libre hors de l’origine

On choisit un point $p$ dont le stabilisateur $\Gamma_{p}$ est non trivial et minimal. Près de $(p, p)$, le produit fibré pour $\Gamma_{p}$ est étale sur celui pour $\Gamma$, donc il suffit de traiter $\Gamma_{p}$.

On écrit $V/H$ = (partie fixe) × $W$. Par minimalité, $\Gamma_{p}$ agit librement sur $W$ privé de 0. Comme $\Gamma$ ne contient pas de réflexion, $\dim W \ge 2$. On note désormais $\Gamma$ ce groupe, $S = k[W]$ et $B = S^{\Gamma}$.

### Étape 3 : Γ possède un caractère non trivial χ

Soit $M$ le $B$-module des semi-invariants de caractère $\chi$.

- $M$ n’est pas engendré par un seul élément $f$. En effet, en tout point $p \ne 0$, l’orbite est libre et une moyenne fournit un élément de $M$ non nul en $p$. Donc $f$ ne s’annulerait qu’en 0 au plus. Comme $\dim W \ge 2$, $f$ serait constant et $\chi$ trivial.
- Soient donc $m_{1}$ et $m_{2}$ deux générateurs minimaux distincts. L’élément suivant s’annule sur chaque graphe, car les deux termes y sont multipliés par le même $\chi(g)$.

```math
m_1(x)\,m_2(y)-m_2(x)\,m_1(y)
```

Il est non nul dans $M \otimes_{B} M$, puisqu’il est non nul après réduction modulo les invariants de degré positif. C’est un nilpotent non nul.

### Étape 4 : Γ n’a aucun caractère non trivial

$\Gamma$ est alors parfait et agit librement hors de 0. D’après Zassenhaus, le seul groupe non trivial de ce type est SL(2,5), le groupe binaire de l’icosaèdre. Ses représentations irréductibles sans point fixe sont les deux représentations de dimension 2. Donc $W = U \oplus W'$ avec $\dim U = 2$.

**Réduction à $U$.** On gradue $k[W]$ par le degré en les variables de $W'$. La partie de degré 0 de $A$ est exactement $k[U] \otimes_{k[U]^{\Gamma}} k[U]$. C’est un sous-anneau de $A$, donc un nilpotent trouvé pour $U$ convient pour $W$.

**Cas de $U$.** Les invariants de Klein $f$, $H$, $T$ ont pour degrés 12, 20 et 30. Le module des covariants à valeurs dans $U$ a quatre générateurs minimaux, de degrés 1, 11, 19 et 29 :

```math
e=(x_1,x_2),\qquad m_F=(\partial_2F,\,-\partial_1F)\quad (F=f,H,T)
```

Avec la normalisation $T = \partial_{1}f \partial_{2}H - \partial_{2}f \partial_{1}H$, les déterminants valent :

```math
m_f\wedge m_H=T,\qquad e\wedge m_T=-30\,T
```

L’élément suivant s’annule donc sur tous les graphes :

```math
30\,(m_f\otimes m_H-m_H\otimes m_f)+(e\otimes m_T-m_T\otimes e)
```

Il est non nul, car les quatre générateurs sont minimaux. C’est un nilpotent de degré 30, ce qui achève la preuve.

## Preuve du corollaire

Près de $(p, gp)$, la translation par $g$ ramène à $(p, p)$. Là, le produit fibré pour $G_{p}$ est étale sur celui pour $G$. Le théorème appliqué à $G_{p}$ conclut, car le produit fibré pour $G_{p}$ est un cône : il est réduit partout dès qu’il l’est à l’origine.

## Vérification par calcul exact

Calcul Singular sur $\mathbb{Q}$, pour SL(2,5) en dimension 2 :

- l’idéal engendré par $f(x) - f(y)$, $H(x) - H(y)$ et $T(x) - T(y)$ a pour dimension 2 et pour multiplicité 120, l’ordre du groupe ;
- les quatre composantes de l’élément ci-dessus, de degré 30, ne sont pas dans cet idéal ;
- leurs carrés y sont.

Ce calcul confirme l’étape 4 dans le cas de $U$. Il ne vérifie pas les étapes 1 à 3.

## Vérification en Lean

Le fichier Etape3.lean compile avec Lean 4.37.0 et Mathlib b19a33db, sans `sorry`, avec les seuls axiomes propext, Classical.choice et Quot.sound. Le cadre est plus général que celui du texte : $G$ est un groupe fini agissant sur un anneau commutatif $S$, $B$ est l’anneau des invariants et l’ordre de $G$ est inversible dans $B$.

| Théorème Lean | Ce qu’il établit |
| --- | --- |
| `nilpotent_of_graphes` | un élément de $A$ nul sur tous les graphes est nilpotent, d’exposant au plus l’ordre de $G$ |
| `graphe_antisym` | l’élément de l’étape 3 est nul sur tous les graphes |
| `antisym_ne_zero` | il est non nul si $m_{1}$ et $m_{2}$ sont indépendants modulo un idéal maximal de $B$ |
| `not_isReduced` | sous ces hypothèses, $A$ n’est pas réduit |

**Preuve du premier théorème.** Soit $x$ un élément nul sur tous les graphes. On forme le produit des $T - g\cdot x$, où $g$ agit sur le second facteur. Ses coefficients sont invariants à droite, donc de la forme $s \otimes 1$, où $s$ est leur valeur sur la diagonale. Ce polynôme vaut donc $T$ à la puissance $\lvert G\rvert$. En $T = x$, on obtient que $x$ à la puissance $\lvert G\rvert$ est nul.

**Non formalisé.** L’existence de $m_{1}$ et $m_{2}$ (premier point de l’étape 3), les étapes 1, 2 et 4, le sens facile et le corollaire.

## Points à faire relire

1. L’étape 2 : l’argument étale et le choix du stabilisateur minimal.
2. L’étape 4 : la citation exacte du théorème de Zassenhaus et la liste des représentations de SL(2,5) sans point fixe.
3. L’antériorité. Dufresne définit le schéma séparant comme la version réduite de $V \times_{V/G} V$ ([article](https://ora.ox.ac.uk/objects/uuid:78669266-be97-456e-9ae0-a778e1878f2b/files/m4d592b46e94908aedef278479a2a1dd0)). La question de savoir quand cette réduction est nécessaire peut donc avoir déjà été traitée.

## Antériorité

Recherche du 22 décembre 2026, faite surtout sur des extraits.

- **Sens facile : déjà publié.** McDaniel, lemme 2.6 de [A GKM description of the equivariant coinvariant ring of a pseudo-reflection group](https://arxiv.org/pdf/1609.00849), montre que l’anneau est réduit pour un groupe engendré par des pseudo-réflexions.
- **Réciproque : non trouvée.** Cet article ne l’énonce pas, et aucun autre résultat consulté non plus.
- **Phénomène général : connu.** Kollár signale qu’un tel produit fibré [n’est pas toujours réduit](https://library.slmath.org/books/Book59/files/63kollar.pdf).
- **Théorème de Zassenhaus : énoncé confirmé.** Un groupe fini parfait non trivial agissant sans point fixe est isomorphe à SL(2,5) ([Journal of Algebra 263, 2003, 1–7](https://www.sciencedirect.com/science/article/pii/S0021869303001078/pdf?md5=3c5145476acd74187cab0ae8502218b9&pid=1-s2.0-S0021869303001078-main.pdf)).
- **Représentations de SL(2,5) : liste confirmée.** Les seules irréductibles sans point fixe sont les deux de dimension 2 ([mémoire de Taylor, Oxford](https://people.maths.ox.ac.uk/joyce/theses/TaylorMSc.pdf)).
- **Torsion des produits tensoriels.** La question voisine, savoir quand un produit tensoriel de modules est sans torsion, est un sujet classique depuis Auslander. Un spécialiste pourrait y reconnaître la réciproque.

## Ce que le théorème ne dit pas

Il ne règle pas les paires homométriques réelles à trois routes ou plus. Parmi les 100 cônes non triviaux étudiés, aucun n’est de la forme $V \times_{V/G} V$, à un facteur affine près, pour un groupe fini linéaire $G$.
