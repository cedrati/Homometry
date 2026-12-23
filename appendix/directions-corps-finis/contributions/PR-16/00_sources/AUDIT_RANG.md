# PR-16 — Audit formel du théorème de rang arbitraire

**Statuts.** [D] démontré ici, par calcul fait à la main et entièrement rédigé ; [Cl] résultat classique cité ; [V] vérification exacte sur un domaine fini, qui sert de contrôle et non de preuve ; [Conj] conjecture ; [R] énoncé réfuté.

**Modèle.** Les §1 à §5 se placent dans le modèle abstrait, sur F_p avec p ≥ 5.
- Les droites sont x = a + wt.
- Les passives sont des horizontales.
- T(M) est l'ensemble des instants où deux droites de pentes différentes de 𝒜(M) = V ∪ M se rencontrent.
- r(X, M) = min{|M′| : M′ ⊆ M, X libre sur M′}.
- On réutilise le **lemme 1 (forêt d'épinglage)** de `RANG_DE_SUPPORT.md`, dont la preuve est complète et purement ensembliste.

---

## Résumé

| question | réponse |
|---|---|
| Rang arbitraire avec n = 1 | **[D] Théorème A**, sans aucun argument asymptotique |
| Borne explicite sur p | **P(k) = D_k = (k−1)(10(k−2)² − 7(k−2) + 6)/3 ≤ 10k³/3**. Pour tout premier p > D_k, il existe au moins p − D_k spécialisations valides. Seuls 2 et 3 sont exceptionnels |
| Meilleur résultat sur R(p) | **[D] Théorème B (famille de Möbius, n = 2)** : r = ord(a). D'où **R(p) ≥ p − 1**, et **R(p) ≥ (p − 1)/2 en régime non dégénéré**. **R(p) est linéaire en p** |
| r ≤ \|T\| ? | **[D] r ≤ ℓ(M′) + max(1, τ)**, ce qui donne r ≤ \|T\| dès que τ ≤ n. Le cas général est **[Conj] r ≤ ℓ + 1**, plus fort que r ≤ \|T\|, atteint avec égalité pour tout L par la famille B. Il est vérifié sur 648 293 cas. **[R]** r ≤ \|H_X\| est faux |
| Modèle à 7 coordonnées | §6 : seuls les énoncés locaux survivent, avec k ≤ 5 |

---

## 1. Théorème A — rang k avec une seule passive : preuve auditée [D]

### 1.1 Construction

On fixe k ≥ 3 et on pose m = k − 2. Soit ρ ∈ F_p, avec les notations C = ρ^m et Δ = C − 1. On suppose, et ce sera garanti au §1.4 :

> **(H0)** p ≥ 5, ρ ∉ {0, 1}, C ∉ {0, 1, −1}.

On définit :

| objet | définition |
|---|---|
| s, s₁, σ | s = ρ/(ρ − 1), s₁ = (1 + C)/(1 − C), σ = −2/Δ |
| c_j, 1 ≤ j ≤ k − 1 | c_j = ρ^{j−1}·Δ/(2C) |
| c_k | c_k = Δ/(C + 1) |
| V | {0}, l'horizontale h₀ |
| X | x = t |
| Y_1 | x = s₁ t + 1 |
| Y_a, 2 ≤ a ≤ k − 1 | x = s(t − c_{a−1}), d'ordonnée à l'origine −s·c_{a−1} |
| Y_k | x = σ t + 1 |

### 1.2 Identités, calculées à la main

Pour chaque identité, on donne le calcul complet.

- **(I0)** s − 1 = 1/(ρ − 1), donc s/(s − 1) = ρ.
- **(I1) Visite de Y_1.** s₁t + 1 = 0 donne t = −1/s₁ = (C − 1)/(C + 1) = **c_k**.
- **(I2) X ∩ Y_1.** t = s₁t + 1 donne t = 1/(1 − s₁). Or 1 − s₁ = (1 − C − 1 − C)/(1 − C) = 2C/(C − 1), donc t = Δ/(2C) = **c_1**.
- **(I3) Visite et croisement de Y_a.** Y_a visite 0 à l'instant c_{a−1}, par construction. Pour X ∩ Y_a : t = s(t − c_{a−1}) donne t(s − 1) = s·c_{a−1}, donc t = ρ·c_{a−1} = **c_a**, par (I0).
- **(I4) Y_k.** On a c_{k−1} = ρ^m Δ/(2C) = Δ/2.
  - Y_k visite 0 en t = −1/σ = Δ/2 = **c_{k−1}**.
  - X ∩ Y_k : t = 1/(1 − σ) = 1/(1 + 2/Δ) = Δ/(Δ + 2) = (C − 1)/(C + 1) = **c_k**.
- **(I5) Y_1 ∩ Y_k.** Les deux droites valent 1 en t = 0. On a s₁ − σ = (1 + C)/(1 − C) − 2/(C − 1) = (C − 1)/(1 − C) = **−1**. Les pentes diffèrent toujours, et le croisement a lieu à l'instant **0**.
- **(I6) Y_1 ∩ Y_a.** Par (I0), s·c_{a−1} = c_a/(ρ − 1). On calcule s − s₁ = [ρ(1 − C) − (1 + C)(ρ − 1)]/((ρ − 1)(1 − C)) = (1 + C − 2ρC)/((ρ − 1)(1 − C)).
  - Si 1 + C − 2ρC = 0, les droites sont parallèles et il n'y a pas d'événement.
  - Sinon le croisement a lieu en **τ¹_a = (ρ − 1 + c_a)(1 − C)/(1 + C − 2ρC)**.
- **(I7) Y_k ∩ Y_a.** On calcule s − σ = [ρΔ + 2(ρ − 1)]/((ρ − 1)Δ) = (ρC + ρ − 2)/((ρ − 1)Δ).
  - Si ρC + ρ − 2 = 0, il n'y a pas d'événement.
  - Sinon le croisement a lieu en **τᵏ_a = (ρ − 1 + c_a)·Δ/(ρC + ρ − 2)**.
- **(I8)** Y_a(0) = −s·c_{a−1} = −c_a/(ρ − 1).

**Conséquence.** X a pour contacts H_X = {0, c_1, …, c_k} :
- sa visite de 0 a lieu à l'instant 0 ;
- ses croisements avec Y_1, Y_a et Y_k ont lieu en c_1, c_a et c_k.

Chacun de ces instants est dans T(M) : 0 par (I5), c_1, …, c_{k−1} par les visites de Y_2, …, Y_k, et c_k par (I1). **X est donc libre sur M.**

### 1.3 Liste exhaustive des événements de 𝒜(M) et unicité des témoins

Les paires de droites de 𝒜(M) = {h₀, Y_1, …, Y_k} se répartissent ainsi (X n'est pas dans 𝒜(M)) :
1. h₀ avec Y_i : les visites, aux instants c_1, …, c_{k−1}, c_k ;
2. Y_a avec Y_b, toutes deux dans la chaîne : droites parallèles et distinctes, donc **aucun** événement ;
3. Y_1 avec Y_k : l'instant 0 ;
4. Y_1 avec Y_a : τ¹_a ;
5. Y_k avec Y_a : τᵏ_a.

**Forêt d'épinglage visée.**
- Racines : Y_1 et Y_k épinglent l'instant 0, qui est la visite de X.
- Pour 1 ≤ j ≤ k − 2, Y_{j+1} épingle c_j = c(X, Y_j).

D'après la liste des événements, ces épinglages équivalent exactement aux conditions suivantes :

| condition | énoncé | polynôme dont la non-annulation l'équivaut |
|---|---|---|
| (E0) | c_i ≠ 0 | conséquence de (H0) |
| (E1) | c_i ≠ c_j pour 1 ≤ i < j ≤ k − 1 | ρ^d ≠ 1 pour 1 ≤ d ≤ k − 2 |
| (E2) | c_j ≠ c_k pour 1 ≤ j ≤ k − 2 | j = 1 : C ≠ 1 ; j ≥ 2 : **F_j = ρ^m − 2ρ^{k−1−j} + 1** |
| (E3) | Y_a(0) ≠ 1 (instant 0 : aucun croisement de Y_1 ou Y_k avec la chaîne) | **G_a = ρ^{m+a−1} − ρ^{a−1} + 2ρ^{m+1} − 2ρ^m** |
| (E4) | τ¹_a ≠ c_j pour a ≠ j + 1 | **H¹_{a,j} = 2ρ^{m+1} − 2ρ^m + ρ^{m+a−1} − ρ^{a−1} + ρ^{j−1} + ρ^{m+j−1} − 2ρ^{m+j}** |
| (E5) | τᵏ_a ≠ c_j pour a ≠ j + 1 | **Hᵏ_{a,j} = 2ρ^{m+1} − 2ρ^m + ρ^{m+a−1} − ρ^{a−1} − ρ^{m+j} − ρ^j + 2ρ^{j−1}** |

Les indices vont de 2 à k − 1 pour a, et de 1 à k − 2 pour j.

**Dérivations.**
- **(E2).** ρ^{j−1}Δ/(2C) = Δ/(C + 1) équivaut à ρ^{j−1}(C + 1) = 2C. On divise par ρ^{j−1}, puis on utilise m − j + 1 = k − 1 − j.
- **(E3).** Par (I8), Y_a(0) = 1 équivaut à c_a = 1 − ρ, donc à ρ^{a−1}Δ = 2C(1 − ρ), soit G_a = 0. On a multiplié par 2C ≠ 0.
- **(E4).** On part de (I6) avec 1 − C = −Δ, et on multiplie par 2C/Δ ≠ 0. La condition τ¹_a = c_j devient −(2C(ρ − 1) + ρ^{a−1}Δ) = ρ^{j−1}(1 + C − 2ρC), ce qui équivaut à H¹_{a,j} = 0.
- **(E5).** Même calcul à partir de (I7) : on obtient 2C(ρ − 1) + ρ^{a−1}Δ − ρ^{j−1}(ρC + ρ − 2) = 0.
- **Cas des parallèles.** Si 1 + C − 2ρC = 0 (ou ρC + ρ − 2 = 0), l'événement n'existe pas et la condition correspondante devient superflue. L'inclure dans Π_k ne fait qu'exclure des ρ supplémentaires, ce qui reste correct.

**Non-dégénérescence.**
- Les actifs ne sont pas horizontaux : s₁ = 0 équivaut à C = −1, s ≠ 0, et σ est fini et non nul.
- Les croisements avec X existent : s₁ = 1 équivaut à C = 0, σ = 1 équivaut à C = −1, et s ≠ 1.
- Les droites sont distinctes : la chaîne par (E1) ; Y_1 et Y_k diffèrent de la chaîne par leur ordonnée à l'origine, grâce à (E3) ; Y_1 ≠ Y_k par (I5) ; X a une ordonnée à l'origine nulle.

### 1.4 Le polynôme d'exclusion Π_k

> **Π_k(ρ) = ρ (ρ − 1) (ρ^m + 1) · ∏_{d=1}^{m} (ρ^d − 1) · ∏_{j=2}^{k−2} F_j · ∏_{a=2}^{k−1} G_a · ∏_{a,j} H¹_{a,j} · ∏_{a,j} Hᵏ_{a,j}**

Dans les deux derniers produits, 2 ≤ a ≤ k − 1, 1 ≤ j ≤ k − 2 et j ≠ a − 1. Le facteur d = m contient C ≠ 1, et (ρ^m + 1) assure C ≠ −1.

**Lemme A.1 (coefficients dominants) [D].** Chaque facteur a un coefficient dominant dans {±1, ±2, 3}.

*Preuve, au cas par cas.*
- **ρ^d − 1 et ρ^m + 1** : coefficient 1.
- **F_j** (j ≥ 2) : l'exposant k − 1 − j est au plus k − 3 < m, donc le coefficient de ρ^m est 1.
- **G_a** : les degrés présents sont m + a − 1 (+1), a − 1 (−1), m + 1 (+2) et m (−2).
  - Si a ≥ 3, on a m + a − 1 > m + 1 et le coefficient dominant est 1.
  - Si a = 2, les termes de degré m + 1 fusionnent et donnent 1 + 2 = **3**.
- **H¹_{a,j}** : les degrés présents sont m + 1, m, m + a − 1, a − 1, j − 1, m + j − 1 et m + j.
  - Si j ≥ a, le degré maximal est m + j, avec coefficient −2. Il est atteint une seule fois : m + 1 = m + j imposerait j = 1, ce qui est exclu puisque j ≥ a ≥ 2 ; et m + a − 1 < m + j.
  - Si j ≤ a − 2, alors a ≥ 3. Le degré maximal est m + a − 1, avec coefficient +1. Il est atteint une seule fois : m + 1 < m + a − 1, et m + j, m + j − 1 < m + a − 1.
- **Hᵏ_{a,j}** : même analyse, avec un coefficient −1 si j ≥ a et +1 si j ≤ a − 2. ∎

**Conséquence.** Pour tout premier p ≥ 5, la réduction de Π_k modulo p a **exactement** le même degré D_k que sur Z. Il n'y a **aucun premier exceptionnel en dehors de 2 et 3**.

**Lemme A.2 (degré exact) [D].** Avec m = k − 2 :

> **D_k = (m + 1)(10m² − 7m + 6)/3 = 10k³/3 − 19k² + 107k/3 − 20 ≤ 10k³/3.**

*Preuve.* On somme les degrés :
- 2 pour ρ(ρ − 1), et m pour ρ^m + 1 ;
- m(m + 1)/2 pour le produit des ρ^d − 1 ;
- m(m − 1) pour les F_j ;
- Σ_{a=2}^{m+1} (m + a − 1) = m² + m(m + 1)/2 pour les G_a ;
- 2S pour les H, avec S = Σ_{a′ ≠ j, a′, j ∈ [1, m]} (m + max(j, a′)) = m²(m − 1) + m(m + 1)(2m + 1)/3 − m(m + 1).

Le calcul de S utilise Σ_{a′, j} max(j, a′) = Σ_v v(2v − 1), auquel on retire la diagonale. ∎

Valeurs : D_3 = 6, D_4 = 32, D_5 = 100, D_6 = 230, D_8 = 756, D_10 = 1 770.

**Théorème A [D].** Soit k ≥ 3 et p ≥ 5 un premier avec **p > D_k**. Au moins p − D_k valeurs de ρ ∈ F_p vérifient Π_k(ρ) ≠ 0. Pour chacune d'elles, la configuration du §1.1 satisfait **n = 1, |M| = k, X libre sur M et r(X, M) = k**.

*Preuve.* Comme Π_k(ρ) ≠ 0, l'hypothèse (H0) et les conditions (E0) à (E5) sont vérifiées. Le §1.3 donne alors la forêt d'épinglage, et le lemme 1 conclut. ∎

**Spécialisation ρ = 2.** Elle est valide si et seulement si p ∤ Π_k(2). Les premiers exceptionnels sont les facteurs premiers (au moins 5) des valeurs des facteurs en 2. Par exemple :
- k = 5 : {5, 7, 11, 13, 17, 31} ;
- k = 6 : {5, 7, 11, 13, 17, 19, 23, 29, 31, 41, 71, 89, 97, 157}.

[V] Pour k ≤ 10 et p < 400, **tous** les échecs observés auparavant figurent dans cet ensemble exceptionnel. Le critère est suffisant : l'ensemble exceptionnel peut contenir des premiers pour lesquels la configuration marche quand même.

**Contrôles [V], qui ne font pas partie de la preuve.**
- `identites.py` recalcule par sympy chaque identité et chaque équivalence rédigée ci-dessus : 10 à 340 vérifications par k, pour k ≤ 14, toutes exactes, avec les coefficients dominants {−2, −1, 1, 3}.
- `Pi_k.py` vérifie que la formule fermée de D_k coïncide avec le degré calculé, pour k ≤ 12.

---

## 2. Théorème B — famille de Möbius : rang linéaire en p [D]

### 2.1 Construction (n = 2)

- V = {0, 1}.
- **X** : x = a + wt, avec w ≠ 0 et a d'ordre multiplicatif **L ≥ 2** (donc a ≠ 0, 1).
- On pose **ψ(τ) = aτ/(1 − wτ)**, une homographie sur P¹(F_p). Pour l'actif Y_τ : x = t/τ, qui passe par (0, 0) et visite 1 à l'instant τ, X ∩ Y_τ a lieu à l'instant ψ(τ).
- **Formule d'itération** (récurrence immédiate) : ψ^j(τ) = a^j τ / (1 − wτ(1 + a + … + a^{j−1})).
- **L'orbite de ∞** : τ_j := ψ^j(∞) = (1 − a)a^j / (w(a^j − 1)), pour 1 ≤ j ≤ L − 1.
  - Ces valeurs sont finies (a^j ≠ 1), non nulles et deux à deux distinctes : τ_i = τ_j entraîne a^i = a^j.
  - On a τ_1 = −a/w, et τ_{L−1} = **1/w**, car a^{L−1} = a⁻¹.
- **Le point fixe** d₁ = (1 − a)/w ≠ 0 de ψ n'est pas dans l'orbite : τ_j = d₁ entraînerait a^j/(a^j − 1) = 1.
- **Configuration** : M = {Y_{τ_1}, …, Y_{τ_{L−1}}, Y_{d₁}}, soit **k = L** actifs, tous concurrents en (0, 0) et de pentes distinctes.

### 2.2 Preuve

**Événements de 𝒜(M) = {h₀, h₁} ∪ M.**
- Chaque Y visite 0 à l'instant 0, et les Y se croisent deux à deux en (0, 0), donc à l'instant 0.
- Y_τ visite 1 à l'instant τ.
- Donc **T(M) = {0, τ_1, …, τ_{L−1}, d₁}** et **|T| = L + 1**.
- L'instant τ (non nul) n'a qu'**une** paire témoin, {h₁, Y_τ} : **Y_τ épingle τ**.

**Contacts de X (avec a ≠ 0, X ne passe pas par (0, 0)).**
- Visite de 0 en −a/w = **τ_1** ; visite de 1 en (1 − a)/w = **d₁**.
- Croisements : X ∩ Y_{τ_j} a lieu en ψ(τ_j) = **τ_{j+1}** pour j ≤ L − 2 ; Y_{τ_{L−1}} est parallèle à X (pente w) ; X ∩ Y_{d₁} a lieu en ψ(d₁) = **d₁**.
- Tous ces instants sont dans T : **X est libre**.

**Forêt d'épinglage.**
- Y_{τ_1} épingle la visite τ_1 (racine), et Y_{d₁} épingle la visite d₁ (racine).
- Y_{τ_{j+1}} épingle τ_{j+1} = c(X, Y_{τ_j}), dont le parent est Y_{τ_j}.

Le lemme 1 donne **r(X, M) = L = |T| − 1 = ℓ + 1**. ∎

**Lecture.**
- Il n'y a **pas de bouchon** : la chaîne est l'orbite du **groupe cyclique ⟨ψ⟩**.
- La symétrie est brisée **par le point à l'infini**. L'orbite de ∞ commence à ψ(∞), qui est la visite de X, et s'arrête à ψ⁻¹(∞), qui donne l'actif parallèle à X.
- Toutes les collisions mutuelles sont concentrées en **un seul** point (0, 0). Il n'y a donc aucune collision accidentelle à exclure, et **aucune condition de généricité** n'est nécessaire.

### 2.3 Conséquences pour R(p)

On note R(p) le rang maximal sur F_p.

| régime | choix de a | rang obtenu |
|---|---|---|
| T = F_p autorisé | a racine primitive (L = p − 1, \|T\| = p) | **R(p) ≥ p − 1** |
| non dégénéré (\|T\| ≤ p − 2) | ord(a) = (p − 1)/2 | **R(p) ≥ (p − 1)/2**, avec \|T\| = (p + 1)/2 |

Comme r ≤ 2|T| ≤ 2p, on obtient **R(p) = Θ(p)** [D].

La conjecture linéaire est démontrée, **avec n = 2** et sans hypothèse arithmétique sur p.

[V] `moebius.py` vérifie que r = L = |T| − 1 par calcul exact sur tous les sous-ensembles, dans 171 cas sur 171 (p ≤ 23, L ≤ 13), ainsi que pour ord(a) = (p − 1)/2 jusqu'à p = 29.

**Pour n = 1**, le meilleur résultat démontré reste celui du théorème A : rang k dès que p > D_k ≈ 10k³/3, soit R₁(p) ≳ (3p/10)^{1/3}.
- **[Q]** Un rang linéaire est-il possible avec n = 1 ?
- **L'obstruction** : avec une seule passive, aucun actif ne peut passer par le point de visite de X sans rendre le rang égal à 1. La racine doit donc être un croisement hors de V, épinglé par deux actifs. Ces deux actifs croisent la chaîne en dehors du point de concurrence, ce qui réintroduit des collisions possibles.

---

## 3. La borne supérieure : r ≤ |T| ?

**[R] r ≤ |H_X(M′)| est faux.** Plus petit contre-exemple trouvé (p ≤ 11) : p = 7, V = {0}, M′ = {(1,0), (1,1), (3,4)}, X = (1,2). X est parallèle à deux actifs, donc |H_X| = 2, alors que r = 3.

**Théorème C [D].** Soit M′ un support minimal, avec n ≥ 1, et T′ = T(M′).
- On note Q l'ensemble des instants épinglés par **deux** actifs. Chacun a une paire témoin unique, qui est un croisement, et ne contient aucune visite.
- On note A₁ les actifs qui épinglent un instant épinglé par eux seuls, et A₂ = M′ \ A₁.
- On note τ le nombre de composantes du graphe H (sommets M′, une arête par instant de Q) qui sont des **arbres** dont tous les sommets sont dans A₂.

Alors

> **r ≤ ℓ(M′) + max(1, τ) ≤ ℓ(M) + max(1, τ),**

et en particulier **r ≤ |T(M)| dès que τ ≤ n**.

*Preuve.* On choisit Y₀ ∈ M′, dans une composante-arbre si τ ≥ 1. On construit une injection f, définie sur M′ \ {Y₀} privé d'au plus (τ − 1)⁺ éléments, à valeurs dans T′ \ D_{Y₀} :
- **Pour Y ∈ A₁**, f(Y) est un instant épinglé par Y seul. Ces instants sont distincts.
- **Pour Y ∈ A₂**, f(Y) est une arête de Q incidente à Y.
  - Dans une composante qui contient un sommet de A₁, on prend un arbre couvrant enraciné en ce sommet, et chaque autre sommet reçoit l'arête qui le relie à son parent.
  - Dans une composante qui contient un cycle, on prend un sous-graphe couvrant à un seul cycle, que l'on oriente.
  - Dans une composante-arbre, tous les sommets sauf un reçoivent une arête ; le sommet laissé de côté est Y₀ dans sa composante.
  - Deux instants distincts de Q donnent des arêtes distinctes.
- **f évite D_{Y₀}.** Un instant de D_{Y₀} a pour témoin la paire {Y₀, h}. Il ne peut donc être ni épinglé par Y ≠ Y₀ seul, ni appartenir à Q, puisque Q ne contient aucune visite (c'est ici qu'on utilise n ≥ 1).

On obtient |T′| ≥ n + (r − 1) − (τ − 1)⁺. ∎

**Corollaire.** Si aucun instant n'est épinglé par deux actifs, ou plus généralement si τ ≤ 1, alors **r ≤ ℓ + 1 ≤ |T| − n + 1**. La famille B réalise **l'égalité** pour tout L, avec τ = 0. Pour la famille A, τ = 0 également, car Y_1 et Y_k épinglent aussi c_k et c_{k−1}.

**[Conj] (rang et niveau).** Pour tout X libre et tout support minimal, **r ≤ ℓ(M′) + 1**. Cette conjecture entraîne r ≤ |T| − n + 1 ≤ |T|.
- *Appui [V]* : elle est vérifiée sur les 648 293 configurations exhaustives (p ∈ {5, 7, 11}, V normalisé, |M| ≤ 4 ou 3), avec égalité atteinte.
- *Obstruction précise* : il faudrait montrer que plusieurs composantes-arbres de « doubles épinglages » obligent à créer autant d'instants supplémentaires (visites des membres et croisements entre composantes). Le cas τ ≥ 2 n'est pas démontré.

**Le facteur 2 de r ≤ 2|T| n'est approché par aucune famille connue.** Les familles réalisent au mieux r = |T| − 1 (famille B), et le théorème C l'interdit dès que τ ≤ 1.

---

## 4. Ce qui a changé par rapport à la note précédente

- **Le lemme 2 asymptotique est remplacé** par les lemmes A.1 et A.2, entièrement algébriques. Les premiers exceptionnels, auparavant en nombre fini non précisé, sont maintenant réduits à **aucun au-delà de p > D_k**.
- **La conjecture « R(p) linéaire » est démontrée**, par le théorème B.
- **La question « r ≤ |T| ? »** : partiellement démontrée (théorème C), et précisée en la conjecture plus forte r ≤ ℓ + 1. La variante r ≤ |H_X| est réfutée.
- Rien d'antérieur n'est infirmé. Les familles n = k (√p) et n = 1 restent valides mais sont dépassées pour R(p).

---

## 5. Points vérifiés comme cas dégénérés

| cas | traitement |
|---|---|
| ρ ∈ {0, 1}, C = ±1, p ∈ {2, 3} | exclus par Π_k et l'hypothèse p ≥ 5 |
| Bouchon parallèle à la chaîne (1 + C − 2ρC = 0 ou ρC + ρ − 2 = 0) | inoffensif : événement absent |
| Famille B, actif parallèle à X (τ_{L−1} = 1/w) | voulu : il termine la chaîne sans croisement |
| Famille B, a = 1 | exclu : ψ deviendrait parabolique, d₁ = 0 coïnciderait avec le point de concurrence |
| T = F_p (famille B avec L = p − 1) | rang bien défini (r = p − 1), mais coût nul ; c'est pourquoi le régime non dégénéré est séparé |
| n = 0 | r = 0, et le théorème C suppose n ≥ 1 |

---

## 6. Modèle à 7 coordonnées fixes

**Ce qui survit tel quel.**
- Toute configuration issue de PR-16 (une direction w : passives V, actifs M, et X l'un des actifs) est aussi une configuration du modèle abstrait.
- Les énoncés **locaux** s'appliquent donc à elle, quand le rang est défini par **retrait** de trajectoires : lemme d'épinglage, lemme 1, théorème C, r ≤ 2|T|.
- Comme X, les k actifs et au moins une passive sont parmi les 7 coordonnées, **k ≤ 5 et r ≤ 5**.

**Ce qui ne survit pas.**
1. **Les théorèmes A et B** exigent des positions initiales choisies : intercepts prescrits, ou concurrence de L actifs en un même point. Or A* fixe les positions, et au plus deux coordonnées partagent un résidu mod p (doublons de A*). La famille B n'est donc réalisable dans A* que pour L ≤ 2.
2. **Le rang défini par passivation n'est pas le même objet.** Dans le modèle fixe, « retirer » un actif signifie le rendre passif, ce qui **ajoute** son résidu à V. Les instants épinglés peuvent alors recevoir de nouveaux témoins (des visites de cette nouvelle horizontale), et l'inclusion T(M′) ⊆ T(M \ Y), sur laquelle repose le lemme d'épinglage, **tombe**. Ce rang par passivation n'est pas étudié ici.
3. **La liberté par activation** obéit à la condition de recréation de `STRUCTURE_Phi.md` (§8), qui n'a pas d'analogue abstrait.

---

## 7. Reproductibilité

Contrôles uniquement, aucun calcul massif.

| commande | contenu | durée |
|---|---|---|
| `python3 identites.py` | identités et équivalences du §1, k ≤ 14 | ~1 min |
| `python3 Pi_k.py` | degré de Π_k, premiers exceptionnels de ρ = 2, cohérence avec les échecs observés | ~2 s |
| `python3 moebius.py` | famille B, rang exact | ~2 s |
| `python3 rT.py` | r ≤ \|T(M′)\| sur le domaine exhaustif | ~30 s |
| `python3 rH.py` | r ≤ \|H_X\| (réfuté) et r ≤ ℓ + 1 sur le même domaine | ~35 s |

Tous les calculs sont exhaustifs sur leur domaine, sans graine. Les empreintes SHA-256 sont dans `SHA256SUMS_audit_rang.txt`.
