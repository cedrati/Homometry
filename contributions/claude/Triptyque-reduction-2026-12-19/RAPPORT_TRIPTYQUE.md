# Audit final et formalisation du triptyque branche / réduction / tangent schématique

```text
Auteur principal et responsable scientifique : Olivier CEDRATI
Co-auteurs IA / co-contributeurs IA : Claude (Anthropic) ; ChatGPT (OpenAI)
Rôles respectifs : Claude — preuves proposées, moteurs exacts (Fractions, python-flint, sympy), campagnes,
                   veille, rédaction.
                   ChatGPT — programme de travail et corrections demandées sur la PR #43 (repris ici, partie A).
Date : 2026-12-19
Branche / PR : claude/triptyque-reduction-2026-12-19 — PR brouillon (numéro attribué par GitHub)
Bases : PR #42 et PR #43 — non modifiées ; copies en lecture seule dans copies_pr43/
```

Statuts : **[D]** preuve complète, proposée par Claude, audit indépendant en attente ; **[Cl]** résultat classique référencé ; **[Calc]** calcul exact sur un corpus borné, explicitement décrit ; **[Conj]** ; **[Heur]** ; **[R]** réfuté, avec contre-exemple ; **[Ouvert]**.

**Corpus bornés** (tous les énoncés statistiques s'y rapportent, et à eux seuls) : paires homométriques non triviales énumérées exhaustivement, avec

- k = 6 : D ≤ 40 ;
- k = 7 : les 1035 paires du fichier z7b, D ≤ 112 ;
- k = 8 : D ≤ 24 ;
- k = 9 : D ≤ 22 ;
- k = 10 : D ≤ 20.

Cela fait 1776 paires, dont 90 singulières (toutes avec k ≥ 8).

## 0. Résumé

1. **Théorème R [D].** Le germe **schématique** de H_k en p = (A,B) est le germe en 0 d'un **cône**. Ce cône est défini, dans T = ker Φ, par l'idéal homogène I = (P_{ℓ,q}|_T : 2 ≤ q ≤ m_ℓ).
   Conséquence : H_k est réduit en p si et seulement si I est radical, si et seulement si dim I_d = dim J_d pour tout d ≤ b. Ici J est l'idéal de la réunion des branches et b le nombre de branches (borne de Derksen–Sidman). C'est un critère exact et décidable par algèbre linéaire.
2. **Triptyque [D].** On a K_max ⊆ K₊ ⊆ T, et E_total = E_collision + E_tangent.
   - E_collision > 0 si et seulement s'il y a au moins deux branches maximales distinctes.
   - E_tangent > 0 implique que le schéma n'est pas réduit.
   - E_tangent = 0 **n'implique pas** la réduction en général : l'exemple abstrait (x²y, xy²) le montre.
3. **Corpus [Calc, corpus bornés].**
   - Les 44 points de collision pure sont tous **réduits**.
   - Les 46 points non réduits ont tous un défaut tangent.
   - Aucun point n'est non réduit sans défaut tangent. Cela reste [Ouvert] en général.
4. **Ordres supérieurs [Calc + certificats].** Dans les 90 cas singuliers :
   - les quadriques suffisent ensemblistement (V₂ = ∪K_σ, certificats d'appartenance au radical) ;
   - elles suffisent même **schématiquement** : I = I_{≤2}, toutes les équations d'ordre ≥ 3 étant dans l'idéal des quadriques ;
   - l'épaisseur du défaut tangent, c'est-à-dire le plus petit s tel que ℓ^s ∈ I pour une forme linéaire ℓ nulle sur K₊, vaut 2 dans 45 cas et 3 dans 1 cas (k = 10).
   Aucune direction n'est libre à l'ordre 2 et bloquée à un ordre supérieur dans ces corpus.
5. **Généralisation [D, cadre linéaire].** Le Théorème R, le triptyque et le critère valent pour toute image réciproque linéaire δ⁻¹(V ×_{V/G} V), où G est un groupe fini agissant linéairement en caractéristique 0. C'est exactement le cadre du « homomorphic sensing » de Tsakiris–Peng, qui contient l'unlabeled sensing et la phase retrieval réelle.
   Hors de ce cadre linéaire, il ne reste que les invariants classiques (dimension, dimension de plongement du réduit, dimension de plongement du schéma), sans critère effectif **[Heur]**.

## 1. Corrections de la PR #43 (partie A, additives)

1. **Nombre de branches parmi les 90 singuliers** : une branche dans 35 cas (dégénérescences pures), deux dans 49, trois dans 5, quatre dans 1. La PR #43 omettait la ligne « une branche ».
2. **Vocabulaire**, désormais distingué strictement :
   - **défaut tangent de réduction** E_tangent = dim T − dim K₊ ;
   - **non-réduction effective** : I ≠ rad I, décidée par le Théorème R ;
   - **collision de branches** du germe réduit : au moins deux branches maximales, ce qui équivaut à E_collision > 0.
   Le libellé « dégénérescence pure (non réduit) » de la PR #43 signifie « une branche et E_tangent > 0 ». La non-réduction est alors une conséquence démontrée, et non une définition.
3. **Erratum sur la réduction.** La PR #43 (§5) ne concluait pas à la réduction quand E_tangent = 0, et elle avait raison. Le cas est maintenant décidé par le Théorème R sur le corpus (44 cas réduits). Il reste ouvert en général, voir §2.3.
4. **Statut du moteur C de la PR #43.** C'est un contrôle exhaustif **modulo deux nombres premiers**, avec identification des sous-espaces par empreintes 64 bits de formes échelonnées modulo p. Ce n'est **pas** un certificat rationnel autonome.
   - Sur Q, le rang est supérieur ou égal au rang modulo p, et des empreintes peuvent entrer en collision.
   - La valeur probante vient de la **concordance** avec le moteur rationnel exact (Fractions) et avec les certificats sympy.
5. **Domaines.** Tous les énoncés statistiques de la PR #43 doivent se lire avec les bornes rappelées en tête : k = 8 (D ≤ 24), k = 9 (D ≤ 22), k = 10 (D ≤ 20), etc.

## 2. Le triptyque

Les notations sont celles des PR #42 et #43. Les branches sont les K_σ maximaux pour l'inclusion, K₊ = Σ_σ K_σ, K_max désigne un K_σ de dimension maximale, et T = ker Φ = T_p H_k. On a

    K_max ⊆ K₊ ⊆ T,      E_collision = dim K₊ − max_σ dim K_σ,      E_tangent = dim T − dim K₊.

### 2.1 Interprétations [D]

- **T_p(H_k)_réd = K₊** (PR #43, §5 (v)), et T_p H_k = T (PR #42, Théorème 4 (i)).
- E_tangent est donc l'écart entre l'espace tangent du schéma et celui du réduit.
- E_collision est l'écart entre l'espace tangent du germe réduit et la dimension de ce germe : c'est l'excès de dimension de plongement du réduit.

### 2.2 Équivalences [D]

**(a) E_collision > 0 ⇔ au moins deux branches maximales distinctes.**

- Supposons une seule branche maximale K*. Tout K_σ est contenu dans une branche maximale, puisque l'ensemble des K_σ est fini, donc dans K*. Alors K₊ = K* et max dim = dim K*, d'où E_collision = 0.
- Supposons au moins deux branches K₁ ≠ K₂, et prenons pour K₁ une branche de dimension maximale. Comme K₂ ⊄ K₁, on a dim K₊ ≥ dim(K₁ + K₂) > dim K₁, donc E_collision > 0. ∎

**(b) E_tangent > 0 ⇒ H_k non réduit en p.** Si H_k était réduit en p, ses germes et ceux de (H_k)_réd coïncideraient, donc aussi leurs espaces tangents : T = K₊. ∎

**(c) E_tangent = 0 ne permet pas de conclure à la réduction [D].** Prenons I = (x²y, xy²) ⊂ Q[x,y].

- Son lieu des zéros est la réunion des deux axes, et rad I = (xy). Aucune forme linéaire ne s'annule sur les deux axes, donc le défaut tangent est nul.
- Pourtant xy ∉ I, car I₂ = 0 (`exemple_abstrait.py`, réduction modulo une base de Gröbner). Il y a un point immergé à l'origine.

Cet exemple n'est pas une fibre homométrique : il montre seulement que l'implication n'est pas formelle. Dans le cadre homométrique, la question est **[Ouvert]**. Sur les corpus bornés, E_tangent = 0 entraîne la réduction dans 44 cas sur 44 **[Calc]**.

### 2.3 Théorème R (structure schématique locale) [D, modulo deux résultats classiques]

**Hypothèses.**

- A et B ont k points distincts, étiquetés dans l'ordre croissant. On pose N = C(k,2).
- Les arêtes de B sont indexées de façon à respecter les classes de longueur. Ainsi δ_A(p) = δ_B(p) = d ∈ A^N, et le stabilisateur de d est G_d = Π_ℓ S_{m_ℓ}.
- Caractéristique 0.

**Énoncé.** Soit v ∈ T, écrit en coordonnées a sur une base de T. Le germe schématique de H_k en p est isomorphe au germe en 0 de Spec Q[T]/I, avec

    I = ( P_{ℓ,q}|_T : ℓ classe fautive, 2 ≤ q ≤ m_ℓ ),   P_{ℓ,q}(a) = Σ_{e∈A_ℓ} (s(e)·a)^q − Σ_{f∈B_ℓ} (s(f)·a)^q,

qui est un idéal **homogène**.

**Preuve.**

1. *Écriture en produit fibré.* H_k = δ⁻¹(A^N ×_Y A^N), où Y = A^N / S_N et δ = (δ_A, δ_B). Les sommes de puissances p ≤ N engendrent les invariants de S_N.
2. *Lemme étale [Cl].* L'application A^N/G_d → A^N/S_N est étale en l'image de d (math/0206008, énoncé (a), pour une action fidèle sur une variété affine normale).
3. *Réduction au stabilisateur.* Un morphisme non ramifié a une diagonale qui est une immersion ouverte [Cl]. Donc, près de (y′, y′), Y′ ×_Y Y′ coïncide avec la diagonale de Y′ (ici Y′ = A^N/G_d). Par changement de base, le germe de A^N ×_Y A^N en (d, d) est égal à celui de A^N ×_{Y′} A^N.
4. *Équations du stabilisateur.* A^N ×_{Y′} A^N est défini par l'égalité des générateurs des invariants de G_d : les sommes de puissances par bloc, d'ordre ≤ m_ℓ (caractéristique 0).
5. *Recentrage.* On pose a = d + α et b = d + β. Les équations Σ(ℓ + α_i)^q − Σ(ℓ + β_i)^q, pour q ≤ m, engendrent le même idéal que Σα_i^q − Σβ_i^q : le changement est triangulaire et unipotent en q.
6. *Linéarité.* α et β sont linéaires en v, donc l'idéal est homogène en v.
7. *Élimination des équations linéaires.* Les équations d'ordre q = 1 sont les lignes de Φ. Le quotient par ces équations identifie l'anneau à Q[T].
8. *Classes non fautives.* Si les multiensembles de signatures d'une classe coïncident, P_{ℓ,q}|_T ≡ 0. ∎

**Corollaires [D].**

- (i) H_k est réduit en p ⇔ I est radical. Pour un idéal homogène, les idéaux premiers associés sont homogènes et contenus dans l'idéal maximal irrélevant. Un module gradué non nul reste donc non nul après localisation en ce maximal.
- (ii) rad I = J := I(∪_σ K_σ). Cela résulte du Nullstellensatz et de la Proposition C de la PR #43 (lieu des zéros de I = ∪K_σ).
- (iii) J est engendré en degré ≤ b, le nombre de branches, d'après Derksen–Sidman : l'idéal d'une réunion de t sous-espaces a une régularité ≤ t [Cl]. Comme I ⊆ J :

      H_k réduit en p  ⇔  dim I_d = dim J_d pour tout d ≤ b.

- (iv) E_tangent = dim J₁, puisque I n'a pas de partie linéaire.

Les **informations schématiques supplémentaires** sont fournies par :

- la fonction de Hilbert d ↦ dim J_d − dim I_d ;
- le premier degré de non-réduction ;
- l'épaisseur s(g) = min{s : g^s ∈ I} pour les générateurs g de J.

**Nouveauté par rapport au Théorème 4 de la PR #42.** Le Théorème 4 donnait l'espace tangent et le germe réduit. Le Théorème R donne le **schéma** local complet : c'est un cône homogène, de degré ≤ max m_ℓ. Les équations d'ordre supérieur deviennent ainsi le moyen exact de décider la réduction.

## 3. Le produit fibré symétrique : quatre phénomènes distincts

Chaque phénomène a sa traduction dans le Théorème R.

| Phénomène | Traduction | Effet |
|---|---|---|
| **Ramification du quotient symétrique** en d (coordonnées répétées) | Seules les sommes de puissances par bloc survivent. Les termes d'ordre 1 forment Φ, qui ne voit que les sommes par classe. | C'est la source de **T** et de la possibilité de E_tangent > 0. Sans répétition, G_d = 1 et H_k est lisse. |
| **Intersection des graphes de permutations** (germe réduit de A^N ×_{Y′} A^N = ∪_{g∈G_d} graphe(g), Buchweitz–Faber–Ingalls [Cl]) | K_σ = δ⁻¹(graphe(σ)) | Les branches et leurs **collisions** (E_collision). |
| **Non-transversalité de l'image de δ** | L'image de δ coupe la réunion des graphes de façon non transverse. | Elle peut créer de la **non-réduction**, détectée par E_tangent > 0 ou, plus finement, par I ≠ J. |
| **Composantes immergées** | Premiers associés immergés de I : le cas « I ≠ rad I avec E_tangent = 0 ». | **Aucun** dans les corpus [Calc]. Possible en principe (exemple abstrait, §2.2 (c)). |

**Critère précis [D] pour distinguer collision et défaut de réduction :**

- collision ⇔ au moins deux branches (lu sur les D_σ, Lemme B de la PR #43) ;
- défaut de réduction ⇔ dim I_d < dim J_d pour un certain d ≤ b ;
- défaut **tangent** ⇔ d = 1 convient.

**Précautions.**

- L'énoncé de Buchweitz–Faber–Ingalls porte sur X ×_{X/G} X lui-même.
- Aucun théorème de platitude ou de transversalité n'est appliqué à δ⁻¹(·) : l'image réciproque par δ n'est pas plate en général.
- Le Théorème R n'utilise que le lemme étale (énoncé ponctuel au point considéré) et le changement de base. Ces deux outils sont valables sans hypothèse de platitude.

## 4. Obstructions d'ordre supérieur [Calc exact + certificats ; 90 paires singulières, corpus bornés]

On note ord(v) = min{q ≥ 2 : ∃ℓ, P_{ℓ,q}(v) ≠ 0}, avec ord(v) = ∞ si et seulement si v ∈ ∪K_σ. On note V_q le lieu d'annulation des ordres ≤ q.

**Premier ordre supérieur.**

- Pour les 90 paires, l'ordre générique vaut 2 : une quadrique P_{ℓ,2}|_T est non nulle.
- Les vecteurs obstrués dès l'ordre 2 sont donc tous ceux hors de V₂, ce qui inclut les vecteurs génériques de T et les directions de collision k₁ + k₂ (`resultats_obstructions.json`).

**Les quadriques suffisent-elles ? Oui, ensemblistement, 90/90.** `radical.py` le certifie : pour chaque générateur g de J (degré ≤ b), il existe s avec g^s dans l'idéal des seules quadriques, par un test d'appartenance exact (rang). Donc V₂ ⊆ V(J) = ∪K_σ.

Un critère suffisant **[D]** couvre déjà 7 cas : si toutes les classes fautives ont m_ℓ ≤ 2, deux nombres sont déterminés par leur somme et leur somme des carrés.

**Les quadriques suffisent-elles schématiquement ? Oui, 90/90.** Pour tout q ≥ 3 et toute classe, P_{ℓ,q}|_T appartient à l'idéal engendré par les ordres < q (`ordres_superieurs.py`). Donc I = I_{≤2}, et le schéma local est une **intersection de quadriques**.

**Directions non obstruées à l'ordre 2 mais bloquées à un ordre supérieur : aucune** dans ces corpus. C'est une conséquence directe de V₂ = ∪K_σ.

La recherche constructive de témoins (`obstructions.py`) n'en avait d'ailleurs trouvé aucune. Elle cherche v = x + u avec x dans une branche, de sorte que P_{ℓ,2}(x+u) soit affine en x. Le certificat de radical explique ce résultat négatif.

**Épaisseur** (nilpotence des générateurs linéaires de J dans O_{H,p}) :

- s = 2 dans 45 cas ;
- s = 3 dans 1 cas : k = 10, A = {0,1,2,3,5,7,8,9,11,14}, mixte, 4 branches. On y a ℓ² ∉ I mais ℓ³ ∈ I, et les générateurs quadratiques de J y ont aussi s = 2.

**Cohérence [Calc].** Le critère par fonction de Hilbert et le test « s = 1 pour tous les générateurs » donnent le même verdict de réduction dans les 90 cas.

## 5. Bilan par type (corpus bornés)

| k | Collision pure (réduite) | Une branche, E_tangent > 0 (non réduite) | Mixte (non réduite) |
|---|---:|---:|---:|
| 8 | 2 | 0 | 0 |
| 9 | 12 | 18 | 4 |
| 10 | 30 | 17 | 7 |

**Réponse à la question finale de la PR #43, affinée.** Les singularités observées sont :

- soit des **collisions réduites** (arrangements de sous-espaces) ;
- soit des **épaississements tangents** (E_tangent > 0, épaisseur 2 ou 3) ;
- soit les deux à la fois.

Aucune singularité ne présente de composante immergée sans défaut tangent **[Calc, corpus bornés]**.

## 6. Question de généralisation (partie E)

**Cadre où la filtration et le critère valent [D].** Les ingrédients sont :

- G un groupe fini agissant linéairement sur V, en caractéristique 0 ;
- δ = (δ₁, δ₂) : W → V × V linéaire ;
- H = δ⁻¹(V ×_{V/G} V) et p ∈ H, avec x = δ₁(p), δ₂(p) dans la même orbite. Quitte à composer par un élément de G, on peut supposer δ₁(p) = δ₂(p) = x.

La preuve du §2.3 s'applique mot pour mot, avec G_x à la place de Π S_{m_ℓ} et les invariants homogènes de G_x (Noether) à la place des sommes de puissances par bloc :

- le germe de H est un cône homogène dans T ;
- les branches sont K_g = δ⁻¹(graphe(g)), pour g ∈ G_x ;
- le triptyque, les équivalences du §2.2 et le critère de Derksen–Sidman valent sans changement.

**Instances.**

- Homométrie : G = S_N, δ = différences.
- Unlabeled sensing et shuffled linear regression : G = S_m. Les sommes de puissances y sont déjà l'outil central (Tsakiris–Peng–Conca–Kneip–Shi–Choi).
- Phase retrieval réelle : G = {±1}^m.
- Plus généralement le homomorphic sensing, c'est-à-dire un ensemble fini d'applications linéaires (Tsakiris–Peng ; Peng–Tsakiris pour les arrangements de sous-espaces).

**Hors de ce cadre** (reconstruction par spectres de matrices, factorisation polynomiale en coefficients) : les branches ne sont plus linéaires et le germe n'est plus un cône. La filtration se réduit aux invariants classiques dim ≤ edim(X_réd) ≤ edim(X), sans le critère de Derksen–Sidman ni la décomposition par sous-espaces **[Heur]**.

**Réponse à la question centrale.**

- **Oui**, comme invariant général et effectivement calculable, pour les fibres de reconstruction de la forme « application linéaire suivie du quotient par un groupe fini » **[D]**.
- **Non** au-delà, sans hypothèses supplémentaires. Ce n'est alors qu'une spécialisation d'invariants classiques (dimension, dimension de plongement du réduit et du schéma), sans contenu nouveau démontré.
- Aucune nouveauté n'est revendiquée : la structure par sous-espaces et l'usage des sommes de puissances sont déjà présents dans la littérature du homomorphic sensing (§7). L'apport éventuel, à comparer précisément, porte sur la géométrie **schématique locale** aux points non génériques.

## 7. Bibliographie vérifiée

- H. Derksen, J. Sidman, *A sharp bound for the Castelnuovo–Mumford regularity of subspace arrangements*, Adv. Math. 172 (2002), arXiv:math/0109035. Régularité ≤ nombre de sous-espaces, d'où des générateurs de degré ≤ b. Cité comme « borne classique reg(I_X) ≤ k de Derksen et Sidman » dans arXiv:2607.18892. Améliorations pour des sous-espaces génériques : Conca–Tsakiris, arXiv:2402.02305.
- Lemme étale pour les quotients finis : arXiv:math/0206008 (Invariant tensor fields and orbit varieties…), énoncé (a) : X/H → X/G est étale en π_{X,H}(x) si et seulement si H ⊇ G_x, pour X affine normale avec action fidèle. Même énoncé dans arXiv:1803.08417 (« Theme 1 »). Diagonale d'un morphisme non ramifié : immersion ouverte (Stacks Project, chapitre Morphisms, section « Unramified morphisms »).
- R.-O. Buchweitz, E. Faber, C. Ingalls, *A McKay correspondence for reflection groups*, arXiv:1709.04218 : (X ×_Y X)_réd = GX, et la différence se réduit à d'éventuelles composantes immergées.
- M. C. Tsakiris, L. Peng, A. Conca, L. Kneip, Y. Shi, H. Choi, *An algebraic-geometric approach for linear regression without correspondences*, IEEE Trans. Inf. Theory 66(8) (2020) 5130–5144, arXiv:1810.05440. Sommes de puissances pour éliminer la permutation inconnue.
- M. C. Tsakiris, L. Peng, *Homomorphic sensing*, ICML 2019, PMLR 97:6335–6344, arXiv:1901.07852 ; L. Peng, M. C. Tsakiris, *Homomorphic sensing of subspace arrangements*, arXiv:2006.05158. Récupération unique dans un sous-espace, ou un arrangement, à partir d'images sous un ensemble fini d'applications linéaires. *Comparaison :* ces travaux étudient l'unicité générique et la stabilité, pas la structure schématique locale aux points spéciaux, d'après les parties consultées.
- H. Liang, J. Lu, M. C. Tsakiris, L. Zhi, *A field-theoretic view of unlabeled sensing*, arXiv:2303.01175.
- Rappels des PR #42 et #43 : Connelly–Gortler–Theran, Combinatorica 44(6) (2024) ; Lemke–Skiena–Smith (DIMACS TR 2002-37) ; Rosenblatt–Seymour (1982) ; Buhai (2026, non relu).

## 8. Reproduction, tests, intégrité

- `REPRODUIRE.sh` travaille dans une copie temporaire. Codes de sortie : 0 identique, 1 différent, 2 échec, 3 incomplet ou empreintes invalides.
- Les rangs exacts sur Q sont calculés avec python-flint 0.9.0 (`fmpz_mat.rank`, arithmétique entière exacte, lignes rendues entières par multiplication par le ppcm des dénominateurs). Les bases restent calculées par Fractions.
- `test_automatiques.py` contient 14 tests ; il renvoie un code 1 en cas d'échec.
- `EMPREINTES_SHA256.txt` est vérifié par `sha256sum -c` dans une copie propre (`VERIFICATION_SHA256.txt`).
- Résultat en environnement propre : `RESULTATS_REPRODUCTION.md`.

## 9. Questions ouvertes

1. Une fibre homométrique peut-elle être non réduite sans défaut tangent (composante immergée pure) ? **[Ouvert]**
2. Le schéma local est-il toujours une intersection de quadriques (I = I_{≤2}) ? Vrai sur les corpus **[Calc]**, sinon **[Ouvert]**.
3. Quelles valeurs l'épaisseur peut-elle prendre en général ? Est-elle bornée par une fonction des multiplicités ? **[Ouvert]**
4. Pour k = 7, lissité en toute paire **[Conj]** (PR #42).
