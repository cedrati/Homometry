# Dualité entre stress commun et déformation factorielle

```text
Auteur principal et responsable scientifique : Olivier CEDRATI
Co-auteurs IA / co-contributeurs IA : Claude (Anthropic) ; ChatGPT (OpenAI)
Rôles respectifs : Claude — conception des expériences, moteurs de calcul, preuves proposées, veille, rédaction de ce dossier.
                   ChatGPT — matériaux repris et cités, non audités ici : identité d_app(σ) = dim W_σ − 9,
                   espaces W_σ et Γ_σ, signatures de cycles (PR #37) ; audit croisé de la PR #38.
Date : 2026-12-19
Branche / PR : claude/dualite-stress-deformation-2026-12-19 — chantier « PR #41 » de la feuille de route ;
               le numéro #41 étant déjà attribué par GitHub (README, ChatGPT), la PR brouillon porte le numéro suivant disponible
Bases : PR #27 (moteur Θ), #37, #38, #39 — aucun de ces fichiers n'est modifié
```

Statuts utilisés : **[D]** preuve complète, proposée par Claude, audit indépendant en attente ; **[Cl]** résultat classique avec référence ; **[Calc]** calcul exact sur un domaine décrit ; **[Conj]** conjecture ; **[Ouvert]** ; **[R]** réfuté, avec contre-exemple.

## 0. Résumé

Les deux espaces ne sont **pas isomorphes** **[R]**. Par exemple, sur la strate générique de F₁, dim W_commun = 6 mais dim V_fact = 4.

En revanche, ce sont **le conoyau et le noyau d'un même opérateur**. C'est la matrice de rigidité « agrégée par classe de longueur » :

    Φ : Q^{2k} → Q^L,   Φ(x,y)_ℓ = Σ_{arêtes e de A, len e = ℓ} δ_e(x) − Σ_{arêtes f de B, len f = ℓ} δ_f(y).

On a :

- **W_commun = ker Φᵀ** **[D]** ;
- **V_fact ⊂ ker Φ** **[D]**, avec égalité pour le choix maximal sur F₁, les sporadiques et tout le corpus **[D/Calc]**.

L'indice de Φ donne une loi de Maxwell–Calladine agrégée **[D]** :

    dim ker Φ − dim W_commun = 2k − |L|.

Combinée à l'égalité, elle donne la formule

    D_fact = 12 − |L| + dim W_commun        (k = 7).

Cette formule est démontrée sur **toute** la famille F₁ et sur toutes les dilatations de S₁–S₅. Elle est vérifiée sur les 1035 paires z7b (diamètres 12–112).

**Interprétation [D].**

- ker Φ est l'espace tangent de Zariski, en (A,B), du schéma d'homométrie défini par les sommes de puissances des distances.
- La formule équivaut à la **lissité** de ce schéma au point (A,B).
- Les stress communs sont exactement les **obstructions** à réaliser une variation au premier ordre du spectre des distances. Chacun ajoute un degré de liberté par rapport au décompte naïf 12 − |L|.

**Contre-exemples [R] hors de k = 7.** Pour 8, 9 et 10 points, il existe des paires homométriques où le schéma est singulier (ker Φ est strictement plus grand que tout K_σ). La relation n'est donc pas un principe général.

## 1. Conventions

