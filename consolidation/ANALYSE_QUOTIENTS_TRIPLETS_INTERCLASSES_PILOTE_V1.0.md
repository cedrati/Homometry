# Géométrie des quotients associés aux triplets minimaux — pilote V1.0

Date : 21 décembre 2026  
Corpus source : `cas_90.json`, HEAD de PR #57 `e5ef6739015da45f1d56fe78548dd4e718c3b560235884c105a43409b76ccb79`.  
Résultats de sélection : artifact CI `interclass-triplet-necessity.json`, run #216.  
Statut : **calcul exact rationnel sur 10 exemples positifs ciblés**, pas encore le recensement des 1 396 positifs.

## 1. Objet mathématique

Pour une cible homogène (f) de degré (d), et un triplet positif (T={a,b,c}), on pose :

[
W_T=sum_{j
otin T} U_j,
qquad
Q_T=V_d/W_T,
qquad
overline U_i=(U_i+W_T)/W_T,
qquad
overline f=f+W_T.
]

Ici (U_j) est l'espace des multiples homogènes de degré (d) des quadriques de la classe (j). **La classe cible reste dans (W_T)** : seules les trois classes sources retirées sont exclues. Cette convention est indispensable pour reproduire exactement le test de suppression du script CI.

La positivité et la minimalité du triplet donnent :
- (overline f
e0), puisque (f
otin W_T) ;
- (overline finoverline U_a,overline U_b,overline U_c), puisque chaque suppression individuelle conserve l'appartenance ;
- donc (overline finoverline U_acapoverline U_bcapoverline U_c).

La dimension de l'intersection triple est ainsi un invariant naturel à mesurer. Elle ne suffit pas à elle seule à caractériser le triplet : il faut également les dimensions des trois sous-espaces et de leurs sommes.

## 2. Méthode de calcul

Les polynômes sont lus depuis le corpus archivé. Les multiples monomiaux des quadriques sont construits dans la base des monômes de degré (d). Les calculs de rang et de sous-espaces sont effectués sur (mathbb Q) avec arithmétique rationnelle exacte à numérateurs/dénominateurs entiers (BigInt), sans flottants.

Après réduction modulo la forme échelonnée de (W_T), les trois sous-espaces images sont représentés dans un espace de coordonnées de dimension (dim Q_T). Les intersections sont calculées via les orthogonaux : ((Ucap V)^perp=U^perp+V^perp), puis étendues à l'intersection triple.

Le calcul a été exécuté sur dix triplets déjà positifs dans l'artifact CI, tous de degré 3. La sélection couvre les deux configurations k9 homothétiques, la configuration k10 dominante et une autre configuration k10. Le protocole est consigné dans `analyse_quotients_triplets_pilote.py`, qui utilise uniquement `fractions.Fraction` et vérifie les profils attendus ainsi que l'appartenance non nulle de la cible à la somme et à chacune des trois images. Le script est ajouté au dépôt mais n'est pas encore intégré au workflow CI ; son exécution indépendante sur le corpus reste à effectuer.

## 3. Résultats

Les dimensions sont données dans l'ordre des trois classes du triplet.

| Configuration | Cible | Triplet | (dim Q_T) | ((dim ar U_a,dim ar U_b,dim ar U_c)) | Dimensions des intersections deux à deux | Intersection triple |
|---|---:|---|---:|---|---|---:|
| k9 A | 1 | (2,3,8) | 6 | (4,4,4) | (2,2,2) | **2** |
| k9 A | 2 | (1,4,7) | 5 | (3,3,3) | (1,1,1) | **1** |
| k9 B | 2 | (4,6,16) | 6 | (4,4,4) | (2,2,2) | **2** |
| k9 B | 4 | (2,8,14) | 5 | (3,3,3) | (1,1,1) | **1** |
| k10 dominant | 1 | (2,3,5) | 11 | (5,7,7) | (3,3,5) | **3** |
| k10 dominant | 2 | (1,3,5) | 11 | (5,7,7) | (3,3,5) | **3** |
| k10 dominant | 3 | (1,2,4) | 11 | (7,7,7) | (5,5,5) | **5** |
| k10 dominant | 5 | (1,2,3) | 11 | (7,7,7) | (5,5,5) | **5** |
| k10 dominant | 9 | (1,2,3) | 11 | (7,7,7) | (5,5,5) | **5** |
| autre k10 | 1 | (2,6,10) | 3 | (3,3,3) | (3,3,3) | **3** |

