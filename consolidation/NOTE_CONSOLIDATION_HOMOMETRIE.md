# Rigidité linéaire, déformations et singularités des paires homométriques dans Z — note de consolidation

```text
Auteur principal et responsable scientifique : Olivier CEDRATI
Co-auteurs IA / co-contributeurs IA : ChatGPT (OpenAI) ; Claude (Anthropic)
Rôles respectifs : Olivier CEDRATI — direction, arbitrage, gouvernance.
                   ChatGPT — PR #37 (W_σ, identité d_app(σ) = dim W_σ − 9, espaces de cycles), audits croisés,
                   programmes de travail des PR #43 et #44 et de la présente consolidation.
                   Claude — PR #27, #38, #39, #42, #43, #44 et la présente consolidation : moteurs, preuves proposées,
                   campagnes, rédaction.
Date : 2026-12-19
Branche : claude/consolidation-homometrie-2026-12-19 — PR brouillon unique de consolidation
Sources (non modifiées) : PR #27, #37, #38, #39, #42, #43, #44 (et, pour les dépendances amont, #30, #31, #33, #34, #36)
```

**Statuts.**

- **[D]** preuve écrite, proposée par une IA, **non auditée par un humain** ;
- **[Cl]** résultat classique, avec référence ;
- **[Calc]** calcul exact sur un domaine fini explicitement décrit ;
- **[Conj]** conjecture ;
- **[Heur]** heuristique ;
- **[R]** réfuté, avec contre-exemple ;
- **[Ouvert]** question non résolue.

**Aucune nouveauté n'est revendiquée.** Les antériorités proches sont discutées au §9.

**Ce qu'il faut savoir avant de lire.** Aucun énoncé de cette note n'a été relu par un mathématicien humain. Les « preuves » [D] sont des arguments écrits par des IA. Les reproductions en environnement propre montrent que les calculs sont reproductibles ; elles ne montrent pas qu'ils sont justes.

---

## 1. Le problème et les données

**Ensembles et homométrie.**

- A, B ⊂ Z sont des ensembles finis de même cardinal k. On les trie et on les translate pour que min = 0 ; on note D le diamètre.
- Δ(A) est le multiensemble des différences a_j − a_i, pour i < j. Il contient N = C(k,2) éléments.
- A et B sont **homométriques** si Δ(A) = Δ(B).
- La paire est **triviale** si B est un translaté ou un réfléchi de A.
- En termes de polynômes, P_A(x) = Σ_{a∈A} x^a. L'homométrie équivaut à P_A(x)P_A(x⁻¹) = P_B(x)P_B(x⁻¹).
- Structure factorielle (Rosenblatt–Seymour 1982) [Cl] : A ↔ F·G et B ↔ F^#·G, où F^# est le réciproque de F.

**Données pour k = 7.**

- La famille à deux paramètres F₁(u,c) : A = {0,u,3u,6u,c,c+u,c+5u}, B = {0,3u,5u,6u,c,c+4u,c+5u}.
- Cinq paires sporadiques S₁, …, S₅.
- Le corpus des 109 fibres ambiguës de diamètre 26 à 45, régénéré par le programme C++ de la PR #34.
- Le fichier z7b (1035 paires non triviales de diamètre 12 à 112, provenance : PRs antérieures). Il est **utilisé tel quel, et non revérifié comme exhaustif**.

**Corpus pour k ≠ 7.** Énumérations exhaustives des paires non triviales pour :

- k = 6 : D ≤ 40 ;
- k = 8 : D ≤ 24 ;
- k = 9 : D ≤ 22 ;
- k = 10 : D ≤ 20.

