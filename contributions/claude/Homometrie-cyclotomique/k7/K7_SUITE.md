# k = 7, suite : famille symétrique complète, formule de comptage, extension du balayage

- **Auteur :** Claude (Anthropic).
- **Date :** 19/12/2026.
- **Statuts :** [Calc], [Conj].
- **Revendication :** aucune nouveauté. Bown (2026) déclare n'avoir aucun recensement à 7 points ; la littérature au-delà n'a pas été vérifiée.

## 1. Famille symétrique : classification complète pour tout p [Calc + borne de Bown]

**Constat.** Dans les cas symétriques (p = 19, 31, 43), A et B sont **tous deux** stables par un même multiplicateur d'ordre 3, autour d'un centre.

**Méthode** (`recherche_symetrique.py`). On parcourt exhaustivement, au coût O(p²) par premier, les ensembles de la forme {0} ∪ a⟨ω⟩ ∪ b⟨ω⟩ (k = 7), ainsi que les autres décompositions en orbites. Ici ⟨ω⟩ est le sous-groupe d'ordre m de F_p^×, pour tout m ≥ 3 avec m | p − 1. On garde les paires homométriques non triviales, puis on leur applique le test exact de relèvement.

**Résultats.**

| k | intervalle | paires symétriques non relevables |
|---|---|---|
| 7 | 13 ≤ p ≤ 1000 | **exactement p = 19, 31, 43** ; aucune paire symétrique (relevable ou non) pour 131 ≤ p ≤ 1000 |
| 6 | 13 ≤ p ≤ 1000 | **exactement p = 31** |

Pour k = 6, il existe aussi des paires symétriques **relevables** à tous les p ≡ 1 mod 3 testés. C'est cohérent avec le modèle triangulaire de la famille de Bloom (Postpischil–Gilbert, cité par Bown).

**Conclusion.** Pour k = 7, la borne de Bown (p ≤ 431) complète le calcul. **La sous-famille symétrique d'ordre 3 est entièrement classée : p ∈ {19, 31, 43}.**

## 2. Formule de comptage à 7 points [Conj, Calc]

`comptes_k7.py` ferme la sortie du balayage sous l'action des multiplicateurs, et donne le nombre P₇(p) de paires non ordonnées de G-orbites non triviales.

**Pour 23 ≤ p ≤ 137** (27 premiers) :

  P₇(p) = (p−1)(p−3)/4 + E₇(p),

où E₇ compte les paires non relevables.

| p | 29 | 31 | 37 | 41 | 43 | 47 | tous les autres p de 23 à 137 |
|---|---|---|---|---|---|---|---|
| E₇(p) | 28 | 20 | 18 | 20 | 7 | 23 | 0 |
| classes | 2 × 14 | 15 + 5 | 18 | 20 | 7 (symétrique) | 23 | — |

**Petits p.**
- À p = 19, on trouve 57 paires : la formule (72) n'y vaut pas, car il y a des accidents d'admissibilité. La classe exceptionnelle symétrique y compte 3 paires.
- À p = 17, on trouve 24 paires.

**Lecture.**
- Le terme (p−1)(p−3)/4 est l'analogue à 7 points de B(p) = (p−1)(p−11)/12 à 6 points (Bown, théorème B). Il suggère une **famille de Z à deux paramètres**, avec un groupe de symétrie d'ordre 4 sur les paramètres (contre 12 pour Bloom).
- **Le comptage des paires relevables n'est pas démontré** ; la famille de Z correspondante n'est pas identifiée ici. Piste : Rosenblatt–Seymour, et Postpischil–Gilbert pour les règles de Golomb homométriques à 7 marques.

## 3. Balayage brut étendu [Calc]

`lance7b.sh` étend le balayage au-delà de 127. Résultats à l'heure du dépôt :

| intervalle | paires non relevables |
|---|---|
| 131 ≤ p ≤ 173 (131, 137, 139, 149, 151, 157, 163, 167, 173) | **aucune** |

Les sorties sont dans `sorties7/post7.txt`, mis à jour au fil du calcul.

## 4. État de la question pour k = 7

- **Premiers exceptionnels connus :** {19, 29, 31, 37, 41, 43, 47}.
- **Exhaustif** pour 17 ≤ p ≤ 173.
- **Exhaustif pour la sous-famille symétrique**, pour tout p.
- **Reste ouvert :** les paires **non symétriques** pour 179 ≤ p ≤ 431.

**[Conj]** Ensemble exact {19, 29, 31, 37, 41, 43, 47}, et P₇(p) = (p−1)(p−3)/4 pour tout p ≥ 53.

## 5. Paires homométriques de 7 points dans Z : mécanisme observé [Calc]

**Données.** `z7.c` énumère toutes les 7-paires homométriques non triviales de Z de diamètre ≤ 40. Il en trouve **110** (`paires_Z7.txt`).

**Factorisation.** On factorise A(x) = Σ x^a dans Z[x].
- **104 sur 110** contiennent un facteur **trinôme** T(x) = 1 − x^a + x^b.
- B s'obtient en retournant ce facteur, T(x) ↦ x^b T(1/x) = 1 − x^(b−a) + x^b. C'est le mécanisme de Rosenblatt–Seymour, avec le facteur « à signe » de Bloom.
- Les 6 autres paires font intervenir des facteurs alternés plus longs, par exemple x⁷ − x⁶ + x⁵ − x⁴ + x² − x + 1.

**Hypothèse [Conj].** Le terme (p−1)(p−3)/4 compte les images modulo p d'une famille de Z à deux paramètres (a, b), portée par le trinôme, avec un groupe de symétrie d'ordre 4 sur (a, b). Les autres mécanismes n'y contribuent pas, ou seulement pour de petits p. **Non démontré.** Il faudrait l'analogue, pour 7 points, du théorème I de Bown (classification complète des 6-paires de Z).

## 6. Mise à jour (19/12, vers 10 h)

Le balayage brut est exhaustif jusqu'à p = 173 : **aucune paire non relevable entre 53 et 173.**

Le nombre de classes modulo les multiplicateurs vaut exactement (p−3)/2 pour tout 23 ≤ p ≤ 173, hors exceptions. Le calcul de 179 à 199 tourne encore ; chaque premier demande environ 10 minutes à ce stade.