- A et B sont triés ; les coordonnées sont (x, y) ∈ Q^{2k}.
- L est l'ensemble des longueurs distinctes, m_ℓ la multiplicité de la longueur ℓ (la même dans A et dans B).
- N_A[v,ℓ] = Σ_{e∋v, len e = ℓ} ±1, avec +1 si v est l'extrémité supérieure de e. N_B est défini de même.
- Φ = [N_Aᵀ | −N_Bᵀ].
- W_commun = ker[N_A ; N_B] (PR #39).
- M_σ a pour lignes e_j − e_i − (f_l − f_k) ; on note K_σ = ker M_σ et W_σ = ker M_σᵀ.
- V_F = Im Θ_F + ⟨1_A, 1_B⟩ pour chaque choix admissible F (moteur de la PR #27) ; D_fact = max_F dim V_F − 2.
- d_app = max_σ dim K_σ − 2.

**Notations de graphe.**

- R = diag(R_A, R_B) : Q^{2k} → Q^{E(A)} ⊕ Q^{E(B)} est l'application des différences d'arêtes.
- C = Im R est l'espace des coupes, Z = C^⊥ celui des cycles.
- Π = (π_A ; π_B) : Q^L → Q^{E(A)} ⊕ Q^{E(B)} envoie g sur (g∘len_A, g∘len_B).
- J = diag(1, −1).
- X = ker(Πᵀ J) est l'espace des couples de fonctions d'arêtes dont les sommes par classe sont égales.

## 2. Énoncés démontrés [D]

**Proposition 1 (factorisation commune).**

1. Pour tout appariement σ, Φ = π_Aᵀ ∘ M_σ. Autrement dit, sommer les lignes de M_σ par classe de longueur donne Φ, quel que soit σ.
2. Dualement, M_σᵀ ∘ π_A = Φᵀ.
3. Par conséquent, K_σ ⊂ ker Φ pour tout σ, et W_commun = ker Φᵀ.

*Preuve.* σ envoie bijectivement les arêtes de longueur ℓ de A sur celles de B. La somme des lignes (x_j − x_i) − (y_l − y_k) sur la classe ℓ vaut donc Φ_ℓ. Le point 2 est la transposée du point 1. Enfin, ker[N_A ; −N_B] = ker[N_A ; N_B]. ∎

On obtient ainsi un diagramme commutatif : Q^{2k} → Q^{E(A)} → Q^L, la première flèche étant M_σ et la seconde π_Aᵀ. Le composé Φ ne dépend pas de σ.

**Proposition 2 (indice de Maxwell–Calladine agrégé).**

1. dim ker Φ − dim W_commun = 2k − |L|.
2. De plus, (1_A, 0), (0, 1_B) et (A, B) appartiennent à ker Φ et sont indépendants. Donc rang Φ ≤ 2k − 3, et dim W_commun ≥ |L| − (2k − 3). Pour k = 7 : c ≥ |L| − 11.

*Preuve.*

1. C'est le théorème du rang appliqué à Φ et à Φᵀ.
2. Les translations sont dans ker Φ car chaque colonne de N_A est de somme nulle.
3. Pour la dilatation : Φ(A,B)_ℓ = m_ℓ ℓ − m_ℓ ℓ = 0. C'est ici qu'intervient l'homométrie. ∎

C'est l'analogue, pour le système agrégé, de la règle de Maxwell–Calladine m − s = dj − b **[Cl]** (Calladine 1978 ; Pellegrino–Calladine 1986). L'identité de ChatGPT d_app(σ) = dim W_σ − 9 en est la version non agrégée, appariement par appariement.

**Proposition 3 (complexe).** La suite

    E(F,G) ⊕ Q²  --(Θ, translations)-->  Q^{2k}  --Φ-->  Q^L  --(restriction)-->  W_commun*  -->  0

est un complexe. Il est exact en Q^L et en W_commun*, car Im Φ = (ker Φᵀ)^⊥. Pour la composition Φ∘Θ = 0 : Im Θ ⊂ K_{σ0} (Théorème 2, PR #30/#31) et K_{σ0} ⊂ ker Φ (Proposition 1).

L'exactitude en Q^{2k} équivaut à V_F = ker Φ. Elle est établie au §3. La caractéristique d'Euler du complexe redonne alors la formule de D_fact.

**Théorème 4 (interprétation tangente et lissité).** Soit H_k ⊂ A^{2k} le schéma défini par les équations F_p = Σ_{i<j}(x_j − x_i)^p − Σ_{i<j}(y_j − y_i)^p = 0, pour p = 1, …, C(k,2). En un point (A,B) homométrique, A et B étant triés :

1. l'espace tangent de Zariski T_{(A,B)}H_k est égal à ker Φ ;
2. le germe (analytique, sur C) de H_k en (A,B) est la réunion des sous-espaces affines (A,B) + K_σ ⊗ C ;
3. par conséquent, d_app + 2 ≤ dim ker Φ, c'est-à-dire **d_app ≤ 2k − 2 − |L| + c** ;
4. l'égalité a lieu si et seulement si H_k est lisse en (A,B). Elle équivaut aussi à ce que ker Φ soit l'un des K_σ, nécessairement l'unique K_σ maximal.

*Preuve.*

1. Calcul de la jacobienne : dF_p(v) = Σ_ℓ p ℓ^{p−1} Φ(v)_ℓ. La jacobienne s'écrit donc 𝒱·Φ, avec 𝒱 = (p ℓ^{p−1}). La matrice 𝒱 est de rang |L|, car les ℓ sont distincts : c'est une matrice de Vandermonde multipliée par une diagonale. Les deux matrices ont donc le même noyau.
2. Germe. Des sommes de puissances égales pour p ≤ C(k,2) entraînent l'égalité des multiensembles de différences (identités de Newton). Près de (A,B), l'ordre des points est conservé et chaque différence reste proche de sa longueur initiale. L'appariement qui réalise l'égalité respecte donc les classes de (A,B), d'où v ∈ K_σ. Réciproquement, (A,B) + v avec v ∈ K_σ est homométrique, car en dimension 1 les longueurs sont linéaires.
3. La dimension locale vaut max dim K_σ. On conclut par le critère jacobien (anneau local régulier ⇔ dim T = dim locale) **[Cl]**.
4. Un espace vectoriel sur un corps infini n'est pas réunion finie de sous-espaces stricts. ∎

**Lemme 5 (test exact sans énumération).** Soit (v_1, …, v_r) une base de ker Φ. Les deux conditions suivantes sont équivalentes :

- il existe σ tel que ker Φ ⊂ K_σ ;
- pour chaque classe ℓ, le multiensemble des signatures s(e) = (δ_e(v_1), …, δ_e(v_r)) sur les arêtes de longueur ℓ est le même dans A et dans B.

*Preuve.* (⇒) Les arêtes e et σ(e) ont la même signature. (⇐) On apparie les arêtes de même signature. ∎

Ce test a été contrôlé contre l'énumération complète des appariements : **276/276** concordances (`sortie_controle_rapide_vs_lent.txt`).

**Proposition 6 (dualité coupes ↔ cycles dans Q^L).** On pose U = {h ∈ Q^L : Πh ∈ C}, l'espace des fonctions de longueur réalisables comme coupes communes, et u = dim U. Alors :

1. W_commun = (Πᵀ C)^⊥ et U = (Πᵀ Z)^⊥, pour le produit scalaire standard de Q^L. On passe de l'un à l'autre en échangeant coupes et cycles, comme dans la dualité d'un matroïde graphique **[Cl]**.
2. W_commun ∩ U = 0.
3. Σ_ℓ m_ℓ g_ℓ h_ℓ = 0 pour tout g ∈ W_commun et tout h ∈ U : les deux espaces sont orthogonaux pour la forme des multiplicités.
4. K_∩ := ∩_σ K_σ = R⁻¹(Im Π), donc dim K_∩ = 2 + u.
5. dim(X∩C) = 12 − |L| + c, et dim(X∩Z) = 30 − |L| + u (pour k = 7).
6. Les graphes de transport Γ_σ de ChatGPT sont contenus dans X∩Z. De plus, Γ_∩ = Π(W_commun) (PR #39).

*Preuve.*

- Point 1 : g ∈ W_commun ⇔ π_A g ∈ Z_A et π_B g ∈ Z_B ⇔ Πg ⊥ C. Le raisonnement est le même pour U.
- Point 2 : si g est dans les deux, alors Πg ∈ C ∩ Z = 0 ; or Π est injective.
- Point 3 : ⟨π_A g, π_A h⟩ = 0, car Z_A ⊥ C_A.
- Point 4 : v ∈ K_σ pour tout σ ⇔ la variation de chaque arête ne dépend que de sa classe, et c'est la même dans A et dans B.
- Point 5 : théorème du rang appliqué à ΠᵀJ restreinte à C, puis à Z. Les images sont Πᵀ C et Πᵀ Z, de dimensions |L| − c et |L| − u.
- Point 6 : (w, P_σ w) appartient à Z_A ⊕ Z_B et a les mêmes sommes par classe. ∎

## 3. Égalités : démontrées sur F₁ et les sporadiques, calculées sur le corpus

**Théorème 7 [D, par épuisement fini exact].**

*Énoncé.* Pour toute paire non triviale admissible de F₁ (tout t = c/u ∈ Q, à l'exception des 10 collisions et des 3 paires triviales), et pour toute dilatation de S₁, …, S₅ :

- max_σ dim K_σ = dim ker Φ ;
- ce maximum est atteint par un **unique** sous-espace, égal à ker Φ = Σ_σ K_σ.

Donc **d_app = 12 − |L| + c**, et H₇ est lisse en ces points.

*Preuve* (`f1_chambres.py`, `sporadiques_base.py`).

1. Φ et les M_σ ne dépendent que du type combinatoire : ordre des points, et partition des paires selon l'égalité des longueurs.
2. Pour F₁ (u = 1 par dilatation), ce type ne change qu'en un ensemble fini de valeurs critiques de t. Il y en a **35** ; ce sont exactement les 35 murs du Lemme M′ (PR #33).
3. On calcule exactement en chacune des 35 valeurs et en un point de chacune des 36 chambres ouvertes. Cela fait 58 points admissibles, et la propriété vaut **58/58**.
4. Pour S₁–S₅, on fait un calcul exact sur la forme de base, ce qui suffit par invariance par dilatation des quantités combinatoires.

*Limite :* c'est une preuve par calcul exact fini. Elle hérite donc de la correction des moteurs, que l'audit doit vérifier.

**Corollaire 8 [D | Théorème 3′ et égalité D_fact = d_app de la PR #38 sur F₁ et les sporadiques dilatés].**

- D_fact = 12 − |L| + dim W_commun.
- V_fact(choix maximal) = ker Φ, car V ⊂ K_{σ0} ⊂ ker Φ et les dimensions sont égales.

Le complexe de la Proposition 3 est donc exact en Q^{2k}. W_commun* en est le conoyau, V_fact le noyau.

**Calculs [Calc exact].**

| Corpus | Résultat |
|---|---|
| 109 fibres (D 26–45) + 132 paires z7b (D 46–60), soit 570 choix admissibles | Indice de Maxwell agrégé 241/241. V_F ⊂ ker Φ 570/570. V_F = ker Φ pour 482 choix ; les 88 autres sont de codimension 1 : ce sont les choix non maximaux. Au moins un choix maximal par paire : 241/241. Σ_F V_F = Σ_σ K_σ : 241/241. **D_fact = 12 − \|L\| + c : 241/241**. |
| Égalité de tous les K_σ | 214/241 seulement. Aux 27 points de coïncidences accidentelles de F₁, K_∩ est de dimension 3 (seule une partie des appariements, 32 dans chaque cas observé, atteint le maximum), mais le K_σ maximal reste unique et égal à ker Φ. |
| Proposition 6 | 1 et 2 : 241/241. **dim Γ₊ = dim(X∩Z) : 241/241**, d'où Γ₊ = X∩Z puisque l'inclusion est démontrée. X∩C = Π(U) et u = D_fact : 214/241 (échec exactement aux coïncidences accidentelles, où u = D_fact − 1). |
| 1035 paires z7b à 7 points, diamètres 12–112 (test exact du Lemme 5) | Lissité **1035/1035**. d_app = 12 − \|L\| + c : **1035/1035**. |
| Sporadiques (\|L\|, c, D_fact) | S₁ (15,4,1) ; S₂ (14,3,1) ; S₃ (12,1,1) ; S₄ (13,2,1) ; S₅ (15,4,1). F₁ générique : (16,6,2). |

## 4. Contre-exemples et limites [R]

Le test exact du Lemme 5 donne, sur des énumérations exhaustives des paires non triviales :

| k | Domaine | Paires | Lisses | Singulières |
|---|---|---|---|---|
| 4 et 5 | D ≤ 30 et D ≤ 40 | 0 | — | — |
| 6 | D ≤ 40 | 39 | 39 | 0 |
| 8 | D ≤ 24 | 71 | 69 | **2** |
| 9 | D ≤ 22 | 486 | 452 | **34** |
| 10 | D ≤ 20 | 145 | 91 | **54** |

Certificat vérifiable à la main (`sortie_verif_contre_exemples.txt`) : pour A = {0,1,3,4,7,8,9,13}, B = {0,1,5,6,7,9,10,13} (k = 8), on a dim ker Φ = 5. Dans la classe ℓ = 1, les multiensembles de signatures diffèrent. Donc tout K_σ est strictement inclus dans ker Φ, et d_app < 2k − 2 − |L| + c.

L'énumération directe des appariements est hors de portée pour ces paires : jusqu'à environ 4,6·10¹² appariements.

**Conséquences.**

- « W_commun détermine D_fact » **n'est pas** un principe universel de l'homométrie **[R pour k ≥ 8]**.
- Pour k = 7, l'énoncé suivant reste une conjecture : **H₇ est lisse en toute paire non triviale**, c'est-à-dire d_app = 12 − |L| + c pour toute paire à 7 points **[Conj]**. Il est démontré sur F₁ et les sporadiques, mais la classification des paires à 7 points reste **[Ouvert]**.
- La relation D_fact = d_app hors de F₁ et des sporadiques reste **[Ouvert]**.

## 5. Réponse à la question posée

Les stress communs ne sont ni isomorphes ni duaux aux déformations factorielles **[R]**. Ce sont **les obstructions** du même problème linéaire. Une variation au premier ordre δ ∈ Q^L des valeurs de distances (agrégées par classe) est réalisable si et seulement si δ ⊥ W_commun. Le noyau de ce même opérateur est V_fact.

La « dualité » est donc celle d'un couple noyau/conoyau lié par un indice. Ce n'est pas un appariement non dégénéré : l'accouplement naturel ⟨Φv, g⟩ est identiquement nul sur V_fact × W_commun.

Le rôle d'obstruction est quantitatif. Le décompte naïf est 2k − 2 − |L| = 12 − |L| ; chaque stress commun le relâche d'une unité. Pour k = 7 (corpus, F₁, sporadiques), c'est exactement la dimension factorielle. Pour k ≥ 8, il peut subsister un écart, mesuré par la singularité du schéma d'homométrie.

## 6. Veille bibliographique (antériorités)

Rien de ce qui suit n'est revendiqué comme nouveau. Les sources consultées n'ont pas montré la formule d_app = 2k − 2 − |L| + c ni la caractérisation par la lissité de H_k ; ce n'est pas une preuve d'absence d'antériorité.

- Maxwell–Calladine **[Cl]** : C. R. Calladine, *Buckminster Fuller's « tensegrity » structures and Clerk Maxwell's rules for the construction of stiff frames*, Int. J. Solids Struct. 14 (1978), doi:10.1016/0020-7683(78)90052-5. Forme m − s = 3j − b − 6, conventions de Pellegrino–Calladine 1986, citées dans arXiv:0803.2325 §2.1. *Portée :* la Proposition 2 en est l'analogue linéaire pour la matrice agrégée.
- Stress d'équilibre et conoyau de la matrice de rigidité **[Cl]** : R. Connelly, S. J. Gortler, L. Theran, *Generically globally rigid graphs have generic universally rigid frameworks*, Combinatorica, doi:10.1007/s00493-018-3694-4. On y lit : « The equilibrium stress vectors of (G,p) form the co-kernel of its rigidity matrix R(p) ».
- Noyau de stress partagé : S. J. Gortler, A. D. Healy, D. P. Thurston, *Characterizing generic global rigidity*, Amer. J. Math. 132(4) (2010) 897–939, doi:10.1353/ajm.0.0132 ; S. J. Gortler, L. Theran, D. P. Thurston, *Generic unlabeled global rigidity*, Forum Math. Sigma 7 (2019) e21, doi:10.1017/fms.2019.16, Définition 2.14 (« shared stress kernel »). *Portée :* notion voisine mais distincte. Le « shared stress kernel » est l'intersection des noyaux des matrices de stress, dans l'espace des configurations. Notre W_commun est un espace de stress commun à deux configurations, contraint à dépendre de la seule longueur.
- Rigidité non étiquetée : Gortler–Theran–Thurston (ci-dessus) montrent qu'en dimension d ≥ 2, une configuration générique est déterminée par ses distances non étiquetées si et seulement si elle l'est par ses distances étiquetées. Le cas d = 1 (problème turnpike) est exclu de leur énoncé ; nos fibres homométriques sont non génériques.
- Distribution des distances : M. Boutin, G. Kemper, *On reconstructing n-point configurations from the distribution of distances or areas*, arXiv:math/0304192. Résultat : la plupart des configurations sont reconstructibles, avec des contre-exemples. *Portée :* approche par invariants et sommes de puissances, proche de l'outil du Théorème 4.
- Turnpike et factorisation : P. Lemke, S. S. Skiena, W. D. Smith, *Reconstructing sets from interpoint distances*, DIMACS TR 2002-37 / Discrete and Computational Geometry (2003). Méthode de factorisation polynomiale Q(a) = R(a)R(a⁻¹), d'après Lemke–Werman, résumée dans arXiv:1804.02465 §1.1. J. Rosenblatt, P. D. Seymour, *The structure of homometric sets*, SIAM J. Algebraic Discrete Methods 3(3) (1982) 343–350, doi:10.1137/0603035. *Portée :* fondements de la déformation factorielle (PR #27).
- Matroïdes représentés : la dualité coupes/cycles d'un graphe (espace des coupes = orthogonal de l'espace des cycles) **[Cl]** (manuels standard de théorie algébrique des graphes et des matroïdes). La Proposition 6 en est une conséquence directe.
- Critère jacobien et espace tangent de Zariski **[Cl]** : définitions rappelées par exemple dans arXiv:1709.03936, Annexe A (Gkioulekas–Gortler–Theran–Zickler, Définition A.11 et Théorème A.13).

## 7. Reproduction et intégrité

- `REPRODUIRE.sh` recalcule tout dans une copie temporaire et compare aux références. Codes de sortie : 0 identique, 1 différent, 2 échec d'un script, 3 dossier incomplet. L'option `PARTIES` limite les étapes.
- `EMPREINTES_SHA256.txt` couvre tous les fichiers sauf lui-même. Il est vérifié par `sha256sum -c` dans une copie propre ; le journal de cette vérification est `VERIFICATION_SHA256.txt`.
- `RESULTATS_REPRODUCTION.md` contient la reproduction en environnement propre.
- Copies à l'identique de la PR #38 : `dapp_independant.py`, `deps/`, `fibres_ambigues_k7_D26_45.json`, `resultats_109.json`, `comparer_json.py`. Copie de la PR #39 : `resultats_graphes_transport_109.json`, pour comparaison.

## 8. Questions ouvertes

1. H₇ est-il lisse en toute paire non triviale à 7 points ? **[Conj]**
2. Quelle structure ont les points singuliers pour k ≥ 8 ? Sont-ils à l'intersection de plusieurs familles, ou non réduits ? **[Ouvert]**
3. Que valent D_fact et la relation D_fact = d_app aux points singuliers pour k ≥ 8 ? **[Ouvert]** Le moteur factoriel utilisé est celui de k = 7.
4. Peut-on remplacer la preuve par épuisement des chambres de F₁ par une preuve symbolique ? **[Ouvert]**
