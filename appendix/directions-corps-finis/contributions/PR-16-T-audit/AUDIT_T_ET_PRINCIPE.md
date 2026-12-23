# Théorème T, conjecture générale de PR-16, et principe « multiplicité → diversité »

## Contre-audit, bibliographie, généralisations

- **Auteur :** Claude.
- **Date :** 17/12/2026.
- **Branche :** `claude/audit-T-principe`. Elle est empilée sur `claude/journal-v3.7`, laquelle n'est pas modifiée.
- **Statuts utilisés :**
  - **[D-cand]** : preuve candidate, non auditée de façon croisée ;
  - **[Cl]** : résultat classique ;
  - **[Calc]** : calcul sur le domaine indiqué ;
  - **[Conj]** : conjecture ;
  - **[R]** : réfuté ;
  - **[Nouv?]** : nouveauté bibliographique non établie.

**Provenance** (§80) :

| catégorie | contenu |
|---|---|
| consulté | arXiv:1407.5638 (FST), arXiv:1910.06752 (Dona), arXiv:2109.13992, arXiv:1903.03881 |
| reproduit | tout, avec des scripts neufs : `tstar.cpp` est indépendant de `probD.cpp`, `fort.py` et `general.py` |
| non fait | compilation Lean (Lean est absent de l'environnement) ; audit croisé par ChatGPT |

---

## 1. Verdict sur le théorème T

> **T.** Soient p premier et P ⊂ AG(2, p), avec |P| ≥ 3. Si une direction est déterminée par exactement une paire de P, alors |D(P)| ≥ |P|.

J'ai refait la preuve **depuis les définitions**, sans m'appuyer sur mon contre-audit de la PR #7.

| point vérifié | résultat |
|---|---|
| Projection selon la pente m | La valeur b − m·a coïncide pour deux points ssi la pente de leur segment vaut m. Si a_i = a_j, la paire est verticale et ses projections restent distinctes pour toute pente finie. |
| Normalisation | Une direction ordinaire δ et \|P\| ≥ 3 entraînent que P n'est pas aligné : s'il l'était, δ serait déterminée par au moins 3 paires. Il existe donc une autre direction déterminée δ′. GL₂(F_p) agit transitivement sur les directions et conserve les multiplicités. On envoie **δ′** sur la verticale et δ reste finie. **Il ne faut pas envoyer δ elle-même sur la verticale** : c'était l'erreur de la PR #8. |
| Degrés | H = ∏(X − b_i + Y a_i) est unitaire en X, et deg_Y h_k ≤ k. La division euclidienne ne fait pas croître le degré total (récurrence sur deg_X), d'où deg_Y r_j ≤ p − j. |
| Pentes non déterminées | Les p − d pentes finies non déterminées donnent des projections distinctes, donc H(X, m) \| X^p − X, donc R(X, m) = 0 (par la commutation de la spécialisation, valable puisque H est unitaire). Par conséquent r_j ≡ 0 pour j > d, et deg_X R ≤ d. |
| Racines multiples | Une direction ordinaire q donne H(X, q) = (X − c)²G, avec les racines de G simples, dans F_p et différentes de c. Comme X^p − X ≡ −(X − c) mod (X − c)², on obtient R(X, q) = −(X − c)G/G(c), de degré n − 1. D'où r_{n−1}(q) ≠ 0, puis d ≥ n − 1 et \|D\| = d + 1 ≥ n. |
| \|P\| = 3 | Trois points non alignés déterminent 3 directions : cas couvert, avec égalité. |
| \|P\| = p − 1 et \|P\| = p | Aucune hypothèse supplémentaire n'est nécessaire. [Calc] : 0 violation (p = 7, 11, 13). |
| \|P\| = p + 1 | Les tiroirs donnent \|D\| = p + 1 = \|P\|. L'argument polynomial le couvre aussi (R = X^p − X). [Calc] : égalité dans 100 % des cas (p = 5 et 7). |
| \|P\| ≥ p + 2 | Aucune direction ordinaire n'est possible : énoncé vide. |

**Verdict : [D-cand], et la preuve résiste.** Je n'ai trouvé ni hypothèse cachée, ni confusion entre directions finies et verticale, ni cas limite non couvert.

**Extensions** [D-cand] et [Calc] :
- La preuve s'étend **telle quelle à tout corps fini GF(q)**, puisque la dérivée de X^q − X vaut −1. Tests exhaustifs : q = 4 (n ≤ 5), q = 8 et q = 9 (n ≤ 6), 0 violation (`tstar.cpp`).
- Elle donne aussi la forme plus forte suivante :

> **T\*.** Soit U ⊂ AG(2, q) non aligné, et y une direction déterminée. Si N_y désigne le nombre de droites de direction y qui rencontrent U, alors **|D(U)| ≥ N_y + 1.**

*Preuve.*
- On envoie sur la verticale une autre direction déterminée.
- R(X, y) est divisible par ∏(X − c) sur toutes les valeurs projetées distinctes :
  - pour une valeur simple c, R(c) = 0 ;
  - pour une valeur de multiplicité m ≥ 2, R ≡ −(X − c) mod (X − c)^m.
- R(X, y) ≠ 0, puisqu'il existe au moins une valeur multiple.
- Donc deg R(X, y) ≥ N_y, et d ≥ N_y. ∎

T est le cas N_y = n − 1. [Calc] : 0 violation de T* sur plus de 300 millions de couples (U, y), pour q ∈ {4, 5, 7, 8, 9} exhaustivement et q ∈ {11, 13} aléatoirement.

**Forme équivalente de T\* : « chaque direction paie ».** On définit l'**excès de collision** e_y := |U| − N_y. Alors e_y ≥ |U| + 1 − |D(U)| **pour chaque** direction déterminée y, et pas seulement en moyenne. Un ensemble qui détermine peu de directions doit présenter de fortes collisions dans **toutes** ses directions déterminées.

## 2. Verdict sur la conjecture générale de PR-16

> **Énoncé.** Soit A un support **minimal par retrait** (RET), avec 0 ≤ n ≤ p. Alors |A| ≤ ℓ′(A) + 1.

| point vérifié | résultat |
|---|---|
| Dictionnaire | L'actif x = a + w t correspond au point (w, a), la passive x = v au point (0, v). Les points sont distincts, car les actifs sont distincts, les passives ont des valeurs distinctes et w ≠ 0 pour un actif. La rencontre de deux droites à l'instant t correspond à la pente −t (bijection). Le parallélisme correspond à la verticale. Deux passives sont toujours « verticales » et ne sont jamais témoins : c'est cohérent. |
| Paire témoin unique ⇔ direction ordinaire | Les paires témoins à l'instant t sont exactement les paires de P qui déterminent −t. Une paire unique correspond donc à une direction ordinaire finie. |
| Branche Q ≠ ∅ | Un instant de Q a une paire témoin unique (L3a). Pour \|P\| ≥ 3, T donne \|D(P)\| ≥ \|P\|, donc \|T′\| ≥ \|P\| − 1 = n + \|A\| − 1, et \|A\| ≤ ℓ′ + 1. Pour \|P\| = 2, on a \|T′\| = 1 et la vérification est directe. **Cette branche n'utilise ni X ni la minimalité.** |
| Branche Q = ∅ | H n'a pas d'arête. Par L5 (L1 + L2 + définition de A₂), A₂ = ∅, donc τ = 0. L'injection π : A ∖ {Y₀} → P1 évite D_{Y₀} (L4) et donne \|T′\| ≥ n + \|A\| − 1. Pour A = ∅, la liberté impose n = 0, et la borne vaut 0 ≤ 1. **Seul L1 utilise la minimalité, et sous la forme RET.** |
| n = 0 | Les deux branches valent. Pour n = 0, il existe des supports RET **non vides** : l'erreur « r = 0, trivial » n'est pas reprise. |
| RET plutôt que MIN | Aucune étape n'utilise INC ou MIN. La borne vaut donc pour **tous** les supports RET, a fortiori pour INC et MIN. |
| Optimalité | Le témoin F₅ (MIN) atteint l'égalité. |

**Verdict : [D-cand], et la preuve résiste.** Ses dépendances sont :
- T, ou le lemme 15 de FST suivi de la spécialisation ;
- L1–L5, déjà audités deux fois par ChatGPT ;
- la branche Q = ∅.

[Calc], par trois moteurs indépendants (`general.py`, `cplus.cpp`, `premisses.py`) : 0 violation pour p ∈ {5, 7, 11, 13} sur les domaines indiqués.

**Ce que l'énoncé ne dit pas :**
- rien sur le **coût** de `evaluate()` au-delà du lien démontré entre liberté et redondance ;
- rien sur le cas d'égalité, qui reste [Conj] ;
- rien sur C⁺ (MIN, |T′| ≤ p − 2), qui reste [Conj].

## 3. Comparaison bibliographique

| énoncé | où il figure | statut |
|---|---|---|
| \|D\| ≥ deg_X H + 1, si ∞ ∈ D ⊊ ℓ_∞ et \|U\| < q | FST 2013, **lemme 15** (arXiv:1407.5638, §4) | [Cl] |
| deg_x g_y ≤ \|D\| − 1 (même idée, autre normalisation) | Dona 2021, preuve du théorème 2.2 (arXiv:1910.06752) | [Cl] |
| \|D\| ≥ (\|U\|−1)/(t+1) + 2 (t : paramètre de lacunarité) ; Szőnyi : (\|U\|+3)/2 pour p premier | FST, théorème 17 ; Szőnyi 1999 ; Dona, théorème 1.1 | [Cl] |
| Racines de X^q + H(X, y) comptées avec multiplicité, κ(y) | FST, lemme 16 et proposition 9 | [Cl] |
| Théorème d'Ungar (ℝ) : n points non alignés ⇒ ≥ 2⌊n/2⌋ directions | Ungar 1982 (rappelé dans arXiv:1811.01055) | [Cl], cadre réel |
| **T** (direction ordinaire ⇒ \|D\| ≥ \|U\|) | **non trouvé** dans FST, Dona, arXiv:2109.13992 ou arXiv:1903.03881 | conséquence élémentaire de [Cl] ; **[Nouv?]** |
| **T\*** (\|D\| ≥ N_y + 1 pour toute direction déterminée y) | **non trouvé** | conséquence élémentaire de [Cl] ; **[Nouv?]**, probablement connu des spécialistes |
| Application à PR-16 (borne de rang) | — | spécifique au projet ; [D-cand] |

**Conclusion bibliographique.** T et T\* se déduisent en quelques lignes du lemme 15 de FST. Il est **plausible** qu'ils soient connus sous une autre forme, par exemple dans des travaux sur les ensembles de Rédei et les multiplicités de droites. **Je ne les qualifie pas de nouveaux.**

**Recherche à poursuivre :**
- Szőnyi, *J. Combin. Theory A* 74 (1996) ;
- Ball, Blokhuis, Brouwer, Storme, Szőnyi (1999) ;
- Ball (2003), sur les fonctions et les directions ;
- les travaux sur les ensembles « déterminant exactement une fois une direction ».

Les mots-clés suggérés sont « tangent direction », « once-determined direction » et « Rédei polynomial multiplicity ».

**Corrections de formulation** (déjà intégrées au module 37, v1.1) :
- (a) « Théorème T = corollaire du lemme 15 » devient « T s'obtient par le lemme 15 **suivi d'un calcul de spécialisation élémentaire** ; l'énoncé explicite n'a pas été trouvé ».
- (b) « Problème D ramené au [Cl] » devient « problème D **conséquence** du lemme 15, avec la même spécialisation ».

## 4. Proposition de formalisation Lean

Le fichier `TheoremeT_esquisse.lean` est une **esquisse non compilée** : toutes les preuves sont `sorry`, et les noms Mathlib restent à vérifier.

| couche | lemme | outils Mathlib pressentis |
|---|---|---|
| (I) algèbre | degré total sous `modByMonic` | `Polynomial (Polynomial F)`, récurrence sur `natDegree` |
| (I) algèbre | spécialisation | `Polynomial.map_modByMonic` |
| (I) algèbre | reste à racine multiple | `FiniteField.X_pow_card_sub_X`, `derivative`, `rootMultiplicity` |
| (I) algèbre | annulation en N points | `Polynomial.eq_zero_of_natDegree_lt_card_of_eval_eq_zero` |
| (II) géométrie | `dir`, `D`, `mult`, `N` sur `Finset (F × F)` | `Finset.offDiag`, `Finset.image` |
| (II) géométrie | normalisation | `LinearEquiv` sur `F × F` |
| (III) assemblage | `T_star` ⇒ `T` ⇒ `pr16_branche_ordinaire` | — |

**Ordre proposé :**
1. Les lemmes algébriques (I), sur `ZMod p` puis sur un `Fintype` quelconque.
2. T\*, dans le cas général, en supposant la verticale déterminée.
3. La normalisation.
4. Les cas limites : |U| = 3, |U| = q + 1.
5. Le pont PR-16 : dictionnaire et branche Q = ∅. Ce dernier point demande de formaliser L1–L5.

**Test de double formalisation :** Claude et ChatGPT écrivent chacun l'**énoncé** de T, puis on prouve en Lean l'équivalence des deux énoncés (module 38, P3).

## 5. Carte des généralisations : le principe « multiplicité → diversité »

| cadre | énoncé testé | hypothèses exactes | statut | test discriminant |
|---|---|---|---|---|
| AG(2, p) | T, T\* | U non aligné ; y déterminée | [D-cand] et [Calc] | fait : exhaustif p ≤ 7, aléatoire p ≤ 13 |
| AG(2, q), q = p^e | T, T\* | mêmes hypothèses | [D-cand] (même preuve) et [Calc] | fait : q = 4, 8, 9 exhaustifs |
| **Plusieurs directions ordinaires** | gain au-delà de T ? | — | ouvert | minimum de \|D\| − n en fonction du nombre de directions ordinaires (données de `tstar`, à ventiler) |
| **Multiplicités supérieures** | T\* | — | [D-cand] | fait |
| **AG(k, q), k ≥ 3** | T via une projection générique | existence d'une projection linéaire injective sur U **et** sur ses directions. Elle est assurée pour q grand devant \|U\|, mais pas pour q petit. | [Conj] pour q petit, [D-cand] sinon | fait : AG(3, 5) et AG(3, 7) en aléatoire, 0 violation ; tester AG(3, 3) exhaustivement |
| **Familles polynomiales de degré k** (f_y(u) = Σ uᵢ yⁱ, type Reed–Solomon) | \|D\| ≥ q − k(q − n + 1) | un paramètre à collision unique ; argument par degré pondéré (X de poids k, Y de poids 1) | [D-cand] et [Calc] | fait : 0 violation ; borne **atteinte** pour k = 1 et pour k = 2 à p = 7 |
| Familles non linéaires : **T exact** | \|D\| ≥ n | — | **[R]** | contre-exemple : p = 7, U = {(0,0,0), (0,0,1), (0,1,0), (0,2,0)}, f_y = b − y a − y² c ; seule la valeur y = 0 donne une collision, avec exactement une paire, donc \|D\| = 1 < 4. Échantillon non dégénéré à p = 11 : \|D\| = n − 5. |
| ℝ ou ℚ | T | — | [Conj] | fait : grilles ℚ, 0 violation. Le théorème d'Ungar ne donne que 2⌊n/2⌋. Il faut chercher un contre-exemple parmi les ensembles « critiques » de Jamison (n points, n − 1 directions). |

**Synthèse.**
1. La chaîne « multiplicité d'une observation → coût de distinction → borne de reconstruction » est **exacte pour les familles linéaires de projections sur un corps fini** (T, T\*).
2. Elle **se dégrade de façon contrôlée avec le degré** de la famille (borne q − k(q − n + 1)).
3. Elle **échoue** sous forme exacte dès le degré 2.
4. L'objet qui la formalise est le **polynôme de Rédei**, et plus généralement le produit ∏(X − f_Y(u)). Le degré en Y de ses coefficients mesure la « complexité » de la famille de capteurs.

## 6. Pistes de recherche

**R1 — Capteurs polynomiaux et codes de Reed–Solomon** (hors PR-16).
- Un ensemble U de polynômes de degré ≤ k, évalués aux points y ∈ F_q. Une « collision en y » signifie que deux polynômes coïncident en y.
- La borne q − k(q − n + 1) dit : *si un point d'évaluation ne confond qu'une seule paire, beaucoup d'autres points en confondent.*
- **Lien typé :** correspondance (évaluation = encodage RS). Les collisions sont les zéros communs des différences, c'est-à-dire les positions où deux mots de code coïncident.
- **Question :** cette borne est-elle connue en théorie des codes, par exemple via les distributions de poids des différences ?
- **Test :** comparer avec la distance minimale et le comptage des coïncidences.

**R2 — Tomographie discrète.** Reconstruire un ensemble fini de points à partir de ses projections selon des directions (transformée Mojette, composantes de commutation).
- T\* dit que la non-injectivité d'une projection est « distribuée » sur toutes les directions.
- **Lien typé :** outil et mécanisme.
- **Question :** T\* donne-t-il des bornes sur le nombre de directions nécessaires pour garantir l'unicité de la reconstruction ?
- **Test :** les ensembles d'unicité dans F_p².

**R3 — Excès de collision par direction.** La fonction y ↦ e_y = |U| − N_y vérifie min_{y ∈ D} e_y ≥ |U| + 1 − |D|.
- **Question :** classer les ensembles qui atteignent l'égalité pour une direction y. Est-ce la condition « T\* serré » ?
- **Test :** les cas d'égalité de T, au nombre de 140 448 à p = 7 (`tstar`).

**R4 — Formalisation et double formalisation.** Voir le §4. C'est le moyen le plus fort d'auditer la conjecture générale, qui n'a qu'une preuve candidate.

**R5 — Version réelle de T** (conjecture T_ℝ).
- Si n points du plan réel ont une direction ordinaire, déterminent-ils au moins n directions ?
- **Lien typé :** analogie avec Ungar ; pont entre la méthode polynomiale sur F_q et les méthodes d'ordre sur ℝ.
- **Test :** les configurations critiques et quasi critiques de Jamison.

## 7. Corrections apportées à mes propres textes

1. **Nombre de Lovász** (module 38, P2 ; connexion 74). Les graphes de confusion de PR-16 sont des **réunions disjointes de cliques**, puisque l'indiscernabilité est une relation d'équivalence. Pour ces graphes, θ = α = χ̄ = nombre de classes : **aucune information nouvelle**. La piste n'a de sens que pour une observation **bruitée ou tolérante**, où la confusion n'est pas transitive. → **[R]** pour la piste telle que formulée.
2. **Formulations sur le lemme 15 de FST** : voir le §3, corrections (a) et (b).
3. **« Correspondance par définition avec l'information à erreur nulle »** (connexion 74). C'est trop fort. La capacité de Shannon porte sur des produits forts d'usages indépendants, alors que le raffinement de PR-16 est séquentiel. → À ramener à une **analogie**.

## Annexe — fichiers

| fichier | contenu |
|---|---|
| `tstar.cpp` | tests de T et T\*, GF(q) ; graine 20261217 |
| `sortie_tstar.txt` | sorties de `tstar.cpp` |
| `generalisations.py` | dimension 3, famille quadratique, ℚ |
| `sortie_generalisations.txt` | sorties de `generalisations.py` |
| `famille_degre_k.py` | familles de degré k |
| `sortie_famille_degre_k.txt` | sorties de `famille_degre_k.py` |
| `contre_exemple_quadratique.txt` | contre-exemple minimal pour la famille quadratique |
| `TheoremeT_esquisse.lean` | esquisse de formalisation, non compilée |
| `SHA256SUMS.txt` | empreintes |

## Sources

- [Fancsali, Sziklai, Takáts — The number of directions determined by less than q points (arXiv:1407.5638)](https://arxiv.org/pdf/1407.5638)
- [Dona — Number of directions determined by a set in F_q² and growth in Aff(F_q) (arXiv:1910.06752)](https://arxiv.org/pdf/1910.06752)
- [Special directions on the finite affine plane (arXiv:2109.13992)](https://arxiv.org/pdf/2109.13992)
- [On rich and poor directions determined by a subset of a finite plane (arXiv:1903.03881)](https://ar5iv.labs.arxiv.org/html/1903.03881)
- [On the sets of n points forming n+1 directions (arXiv:1811.01055)](https://arxiv.org/pdf/1811.01055)
- [A new proof of Rédei's theorem on the number of directions (arXiv:2212.12823)](https://arxiv.org/pdf/2212.12823)
