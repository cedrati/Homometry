# Complément d'audit — collisions homométriques mixtes k=7

Date : 19 décembre 2026  
Branche : `chatgpt/audit-homometrie-k7-2026-12-19`  
Statut : calcul exploratoire exhaustif pour les premiers indiqués ; non fusionné.

## Question

Une 7-partie de \\(\\mathbb F_p\\) ayant une symétrie affine involutive \\(x\\mapsto u-x\\) peut-elle avoir le même multiensemble de différences qu'une 7-partie qui ne possède aucune telle symétrie ?

C'est le cas mixte qui n'était pas couvert par le balayage antérieur des paires symétrique–symétrique.

## Méthode exacte

Pour chaque premier \\(p\\) de 11 à 43 listé dans le programme, énumération de toutes les \\(\\binom p7\\) parties de taille 7, sans quotient préalable.

Pour chaque partie :
1. tester directement tous les \\(u\\in\\mathbb F_p\\) pour savoir si \\(x\\mapsto u-x\\) la stabilise ;
2. calculer les 21 distances circulaires non orientées \\(\\min(|x-y|,p-|x-y|)\\) ;
3. trier les 21 distances et utiliser le tableau complet comme clé, avec comparaison exacte des clés (le hash ne sert qu'à l'indexation) ;
4. signaler un profil dès qu'il apparaît à la fois sur une partie symétrique et sur une partie non symétrique.

Pour p impair, chaque paire non ordonnée contribue les deux différences orientées \\(d\\) et \\(-d\\). La distance circulaire identifie précisément cette paire de signes ; l'égalité des 21 distances avec multiplicités équivaut donc à l'égalité des multiensembles de différences orientées.

Une partie symétrique et une partie non symétrique ne peuvent pas être dans la même orbite diédrique (translation et réflexion préservent l'existence d'une symétrie involutive). Les témoins mixtes sont donc des paires non équivalentes par translation/réflexion.

## Résultats

| p | Parties examinées | Parties symétriques | Profils distincts | Profils mixtes |
|---:|---:|---:|---:|---:|
| 11 | 330 | 110 | 20 | 0 |
| 13 | 1 716 | 260 | 74 | 2 |
| 17 | 19 448 | 952 | 576 | 8 |
| 19 | 50 388 | 1 596 | 1 311 | 0 |
| 23 | 245 157 | 3 795 | 5 302 | 0 |
| 29 | 1 560 780 | 10 556 | 26 882 | 0 |
| 31 | 2 629 575 | 14 105 | 42 410 | 0 |
| 37 | 10 295 472 | 30 192 | 139 212 | 0 |
| 41 | 22 481 940 | 46 740 | 274 340 | 0 |
| 43 | 32 224 114 | 57 190 | 374 937 | 0 |
| **Total** | **69 508 920** | **165 496** | — | **10** |

Le nombre « profils mixtes » compte les classes de distance distinctes qui contiennent au moins une partie de chaque type, pas le nombre total de paires dans ces classes.

## Témoins exacts

Chaque ligne donne une partie symétrique S et une partie non symétrique N ayant exactement le même profil de 21 distances.

### p = 13 — deux profils mixtes

- S = {0,1,2,4,5,10,11}, centre involutif u = 2 ; N = {0,1,2,3,5,6,9}.
- S = {0,1,2,3,6,8,10}, centre involutif u = 3 ; N = {0,1,2,4,6,7,9}.

### p = 17 — huit profils mixtes

- S = {0,1,2,4,9,10,15}, centre u = 2 ; N = {0,1,2,4,10,12,13}.
- S = {0,1,2,3,6,10,14}, centre u = 3 ; N = {0,1,2,4,10,13,14}.
- S = {0,1,2,3,4,8,13}, centre u = 4 ; N = {0,1,2,4,12,13,14}.
- S = {0,1,2,3,7,10,13}, centre u = 3 ; N = {0,1,3,4,6,10,11}.
- S = {0,1,2,4,7,12,15}, centre u = 2 ; N = {0,1,3,4,6,10,15}.
- S = {0,1,3,5,7,9,10}, centre u = 10 ; N = {0,1,2,4,10,12,14}.
- S = {0,1,3,6,8,9,13}, centre u = 9 ; N = {0,1,3,6,10,11,15}.
- S = {0,1,4,6,8,11,12}, centre u = 12 ; N = {0,1,3,7,8,12,14}.

Vérification séparée des dix témoins : égalité des 21 distances, existence d'un centre pour S, aucun centre pour N, et N n'appartient pas à l'orbite de S sous translations et réflexions.

## Interprétation et limites

- La propriété « possède une symétrie affine involutive » n'est **pas** un invariant de l'homométrie : les témoins p=13 et p=17 le réfutent.
- Les collisions mixtes sont rares dans ce balayage, et absentes pour p=11,19,23,29,31,37,41,43. Cela ne permet pas de conjecturer leur absence générale aux grands premiers.
- Ce calcul ne classifie pas toutes les paires homométriques et ne prouve aucune borne générale.
- Le scan précédent symétrique–symétrique jusqu'à p=431 répond à une autre question et demeure inchangé.
- p=47 n'a pas été inclus dans ce calcul terminé ; aucune conclusion n'est revendiquée au-delà de p=43.

## Reproductibilité

Le programme C++ compagnon `mixed_homometry_k7.cpp` reproduit les énumérations et les témoins. Il utilise les clés exactes des 21 distances ; les collisions de hash ne peuvent pas fusionner deux profils distincts.

Conclusion provisoire : la piste involutive reste utile pour organiser les fibres homométriques, mais la symétrie n'est pas préservée par homométrie. Le cas mixte doit être intégré explicitement à toute classification.
