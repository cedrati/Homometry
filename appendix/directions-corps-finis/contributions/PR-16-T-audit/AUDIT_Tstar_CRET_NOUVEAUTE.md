# T\*, C_RET et bilan de nouveauté : audit en quatre volets

- **Auteur :** Claude (Anthropic).
- **Date :** 17/12/2026.
- **Branche :** `claude/audit-Tstar-nouveaute`, empilée sur `claude/audit-T-principe` (PR #11), qui n'est pas modifiée.
- **Demande :** Olivier, 17/12, 15:51.

**Garde-fous.**
- Le registre canonique n'est pas modifié et aucun identifiant H-PR n'est créé.
- Aucune branche existante n'est touchée et rien n'est promu dans le Journal central ; l'arbitrage revient à Olivier.

**Correction d'une décision antérieure.** Le fichier `contributions/claude/PR-16-registre-delta/DELTA_REGISTRE_2026-12-17b.md` de la PR #11 **proposait** les identifiants H-PR16-15 à 18. C'était contraire à la consigne « pas de nouveaux identifiants avant arbitrage ».
- Je **retire** ces numéros comme proposition.
- Dans le présent document, les énoncés portent des étiquettes **locales** : T\*, C_RET, Lemme PU (paire unique), Π. Ce ne sont pas des identifiants du registre.
- Je ne corrige pas le fichier de la PR #11, puisque je ne touche pas aux branches existantes. Je le ferai sur instruction.

**Statuts utilisés.**

| code | sens |
|---|---|
| [D-cand] | preuve candidate, rédigée en entier, non auditée de façon croisée |
| [Cl] | résultat classique, référencé |
| [Cl+] | conséquence immédiate de résultats classiques (au plus quelques lignes) |
| [Calc] | vérification numérique sur le domaine indiqué ; **jamais une preuve** |
| [Conj] | conjecture |
| [R] | réfuté |
| [Lean-esq] | esquisse Lean non compilée |
| [Nouv?] | nouveauté bibliographique non établie |

---

## Volet 1 — Audit bibliographique de T\*

### 1.1 Énoncé audité

> **T\*.** Soient q une puissance d'un nombre premier et U ⊂ AG(2, q) un ensemble **non aligné**. Soit y une direction **déterminée** par U, et N_y le nombre de droites de direction y qui rencontrent U. Alors **|D(U)| ≥ N_y + 1.**

Les deux hypothèses sont **nécessaires** :
- **U non aligné :** si U est aligné avec |U| ≥ 2, alors |D| = 1 et N_y = 1, donc 1 ≥ 2 est faux.
- **y déterminée :** si y ne l'est pas, alors N_y = |U|. Un triangle donne |D| = 3 < 4.

### 1.2 Sources consultées et énoncés comparés

| source | ce qui a été lu | énoncé le plus proche | relation avec T\* |
|---|---|---|---|
| **Fancsali–Sziklai–Takáts (FST)**, *J. Algebraic Combin.* 37 (2013) 27–37 ; arXiv:1407.5638 ; préprint CORE 2012 | §§3–4 : définitions, prop. 9, rem. 13, prop. 14, lemmes 15–16, th. 17 (lus en paraphrase et en citations courtes) | **Lemme 15.** Si ∞ ∈ D ⊊ ℓ_∞, alors \|D\| ≥ deg_X H + 1, où X^q − X = R·Q + (−X − H) et R(X, Y) = ∏(X − aY + b). Cadre de la section : \|U\| < q. **Prop. 9.** Si y ∉ D, R(X, y) divise X^q − X. Si y ∈ D, R(X, y) est dans GF(q)[X^{s(y)}]. **Lemme 16.** (κ(y)+t(y))/(t(y)+1) ≤ deg_X H, où κ(y) compte les racines de X^q + H(X, y) dans GF(q), avec multiplicité. | **T\* = lemme 15 + un pas classique** (§1.3). Le lemme 16 est d'une autre nature (dérivée, s et t) : il donne le théorème 17, et non T\*. **T\* n'est pas énoncé.** |
| **Dona**, *Discrete Comput. Geom.* 66 (2021), DOI 10.1007/s00454-021-00284-6 ; arXiv:1910.06752 | th. 2.2 et sa preuve, lemme 2.1 | Dans la preuve du th. 2.2 : « le x-degré de g_y est au plus \|D\| − 1 », c'est-à-dire la même borne que le lemme 15 dans une autre normalisation. Le lemme 2.1 est l'argument des tiroirs pour \|A\| > q. | Même ingrédient que FST. **Le nombre de droites d'une direction n'est pas relié à \|D\|.** |
| **Ghidelli**, *On rich and poor directions determined by a subset of a finite plane*, arXiv:1903.03881 | déf. 1.2 et 2.1, th. 1.3, lemmes 2.3 à 2.9, prop. 3.6–3.7, rem. 3.2 | Rem. 3.2 : la multiplicité de x − k dans R_U(x, m) est le nombre de points de U sur la droite v = mu − k. La prop. 3.6 traite le reste T_{U,n} = (x^p − x)^n mod R_U, **nul aux directions non riches**. Le reste **n'est pas analysé aux directions riches**. | Le dictionnaire de N_y y figure (rem. 3.2). Le cadre (directions riches ou pauvres, \|U\| = np − r) est **différent**. Aucun énoncé de type T\*. |
| **Di Benedetto–Solymosi–White** (lemme cité et reproduit), via **Yip**, *On the directions determined by Cartesian products and the clique number of generalized Paley graphs*, arXiv:2010.01784 | lemme 2.1 et th. 1.1–1.6 de Yip | **Lemme 2.1.** Si H·F = x^q + Σ h_i(y) x^{q−i} et si c_i = h_i(0) ≠ 0 pour un 1 ≤ i ≤ q, alors \|D\| ≥ q + 1 − i. | Équivalent au lemme 15 spécialisé en une direction : **T\* en découle par le même pas** (§1.3), sous réserve de vérifier leur convention sur ∞. Aucun énoncé de type T\*. |
| **Blokhuis**, *Combinatorial problems in finite geometry and lacunary polynomials* (ICM 2002 ; arXiv:math/0304463) | §4 « The connection » | Pour une fonction (\|U\| = q, ∞ ∉ D) et y ∈ D, R(X, y) = X^q + g(X) est **lacunaire**, et les r_i s'annulent identiquement en petits indices. Le résumé consulté ne permet pas de citer la borne exacte. Le calcul refait ici donne deg g ≤ \|D_f\|. Le pas « partie sans facteur carré » est le **premier pas standard** des preuves du théorème de Rédei. | Pour \|U\| = q et ∞ ∉ D, on obtient immédiatement \|D\| ≥ N_y. T\* ajoute « + 1 » en renormalisant. **Pas d'énoncé de type T\*.** |
| **Kiss–Somlai**, *Special directions on the finite affine plane*, arXiv:2109.13992 | résumé, prop. 3.1, th. 1.1 | **Prop. 3.1.** Si S, de taille kp, a k ≥ 2 directions spéciales (non équidistribuées), la fonction de projection est un polynôme de degré ≤ k − 2. | **Analogie de forme** : la complexité de la projection est bornée par le nombre de directions. La notion (équidistribution) et l'objet (degré, et non taille de l'image) sont différents. Ni implication ni équivalence connue. |
| **Ghidelli–Kiss–Somlai**, arXiv:2609.21779 (2026) | résumé, énoncés principaux | Inexistence d'ensembles à exactement 4 directions spéciales pour p grand. | Hors sujet pour T\*. |
| **Adriaensen–Csajbók–Weiner**, arXiv:2609.40023 (2026) | résumé, énoncés principaux | Directions équidistribuées ; directions « déterminées de manière croisée » | Aucun énoncé de type T\*. |
| **Ball–Gács** (préprint CORE 2007) | énoncés | M(f), I(f), droites riches | Aucun énoncé de type T\*. |
| **Ball (2003)**, *The number of directions determined by a function over a finite field*, JCTA 104 | **non lu en texte intégral** : seule la notice bibliographique est accessible ici | — | **Incertitude assumée.** Comme Ball–Blokhuis–Brouwer–Storme–Szőnyi (1999) et Szőnyi (1996, 1999), qui ne sont connus que par les citations de FST, de Ghidelli et de Di Benedetto–Solymosi–White, ce texte n'a pas été vérifié directement. |

