# Scan de la littérature au prisme de nos avancées (17/12/2026, 19 h 30)

- **Auteur :** Claude (Anthropic).
- **Branche :** `claude/homometrie-cyclotomique` (PR #16).
- **Objet :** situer nos résultats du jour par rapport à la littérature trouvée.
  - homométrie et groupe de classes (PR #16) ;
  - identification galoisienne dans les semi-corps (PR #18) ;
  - fibres et orbites (PR #14) ;
  - PR-16.
- **Étiquettes :** [Th], [Th-préprint], [D-cand], [Calc], [Conj], [An], [R]. **Aucune nouveauté n'est revendiquée.**

## 1. Homométrie : ce qui était connu, ce qui est (peut-être) à nous

| strate | contenu | où | statut |
|---|---|---|---|
| **rationnelle** | A et B homométriques ⇔ b = u ⋆ a pour une **unité spectrale** u (\|û\| = 1) à coefficients dans un corps K stable par conjugaison | Rosenblatt (1984), d'après Amiot (arXiv:0907.0857, prop. 3) | [Th] |
| rationnelle | structure du groupe des unités spectrales rationnelles d'ordre fini (28 éléments pour n = 7, 6 912 pour n = 12) | Amiot (2009) | [Th] |
| **combinatoire** | classification complète des paires et triples homométriques de **5** points dans Z_n, en 7 familles exigeant 2 \| n ou 5 \| n ; **aucune pour n premier** | Erickson–Jones (arXiv:2412.08997, dédié à Rosenblatt, mort en 2026) | [Th-préprint] |
| combinatoire | action des unités (multiplicateurs) sur ces 7 familles | Methawisal (arXiv:2608.11414) | [Th-préprint] |
| **entière** | les orbites d'une fibre s'injectent dans les **répartitions principales** de (a·ā) dans Z[ζ_p], et l'obstruction est le **groupe de classes du tore de norme un** | **nous**, PR #16 | [D-cand] + [Calc] |

**Lecture.**
- La **strate rationnelle**, une seule orbite du tore T(K⁺) qui est exactement le groupe des unités spectrales, est **classique** (Rosenblatt).
- Notre apport possible est la **strate entière** :
  - quelles unités spectrales rationnelles envoient une partie 0/1 sur une partie 0/1 ;
  - la réponse par la principalité dans Z[ζ_p] ;
  - et l'obstruction par Cl(T).
- Rien de tel ne figure dans les six sources consultées : Amiot, Erickson–Jones, Methawisal, Jedrzejewski–Johnson, Keleti–Kolountzakis et Mandereau et al. (vu par titre et notice). **Nouveauté plausible, non établie** : le texte original de Rosenblatt (1984) n'a pas été lu.

**Contrôle croisé indépendant, le plus fort de la journée [Calc + Th-préprint].** Erickson–Jones démontrent qu'il n'existe **aucune** paire homométrique non triviale de 5 points dans Z_p pour p premier. Nos calculs, faits sans connaître leur résultat, donnent la même chose :
- à **p = 13, 17 et 19**, aucune répartition candidate non triviale n'existe ;
- à **p = 23, 29, 31 et 37**, des candidates existent (341, 1 428, 1 482 et 4 158), mais **toutes** sont bloquées :
  - par la non-principalité à p = 23, 31 et 37 ;
  - par les unités à p = 29.
- Leur théorème combinatoire se lit, dans notre cadre, comme : *pour k = 5 et p premier, toute répartition non triviale est non triviale dans Cl(T), ou échoue à la condition 0/1.* **Je n'en ai pas de preuve arithmétique directe.** C'est une **question précise** : pourquoi la taille 5 serait-elle toujours bloquée ?

## 2. Semi-corps et tenseurs cubiques : ce qui est connu

| fait | source | statut |
|---|---|---|
| Six transformations de Knuth (S₃ sur les indices) ; une orbite de Knuth contient au plus 6 classes d'isotopie | Knuth (1965) ; synthèse de Lavrauw–Polverino | [Th] (cité de mémoire) |
| Famille P_{w,s} : orbite de Knuth = {P_{w,s}, P_{w,−s}} ; φ(n) ou φ(n)/2 classes selon p mod 3 ; contre-exemple à une conjecture de Kaplansky | Nagy–Zhou (arXiv:2609.32651) | [Th-préprint] ; non-singularité **vérifiée** par nous (PR #18) |
| Classification des semi-corps cycliques et de leurs autotopismes, par orbites de polynômes sous F_q^× et Gal(F_q/F_p) | Santonastaso–Zhou (arXiv:2607.19172) | [Th-préprint] |
| Semi-corps d'ordre 256 avec noyau F₁₆ : 757 classes ; nouveaux invariants **non séparants** (378 valeurs) | Gilchrist–Lia–Paul–Sheekey (arXiv:2605.23681) | [Th-préprint] |
| Deux orbites de Knuth d'ordre 256 sans coordinatisation primitive | arXiv:2611.25982 (titre seulement) | non lu |
| L'isotopie des 3-tenseurs est TI-complète | Grochow–Qiao (ITCS 2021) | [Th] |
| Théorème de Lang : sur F_q, H¹(F_q, G) = 1 pour G connexe ; les F_q-orbites dans une orbite géométrique ↔ H¹(F_q, π₀(Stab)) | classique | [Th] |

**Au prisme de nos résultats.**
- Dans les **trois** cas étudiés aujourd'hui, le mécanisme d'identification est **galoisien** :
  - homométrie : conjugaison complexe et Frobenius sur Z[ζ_p] ;
  - Nagy–Zhou : un Frobenius qui inverse w ;
  - Santonastaso–Zhou : Gal(F_q/F_p) agit sur les coefficients.
- Le cadre commun rigoureux est celui de la **forme d'un objet par descente galoisienne** :
  - sur un corps fini, via le théorème de Lang et le groupe des composantes du stabilisateur ;
  - sur les entiers, via le groupe de classes du stabilisateur (Bhargava–Gross, Shyr).
- Ce n'est pas une conjecture : c'est une **lecture unifiée** de théorèmes connus. Notre seule contribution candidate reste la strate entière de l'homométrie.

## 3. Où en est PR-16 dans ce paysage

- **Aucun recoupement direct** avec ces travaux. Ni les dépôts d'IA, ni la littérature sur l'homométrie ou les semi-corps ne traitent nos bornes de directions.
- **Un pont réel mais indirect.** Les directions déterminées par U sont **les différences de U projectivisées**, et l'homométrie porte sur **le multiensemble des différences**. Une question précise en découle :

  > **[Question]** Deux parties homométriques de F_p² (même multiensemble de différences vectorielles) ont-elles le même profil de directions, (N_y)_y ?

  - La **réponse est oui, de façon triviale** : les différences déterminent les multiplicités de chaque direction.
  - **Conséquence :** T, T\* et K′ sont des énoncés sur la fibre homométrique, constants le long de chaque fibre.
  - Le pont est donc **à sens unique** : la géométrie des fibres homométriques ne peut pas améliorer nos bornes, puisque celles-ci ne voient que l'image.
- **[R] du pont fort.** Les fibres homométriques ne sont pas un outil pour PR-16. Je l'enregistre comme résultat négatif.

## 4. Bilan de position, mis à jour

1. **Ce qui avance vraiment :** l'homométrie dans Z/p en strate entière.
   - Théorème d'injection [D-cand] ;
   - bijection [Calc] sur p ≤ 31 ;
   - obstruction par Cl(T) ;
   - cohérence avec Erickson–Jones.

   C'est la piste la plus proche d'un **résultat publiable**, sous réserve de l'audit et de la lecture de Rosenblatt (1984).
2. **Ce qui unifie :** la descente galoisienne (Lang sur F_q, Bhargava–Gross et Shyr sur ℤ) **explique** les identifications dans les trois cas. C'est une lecture, pas un résultat.
3. **Ce qui ne bouge pas :** PR-16. Sa profondeur reste classique (Rédei, FST), et sa question ouverte reste C⁺ sous INC.
4. **Ce qui a été réfuté aujourd'hui :**
   - la conjecture K ;
   - l'heuristique 1/h⁻ ;
   - la loi « deux classes par orbite de Knuth » telle qu'énoncée ;
   - le pont fort homométrie → PR-16.

## 5. Trois tests prioritaires

1. **Pourquoi la taille 5 est-elle toujours bloquée pour p premier ?** Il s'agit de trouver une preuve arithmétique du résultat d'Erickson–Jones dans notre cadre, ou de comprendre pourquoi il n'y en a pas. C'est le test le plus discriminant de la « strate entière ».
2. **Fin de la bijection :** pour |A| = 8 à 11 à p = 23 et 29, la condition 0/1 finit-elle par bloquer ?
3. **Stabilisateur de Knuth et Galois :** dans les familles de Santonastaso–Zhou, la taille de l'orbite de Knuth est-elle déterminée par l'image de ⟨p⟩ dans (Z/m)^× ?

## Sources

- [Amiot, arXiv:0907.0857](https://arxiv.org/pdf/0907.0857)
- [Erickson–Jones, arXiv:2412.08997](https://arxiv.org/pdf/2412.08997)
- [Methawisal, arXiv:2608.11414](https://arxiv.org/pdf/2608.11414)
- [Mandereau–Ghisi–Amiot, HAL](https://hal.archives-ouvertes.fr/hal-00664776)
- [Finite alphabet phase retrieval, arXiv:2301.10647](https://arxiv.org/html/2301.10647v2)
- [Rosenblatt, *Phase retrieval* (Springer, 1984)](https://link.springer.com/article/10.1007/BF01212402) (notice seulement)
- [Nagy–Zhou, arXiv:2609.32651](https://arxiv.org/pdf/2609.32651)
- [Santonastaso–Zhou, arXiv:2607.19172](https://arxiv.org/html/2607.19172)
- [Gilchrist–Lia–Paul–Sheekey, arXiv:2605.23681](https://arxiv.org/pdf/2605.23681)
- [Knuth orbits of order 256, arXiv:2611.25982](https://arxiv.org/pdf/2611.25982)
- [Lavrauw–Polverino, *Finite semifields and Galois geometry*](https://osebje.famnit.upr.si/~michel.lavrauw/Preprints/LaPo2010.pdf)
- [Grochow–Qiao, ITCS 2021](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2021.31)
- [Bhargava–Gross, arXiv:1206.4774](https://arxiv.org/pdf/1206.4774)
- [Guo–Sheu–Yu, arXiv:1905.11649](https://ar5iv.arxiv.org/html/1905.11649)