Dans les dix exemples, le contrôle exact confirme que (overline f) appartient à chacun des trois sous-espaces et est non nul dans le quotient.

## 4. Motifs qui émergent

### 4.1 Les deux configurations k9 homothétiques

Les deux exemples k9 reproduisent exactement les mêmes profils dimensionnels :
- type A : quotient de dimension 6, trois sous-espaces de dimension 4, intersection triple de dimension 2 ;
- type B : quotient de dimension 5, trois sous-espaces de dimension 3, intersection triple de dimension 1.

C'est cohérent avec le changement d'échelle exact déjà constaté entre les deux configurations k9. Ce pilote confirme la même invariance sur ces exemples, mais ne constitue pas un résultat exhaustif sur toutes leurs cibles.

### 4.2 La configuration k10 dominante n'a pas un profil unique

Deux profils sont visibles :
- profil de type I : (dim Q_T=11), dimensions (5,7,7), intersections deux à deux (3,3,5), intersection triple 3 ;
- profil de type II : (dim Q_T=11), dimensions (7,7,7), intersections deux à deux (5,5,5), intersection triple 5.

Dans le profil I, une intersection par paire est strictement plus grande que l'intersection triple. Dans le profil II, les trois intersections deux à deux ont la dimension de l'intersection triple ; elles coïncident donc toutes avec celle-ci.

Il serait prématuré d'identifier ces profils à deux mécanismes universels : la sélection ne porte que sur cinq cibles de degré 3.

### 4.3 Une dégénérescence plus forte dans l'autre k10

Pour le triplet (2,6,10), les trois images ont chacune dimension 3 dans un quotient de dimension 3. Elles sont donc toutes égales à (Q_T). Leur intersection triple est tout le quotient.

Ce cas est géométriquement différent des profils précédents : il ne s'agit pas de trois sous-espaces propres qui se recoupent, mais de trois images qui engendrent chacune déjà tout le quotient.

## 5. Contrôles et limites

- Les dix triplets ont été pris parmi les positifs de l'artifact CI ; le présent pilote ne recalcule pas l'intégralité des 28 747 tests de nécessité.
- Les rangs sont calculés exactement sur (mathbb Q), pas modulo un premier et pas en virgule flottante.
- Les dix cas sont tous de degré 3. Les degrés 4, 5 et 6 restent à profiler.
- Le pilote n'établit aucune distribution sur les 1 396 triplets positifs.
- Les profils dimensionnels ne sont pas encore des classes d'équivalence : il faudra comparer les positions relatives des sous-espaces, pas seulement leurs dimensions.
- Les résultats ne prouvent aucun théorème général sur les configurations homométriques.

## 6. Étape suivante

1. Étendre le calcul à tous les 1 396 triplets positifs, en réutilisant les bases quotient par cible et degré pour éviter de refaire les réductions de (W_T).
2. Produire la distribution de (dim Q_T), des trois dimensions (dimar U_i), des trois intersections deux à deux et de l'intersection triple.
3. Distinguer les profils où les trois intersections deux à deux coïncident de ceux où l'une est strictement plus grande.
4. Comparer les profils entre degrés pour un même triplet (cas, cible, classes sources).
5. Rechercher ensuite des invariants plus fins : positions relatives, rangs des applications d'incidence induites et classes d'isomorphisme des configurations de sous-espaces.

**Conclusion provisoire :** les triplets minimaux donnent bien lieu à un vecteur cible non nul commun aux trois images de classes dans le quotient. Les premiers exemples révèlent au moins trois géométries dimensionnelles distinctes. La priorité est maintenant le recensement complet, pas la formulation prématurée d'une conjecture universelle.