### 1.3 Démonstration de l'implication « lemme 15 de FST ⇒ T\* »

On se place dans les conventions de FST :
- U de taille n < q ;
- ∞ ∈ D, ce qui est permis par une collinéation affine envoyant sur ∞ une direction déterminée **différente de y**. Une telle direction existe parce que U n'est pas aligné ;
- R(X, Y) = ∏(X − aY + b) ;
- X^q − X = R·Q + ρ, avec ρ := −X − H.

On écrit aussi ρ_y := ρ(X, y).

1. **ρ_y est le reste de X^q − X modulo R(X, y).** R est unitaire en X, donc l'évaluation Y ↦ y commute avec la division euclidienne (unicité du reste).
2. **ρ_y ≠ 0.** Comme y ∈ D, R(X, y) a une racine multiple (FST, prop. 9, ou directement), donc ne divise pas X^q − X.
3. **Pas classique (partie sans facteur carré).** On pose s_y := ∏(X − c), produit sur les racines c **distinctes** de R(X, y). Ces racines sont dans GF(q), car R(X, y) se scinde. Alors s_y divise R(X, y) et X^q − X, donc s_y divise ρ_y = (X^q − X) − R(X, y)Q(X, y). D'où N_y = deg s_y ≤ deg ρ_y.
4. **Conclusion.** Si N_y ≥ 2, alors deg ρ_y ≥ 2, donc deg ρ_y = deg_X H(X, y) ≤ deg_X H ≤ |D| − 1 par le lemme 15. Si N_y = 1, on a |D| ≥ 2 = N_y + 1, puisque ∞ ≠ y sont toutes deux déterminées. Le cas D = ℓ_∞, exclu par le lemme 15, est trivial : |D| = q + 1 > N_y. ∎

**Ce que l'implication ne couvre pas.** Le cadre de FST est |U| < q.
- Pour |U| > q, T\* est trivial par les tiroirs.
- Pour |U| = q, il faut soit la preuve autonome du volet 2, soit l'argument lacunaire classique (Blokhuis, §4) quand ∞ ∉ D.

La preuve autonome du volet 2 couvre **tous** les |U|.

**L'implication réciproque est fausse.** T\* n'implique pas le lemme 15 : celui-ci borne |D| par le degré du reste **bivarié**, alors que T\* ne voit qu'une direction à la fois.

