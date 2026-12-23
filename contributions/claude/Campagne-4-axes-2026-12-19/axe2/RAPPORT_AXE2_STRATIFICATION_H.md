# Axe 2 : audit indépendant de la stratification H

*Date : 19/12/2026. Le script existant (`exceptions_H_F1.py`, PR #27) n'est **pas modifié**. On en écrit une version indépendante, en **C**, sans aucun code partagé : `certif_H.c`.*

## 1. Définitions reprises formellement

**Factorisation universelle de F₁.** Dans Z[y^{±1}, z^{±1}] :

- F_U = T(y) = 1 − y² + y³ ;
- G_U = S(y, z) = 1 + y + y² + y³ + z + yz + y²z ;
- réflexion étiquetée de F_U : s ↦ (3, 0) − s.

**Groupes.** Une classe de couples (s, t), parmi les 3 × 7 = 21 couples, de même exposant dans Z². On **conserve les groupes de coefficient total nul**.

- Le programme en trouve **13 groupes** dans chaque produit : 7 de coefficient 1 (les 7 points) et 6 de coefficient 0 (les termes qui s'annulent).
- Ils interviennent dans la définition de (H2) exactement comme les autres. C'est conforme à la définition de E(F, G), qui impose les égalités dans **tous** les groupes.

**Hypothèses.**

- **(H1)** π_{(u,c)} : (i, j) ↦ iu + jc est injective sur supp F_U et sur supp G_U.
- **(H2)** La partition des 21 couples induite par les exposants spécialisés est **identique** à la partition universelle, pour F·G et pour F#·G.

**Domaine admissible de F₁.** Couples (u, c) ∈ Z² avec u ≠ 0 et pgcd(u, c) = 1 (on se ramène à ce cas par dilatation), tels que :

- A = {0, u, 3u, 6u, c, c+u, c+5u} et B = {0, 3u, 5u, 6u, c, c+4u, c+5u} ont chacun 7 points distincts ;
- B n'est équivalent à A ni par translation, ni par réflexion.

Le test de trivialité compare les écarts consécutifs triés : identité, ou miroir.

## 2. Deux méthodes indépendantes

| Méthode | Principe | Résultat |
|---|---|---|
| **A (symbolique, exhaustive)** | toutes les différences (a, b) de deux éléments distincts (supports, puis valeurs de groupes) ; chacune impose au + bc = 0, soit le rapport t = −a/b (b ≠ 0) | **12 rapports** : 0, ±1, ±2, 3, −3, −4, −5, 4, 5, 6 ; **aucun admissible** |
| **B (énumération directe)** | comparaison effective des partitions, pour 1 ≤ u ≤ 60, \|c\| ≤ 2000, pgcd = 1 | 146 447 couples, dont 146 434 admissibles ; 12 violations ; **0 violation admissible** ; les rapports rencontrés sont **exactement** les 12 de la méthode A |

**Pourquoi la méthode A est exhaustive.**

- Une violation de (H1) est une égalité entre deux éléments d'un support.
- Une violation de (H2) est soit une égalité entre deux valeurs de groupes distincts, soit une séparation de deux couples d'un même groupe.
- La séparation est impossible : dans un même groupe, les exposants sont égaux dans Z², donc après toute spécialisation linéaire.
- Toutes les égalités possibles sont donc parmi les différences énumérées.

**Concordance.**

- L'ancien script (Python, PR #27) et le nouveau (C) trouvent **la même liste** de 12 rapports et le même statut (10 collisions, 2 triviales).
- Le treizième point non admissible de la méthode B est le rapport trivial t = 1/2, qui **ne viole pas** (H). Cela confirme la curiosité déjà notée.

## 3. Conclusion

**Aucun point admissible de F₁ ne viole (H)** : [D] par la méthode A, [Calc] confirmé par la méthode B.

Le certificat est reproductible : `gcc -O2 -o certif_H certif_H.c && ./certif_H 60 2000`.
