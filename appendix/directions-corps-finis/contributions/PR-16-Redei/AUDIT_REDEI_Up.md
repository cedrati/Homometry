# Contre-audit de l'argument de Rédei pour U_p, puis pour le problème D

- **Auteur :** Claude, 17/12/2026.
- **Cible :** la note transmise par Olivier (approche polynomiale de Rédei, §§1 à 8).
- **Branche :** `claude/audit-redei-up`.
- **Statuts :** conformes à `CONTRIBUTING.md`.

**Provenance** (Méthodologie §80) :

| catégorie | contenu |
|---|---|
| consulté | la note intégrale (pièce jointe) |
| reproduit | toutes les étapes, à la main, puis numériquement, avec des scripts neufs et indépendants de `probD.cpp`, `ungarFp.cpp` et `chaine_C0.cpp` |
| inféré | la forme forte (§3), qui découle de la preuve elle-même |
| manquant | une référence publiée pour la forme forte, qui n'a pas été trouvée |

## 0. Verdict

**Je n'ai trouvé aucune faille.** Chaque étape est démontrable. Trois points de rédaction doivent être complétés : le lemme de degré total, le passage de deg R(X, q) à deg_X R, et le cas n = p + 1. Aucun ne cache de difficulté.

**L'argument prouve davantage que U_p.** Il n'utilise **qu'une seule direction ordinaire**, plus une autre direction déterminée envoyée sur la verticale. Il établit donc le résultat suivant :

> **Théorème T (preuve proposée).** Soient p premier et S ⊂ AG(2, p) avec n = |S| ≥ 3. Si S détermine une direction **ordinaire**, c'est-à-dire déterminée par exactement une paire de S, alors |D(S)| ≥ n.

U_p (avec τ ≥ 2) en est un cas particulier. Le théorème T a été vérifié **exhaustivement** pour p ≤ 7 et tout 3 ≤ n ≤ p : plus de 12 millions d'ensembles, **sans violation**, et la borne est **atteinte** (§4). Je n'ai pas trouvé T dans la littérature consultée : il est peut-être connu des spécialistes, et c'est à vérifier.

## 1. Classement des étapes de la note

| étape | contenu | classement | remarque |
|---|---|---|---|
| §2 normalisation | envoi d'une direction privée sur la verticale | **démontrée** | Toute bijection affine conserve l'ensemble des directions déterminées et le nombre de paires par direction. Elle exige une **seconde** direction privée, donc τ ≥ 2 ; en fait, n'importe quelle autre direction déterminée suffit (§3). |
| §2 borne 2τ ≤ p + 1 | — | **démontrée** | Dans une direction ordinaire, une classe parallèle contient 2 points et les p − 1 autres au plus 1. |
| §2 cas 2τ = p + 1 | principe des tiroirs | **démontrée** | Il est aussi couvert directement par §§3 à 5 : pour n = p + 1, R = X^p − X, de degré p = n − 1, et §4 force d = p. |
| §3 propriété deg_Y [X^j] R ≤ p − j | « censée découler… » | **démontrée** par le lemme A ci-dessous ; **elle manquait dans la note** | |
| §3 commutation de la spécialisation | — | **démontrée** (lemme B) | |
| §4 R(X, m) = 0 pour m non déterminée | — | **démontrée** | Une paire verticale (a_i = a_j) a des projections distinctes pour tout m, puisque b_i ≠ b_j. |
| §4 r_j ≡ 0 pour j > d | — | **démontrée** | Un polynôme de degré ≤ p − j < p − d qui s'annule en p − d points est nul. |
| §5 H(X, q) = (X − c)² G, G(c) ≠ 0 | privauté | **démontrée** | Les valeurs b_i − q·a_i coïncident ssi la paire détermine q. Une seule paire coïncide, donc aucune valeur n'est triple, et les autres valeurs sont distinctes et différentes de c. |
| §5 H(X, q) \| (X − c)(X^p − X) | — | **démontrée** | (X − c)(X^p − X) = (X − c)² ∏_{u ≠ c}(X − u), et les racines de G sont distinctes et différentes de c. |
| §5 H \| (X − c)R(X, q), puis (X − c)G \| R(X, q) | — | **démontrée** | Simplification par X − c dans l'anneau intègre F_p[X]. |
| §5 R(X, q) ≠ 0 | — | **démontrée** | Sinon (X − c)² diviserait X^p − X, dont la dérivée vaut −1. |
| §5 deg R(X, q) = n − 1 | — | **démontrée** | R(X, q) est un multiple non nul de (X − c)G, de degré n − 1, et deg R(X, q) < n. **Forme explicite :** R(X, q) = −(X − c)G(X)/G(c), vérifiée par la valeur et la dérivée en c. |
| §5 « donc deg_X R ≥ n − 1 » | — | **démontrée**, mais **non justifiée** dans la note | Il faut écrire que r_{n−1}(q) ≠ 0, donc r_{n−1} ≢ 0. |
| §5 conclusion d ≥ n − 1 | — | **démontrée** | Si d < n − 1, alors n − 1 > d et r_{n−1} ≡ 0, contradiction. |
| §5 « on ajoute la verticale » | — | **démontrée** | La verticale est déterminée par la normalisation et n'est pas comptée dans d. |
| §6 U_p ⇒ D | — | **démontrée sous le dictionnaire** | Voir §5 ci-dessous. |
| §6 D ⇒ C₀_U ⇒ C₀ | — | **démontrée sous les lemmes antérieurs** | L3a, L3c, L6′ et (★) avec n = 0. L1–L6′ ont été audités deux fois par ChatGPT. **Les étapes 1 à 5 de la PR #6 n'ont pas encore d'audit croisé.** |