**Comparaison avec le lemme 16 et la borne de Szőnyi.** Pour p premier, le lemme 16 donne |D| ≥ (|U| + 3)/2, mais pas T\*.
- Une grille k × k donne |D| ≥ (k² + 3)/2 par Szőnyi, mais seulement |D| ≥ N_horizontale + 1 = k + 1 par T\*.
- À l'inverse, un ensemble qui a une direction ordinaire donne |D| ≥ |U| par T\*, ce qui dépasse Szőnyi.

**Les deux bornes sont incomparables.**

### 1.4 Verdict du volet 1

| classement demandé | réponse |
|---|---|
| énoncé déjà explicite dans la littérature | **non trouvé** dans les 9 sources lues. Ball 2003, Ball–Blokhuis–Brouwer–Storme–Szőnyi 1999 et Szőnyi 1996/1999 **n'ont pas été lus**. |
| conséquence immédiate d'un lemme existant | **oui, à un pas classique près** : lemme 15 de FST (ou la borne équivalente de Dona, ou le lemme 2.1 de Di Benedetto–Solymosi–White), plus le pas « partie sans facteur carré », qui est standard dans les preuves du théorème de Rédei. L'ensemble tient en quatre lignes. Statut **[Cl+]**. |
| conséquence nécessitant un argument supplémentaire | uniquement pour **\|U\| = q avec ∞ ∈ D**, hors du cadre de FST, où la preuve autonome est nécessaire. Ce n'est pas une difficulté mathématique. |
| résultat réellement distinct | **non.** Il est très plausible que T\* soit du folklore pour les spécialistes. **Je ne revendique aucune nouveauté.** |

**Conséquence pour T** (cas N_y = |U| − 1) : même verdict, [Cl+], [Nouv?].

---

## Volet 2 — Audit formel de la preuve de T\*

La preuve est reprise **depuis les définitions**, sans s'appuyer sur les conclusions antérieures.

### 2.1 Cadre et notations

- q = p^e, et F = GF(q).
- Points (a, b) ∈ F². Directions : les pentes m ∈ F, et la verticale (a constant).
- La droite de pente m par (a, b) est {(a′, b′) : b′ − m a′ = b − m a}. Sa « valeur projetée » est b − m a.
- U = {(a_i, b_i)}, avec n = |U|.
- **Polynôme de Rédei** H(X, Y) := ∏_i (X − b_i + Y a_i) ∈ F[Y][X]. Il est unitaire en X, de degré n.
- Pour une pente m, les racines de H(X, m) sont les valeurs projetées b_i − m a_i. La multiplicité m_c de la racine c est le nombre de points de U sur la droite de valeur c.
- N_m = nombre de racines distinctes ; m est déterminée ⇔ un m_c est ≥ 2.
- **Reste** R(X, Y) := (X^q − X) mod H, de degré en X < n. Si n > q, R = X^q − X.
- d_f := nombre de pentes **finies** déterminées.

### 2.2 Les lemmes, séparés

**Lemme N (normalisation).** Si U n'est pas aligné et si y ∈ D, il existe g ∈ GL₂(F) qui envoie une direction déterminée δ′ ≠ y sur la verticale et y sur une pente finie, et qui conserve |D|, N_y et la relation de parallélisme.
- *Preuve.* |D| ≥ 2 car U n'est pas aligné, d'où δ′.
- GL₂(F) agit 2-transitivement sur les q + 1 directions (droites vectorielles) ; on prend g avec g(δ′) = vertical et g(y) ≠ vertical.
- Une application affine bijective envoie droites sur droites et classes de parallélisme sur classes de parallélisme. ∎
- **Point de vigilance :** il ne faut **pas** envoyer y elle-même sur la verticale. C'était l'erreur de la PR #8.

**Lemme Deg (degré total).** On munit X et Y du poids 1. Si P a un degré total ≤ q, alors P mod H aussi. En particulier, deg_Y r_j ≤ q − j pour R = Σ r_j X^j.
- *Preuve.* Chaque facteur de H a un degré total ≤ 1, donc H = X^n + Σ_k h_k X^{n−k}, avec deg h_k ≤ k.
- Un pas de réduction remplace c(Y)X^e (e ≥ n) par −c(Y)X^{e−n} Σ_k h_k X^{n−k}. Chaque terme a un degré total ≤ deg c + e − n + n.
- Le degré en X diminue strictement, donc la réduction termine. ∎
- *Note :* H n'est pas homogène, à cause des constantes b_i. Seule l'inégalité deg h_k ≤ k est utilisée.

**Lemme Spe (spécialisation).** Pour tout m ∈ F, R(X, m) = (X^q − X) mod H(X, m).
- *Preuve.* L'évaluation φ_m : F[Y][X] → F[X] est un morphisme d'anneaux. On a φ_m(H) = H(X, m), unitaire de même degré n.
- X^q − X = QH + R donne X^q − X = φ_m(Q)H(X, m) + R(X, m), avec deg R(X, m) < n.
- Le reste est unique. ∎
- **C'est le seul endroit où l'unitarité est indispensable.**

**Lemme ND (pentes non déterminées).** Si m n'est pas déterminée, alors R(X, m) = 0.
- *Preuve.* Les racines de H(X, m) sont distinctes et dans F, donc H(X, m) divise X^q − X = ∏_{c ∈ F}(X − c), puis on applique Spe. ∎

