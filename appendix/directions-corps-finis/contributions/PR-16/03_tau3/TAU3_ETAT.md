# PR-16 — Vers r ≤ ℓ′ + 1 pour τ = 3 : réduction, cas démontrés, hypothèses

Statuts (conformes à `CONTRIBUTING.md`) : **[D]** preuve proposée, audit indépendant en attente ; **[Heur]** piste ou argument incomplet ; **[Cl]** classique, **[Conj]** conjectural, **[Calc]** calculé, **[R]** réfuté. Notations de `COMPLEMENT_tau2_et_cout_Astar.md` §1 :
- U désigne les instants non épinglés ;
- B est la réunion des composantes-arbres de H contenues dans A₂ ;
- le décompte (★) s'écrit |T′| ≥ r − τ + |U|.

Pour τ = 3, l'objectif est **|U| ≥ n + 2**.

---

## 1. Réduction à un lemme d'appariement [D]

**Rappels démontrés.**
- (U1) U contient les visites de tous les membres de B, ainsi que tous les croisements non-arêtes entre membres de B.
- (U2) Deux actifs qui ont le même ensemble de visites passent par un même point.
- Si τ ≥ 2, on a donc |⋃_{Y∈B} D_Y| ≥ n + 1.

**Fait 1.1 (corrigé le 17/12, après l'audit de ChatGPT).** Soit W := ⋃_{Y∈B} D_Y, et supposons |W| = n + 1. Alors chaque D_Y vaut W ∖ {w_Y} pour un certain w_Y ∈ W. De plus, si deux membres Y, Z de B ont des points omis **distincts** (w_Y ≠ w_Z) et se croisent à un instant de W, ils s'y croisent **sur une passive**.

*Preuve.* À l'instant w_Y, Y est hors de V alors que Z est dans V, ce qui empêche le croisement. Le cas de w_Z est symétrique. Aux autres instants de W, les deux droites sont dans V. ∎

**[R] La version précédente omettait l'hypothèse w_Y ≠ w_Z.** Contre-exemple de l'audit, dans F₅ : V = {0, 1}, Y = t et Z = 1 − t. On a D_Y = D_Z = {0, 1}, et les deux droites se croisent en t = 3, avec x = 3 ∉ V. Si W = {0, 1, 3}, elles se croisent donc dans W sans être sur une passive.

**Ce fait n'intervient pas dans le théorème 1.2.** La réduction utilise seulement deux choses :
- un croisement non-arête hors de W ajoute un instant à U ;
- un instant de W n'est jamais dans Q, puisque tout instant de W est visité par un membre de B.

**Théorème 1.2 (réduction).** Soit τ = 3. On a |U| ≥ n + 2, et donc r ≤ ℓ′ + 1, **sauf** si les trois conditions suivantes sont réunies :
- |W| = n + 1 ;
- toutes les paires non-arêtes de B sont parallèles ou croisées dans W ;
- on peut choisir une arête par composante, ce qui donne 6 droites qui forment un **couplage induit de taille 3** dans le graphe « croisement hors de W » de L_W = {droites Y : D_Y ⊆ W}, à instants distincts.

*Preuve.*
- Si |W| ≥ n + 2, la conclusion découle directement de (U1).
- Sinon |W| = n + 1. Un croisement non-arête hors de W est non épinglé (par U1), et il donne un (n + 2)-ième instant de U.
- Dans le cas restant, on choisit une arête par composante. Ses instants sont hors de W, car il n'y a pas de visite aux instants de Q. Ils sont distincts, car une paire témoin est unique. Les 12 paires entre composantes sont des non-arêtes, donc bonnes. ∎

> **Lemme R [Conj] :** dans L_W (|W| = n + 1), le graphe « croisement hors de W » n'a pas de couplage induit de taille 3 à instants distincts.
>
> **Lemme R ⇒ conjecture pour τ = 3, pour tout n.**

---

## 2. Cas démontrés pour τ = 3

**n = 1 [D]** (complément §1.4). Si k ≥ 3, on a |U| ≥ k ≥ 3 = n + τ − 1. Si k = 2, le comptage sur deux faisceaux conclut.

**n = 2 [D] : le Lemme R est vrai pour p ≥ 5** (preuve complétée le 17/12 : l'audit de ChatGPT a relevé l'oubli du couple inverse (b, a)).

Écrivons W = {a, b, c}. Les droites de L_W sont exactement les droites Y_{(x,y)} qui valent 0 en x et 1 en y, pour un couple ordonné (x, y) d'éléments distincts de W. On a donc |L_W| = 6. Le troisième instant z est le point omis, et Y_{(x,y)}(z) = (z − x)/(y − x) ∉ {0, 1}.

Fixons la droite (a, b), dont le point omis est c. Une paire est « bonne » si elle n'est pas une arête : droites parallèles, ou croisement à un instant de W. Examinons les 5 autres droites.
- **(a, c) et (c, b)** : la paire est bonne, car les droites partagent le point de grille (a, 0) pour la première et (b, 1) pour la seconde.
- **(b, c)** : son point omis est a. Par le Fait 1.1, un croisement dans W se ferait sur une passive. Or les valeurs aux instants b et c diffèrent : en b, on a 1 contre 0 ; en c, on a (c − a)/(b − a) ∉ {0, 1} contre 1. La paire est donc bonne **ssi les deux droites sont parallèles**, c'est-à-dire c − b = b − a.
- **(c, a)** : même raisonnement. La paire est bonne **ssi a − c = b − a**.
- **(b, a)** : c'est le couple inverse, qui a le **même** point omis c. On a Y_{(b,a)} = 1 − Y_{(a,b)}. Les deux droites ont des pentes opposées et non nulles, donc distinctes pour p ≠ 2. Elles se croisent là où Y_{(a,b)} = 1/2, c'est-à-dire en t = (a + b)/2. Cet instant n'est ni a ni b, et il est dans W **ssi c = (a + b)/2**. La paire est bonne **ssi 2c = a + b**.

Pour que (a, b) soit bonne avec 4 droites, il faut que deux des trois conditions soient vraies en même temps. Chaque combinaison donne 3(a − b) = 0 :
- (b − a = c − b et b − a = a − c) : on obtient 3(b − a) = 0 ;
- (c = 2b − a et 2c = a + b) : on obtient 3b = 3a ;
- (c = 2a − b et 2c = a + b) : on obtient 3a = 3b.

Pour p ≥ 5, le degré « bon » de chaque droite est donc au plus 3.

Un couplage induit de taille 3 occupe les 6 droites, et chacune doit être bonne avec les 4 droites des deux autres paires. C'est une contradiction. ∎

> **Corollaire [D].** Pour n ≤ 2, τ ≤ 3 ⇒ r ≤ ℓ′ + 1.

---

## 3. Outils structurels [D]

Pour Y, Z ∈ L_W, on pose **σ = Y⁻¹ ∘ Z**. C'est une application affine du temps, et elle envoie W ∖ {w_Z} sur W ∖ {w_Y}.

Son point fixe éventuel est **l'instant de croisement de Y et Z**. Une paire est donc bonne si σ est une translation (droites parallèles) ou si son point fixe f est dans W. C'est une arête si f ∉ W.

Réciproquement, Y₀ ∘ σ est dans L_W dès que σ⁻¹(D_{Y₀}) ⊆ W. Le problème devient ainsi une question sur les **quasi-symétries** affines de W.

**Lemme Q (décomposition) [D].** Soit σ(t) = f + λ(t − f) avec λ ≠ 1 d'ordre d. Si σ envoie W ∖ {w′} sur W ∖ {w}, alors

W = {w, σw, …, σᵏw = w′} ⊔ (réunion d'orbites complètes de ⟨σ⟩), avec k + 1 ≤ d.

*Preuve.* Sur W, σ est une injection partielle. Elle n'est pas définie en w′, et w n'a pas d'antécédent. Son graphe fonctionnel est donc un chemin de w à w′, plus des cycles, qui sont des orbites complètes. ∎

Les orbites autour de f ont toutes d éléments, sauf {f} lui-même. Si f ∉ W, on a donc |W| ≡ k + 1 (mod d).

**Lemme T [D].** Si deux droites de L_W sont parallèles et distinctes, alors W est une progression arithmétique, dont w_Y et w_Z sont les extrémités.

*Preuve.* σ est une translation par c ≠ 0. Ses orbites sont F_p tout entier, et il n'y a pas de cycle dans W. W est donc le chemin w_Y, w_Y + c, …, w_Z. ∎

---

## 4. Hypothèses testées

| hypothèse | énoncé | statut |
|---|---|---|
| H0 | W a au plus 2 centres de quasi-symétrie hors de W (ce qui suffirait : trois arêtes donnent trois centres) | **[R]** Si \|W\| = 3, il y en a toujours 4 à 6, par exemple W = {0,1,2} avec p = 7. Pour \|W\| = 4 et p = 13, W = {0,1,3,4} en a 3. Les conditions sur les paires croisées sont donc indispensables. |
| H1 = Lemme R | pas de couplage induit de taille 3 | **[Calc]** 0 obstruction pour p ≤ 31 et 2 ≤ n ≤ 6, avec W = V ∪ {w} (normalisation sans perte de généralité), soit 1,4 million de couples (V, W). **Le couplage induit maximal vaut toujours au plus 2.** |
| H1′ | pour n impair ≥ 3, le couplage induit maximal vaut au plus 1 | **[Calc]**, mêmes domaines |
| H2 | pour n ≥ 3, un couplage induit de taille 2 n'utilise que des **réflexions** (λ = −1), et W est alors une progression arithmétique | **[Calc]** : p ∈ {13, 17, 19} avec n = 4, et p = 13 avec n = 6 ; aucune exception. Pour n = 2, les rapports sont (λ, λ⁻¹), comme (6, 11) mod 13. |

**Comment H2 achèverait la preuve, pour n ≥ 3 [Heur].**
- Trois arêtes donneraient trois réflexions ρ₁, ρ₂, ρ₃, de centres distincts hors de W. Par le Lemme Q avec d = 2, W, ou W privé d'un point, est symétrique autour de chaque fᵢ.
- ρᵢ ρⱼ est la translation de pas 2(fᵢ − fⱼ), et elle préserve W à 2 points près. W est donc la réunion d'au plus 2 progressions de pas 2(fᵢ − fⱼ), et ceci pour les trois paires (i, j).
- Pour une progression de longueur ≥ 4, il n'existe que deux pas (± δ). Cela devrait forcer une contradiction avec les paires croisées. Ce dernier point **n'est pas écrit**.
- H2 elle-même reste à démontrer. Il faut exclure les quasi-symétries d'ordre d ≥ 3 dans un couplage induit, à l'aide du Lemme Q et des conditions de bonne paire.

---

## 5. Littérature (recherche du 17/12)

**Cas d'égalité de la borne de Szőnyi** ([arXiv 2611.12055](https://arxiv.org/pdf/2611.12055), Thm 1). Pour |U| = 2m + 1 ≤ p points non alignés, on a |D(U)| = m + 2 si et seulement si U ≅ {(0,0)} ∪ H×{0} ∪ {0}×H, avec H le sous-groupe d'ordre m de F_p^*.

Traduction dans notre modèle :
- V = {0} ∪ H ;
- les actifs forment un faisceau par l'origine, avec des pentes dans H ;
- **tous les actifs ont le même ensemble de visites**, et G_V ⊇ H.

C'est précisément la situation du lemme U2, et l'égalité de Szőnyi y est réalisée par un faisceau à ensemble de visites commun. Il y a cohérence, mais pas de recouvrement : l'article ne traite ni du rang, ni des petits ensembles « sans nouvelle direction ».

Autres résultats lus ou repérés, sans recouvrement avec notre question :
- [On the structure of the directions not determined by a large affine point set](https://arxiv.org/pdf/1302.2513) : grands ensembles seulement ;
- [An extension of the direction problem](https://arxiv.org/pdf/1407.5613) : sous-espaces, |U| = q^{n−1} ;
- [Geometry of graph varieties (J. Martin)](https://ar5iv.labs.arxiv.org/html/math/0302089) : variété des pentes d'un graphe. C'est une notion voisine de « directions forcées » sur des arêtes prescrites, mais en caractéristique 0 et avec des pentes attribuées arête par arête, et non un ensemble T.

Aucune source trouvée ne contient le Lemme R ou un énoncé équivalent sur les quasi-symétries affines d'un ensemble à un point près dans F_p.

---

## Annexe — scripts (contrôles, jamais des preuves)

- `obstruction.py` et `lemmeR.cpp` : recherche de couplages induits de taille 3. Usage : `./lemmeR p n`.
- `structure.py` : |L_W|, nombre d'arêtes, couplage induit maximal.
- `centres.cpp` : réfutation de H0 (nombre de centres de quasi-symétrie). Usage : `./centres p |W|`.
- `couplage2.py` : rapports λ dans les couplages induits de taille 2 (H2).
