# Géométrie locale des singularités homométriques : branches, intersections et excès tangent

```text
Auteur principal et responsable scientifique : Olivier CEDRATI
Co-auteurs IA / co-contributeurs IA : Claude (Anthropic) ; ChatGPT (OpenAI)
Rôles respectifs : Claude — moteurs exacts indépendants (Python/Fractions, sympy, C), audits, campagne,
                   preuves proposées, veille, rédaction.
                   ChatGPT — audit initial du cas k = 8 (|L|, c, rang Φ, deux branches, intersection, somme),
                   repris ici comme hypothèses à vérifier ; énoncé du programme de travail.
Date : 2026-12-19
Branche / PR : claude/singularites-homometriques-2026-12-19 — PR brouillon (numéro attribué par GitHub)
Base : PR #42 (Théorème 4, Lemme 5, contre-exemples k = 8, 9, 10) — non modifiée ; copies en lecture seule dans copies_pr42/
```

Statuts : **[D]** preuve complète proposée par Claude, audit indépendant en attente ; **[Cl]** résultat classique référencé ; **[Calc]** calcul exact sur un domaine décrit ; **[Conj]** ; **[Heur]** ; **[R]** réfuté avec contre-exemple ; **[Ouvert]**.

Notations (celles de la PR #42) :

- H_k est le schéma défini par les sommes de puissances des différences signées F_p, pour p = 1, …, C(k,2). Le point de base est p₀ = (A,B), avec A et B triés.
- Φ est la matrice agrégée par classe de longueur.
- K_σ = ker M_σ. La dimension d'appariement vaut d_app = max_σ dim K_σ − 2.
- Les **branches** sont les K_σ maximaux pour l'inclusion. Ce sont les composantes irréductibles du germe réduit (§5).
- K₊ = Σ_σ K_σ et K_∩ = ∩_σ K_σ.
- T₃ = ⟨1_A, 1_B, (A,B)⟩ est l'espace engendré par les deux translations et la dilatation commune.

## 0. Réponse courte

**La singularité homométrique est une combinaison de deux phénomènes indépendants** **[Calc + D]** :

1. **Collision de branches** : plusieurs sous-espaces K_σ maximaux se rencontrent. C'est déjà une singularité du germe réduit.
2. **Dégénérescence** : une seule branche, mais un espace tangent du schéma H_k strictement plus grand. Le schéma des sommes de puissances n'est alors **pas réduit** en p₀.

L'excès tangent se décompose exactement en deux termes **[D]** :

    dim ker Φ − max dim K_σ  =  (dim ker Φ − dim K₊)  +  (dim K₊ − max dim K_σ)
         excès total            excès non réduit         excès de collision

L'excès de collision est > 0 si et seulement s'il y a au moins deux branches **[D]**. Si l'excès non réduit est > 0, H_k est non réduit en p₀ **[D]**.

Sur les 1776 paires énumérées (k = 6 à 10), les trois types apparaissent :

| k | Paires | Lisses | Collision pure | Dégénérescence pure | Mixte |
|---|---:|---:|---:|---:|---:|
| 6 (D ≤ 40) | 39 | 39 | 0 | 0 | 0 |
| 7 (z7b, D ≤ 112) | 1035 | 1035 | 0 | 0 | 0 |
| 8 (D ≤ 24) | 71 | 69 | 2 | 0 | 0 |
| 9 (D ≤ 22) | 486 | 452 | 12 | 18 | 4 |
| 10 (D ≤ 20) | 145 | 91 | 30 | 17 | 7 |

Aucune des deux explications ne suffit seule **[R]** :

- les cas k = 8 sont des collisions pures ;
- le cas k = 9, A = {0,1,3,4,7,15,16,18,21}, est une dégénérescence pure : ses 3 317 760 appariements donnent tous le **même** K_σ ;
- les cas mixtes cumulent les deux.

## 1. Audit indépendant du cas k = 8 [Calc, trois moteurs]

A = {0,1,3,4,7,8,9,13}, B = {0,1,5,6,7,9,10,13}.

**Moteurs utilisés.**

- `audit_k8_sympy.py` : arithmétique exacte de sympy, aucune routine commune avec les autres moteurs.
- `branches.py` : Fractions, calcul classe par classe.
- `enum_appariements.c` : énumération exhaustive des 1 990 656 appariements, rang modulo deux nombres premiers.

**Résultats.**

| Grandeur | Valeur | Moteurs concordants |
|---|---|---|
| Classes (longueur : multiplicité) | 1:4, 2:2, 3:3, 4:4, 5:3, 6:3, 7:2, 8:2, 9:2, 10:1, 12:1, 13:1 | sympy, branches |
| \|L\|, c, rang Φ, dim ker Φ | 12, 1, 11, 5 | sympy, branches |
| Classes fautives (signatures différentes) | 1, 2, 4, 7 | sympy, branches |
| rang M_σ : effectifs | 12 : 3 488 ; 13 : 1 987 168 | C (p₁ = p₂), branches |
| K_σ distincts | **3** : deux de dimension 4, un de dimension 3 | C, branches |
| Effectifs des deux K_σ de dimension 4 | 32 et 3 456 | C, branches |
| max dim K_σ, d_app | 4, **2** | les trois moteurs |

**Conclusion.** Les valeurs de l'audit ChatGPT sont confirmées : |L| = 12, c = 1, dim ker Φ = 5, rang Φ = 11, max dim K_σ = 4, d_app = 2.

Les certificats matriciels figurent dans `resultats_audit_k8_sympy.json` :

- base exacte de ker Φ ;
- signatures par classe ;
- deux appariements témoins σ₁ et σ₂, vérifiés comme bijections respectant les longueurs ;
- rangs exacts de M_σ₁ et M_σ₂ (12 et 12) ;
- bases exactes de K_σ₁ et K_σ₂.

## 2. Intersections de branches (k = 8) [Calc]

Pour les deux cas k = 8 :

- dim K_σ₁ = dim K_σ₂ = 4 ;
- dim(K_σ₁ ∩ K_σ₂) = 3 ;
- K_σ₁ + K_σ₂ = ker Φ ;
- l'intersection est **exactement T₃** = ⟨1_A, 1_B, (A,B)⟩. Elle contient T₃ et a la même dimension, et T₃ ⊂ K_σ pour tout σ **[D]**.

Il y a exactement **deux** branches et trois K_σ distincts au total. Le troisième, de dimension 3, est T₃ : c'est le K_σ de 1 987 168 appariements. Ce dénombrement est exhaustif : énumération complète en C, et calcul classe par classe qui vérifie Σ effectifs = Π m_ℓ!.

Le second cas k = 8 (A = {0,1,3,4,7,9,10,14}) a la même structure, avec des effectifs de 96 et 3 456.

Ces deux paires sont des **collisions pures** : deux hyperplans de ker Φ qui se coupent le long des mouvements triviaux.

## 3. k = 9 et k = 10

**Méthode.** Le calcul se fait classe par classe (Lemme B ci-dessous) et donne, pour chaque paire :

- dim ker Φ et max dim K_σ ;
- le nombre de K_σ distincts et le nombre de branches ;
- les dimensions des intersections deux à deux et de la somme ;
- l'excès et sa décomposition.

Les données complètes sont dans `resultats_branches_k9.json` et `resultats_branches_k10.json`.

**Contrôles.**

- Concordance avec le test de lissité de la PR #42 : 486/486 et 145/145.
- Les effectifs totaux sont vérifiés égaux à Π m_ℓ!.
- Contrôle exhaustif en C pour trois témoins k = 9, un par type, avec 2 985 984, 3 317 760 et 59 719 680 appariements (`enum_k9_*.json`).
- Contrôle sympy de ces trois témoins (`sortie_audit_exemples_sympy.txt`).

**Observations [Calc].**

- Nombre de branches parmi les singuliers : 2 (49 cas), 3 (5 cas), 4 (1 cas, k = 10).
- Excès total jusqu'à 4 : un cas k = 10 avec 4 branches, excès non réduit 1 et excès de collision 3.
- Toutes les branches n'ont pas toujours la même dimension : 20 cas, par exemple des branches de dimensions 5 et 4 pour k = 9.
- Les intersections de deux branches ne sont pas toujours de codimension 1 : 44/49.
- K_∩ = T₃ ne tient pas toujours : 81/90 singuliers.

**Distinction importante.** Le nombre d'appariements n'est pas le nombre de sous-espaces. Dans le cas mixte k = 9, il y a 59 719 680 appariements mais 3 sous-espaces seulement.

## 4. Classification structurelle par les signatures

**Lemme B (calcul sans énumération) [D].**

*Énoncé.* Soit (v₁, …, v_r) une base de ker Φ, et s(e) ∈ Q^r la signature de l'arête e. En coordonnées, K_σ = D_σ^⊥, avec

    D_σ = Σ_ℓ D_{σ_ℓ},   où   D_{σ_ℓ} = vect{ s(e) − s(σ_ℓ(e)) : e de longueur ℓ }.

*Preuve.* On a K_σ ⊂ ker Φ, et M_σ a = 0 équivaut à (s(e) − s(σ(e)))·a = 0 pour chaque arête e. ∎

*Conséquences.*

- La structure en branches est un **invariant combinatoire des signatures**. Elle se calcule avec Σ_ℓ m_ℓ! opérations par classe, plus une fusion des sous-espaces, au lieu de Π_ℓ m_ℓ!.
- Excès total = min_σ dim D_σ.
- Excès non réduit = dim ∩_σ D_σ.

**Proposition C (équations du germe réduit) [D].** Dans ker Φ, la réunion des K_σ est le lieu des zéros commun aux polynômes

    P_{ℓ,q}(v) = Σ_{e∈ℓ, A} δ_e(v)^q − Σ_{f∈ℓ, B} δ_f(v)^q,   pour 2 ≤ q ≤ m_ℓ.

*Preuve.* Classe par classe, les multiensembles {δ_e(v)} de A et de B coïncident si et seulement si leurs sommes de puissances d'ordre 1 à m_ℓ coïncident (identités de Newton, caractéristique 0). Les équations d'ordre 1 sont exactement Φ. ∎

L'excès non réduit est donc fait de directions tangentes **obstruées à un ordre q ≥ 2**. Dans le cas de dégénérescence pure k = 9, un vecteur explicite v ∈ ker Φ hors de la branche a des obstructions d'ordre 2 non nulles : P_{11,2}(v) = −18/25, P_{12,2}(v) = 18/25, etc. (`sortie_audit_exemples_sympy.txt`).

**Relations candidates** (`sortie_classification.txt` ; 1776 paires, dont 90 singulières) :

| Relation | Statut |
|---|---|
| max_ℓ min dim D_ℓ ≤ excès ≤ Σ_ℓ min dim D_ℓ | **[D]** (1776/1776) |
| excès = Σ_ℓ min dim D_ℓ (additivité par classe) | **[R]** 0/90 (k = 8 : excès 1, somme 4) |
| excès = max_ℓ min dim D_ℓ | **[R]** 84/90 |
| excès = nombre de classes fautives | **[R]** 0/90 |
| excès non réduit = dim Σ_ℓ ∩_{σ_ℓ} D_{σ_ℓ} | **[R]** 1768/1776 ; seule l'inégalité « ≥ » est [D] |
| nombre de branches = Π_ℓ (nombre de D_ℓ minimaux) | **[R]** 16/90 |
| ≥ 2 branches ⇔ excès de collision > 0 | **[D]** |
| somme des branches = K₊ | **[D]** |
| excès de collision ≤ nombre de branches − 1 | [Calc] 1776/1776 ; seule la borne (b−1)(max dim − 3) est [D] |

**Conclusion [Heur].**

- L'excès est un **minimum de rang sur les couplages parfaits** d'un graphe biparti par classe (arêtes de A et de B de même longueur), les poids étant les vecteurs différences de signatures. Il n'est **pas** additif par classe : le couplage optimal doit être choisi globalement, et les espaces D_ℓ de classes différentes interagissent.
- Le calcul par classes avec fusion des sous-espaces est exact et rapide sur tout le corpus (≤ 16 s pour k = 10).
- Aucune formule close n'a été trouvée. Un tel problème de minimisation de rang sur des couplages se rapproche de la famille des problèmes de type « matroid matching » ; c'est une analogie, pas un résultat **[Heur]**.

## 5. Audit algébrique du Théorème 4 de la PR #42

**Hypothèses précisées.**

- Les points sont distincts et étiquetés dans l'ordre croissant, de sorte que les différences signées x_j − x_i (i < j) sont > 0 en p₀.
- Les longueurs peuvent être répétées (multiplicités m_ℓ).
- Corps de base : Q pour le schéma, C (ou R) pour le germe.
- Caractéristique 0, nécessaire aux identités de Newton jusqu'à l'ordre C(k,2).

On distingue trois niveaux d'égalité.

1. **Ensembles sous-jacents.** Près de p₀, H_k(C) = ∪_σ (p₀ + K_σ ⊗ C).
   - *Justifié* par la preuve de la PR #42 : les identités de Newton donnent l'égalité des multiensembles ; la continuité donne l'appariement classe par classe ; la linéarité des longueurs donne v ∈ K_σ.
   - **[D]**
2. **Germes analytiques réduits.** Un germe réduit est déterminé par son ensemble, donc le niveau 1 suffit. Le germe réduit est un arrangement de sous-espaces, dont les composantes irréductibles sont les branches. **[D]**
3. **Schémas.** *Non justifié*, et **faux en général** **[R]**. Dans le cas de dégénérescence pure k = 9, le germe réduit est un sous-espace linéaire de dimension 4, alors que T_{p₀}H₉ = ker Φ est de dimension 5. Le schéma H₉ est donc non réduit en p₀.

**Ce que le Théorème 4 établit réellement** (énoncé révisé proposé) :

- (i) T_{p₀}H_k = ker Φ **[D]**. C'est la jacobienne des générateurs F_p, écrite 𝒱·Φ avec une matrice de Vandermonde 𝒱. C'est un énoncé sur le **schéma**.
- (ii) Le germe **réduit** est ∪ K_σ **[D]**. Il faut lire « germe réduit » là où la PR #42 écrit « germe ».
- (iii) dim locale de H_k en p₀ = max dim K_σ ≤ dim ker Φ **[D]**. La dimension locale (de Krull) du schéma est celle de son ensemble sous-jacent.
- (iv) H_k est lisse (régulier) en p₀ ⇔ dim ker Φ = max dim K_σ **[D]**. Ce critère n'utilise **que** la dimension locale de l'ensemble sous-jacent et la dimension tangente : un anneau local noethérien est régulier si et seulement si dim T = dim, et sur un corps parfait régulier équivaut à lisse **[Cl]**.
- (v) *Ajout.* T_{p₀}(H_k)_réd = K₊ = Σ_σ K_σ **[D]**.
  *Preuve.* Soit f un polynôme nul sur une réunion de sous-espaces linéaires passant par p₀. Chaque composante homogène de f, en particulier sa partie linéaire, s'annule sur chaque sous-espace, puisque ce sont des cônes. Inversement, toute forme linéaire nulle sur K₊ appartient à l'idéal. ∎

D'où la décomposition de l'excès du §0, et les équivalences suivantes :

- lisse ⇔ une seule branche et branche = ker Φ ;
- germe réduit lisse ⇔ une seule branche.

**Limite.** Si l'excès non réduit vaut 0, on ne peut **pas** conclure que H_k est réduit : des composantes immergées restent possibles. La réduction de H_k dans les cas de collision pure reste **[Ouvert]**.

Les conclusions de la PR #42 ne changent pas : critère de lissité, Lemme 5, formule d_app = 12 − |L| + c, contre-exemples. Seule la formulation « germe » doit être précisée en « germe réduit ».

## 6. Mécanisme : ramification du quotient par le groupe symétrique [Cl + Heur]

On pose N = C(k,2). Soit δ : A^{2k} → A^N × A^N, linéaire, qui envoie (x,y) sur les différences signées. Soit q : A^N → A^N / S_N ≅ A^N, donné par les sommes de puissances.

**Description de H_k [D].** H_k = δ⁻¹(A^N ×_{A^N/S_N} A^N), image réciproque schématique du produit fibré.

**Point de ramification [D].** En p₀, les coordonnées de δ(p₀) se répètent selon les multiplicités m_ℓ : on est sur la diagonale, là où q est ramifié. La différentielle de q n'y voit que les sommes par bloc de coordonnées égales ; c'est le calcul de Vandermonde de la PR #42. C'est exactement la source de Φ.

**Ce que dit la littérature [Cl].** D'après Buchweitz–Faber–Ingalls (arXiv:1709.04218), pour un groupe de réflexions G agissant sur X avec Y = X/G, le schéma réduit sous-jacent à X ×_Y X est la réunion GX des graphes de l'action. La seule différence possible entre GX et X ×_Y X tient à des composantes immergées. S_N est un groupe de réflexions.

**Interprétation [Heur].**

- La **collision** correspond à la rencontre en p₀ de plusieurs graphes de permutations, intersectés avec l'image de δ.
- La **dégénérescence** correspond à un défaut de transversalité entre l'image linéaire de δ et cette réunion. Une image réciproque non transverse d'un schéma peut être non réduite.
- L'énoncé de Buchweitz–Faber–Ingalls ne s'applique pas directement à H_k, car l'image réciproque par δ n'est pas plate.

## 7. Veille bibliographique

Aucune nouveauté n'est revendiquée. Les sources ci-dessous ont été consultées, mais ce n'est pas une revue exhaustive.

- R. Connelly, S. J. Gortler, L. Theran, *Reconstruction in one dimension from unlabeled Euclidean lengths*, Combinatorica 44(6) (2024) 1325–1351, doi:10.1007/s00493-024-00119-x, arXiv:2007.06550.
  - *Résultat :* reconstruction efficace de G et p, à partir des longueurs non étiquetées, avec forte probabilité pour p aléatoire ; le problème est NP-difficile dans le pire cas.
  - *Comparaison :* cadre aléatoire ou générique, avec un graphe 3-connexe. Nos fibres homométriques sont par nature hors de ce cadre, et la géométrie locale des fibres n'y est pas étudiée, d'après les parties consultées. Antériorité pour l'usage des espaces de cycles et des matroïdes graphiques (déjà notée en PR #37).
- R.-O. Buchweitz, E. Faber, C. Ingalls, *A McKay correspondence for reflection groups*, arXiv:1709.04218, Prop. 3.3 et texte associé. Structure réduite de X ×_{X/G} X et composantes immergées ; voir §6. *Portée :* outil classique ; l'application à H_k est seulement heuristique.
- P. Lemke, S. S. Skiena, W. D. Smith, *Reconstructing sets from interpoint distances*, DIMACS TR 2002-37 ; Discrete and Computational Geometry (2003). Bornes combinatoires et algorithmes (turnpike et beltway). Seuls le résumé et des extraits ont été consultés : aucune étude de géométrie locale ou de singularités des fibres n'y a été trouvée.
- R.-D. Buhai, *The Exact Turnpike Problem in Polynomial Time*, hexagonmath.org/2612.00321v1. Référence relevée en PR #27, non relue ici, preuves non vérifiées. Algorithme exact par résidus et factorisation ; ce n'est pas une étude de géométrie locale.
- J. Rosenblatt, P. D. Seymour, *The structure of homometric sets*, SIAM J. Algebraic Discrete Methods 3(3) (1982) 343–350, doi:10.1137/0603035. Structure factorielle des ensembles homométriques.
- M. Boutin, G. Kemper, arXiv:math/0304192 : reconstructibilité générique à partir de la distribution des distances, avec des contre-exemples.
- Arrangements de sous-espaces : l'espace tangent d'une réunion de sous-espaces linéaires est leur somme (§5 (v), preuve élémentaire donnée). Aucune référence spécifique n'est utilisée.

**Points non trouvés** dans les sources consultées : une étude des singularités des fibres du turnpike, des espaces de réalisations homométriques comme schémas, ou de l'excès tangent. Ce n'est pas une preuve d'absence d'antériorité.

## 8. Reproduction, tests, intégrité

- `REPRODUIRE.sh` travaille dans une copie temporaire. Codes de sortie : 0 identique, 1 différent, 2 échec, 3 incomplet ou empreintes invalides. L'option `PARTIES` limite les étapes ; la partie `enum_long` (cas mixte k = 9, ≈ 25 min) est optionnelle.
- `test_automatiques.py` contient 33 tests et renvoie un code ≠ 0 en cas d'échec.
- `EMPREINTES_SHA256.txt` est vérifié par `sha256sum -c` dans une copie propre (`VERIFICATION_SHA256.txt`).
- La reproduction en environnement propre est décrite dans `RESULTATS_REPRODUCTION.md`.

## 9. Questions ouvertes

1. Pour k = 7, H₇ est-il lisse en toute paire non triviale ? **[Conj]** (PR #42)
2. Les points de collision pure sont-ils réduits ? **[Ouvert]**
3. Existe-t-il une formule polynomiale (sans fusion de sous-espaces) de l'excès en fonction des signatures ? **[Ouvert]** Les candidates simples sont réfutées (§4).
4. Les deux mécanismes ont-ils une origine commune dans le défaut de transversalité de δ (§6) ? **[Heur]**
5. Comment D_fact se comporte-t-il aux points singuliers (k ≥ 8) ? **[Ouvert]**