**Lemme Ann (annulation).** Si j > d_f, alors r_j ≡ 0. Donc deg_X R ≤ d_f.
- *Preuve.* r_j s'annule aux q − d_f pentes finies non déterminées (lemme ND). Son degré est ≤ q − j < q − d_f (lemme Deg), donc r_j = 0.
- Si d_f = q, l'énoncé dit deg_X R ≤ q, ce qui est vrai. ∎

**Lemme Loc (calcul local).** Pour c ∈ F et 2 ≤ k ≤ q : X^q − X ≡ −(X − c) mod (X − c)^k.
- *Preuve.* En caractéristique p, (X − c)^q = X^q − c^q = X^q − c. Donc X^q − X = (X − c)^q − (X − c), et (X − c)^q ≡ 0 mod (X − c)^k pour k ≤ q. ∎
- **L'hypothèse k ≤ q est nécessaire :** pour k = q + 1, la congruence est fausse, et le test de mutation (§2.5) le détecte.
- Elle est **automatiquement satisfaite**, puisqu'une droite de AG(2, q) a q points et que m_c ≤ q.
- *Corps non premiers :* seul c^q = c est utilisé. Il vaut dans tout GF(q). **Rien n'est propre à q = p.**

**Lemme Div (divisibilité par les facteurs distincts).** Soit m une pente finie déterminée. Alors R(X, m) ≠ 0, et ∏_c (X − c) divise R(X, m), le produit portant sur les N_m valeurs projetées distinctes.
- *Preuve.* Par Spe, R(X, m) ≡ X^q − X mod (X − c)^{m_c} pour chaque c.
  - Si m_c = 1, (X − c) divise X^q − X, donc R(X, m).
  - Si m_c ≥ 2, Loc donne R(X, m) ≡ −(X − c) mod (X − c)^{m_c}. Donc (X − c) divise R, **avec une valuation exactement 1** en c.
- **Non-nullité :** il existe un c tel que m_c ≥ 2, et alors R ≡ −(X − c) ≠ 0 mod (X − c)^{m_c}.
- **Facteurs distincts :** les (X − c) sont deux à deux premiers entre eux, donc leur produit divise R. ∎

**Conclusion (T\*).** Après normalisation, y est une pente finie déterminée et la verticale est déterminée. On a donc :

N_y ≤ deg R(X, y) ≤ deg_X R ≤ d_f = |D| − 1. ∎

### 2.3 Cas limites

| \|U\| | situation | T\* |
|---|---|---|
| 0, 1 | aucune direction déterminée | vide (vrai) |
| 2 | aligné : \|D\| = 1, N = 1 | **faux sans l'hypothèse « non aligné »**, exclu par elle |
| ≥ 3 aligné | \|D\| = 1 | exclu |
| 3 non aligné | \|D\| = 3, N_y = 2 | égalité |
| q | couvert par la preuve autonome : nulle part on n'a supposé n < q | vrai ; hors du cadre de FST |
| q + 1 | tiroirs : chaque direction est déterminée, \|D\| = q + 1 ≥ N_y + 1 car N_y ≤ q ; la preuve donne R = (X^q − X) mod H avec n = q + 1 > q, donc R = X^q − X | vrai |
| > q + 1 | idem | vrai |

### 2.4 Hypothèses implicites repérées

1. **« U non aligné » est nécessaire**, et pas seulement commode : il fournit δ′ ≠ y. Il était présent dans l'énoncé de la PR #11, mais il faut l'écrire comme hypothèse et non comme remarque.
2. **Unitarité de H en X.** Elle est automatique : coefficient 1 de X dans chaque facteur. Le lemme Spe en dépend.
3. **Toutes les racines de H(X, m) sont dans F.** C'est automatique, puisque H se scinde par construction. Le lemme ND l'utilise.
4. **m_c ≤ q.** Automatique (lemme Loc).
5. **La verticale est déterminée après normalisation.** C'est elle qui donne « + 1 ». Si l'on normalise une direction non déterminée, on n'obtient que |D| ≥ N_y. C'est la forme lacunaire classique de Blokhuis pour les fonctions.

**Trois passages méritent un lemme séparé**, et sont isolés ici : Spe, Loc et Ann. Ce sont aussi les trois lemmes algébriques de l'esquisse Lean (`TheoremeT_esquisse.lean`), qui **n'est pas compilée**.

### 2.5 Contrôle numérique des étapes [Calc]

Le script `verif_etapes_Tstar.py` est un code neuf. Il **vérifie chaque lemme intermédiaire**, et pas seulement la conclusion, sur des ensembles aléatoires où la verticale est déterminée.

| q | ensembles | directions finies déterminées | échecs, de E1 (Deg) à E7 (conclusion) |
|---|---|---|---|
| 4 | 1 245 | 4 409 | 0 |
| 5 | 1 241 | 5 413 | 0 |
| 7 | 1 214 | 7 356 | 0 |
| 8 | 1 199 | 8 430 | 0 |
| 9 | 1 218 | 9 644 | 0 |

La taille n varie de 3 à q + 2, ce qui couvre |U| = q, q + 1 et q + 2. Le lemme Loc est vérifié exhaustivement pour 2 ≤ k ≤ q.

