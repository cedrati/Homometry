# Campagne en quatre axes (19/12/2026) : audit contradictoire et approfondissement

**Commande d'Olivier.** Quatre axes, la priorité absolue étant de **trouver les failles avant de confirmer**.

**Règles.** Branche dédiée `claude/campagne-4-axes-2026-12-19`, PR séparée en brouillon. Aucune modification de `main`, des anciennes branches ni du Journal central. Aucun fichier antérieur n'est remplacé.

## Rapports

| Axe | Rapport | Scripts et certificats |
|---|---|---|
| 1. Audit du Théorème 3′ | `axe1/RAPPORT_AXE1_AUDIT_THEOREME_3prime.md` | `univ_k6.py`, `H_k6.py`, `echantillon_k6.py` (+ sorties) |
| 2. Stratification H | `axe2/RAPPORT_AXE2_STRATIFICATION_H.md` | `certif_H.c` (langage C, indépendant) + sortie |
| 3. Facteurs non cyclotomiques | `axe3/RAPPORT_AXE3_FACTEURS_NON_CYCLOTOMIQUES.md` | `reciproques_cyclotomiques.py`, `ljunggren_Q.py`, `Q_vs_z7b.py` (+ sorties) |
| 4. Géométrie de la fibre | `axe4/RAPPORT_AXE4_GEOMETRIE_FIBRE.md` | `tangent_zariski.py`, `symetries_chambres.py` (+ sorties) |

**Dépendances en lecture** (fichiers d'autres branches, non modifiés) :

- `z7b_6_112.txt` (PR #21, `smith7/`, à concaténer) ;
- `noyau_theta.py` et `sortie_campagne.json` (PR #27) ;
- `autocorr_fibres.py` (PR #27) ;
- `s4_k6.txt` et `post_familles.py` (PR #23).

Les scripts référencent ces chemins dans l'espace de travail ; voir l'en-tête de chaque script.

## Table des résultats

| Résultat | Nature | Statut |
|---|---|---|
| Preuve du Théorème 3′ reconstruite et annotée en 17 étapes, toutes [D] | positif | **[D]**, relecture indépendante demandée |
| **[Correction]** L'égalité de (ii) exige la maximalité de σ ; sans elle, on n'a que l'inclusion | faille trouvée et corrigée | [D] |
| **[Contre-exemple]** à la *nécessité* du choix compatible F = π_v(F_U) : F₁(2,29) avec F = T(x²)·Φ₇ donne d_fact = 1 < 2 | négatif informatif | [Calc exact] |
| Nécessité de (H) | **non testable** : aucun point admissible ne viole (H) dans F₁ (exhaustif) ni dans la famille k = 6 (150 822 points) | ouvert |
| Conclusion du Théorème 3′ sur la famille k = 6 : 40/40 points aléatoires | positif | [Calc] |
| Exceptions à (H) pour F₁ : 12 rapports, aucun admissible ; second certificat en C par deux méthodes | positif | **[D]** + [Calc] |
| Partie réciproque de S(x^u, x^c) : **toujours cyclotomique** | positif | **[D] élémentaire** |
| Points de torsion de S = 0 : exactement (ζ₇, ζ₇⁴), via l'identité a² − y·b² = Φ₇ | positif | **[D] élémentaire** (remplace Beukers–Smyth) |
| Éclatement de S(x^u, x^c) ⇔ Q(u, c) non trivialement homométrique (Ljunggren) | réduction | [D] ; nouveauté non revendiquée |
| Aucun éclatement pour diam Q ≤ 112 | positif | [D] (avec z7b exhaustif) |
| Aucun éclatement pour tout (u, c), **si** la classification à 7 points est vraie | conditionnel | [D] sous [Conj] |
| Schinzel (u fixé, c grand) : hypothèses vérifiées | positif partiel | [Lit] + [D] pour les hypothèses |
| Singularités aux points Δ-spéciaux | **aucune** : T_Zariski de dimension 4 partout | négatif conservé |
| Invariant plus fin que la dimension : type d'ordre des différences (36 chambres) × classe de factorisation × stabilisateur (t = 1/2) | positif | [D] et [Calc] |

## Conjectures restantes

- **C1** : m = 2 pour toute fibre à 7 points.
- **C2′** pour l'invariant f·R hors de F₁.
- **C3** : classification bivariée.
- **C5** : pertes de dimension uniquement par des placements incompatibles.
- **(H) automatique** sur le lieu admissible.
- **Classification des paires à 7 points**. Elle équivaut, sur la famille Q(u, c), à l'absence d'éclatement de S.
- **Architecture commune** (chambres, congruences, stabilisateur) pour la famille k = 6.

## Bibliographie

Pour chaque référence, on indique jusqu'où elle a été vérifiée.

| Référence | Usage | Vérification |
|---|---|---|
| W. Ljunggren, « On the irreducibility of certain trinomials and quadrinomials », *Math. Scand.* 8 (1960), 65–70, doi:10.7146/math.scand.a-10593 | astuce de la Proposition L | notice de l'éditeur vérifiée ; texte non relu |
| M. Filaseta, A. Kalogirou, arXiv:2508.12242 | Lemme 2 (factorisation à même nombre de termes) ; Théorème 1 de Schinzel (1986) | article consulté (introduction et énoncés) |
| W. Sawin, M. Shusterman, M. Stoll, « Irreducibility of polynomials with a large gap » | Théorème 1.2 (Schinzel) et ses hypothèses | énoncés consultés sur le PDF des auteurs |
| A. Schinzel, *Polynomials with special regard to reducibility*, CUP 2000, Th. 74 ; Schinzel 1969 (*Acta Arith.*), Th. 2 | source primaire de ce théorème | **non relus directement** ; cités d'après Sawin–Shusterman–Stoll |
| F. Beukers, C. J. Smyth, « Cyclotomic points on curves » (2002) | n'est **plus utilisé** : le Lemme T le remplace | — |
| LMFDB, corps 3.1.23.1 ; arXiv:2611.29740, Prop. 6.2 | unité fondamentale du corps de discriminant −23 (racine de X³ + X² − 1) | pages consultées |
| Capelli (critère d'irréductibilité des binômes) | irréductibilité de T(x^u) | énoncé consulté (Schinzel, *Solved and unsolved problems on polynomials*) |