Avec z7b, cela fait 1776 paires (PR #42 et #43). Le code d'énumération, du même auteur, est partagé entre ces PR (voir AUDIT_MOTEURS.md).

## 2. Appariements et matrice agrégée Φ

**Notations.**

- Les coordonnées sont (x, y) ∈ Q^{2k} : déformation des points de A et de B, étiquetés dans l'ordre croissant.
- δ_e(x) = x_j − x_i pour une arête e = (i < j) ; c'est la variation au premier ordre de la longueur de e.
- L est l'ensemble des longueurs distinctes, m_ℓ la multiplicité de ℓ (la même dans A et dans B), |L| leur nombre.

**Appariements.** Un appariement σ est une bijection des arêtes de A vers celles de B qui respecte les longueurs. Il y en a Π_ℓ m_ℓ!. On lui associe :

- la matrice M_σ, dont la ligne pour l'arête e vaut δ_e(x) − δ_{σ(e)}(y) ;
- K_σ = ker M_σ, l'espace des déformations qui conservent l'homométrie via σ ;
- d_app = max_σ dim K_σ − 2.

**Φ, T et W_commun.** On pose

    Φ(x,y)_ℓ = Σ_{e∈A, len e = ℓ} δ_e(x) − Σ_{f∈B, len f = ℓ} δ_f(y)    (matrice |L| × 2k),
    T := ker Φ,     W_commun := ker Φᵀ = ker [N_A ; N_B].

| Énoncé | Statut | Source |
|---|---|---|
| Pour tout σ, Φ = π_Aᵀ ∘ M_σ (somme des lignes par classe), d'où K_σ ⊂ T. | [D] | PR #42, Prop. 1 |
| W_commun est l'espace des stress communs à A et B dont le poids ne dépend que de la longueur ; il est symétrique en A et B, et invariant par réflexion et dilatation. | [D] | PR #39 |
| Indice : dim T − dim W_commun = 2k − |L|. | [D], théorème du rang | PR #42, Prop. 2 |
| T ⊇ T₃ := ⟨1_A, 1_B, (A,B)⟩ (deux translations et la dilatation commune), donc dim W_commun ≥ |L| − (2k − 3). | [D] | PR #42 |
| Par appariement, d_app(σ) = dim W_σ − 9, avec W_σ = ker M_σᵀ (k = 7). | [D] | PR #37 (ChatGPT) |

## 3. Factorisation, appariements et K_σ

- Θ est l'application des déformations de facteurs F·G vers Q^{2k}. On pose V_fact = Im Θ + ⟨1_A, 1_B⟩ et D_fact = max dim V_fact − 2, le maximum portant sur les choix de facteurs (PR #27 pour le moteur, PR #38 pour l'identification).
- **Théorème 2** (PR #30/#31) [D] : Im Θ ⊂ K_{σ₀} pour l'appariement canonique σ₀, donc D_fact ≤ d_app.
- **Théorème 3′** (PR #30/#31/#33) [D] : égalité sous les hypothèses (H1), (H2) et (Max_σ). La réciproque vaut sous (C), qui est vraie sur F₁.
- **D_fact = d_app** :
  - [Calc] sur les 109 fibres, sur les 132 paires z7b de diamètre 46 à 60 et sur un sondage de 40 paires de diamètre 61 à 112 ;
  - [D | Théorème 3′] sur F₁ et sur les dilatations des sporadiques (PR #38) ;
  - D_fact a aussi été recalculé par la définition intrinsèque, sur 686 choix de facteurs, sans aucun écart (PR #39).
- **Formule [D par épuisement fini exact]** (PR #42, Théorème 7) : sur **toute** la famille F₁ admissible et toutes les dilatations de S₁, …, S₅,

      d_app = 12 − |L| + dim W_commun,

  et ker Φ est l'unique K_σ maximal. La preuve partitionne t = c/u en 35 valeurs critiques et 36 chambres ouvertes, puis fait un calcul exact en un point de chacune (voir §8.1 et la Mission 3.1).
- Avec le Théorème 3′ : D_fact = 12 − |L| + c et V_fact = T [D | Th. 3′].
- **[R]** Pour k ≥ 8, la formule d_app = 2k − 2 − |L| + c est fausse en général. Il y a des contre-exemples certifiés (PR #42) : 2 pour k = 8, 34 pour k = 9, 54 pour k = 10.

## 4. Germe réduit, branches et K₊

On définit le schéma d'homométrie H_k ⊂ A^{2k} par les équations F_p = Σ_{i<j}(x_j − x_i)^p − Σ_{i<j}(y_j − y_i)^p = 0, pour p = 1, …, N. Soit p₀ = (A,B), avec ses points distincts et triés.

| Énoncé | Statut | Source |
|---|---|---|
| T_{p₀}H_k = ker Φ. La jacobienne vaut 𝒱·Φ, où 𝒱 est une matrice de Vandermonde de rang |L|. | [D] | PR #42, Th. 4 (i) |
| Le germe **réduit** de H_k en p₀ est la réunion des p₀ + K_σ. Ce n'est vrai que pour l'ensemble sous-jacent et le germe réduit, **pas** pour le germe schématique (correction de la PR #43). | [D] | PR #42 Th. 4 (ii), PR #43 §5 |
| Lissité de H_k en p₀ ⇔ dim T = max dim K_σ. | [D], critère jacobien [Cl] | PR #42, PR #43 |
| Lemme B : en coordonnées a sur une base de T, K_σ = D_σ^⊥, avec D_σ = Σ_ℓ vect{s(e) − s(σ(e))}, où s(e) est la signature de l'arête e. | [D] | PR #43 |
| Les branches sont les K_σ maximaux pour l'inclusion ; ce sont les composantes irréductibles du germe réduit. | [D] | PR #43 |
| T_{p₀}(H_k)_réd = K₊ := Σ_σ K_σ (une réunion de sous-espaces linéaires a pour espace tangent leur somme). | [D] | PR #43 §5 (v) |

## 5. Le triptyque K_max ⊆ K₊ ⊆ T

Définitions :

    E_collision = dim K₊ − max_σ dim K_σ,      E_tangent = dim T − dim K₊,      E_total = E_collision + E_tangent.

| Énoncé | Statut | Source |
|---|---|---|
| E_collision > 0 ⇔ au moins deux branches maximales distinctes. | [D] | PR #44 §2.2 (a) |
| E_tangent > 0 ⇒ H_k non réduit en p₀. | [D] | PR #44 §2.2 (b) |
| E_tangent = 0 n'implique pas la réduction en général (exemple abstrait (x²y, xy²)). | [D] | PR #44 §2.2 (c) |

## 6. Théorème R et idéal homogène I

**Énoncé** (PR #44, §2.3) [D, modulo deux résultats classiques].

*Hypothèses :*

- (h1) A et B ont k points distincts, étiquetés dans l'ordre croissant ;
- (h2) les arêtes de B sont indexées de façon à respecter les classes, de sorte que δ_A(p₀) = δ_B(p₀) = d ∈ A^N ;
- (h3) caractéristique 0 ;
- (h4) le stabilisateur de d dans S_N est G_d = Π_ℓ S_{m_ℓ}.

*Conclusion :* le germe **schématique** de H_k en p₀ est isomorphe au germe en 0 de Spec Q[T]/I, avec

    I = ( P_{ℓ,q}|_T : ℓ classe fautive, 2 ≤ q ≤ m_ℓ ),   P_{ℓ,q}(a) = Σ_{e∈A_ℓ}(s(e)·a)^q − Σ_{f∈B_ℓ}(s(f)·a)^q,

qui est un idéal **homogène**. Ainsi, localement, H_k est un cône.

**Étapes de la preuve, et ce dont chacune dépend.**

1. *Écriture en produit fibré.* H_k = δ⁻¹(A^N ×_{A^N/S_N} A^N). Ce n'est qu'une réécriture des équations : les F_p sont les égalités des sommes de puissances, qui engendrent les invariants de S_N en caractéristique 0.
2. *Lemme étale [Cl].* Pour un groupe fini agissant fidèlement sur une variété affine normale, l'application X/G_x → X/G est étale en l'image de x (arXiv:math/0206008, énoncé (a)). Ici X = A^N est normale, et l'action de S_N par permutation des coordonnées est fidèle.
3. *Diagonale [Cl].* Un morphisme non ramifié a une diagonale qui est une immersion ouverte. Donc, près de (y′, y′), Y′ ×_Y Y′ = Δ(Y′), et le germe de A^N ×_Y A^N en (d,d) est égal à celui de A^N ×_{Y′} A^N. Le changement de base est valable sans hypothèse de platitude.
4. *Invariants du stabilisateur.* A^N ×_{Y′} A^N est défini par l'égalité des invariants de G_d, c'est-à-dire des sommes de puissances par bloc d'ordre ≤ m_ℓ (Newton, caractéristique 0).
5. *Recentrage.* Les équations recentrées en d engendrent le même idéal que les sommes de puissances non décalées : le changement est triangulaire et unipotent.
6. *Image réciproque par δ.* δ est linéaire, donc l'idéal obtenu est homogène en v. Les équations d'ordre 1 sont exactement Φ, et le quotient par celles-ci identifie l'anneau à Q[T].
7. *Classes non fautives.* Si les multiensembles de signatures d'une classe coïncident, P_{ℓ,q}|_T ≡ 0.

**Contrôle-jouet (Singular, ordre local).** C'est une vérification de l'étape 3 sur de petits exemples, et non une preuve.

- d = (1,1,2) : égalité des germes vérifiée.
- d = (1,1,1,2) et d = (1,1,2,2) : **non abouti** en 40 minutes chacun (journaux `journal_jouet_1_1_1_2.txt` et `journal_jouet_1_1_2_2.txt`).

Le Théorème R repose donc sur sa preuve, et non sur ce contrôle.

## 7. J, réduction et critère de Derksen–Sidman

- J := idéal de ∪_σ K_σ, et rad I = J (Nullstellensatz, avec Proposition C de la PR #43) [D].
- H_k est réduit en p₀ ⇔ I est radical. Pour un idéal homogène, les premiers associés sont homogènes et contenus dans l'idéal maximal irrélevant [D].
- **Derksen–Sidman [Cl]** : la régularité de l'idéal d'une réunion de b sous-espaces linéaires est ≤ b. Donc J est engendré en degré ≤ b, et

      réduit ⇔ dim I_d = dim J_d pour tout d ≤ b

  (PR #44). C'est un critère décidable par algèbre linéaire exacte.

## 8. Résultats computationnels et domaines de validité

Toutes les lignes ci-dessous sont **[Calc]**, sur les seuls corpus bornés du §1, sauf mention contraire.

### 8.1 k = 7

| Résultat | Domaine | Moteurs |
|---|---|---|
| D_fact = 12 − \|L\| + c | 241 paires (109 + 132) | PR #42 |
| d_app = 12 − \|L\| + c, et H₇ lisse | 1035 paires z7b (diamètre 12 à 112) | test exact du Lemme 5, PR #42 |
| Formule et lissité | Toute F₁ et toutes les dilatations de S₁–S₅ | [D] par épuisement, PR #42 |

La lissité de H₇ en **toute** paire non triviale reste une **[Conj]**. La classification des paires à 7 points est **[Ouvert]**.

### 8.2 Singularités (k = 8, 9, 10)

**Répartition** (PR #43, #44) :

- 90 paires singulières sur 702 ;
- nombre de branches : 1 dans 35 cas, 2 dans 49, 3 dans 5, 4 dans 1 ;
- types : 44 collisions pures, 35 dégénérescences (une branche, E_tangent > 0), 11 mixtes.

**Réduction** (critère de Derksen–Sidman, PR #44 ; Singular, ici) : les 44 collisions pures sont réduites, et les 46 points non réduits ont tous E_tangent > 0.

**Recoupement Singular** (moteur indépendant, ici). Sur 89 cas, plus un cas long traité à part :

- I = I_{≤2} ;
- rad I calculé par Singular = J calculé par nos moteurs ;
- premiers minimaux de Singular = nos branches ;
- dimension de Krull = max dim K_σ ;
- verdict de réduction identique.

**Composantes immergées** (Singular, ici, Mission 2A) :

- 25 cas sur les 46 non réduits ont **un** premier immergé ;
- dans les 25 cas, ce premier est **exactement l'idéal de T₃** (translations et dilatation) ;
- aucun premier immergé dans les 44 cas réduits, ce qui est attendu pour un idéal radical ;
- le nombre de premiers immergés est identique avec primdecGTZ et primdecSY (89 cas ; le cas long n'a été traité que par GTZ).

*Correction de la PR #44 :* son §3 affirmait « aucune composante immergée ». C'est faux pour les cas non réduits. Reste vrai : aucun point n'est non réduit **sans** défaut tangent.

**Nilpotence** (Mission 2B). Dans les 6 cas où dim J₁ > 1, l'application Sym²(J₁) → S₂/I₂ est de rang 0 : tous les produits mixtes sont dans I₂. Les invariants valent :

| Invariant | Valeur 2 | Valeur 3 |
|---|---|---|
| Exposant de chaque générateur de J₁ | 45 cas | 1 cas |
| Exposant maximal sur J₁ (y compris un élément générique) | 45 cas | 1 cas |
| Indice du nilradical (Singular) | 45 cas | 1 cas (k = 10, A = {0,1,2,3,5,7,8,9,11,14}) |

**I = I_{≤2}** (Mission 2C) :

- **égalité des idéaux** : 754 certificats rationnels explicites (29 730 termes), contrôlés par un vérificateur autonome qui contrôle aussi la complétude ; confirmé par Singular sur les 90 cas ;
- égalité des radicaux et des lieux de zéros : conséquences.

**Mécanisme** (Mission 3.3) :

- **Lemme N [D]** : si une classe fautive n'a que deux formes restantes après simplification (m_eff ≤ 2), la récurrence de Newton à deux variables place ses équations d'ordre ≥ 3 dans l'idéal de sa propre quadrique. La récurrence est vérifiée symboliquement.
- Ce lemme couvre 44 cas sur 90. Pour les 46 autres (m_eff de 3 à 6), **aucun mécanisme n'est identifié** : l'égalité y est certifiée mais purement expérimentale.

### 8.3 Transition k = 7 → k = 8 (Mission 3.2)

- Aucun invariant simple ne sépare lisses et singulières : chaque invariant testé laisse au moins 68 contre-exemples.
- Observation : multiplicité maximale ≤ 3 ⇒ lisse (1174 paires sur 1174), et singulier ⇒ multiplicité maximale ≥ 4 (90 sur 90). La multiplicité ≥ 4 ne suffit pas : 512 paires lisses la vérifient.
- Toutes les paires z7b à 7 points ont une multiplicité ≤ 3.
- C'est une explication candidate **[Conj]**, non démontrée.

### 8.4 Les 35 murs (Mission 3.1)

Les deux ensembles ont été reconstruits indépendamment et mis en bijection explicite, avec des témoins des deux côtés. Leur égalité est **une conséquence directe des définitions** :

- les formes de longueur de B sont celles de A au signe près ;
- les collisions sont déjà des murs.

Ce n'est donc pas une « convergence remarquable » ; elle avait été surinterprétée dans un échange informel.

## 9. Situation par rapport à la littérature

- **Homométrie et turnpike** : Rosenblatt–Seymour (1982), structure factorielle ; Lemke–Skiena–Smith (2003), bornes et algorithmes ; Connelly–Gortler–Theran (2024), reconstruction unidimensionnelle générique ou aléatoire. Nous n'y avons pas trouvé d'étude de la géométrie locale des fibres.
- **Shuffled / unlabeled sensing** : Tsakiris–Peng–Conca–Kneip–Shi–Choi (2020) utilisent déjà les sommes de puissances pour éliminer la permutation. Le **homomorphic sensing** (Tsakiris–Peng 2019 ; Peng–Tsakiris, arrangements de sous-espaces) étudie l'unicité de la reconstruction à partir d'images par un ensemble fini d'applications linéaires.
  - Notre cadre (§6) est le cas particulier où cet ensemble est un **groupe fini agissant linéairement**. Le homomorphic sensing général (applications linéaires quelconques, non inversibles, sans structure de groupe) **n'est pas couvert** par le Théorème R.
- **Arrangements de sous-espaces** : Derksen–Sidman (2002) ; Conca–Tsakiris (2024).
- **Fibres de quotients par des groupes de réflexions** : Buchweitz–Faber–Ingalls, arXiv:1709.04218 : (X ×_{X/G} X)_réd est la réunion des graphes, aux composantes immergées près.

**Ce que nous croyons, sans le revendiquer, ne pas avoir trouvé dans la littérature :**

- une étude de la structure **schématique locale** des fibres en des points **non génériques** (cône homogène, critère de réduction, composantes immergées supportées sur T₃) ;
- la formule d_app = 2k − 2 − |L| + c pour k = 7.

C'est précisément ce qu'il faut soumettre à un spécialiste (QUESTIONS_RELECTURE_EXTERIEURE.md).

## 10. Où attaquer

Les points faibles et les objections sont détaillés dans `CE_QUI_POURRAIT_ETRE_FAUX.md`. Les plus importants :

1. le Théorème 3′ (PR #30/#31/#33), dont dépend toute identification D_fact = d_app ;
2. les étapes 2 et 3 du Théorème R ;
3. l'usage de Derksen–Sidman, qui doit porter sur l'idéal de la réunion des **branches** ;
4. la preuve par épuisement sur F₁, qui repose sur la correction des moteurs ;
5. l'exhaustivité des corpus, dont l'énumération est commune à plusieurs moteurs.