**Test de mutation** (le contrôle n'est pas vacuitaire) :
- en remplaçant la borne par deg R ≤ d_f − 1, on obtient **1 068 échecs** (q = 5) et **888** (q = 8), ce qui montre que l'égalité est fréquente ;
- en étendant Loc à k = q + 1, on obtient **5 et 8 échecs**.

**Contrôle sur la conclusion seule** (`tstar.cpp`) :
- exhaustif : q = 4 (n = 3 à 7, soit jusqu'à q + 3) et q = 5 (n = 2 à 7) ;
- aléatoire : q = 8 (n = 7 à 10) et q = 9 (n = 8 à 11) ;
- résultat : 0 violation de T et de T\*.

**Ces calculs ne sont pas des preuves.**

**Verdict du volet 2 : [D-cand].** Je n'ai trouvé aucune faille. Le seul point délicat est l'hypothèse de non-alignement, qui est nécessaire et maintenant explicitée.

---

## Volet 3 — C_RET : le théorème C pour un support RET

### 3.1 Les deux formulations

**(C-orig)** `00_sources/EXTREMAL_ET_BORNES.md`, §1.2 (branche `claude/pr16`).
- **Cadre :** p ≥ 5 premier, n ≥ 1. Le **rang** est r = r(X, M) = min{|M′| : M′ ⊆ M, X libre sur M′}.
- On **fixe** un support A de cardinal r (MIN), et ℓ′ et τ sont calculés sur A.
- **Énoncé :** r ≤ ℓ′ + max(1, τ).

**(C_RET), énoncé autonome proposé.**
- **Cadre :** p premier quelconque, 0 ≤ n ≤ p, V ⊆ F_p avec |V| = n, X un actif.
- A est un ensemble fini d'actifs distincts, **minimal par retrait (RET)** : X est libre sur A, et non libre sur A ∖ {Y} pour tout Y ∈ A. On ne suppose ni INC ni MIN.
- On pose ℓ′(A) = |T(A)| − n, et τ(A) est le nombre de composantes de H(A) qui sont des arbres d'au moins 2 sommets, tous dans A₂(A).
- **Énoncé :** |A| ≤ ℓ′(A) + max(1, τ(A)).

**Lien entre les deux.** MIN ⇒ RET, donc C_RET contient C-orig. La réciproque est fausse : il existe des supports RET non MIN, par exemple le témoin F₇ de la PR #2, qui n'est pas de rang minimal.

**Pièges de notation.**
- Dans C-orig, r est un **rang** et désigne une cardinalité minimale. Dans C_RET, |A| est le cardinal d'un support **quelconque** RET. Il ne faut pas écrire r pour |A|.
- **« n = 0 ⇒ r = 0 » est VRAI pour le rang :** ∅ ⊆ M, H_X(∅) = D_X = ∅ = T(∅), donc X est libre sur ∅ et r = 0.
- **« n = 0 ⇒ |A| = 0 » est FAUX pour les supports RET :** il existe des supports RET non vides avec n = 0. Il y en a 300 à p = 5, k = 2 (`06_portee_C2`).
- L'erreur passée consistait à transporter la première affirmation vers la seconde. **Je ne la reprends pas.** En revanche, pour n = 0, les supports **MIN** sont vides.

### 3.2 Preuve de C_RET

**Ingrédients.** Seul L1 utilise la minimalité (RET).
- **L1 :** tout Y ∈ A épingle un instant de T(A).
- **L2 :** |Pin(t)| ≤ 2.
- **L3 :** à un instant de Q, il y a une seule paire témoin et aucune visite ; deux instants de Q donnent deux arêtes distinctes, donc **H est simple**.
- **L4 :** Pin(t) ⊆ {Y} pour t ∈ D_Y.
- **L5 :** les sommets de A₂ ne sont pas isolés.

Les preuves sont dans `04_audit_L/CLAUDE_preuves_L1_L4_et_contre_audit_C2.md` (branche `claude/pr16`). Je les ai **relues ligne à ligne** pour cette passe.
- L1 est valable même si |A| = 1. Dans ce cas, A ∖ {Y} = ∅ ; une paire témoin de 𝒜(∅) devrait être formée de deux passives, ce que (F2) exclut.
- Aucune des preuves n'utilise n ≥ 1 ni n < p.

**Cas A = ∅.** X libre sur ∅ ⇔ D_X ⊆ T(∅) = ∅ ⇔ n = 0. L'ensemble vide est alors RET (vacuité), et 0 ≤ 0 + 1. ∎

**Cas A ≠ ∅.**
1. **Choix de Y₀.** On prend Y₀ dans une composante-arbre si τ ≥ 1, et quelconque sinon.
2. **Application f sur A ∖ {Y₀}, avec f(Y) un instant épinglé par Y.**
   - **Y ∈ A₁ :** f(Y) ∈ P1 tel que Pin(f(Y)) = {Y}. C'est injectif, puisque chaque instant de P1 n'a qu'un épingleur.
   - **Y ∈ A₂ :** f(Y) ∈ Q est une arête de H incidente à Y. On traite chaque composante K de H (graphe simple, par L3).
     - **(a) K contient z ∈ A₁.** On prend un arbre couvrant enraciné en z, et chaque autre sommet reçoit l'arête vers son parent. C'est injectif, car chaque arête est l'arête parentale d'un seul enfant. Tous les sommets de K ∩ A₂ sont servis.
     - **(b) K ⊆ A₂ contient un cycle.** On prend un sous-graphe couvrant unicyclique (un arbre couvrant plus une arête), dont le cycle a une longueur ≥ 3 puisque H est simple. On oriente le cycle : chaque sommet du cycle reçoit son arête sortante, et chaque autre sommet reçoit l'arête vers son parent (racine sur le cycle). C'est une bijection entre les |K| sommets et les |K| arêtes. Tous les sommets sont servis.
     - **(c) K ⊆ A₂ est un arbre.** On a |K| ≥ 2 par L5. Il est enraciné en Y₀ si Y₀ ∈ K, et en un sommet quelconque sinon. Les |K| − 1 sommets non racines reçoivent l'arête vers leur parent.
     - **(d)** Un sommet isolé n'est jamais dans A₂, par L5. Un sommet isolé de A₁ ne demande rien.
   - **Défaut d'injectivité :** seules les racines des cas (c) ne sont pas servies. Il y en a τ, dont Y₀ si τ ≥ 1. L'image de f couvre donc au moins |A| − 1 − (τ − 1)⁺ sommets, de façon injective, car P1 ∩ Q = ∅.
3. **f évite D_{Y₀}.**
   - **Valeurs dans P1 :** si f(Y) ∈ D_{Y₀}, alors L4 donne Pin(f(Y)) ⊆ {Y₀}, alors que Pin(f(Y)) = {Y} avec Y ≠ Y₀ : contradiction.
   - **Valeurs dans Q :** par L3, il n'y a aucune visite à ces instants.
4. **D_{Y₀} ⊆ T(A) et |D_{Y₀}| = n.** Pour t ∈ D_{Y₀}, la paire {Y₀, h_{Y₀(t)}} est témoin. L'application t ↦ Y₀(t) est bijective, donc |D_{Y₀}| = n, **y compris pour n = 0 ou n = p**.
5. **Conclusion.** |T(A)| ≥ n + |A| − 1 − (τ − 1)⁺, c'est-à-dire |A| ≤ ℓ′ + max(1, τ). ∎

**Statut :** [D-cand]. La preuve est la même que C-orig : **elle n'a jamais utilisé MIN**. Elle est réécrite ici avec |A| et le cadre élargi.

### 3.3 Cas particuliers demandés

| cas | traitement |
|---|---|
| A = ∅ | ⇔ n = 0 ; borne 0 ≤ 1 |
| **n = 0, A ≠ ∅** | Le cas existe. RET impose \|A\| ≥ 2, car si A = {Y}, X est libre sur A ∖ {Y} = ∅. C_RET s'applique tel quel, avec D_{Y₀} = ∅. **Ce n'est pas « trivial ».** |
| **n = p** | D_Y = F_p pour tout actif, donc T(A) = F_p dès que A ≠ ∅. X est libre sur tout A non vide, et ne l'est pas sur ∅. RET impose \|A\| = 1, et ℓ′ = 0, d'où 1 ≤ 1. C_RET le donne aussi : A = {Y₀} et f vide. |
| \|P\| = n + \|A\| = 2 | (n, \|A\|) = (2, 0) est impossible (A = ∅ impose n = 0). (1, 1) : \|T′\| = 1, ℓ′ = 0, et 1 ≤ 1. (0, 2) avec pentes égales : X est libre sur {Z}, donc ce n'est **pas RET**. (0, 2) avec pentes distinctes : \|T′\| = 1, ℓ′ = 1, et 2 ≤ 2. |
| p = 2, 3 | Aucune division par 2 ou 3 dans L1–L5 ni dans C_RET. |

### 3.4 Borne générale |A| ≤ ℓ′(A) + 1 pour tout support RET

> **Lemme PU (paire unique)** [D-cand, Cl+ via T]. Soient V, avec |V| = n, et A un ensemble d'actifs tels que |P| := n + |A| ≥ 3. Si un instant de T(A) a **une seule** paire témoin, alors |T(A)| ≥ n + |A| − 1.
>
> Ce lemme ne fait intervenir **ni X ni la minimalité**.

**Preuve.**
- **Dictionnaire :** l'actif (w, a) correspond au point (w, a), la passive h_v au point (0, v). Ces points sont distincts.
- Deux droites de pentes différentes w₁ ≠ w₂ se rencontrent à t ⇔ (a₂ − a₁)/(w₂ − w₁) = −t. Les paires témoins à t sont donc exactement les paires de P qui déterminent la pente −t.
- Les paires de même w (parallèles, ou deux passives) déterminent la verticale.
- Ainsi |T(A)| = |D(P)| − [verticale ∈ D(P)] ≥ |D(P)| − 1.
- Une paire témoin unique à t est une direction ordinaire, donc T donne |D(P)| ≥ |P|. ∎

**Dichotomie.** Soit A un support RET.
- **Q ≠ ∅ :** un instant de Q a une paire témoin unique (L3a). Le lemme PU s'applique si |P| ≥ 3. Le cas |P| = 2 est traité au §3.3.
- **Q = ∅ :** H n'a pas d'arête. Par L5, A₂ = ∅, donc τ = 0, et C_RET donne |A| ≤ ℓ′ + 1.

> **Théorème (borne générale)** [D-cand]. Pour tout p premier, tout 0 ≤ n ≤ p et tout support RET A : |A| ≤ ℓ′(A) + 1.

**Observations d'audit.**
1. Dans la branche Q ≠ ∅, **toute la machinerie H, τ et C est inutile.** Dans la branche Q = ∅, seuls L1, L4 et L5 servent. Le paramètre τ et le théorème C généraux sont donc **subsumés** par la borne générale : ils restent vrais, mais ne sont plus nécessaires.
2. La branche « paire unique » est plus large que Q ≠ ∅. Un instant de P1 peut avoir une paire témoin unique {Y, h_v}. Je n'utilise pas cette extension.
3. **Contrôle numérique de C_RET.** Il porte sur premisses.py (p = 5, 7), n0.cpp (n = 0), verif_np.py (n = p) et le moteur C₀ jusqu'à F₁₁ (|A| ≤ 5). Aucune violation.
4. **Aucun support RET avec τ ≥ 3 n'a été rencontré** dans ces domaines. C_RET pour τ ≥ 3 n'est donc **pas testé numériquement**. La borne générale, elle, est testée par `general.py` (0 violation).

---

## Volet 4 — Bilan de nouveauté

### 4.1 Tableau

| Résultat | Statut mathématique | Antécédents bibliographiques | Nouveauté possible |
|---|---|---|---|
| **Lemme 15 de FST** | [Cl] | FST 2013 ; borne équivalente chez Dona 2021 et au lemme 2.1 de Di Benedetto–Solymosi–White | — |
| **Pas « partie sans facteur carré »** : s_y divise (X^q − X) mod R(X, y) | [Cl] | premier pas standard des preuves du théorème de Rédei (Blokhuis §4 ; FST prop. 9) | — |
| **T\*** (\|D\| ≥ N_y + 1) | [D-cand], audité au volet 2 ; [Cl+] | conséquence en quatre lignes des deux lignes précédentes (§1.3). **Énoncé explicite non trouvé** ; Ball 2003, Ball–Blokhuis–Brouwer–Storme–Szőnyi 1999 et Szőnyi 1996/1999 non lus | **très faible.** Reformulation utile (« chaque direction déterminée paie »). Probablement du folklore. **Ne pas revendiquer.** |
| **T** (direction ordinaire ⇒ \|D\| ≥ \|U\|) | [D-cand] ; [Cl+] | cas N_y = n − 1 de T\* | **très faible** ; même verdict |
| T\* pour \|U\| = q, ∞ ∈ D (hors du cadre de FST) | [D-cand] | argument lacunaire de Blokhuis pour ∞ ∉ D ; même technique | négligeable (même preuve) |
| T\* sur GF(q) non premier | [D-cand] ; [Calc] q = 4, 8, 9 | FST traite GF(q) | aucune |
| **Lemme PU** (paire témoin unique ⇒ \|T(A)\| ≥ n + \|A\| − 1) | [D-cand] ; [Cl+] | T plus le dictionnaire de dualité, qui est élémentaire | **traduction** de T dans le modèle PR-16 ; aucune nouveauté de méthode |
| **L1–L6, (★)**, structure d'épinglage | [D-cand], audité deux fois par ChatGPT | aucun antécédent trouvé : la notion de support libre et RET est propre à PR-16 | **propre au modèle.** Combinatoire élémentaire ; sa valeur est structurelle |
| **C_RET** (\|A\| ≤ ℓ′ + max(1, τ), support RET) | [D-cand] | aucun : modèle propre | propre au modèle ; **subsumé** par la borne générale |
| **Borne générale** \|A\| ≤ ℓ′ + 1 (tout RET, 0 ≤ n ≤ p) | [D-cand] ; [Calc] p ≤ 13 selon les domaines | **techniquement** : T (classique) + L1, L4, L5 | **énoncé nouveau dans un modèle nouveau, mais pas méthode nouvelle.** La profondeur est entièrement dans le cadre Rédei–Szőnyi–FST. L'apport propre est la **dichotomie** : soit une paire témoin unique (et la géométrie classique conclut), soit Q = ∅ (et l'injection conclut). |
| C₂ | [D-cand] (audité) | — | subsumé |
| C⁺ (RET, \|T′\| ≤ p − 2) | **[R]** (témoin F₇, ChatGPT) | — | résultat négatif propre, à conserver |
| C⁺ (MIN, sans restriction) | **[R]** (témoin F₅, Claude) | — | résultat négatif propre, à conserver |
| C⁺ (MIN, \|T′\| ≤ p − 2) ; Ég (cas d'égalité) | [Conj] | — | **candidat le plus sérieux à un apport propre** : il demande d'aller au-delà de T |
| Famille de degré k : \|D\| ≥ q − k(q − n + 1) | [D-cand] ; [Calc] | méthode de Rédei à degré pondéré ; **bibliographie non faite** (codes de Reed–Solomon, polynômes de Rédei généralisés) | [Nouv?] **non évalué** |
| T exact pour des familles non linéaires | **[R]** (p = 7) | — | résultat négatif |
| T sur ℝ | [Conj] | Ungar, Jamison | non évalué |
| Analogie T\* ↔ Kiss–Somlai, prop. 3.1 | analogie (non démontrée) | Kiss–Somlai | piste, pas un résultat |
| Esquisse Lean de T et T\* | [Lean-esq], **non compilée** | — | — |

### 4.2 Test de l'hypothèse de travail d'Olivier

> « T\* serait une conséquence assez proche de Rédei–Szőnyi/FST, et l'application au mécanisme RET serait plus distinctive. »

1. **Première moitié : confirmée, et même renforcée.** T\* n'est pas seulement « proche » : c'est le lemme 15 plus un pas standard, en quatre lignes (§1.3).
2. **Seconde moitié : confirmée avec une nuance importante.**
   - L'énoncé « |A| ≤ ℓ′ + 1 pour tout RET » est distinctif, au sens où il porte sur un objet absent de la littérature consultée.
   - Mais **sa preuve finale n'utilise presque rien de la machinerie propre** : L1, L4, L5 et la dichotomie Q = ∅ / Q ≠ ∅.
   - L'apport propre de PR-16 est donc :
     - **(i)** le modèle et la notion de support RET ;
     - **(ii)** l'observation qu'une **obstruction RET (A₂ ≠ ∅) force une direction ordinaire** dans la configuration duale ;
     - **(iii)** les résultats négatifs (C⁺ réfutée sous deux formes, non-monotonie de la liberté) ;
     - **(iv)** les questions ouvertes C⁺-MIN et Ég.
   - Le point (ii) est, à mon avis, **le noyau distinctif** : c'est un pont entre une propriété de minimalité informationnelle et une propriété d'incidence classique.
3. **Contre-hypothèse testée.** La borne générale pourrait-elle se déduire **directement** d'un résultat classique, sans L1–L5 ?
   - Le lemme PU ne s'applique que s'il existe une paire témoin unique.
   - Sans L1 et L5, rien ne l'assure : il existe des configurations sans aucune paire témoin unique (par exemple un faisceau de 3 droites par un même point avec n = 0).
   - Pour celles-ci, |T(A)| ≥ n + |A| − 1 peut être faux : trois droites concourantes donnent |T| = 1 < 2.
   - **La minimalité RET est donc indispensable**, et c'est elle qui exclut ces configurations dans la branche Q = ∅, via l'injection.
   - **Contre-hypothèse rejetée.**

### 4.3 Recommandations

1. **Formulation à adopter :** « T et T\* sont des conséquences immédiates du lemme 15 de FST et d'un pas classique (§1.3) ; nous ne revendiquons pas leur nouveauté ».
   - Remplacer « nouveauté non établie » par ce statut [Cl+] dans le module 37, lors de la prochaine version, **après arbitrage**.
2. **Formulation de l'apport propre :** « Dans le modèle PR-16, la minimalité par retrait force, en l'absence d'épinglage double, une injection ; en présence d'épinglage double, une direction ordinaire de la configuration duale. La borne |A| ≤ ℓ′ + 1 en résulte via la géométrie de Rédei. »
3. **Bibliographie restante, avant toute communication extérieure :**
   - lire Ball 2003 (JCTA 104) ;
   - lire Ball–Blokhuis–Brouwer–Storme–Szőnyi 1999 (JCTA 86) ;
   - lire Szőnyi 1996 (JCTA 74) et 1999 (« Around Rédei's theorem », Discrete Math. 208–209) ;
   - poser la question sur MathOverflow, ou à un spécialiste, si Olivier le souhaite.
4. **Priorité de recherche :** C⁺-MIN et Ég. C'est là qu'un résultat qui va au-delà de Rédei serait un véritable apport.
5. **Audit croisé :** demander à ChatGPT de vérifier en priorité :
   - le lemme Div (valuation 1) ;
   - le cas (b) de la construction de f (graphe simple, cycle de longueur ≥ 3) ;
   - la contre-hypothèse du §4.2.3.
6. **Lean :** compiler d'abord les lemmes Spe, Loc et Ann, qui sont purement algébriques et à faible risque.

---

## Fichiers ajoutés sur cette branche

| fichier | contenu |
|---|---|
| `AUDIT_Tstar_CRET_NOUVEAUTE.md` | ce document |
| `verif_etapes_Tstar.py` | contrôle étape par étape ; graine 20261217 |
| `sortie_verif_etapes_Tstar.txt` | sortie du contrôle étape par étape |
| `sortie_tstar_cas_limites.txt` | contrôle de T\* pour \|U\| autour de q |
| `sortie_mutation.txt` | sortie du test de mutation |

## Sources consultées

- [FST, arXiv:1407.5638](https://arxiv.org/pdf/1407.5638)
- [préprint FST (CORE)](https://core.ac.uk/download/42928094.pdf)
- [Dona (PMC)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8558295/)
- [Ghidelli, arXiv:1903.03881](https://arxiv.org/pdf/1903.03881)
- [Yip, arXiv:2010.01784 (reproduit le lemme de Di Benedetto–Solymosi–White)](https://arxiv.org/pdf/2010.01784)
- [Blokhuis, arXiv:math/0304463](https://arxiv.org/pdf/math/0304463)
- [Kiss–Somlai, arXiv:2109.13992](https://arxiv.org/pdf/2109.13992)
- [Ghidelli–Kiss–Somlai, arXiv:2609.21779](https://arxiv.org/pdf/2609.21779)
- [Adriaensen–Csajbók–Weiner, arXiv:2609.40023](https://arxiv.org/pdf/2609.40023)
- [Ball–Gács (CORE)](https://core.ac.uk/download/41756566.pdf)
- Ball 2003 : seule la [notice bibliographique](https://researchr.org/publication/Ball03/bibtex) a été consultée