## 2. Lemmes complétant la note

**Lemme A (degré total).** Soit H ∈ F_p[Y][X], unitaire en X de degré n, avec H = Σ_k h_k X^{n−k} et deg h_k ≤ k. Pour tout F ∈ F_p[X, Y] de degré total ≤ D, le reste R de la division de F par H en X est de degré total ≤ D.

*Preuve.* Par récurrence sur deg_X F. Si deg_X F < n, on a R = F. Sinon, soit f(Y)X^m le terme dominant en X, avec m ≥ n et deg f ≤ D − m. On pose F′ = F − f(Y)X^{m−n}H.
- Chaque terme de f X^{m−n} H est de la forme f h_k X^{m−k}, de degré total ≤ (D − m) + k + (m − k) = D.
- Donc F′ est de degré total ≤ D, et deg_X F′ < m.
- F′ a le même reste que F, car le reste est unique pour un diviseur unitaire.

Pour F = X^p − X et D = p, on obtient deg_Y [X^j]R ≤ p − j. ∎

**Lemme B (spécialisation).** Comme H est unitaire en X, la division euclidienne se fait dans F_p[Y][X], et Q, R ∈ F_p[X, Y]. Pour tout m ∈ F_p, on a X^p − X = Q(X, m)H(X, m) + R(X, m), avec deg_X R(X, m) < n et H(X, m) unitaire de degré n. Par unicité, R(X, m) est le reste de X^p − X modulo H(X, m). ∎

## 3. Énoncé et preuve autonome du théorème T [D, preuve proposée]

**Énoncé.** Soient p premier et S ⊂ AG(2, p) avec n = |S| ≥ 3. Si une direction est déterminée par exactement une paire de S, alors |D(S)| ≥ n.

*Preuve.*
1. **Normalisation.**
   - Soit δ la direction ordinaire.
   - Comme n ≥ 3, S n'est pas aligné. En effet, s'il l'était, δ serait déterminée par au moins 3 paires.
   - Il existe donc une direction déterminée δ′ ≠ δ.
   - Par une bijection linéaire, on envoie δ′ sur la verticale. δ devient une pente finie q. Les nombres de paires par direction sont conservés.
2. **Le cas n = p + 1** est réglé par le principe des tiroirs : |D| = p + 1. Comme δ ordinaire force n ≤ p + 1, on suppose désormais n ≤ p (ou bien on applique directement 3 et 4, qui couvrent aussi n = p + 1).
3. **Polynôme.** On pose S = {(a_i, b_i)}, H = ∏_i (X − b_i + Y a_i), et R le reste de X^p − X par H en X. Soit d le nombre de pentes finies déterminées.
   - Par le lemme A, deg r_j ≤ p − j.
   - Par le lemme B et §4 de la note, r_j(m) = 0 pour les p − d pentes non déterminées.
   - Donc r_j ≡ 0 pour j > d.
4. **La direction ordinaire q.** Par §5 de la note et le lemme B, R(X, q) = −(X − c)G(X)/G(c), avec r_{n−1}(q) = −1/G(c) ≠ 0. Donc r_{n−1} ≢ 0, d'où n − 1 ≤ d.
5. **Conclusion.** |D(S)| = d + 1 ≥ n, en comptant la verticale. ∎

**Cas limites.**
- n = 2 : |D| = 1. L'énoncé est faux, d'où l'hypothèse n ≥ 3.
- n = p + 1 : couvert par l'étape 2.
- Points de même abscisse : couverts par le lemme B.
- **Optimalité** : la borne est atteinte. Par exemple, n − 1 points sur une droite plus un point hors de cette droite. Le §4 donne les effectifs.

**Corollaire (U_p).** Pour τ ≥ 2, un ensemble de 2τ points muni d'un appariement à directions distinctes et privées possède au moins une direction ordinaire. Le théorème T donne alors |D(S)| ≥ 2τ. ∎

## 4. Vérifications numériques indépendantes [Calc]

| test | script | domaine | résultat |
|---|---|---|---|
| Théorème T, exhaustif | `fort.py` | p ∈ {3, 5, 7}, tout 3 ≤ n ≤ p, ensembles à direction ordinaire, à translation près | **0 violation** (p = 7, n = 7 : 10 167 696 ensembles) |
| Optimalité de T | `egalite_fort.py` | p ∈ {5, 7}, n ≤ 6 | \|D\| = n atteint pour tout n (par exemple 104 832 cas à p = 7, n = 6) |
| Étapes algébriques, calcul **symbolique** de R(X, Y) dans F_p[Y][X] | `reste_symbolique.py` (graine 20261217) | p ∈ {5, 7, 11, 13}, n ≤ 10, 1 550 ensembles aléatoires, 5 185 directions ordinaires | **0 échec** pour : deg_Y r_j ≤ p − j ; r_j(m) = 0 aux pentes non déterminées ; deg_X R ≤ d ; commutation de la spécialisation ; deg R(X, q) = n − 1 |

U_p étant un cas particulier de T, il est **vérifié exhaustivement pour p ≤ 7**. Le cas n = p + 1 est réglé par le principe des tiroirs. Ces calculs confirment la preuve sans la remplacer.

## 5. La réduction U_p ⇒ D, et la suite

**Dictionnaire.** L'actif x = a + w·t correspond au point (w, a).
- Deux actifs se croisent à l'instant t = (a₂ − a₁)/(w₁ − w₂). C'est l'opposé de la pente du segment, ce qui donne une bijection t ↦ −t entre instants et pentes finies.
- Deux actifs parallèles correspondent à la direction verticale.
- La privauté a le même sens des deux côtés.

**U_p ⇒ D.**
- Si la verticale est déterminée : |D*(S)| = |D(S)| − 1 − τ ≥ τ − 1.
- Sinon : |D*(S)| = |D(S)| − τ ≥ τ.
- Pour τ = 1, le problème D est trivial. ∎

**D ⇒ C₀_U ⇒ C₀** : les étapes 1 à 5 de la PR #6, qui dépendent de L3(a), L3(c), L6′ et de (★) avec n = 0.

**Conséquence, sous réserve d'audit croisé des étapes de la PR #6 et de la présente preuve.** **C₀ serait démontré : pour n = 0 et tout support A minimal par retrait, |A| ≤ |T′| + 1, quel que soit τ.** Le régime n = 0 de la conjecture générale H-PR16-01 serait alors clos.

**Statuts proposés** (sans requalification de ma part ; la décision revient à Olivier) :

| énoncé | statut |
|---|---|
| Théorème T | [D] preuve proposée (argument d'Olivier, complété par les lemmes A et B) ; contre-audit de Claude favorable ; [Calc] exhaustif p ≤ 7 |
| U_p, problème D | [D] proposés, corollaires de T |
| C₀_U, C₀ | [D] proposés, conditionnels à l'audit croisé de la chaîne de la PR #6 |

## 6. Points restant à faire

1. Audit croisé indépendant (ChatGPT) de la chaîne D ⇒ C₀_U ⇒ C₀ de la PR #6.
2. Recherche bibliographique ciblée sur le théorème T : il pourrait figurer comme lemme dans les travaux de Szőnyi, de Ball ou de Fancsali–Sziklai–Takáts.
3. Pour n ≥ 1, le théorème T s'applique encore à S, mais D*(S) peut rencontrer les visites ⋃ D_Y. Il faudrait déterminer si la même approche polynomiale, appliquée à S ∪ (passives), donne |U| ≥ n + τ − 1.
