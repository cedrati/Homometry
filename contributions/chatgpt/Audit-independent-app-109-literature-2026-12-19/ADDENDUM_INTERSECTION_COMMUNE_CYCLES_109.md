# Géométrie collective des appariements — intersection commune des espaces de cycles

Date : 19 décembre 2026  
Complément à `ADDENDUM_ESPACES_CYCLES_MATROIDES.md`.  
Calcul indépendant sur les 109 fibres k=7, diamètres 26–45. Aucun fichier antérieur n'est remplacé.

## 1. Définition

Pour chaque appariement admissible sigma entre les 21 arêtes de K_7(A) et celles de K_7(B), soit
[
W_\sigma=\ker(M_\sigma^T)\subseteq\mathbb Q^{21}.
]
C'est l'espace des relations de cycles qui sont simultanément des cycles après transport par sigma.

On définit l'espace commun à tous les appariements :
[
W_{\mathrm{commun}}(A,B)=\bigcap_{\sigma\text{ admissible}}W_\sigma.
]
Par la loi de De Morgan pour les orthogonaux,
[
W_{\mathrm{commun}}^\perp
=\sum_\sigma \operatorname{Im}(M_\sigma^T).
]
Ainsi, en empilant toutes les matrices M_sigma^T,
[
\dim W_{\mathrm{commun}}
=21-\operatorname{rank}\begin{pmatrix}
M_{\sigma_1}^T\\ \vdots\\ M_{\sigma_t}^T
\end{pmatrix}.
]
C'est un calcul exact sur Q.

## 2. Résultats [Calc exact]

Les 109 fibres ont été reconstruites par réénumération C++ des configurations normalisées puis comparées par leurs signatures complètes de 21 distances. Pour chaque fibre, tous les appariements compatibles ont été énumérés. Les rangs de la matrice empilée et des matrices M_sigma ont été calculés sur Q avec DomainMatrix.

- Fibres : 109.
- Appariements cumulés : 15 072.
- Maximum dans une fibre : 3 456.
- Profil d_app : 7 fibres de dimension 1, 102 de dimension 2.

### Distribution de la dimension commune

| dim W_commun | Nombre de fibres |
|---:|---:|
| 1 | 2 |
| 2 | 4 |
| 3 | 8 |
| 4 | 6 |
| 5 | 3 |
| 6 | 86 |
| **Total** | **109** |

### Tableau conjoint

| d_app | dim W_commun | Nombre |
|---:|---:|---:|
| 1 | 1 | 1 |
| 1 | 2 | 2 |
| 1 | 3 | 2 |
| 1 | 4 | 2 |
| 2 | 1 | 1 |
| 2 | 2 | 2 |
| 2 | 3 | 6 |
| 2 | 4 | 4 |
| 2 | 5 | 3 |
| 2 | 6 | 86 |

La dimension commune n'est donc pas déterminée par d_app : plusieurs fibres de même d_app ont des dimensions communes différentes. Elle fournit une information supplémentaire.

### Les sept fibres où d_app=1

| Indice | dim W_commun | Nombre d'appariements |
|---:|---:|---:|
| 49 | 3 | 128 |
| 51 | 2 | 384 |
| 58 | 4 | 64 |
| 86 | 4 | 96 |
| 95 | 1 | 1 728 |
| 97 | 3 | 128 |
| 99 | 2 | 384 |

Un cas notable est l'indice 95 : sa dimension commune vaut 1, alors que les six autres fibres de dimension d_app=1 ont une dimension commune comprise entre 2 et 4. Ce cas mérite une étude ciblée.

## 3. Contrôle bibliographique

Connelly–Gortler–Theran (Combinatorica 2024) utilisent déjà l'espace de cycles d'un graphe, les relations linéaires entre longueurs et la reconstruction du matroïde graphique à partir de cet espace. Il s'agit d'une antériorité directe pour le cadre « cycle space + reconstruction non étiquetée ».

Référence : https://doi.org/10.1007/s00493-024-00119-x

La dimension de l'intersection de sous-espaces est un outil standard d'algèbre linéaire et de théorie des matroïdes. Le candidat plus précis ici est l'invariant de l'intersection de tous les espaces de cycles transportés par les appariements de distances d'une même fibre homométrique. La recherche effectuée n'établit pas sa nouveauté : priorité bibliographique encore à vérifier, notamment du côté des matroid representations, matroid perspectives, et reconstruction de graphes par cycle spaces.

## 4. Interprétation prudente

Le résultat montre que les contraintes communes à tous les appariements peuvent être beaucoup plus fortes que celles d'un appariement isolé : pour chaque fibre, le maximum de dim W_sigma vaut 10 ou 11 (car d_app=max_sigma(dim W_sigma-9)); certains appariements individuels peuvent toutefois avoir dim W_sigma=9. L'intersection commune de tous les W_sigma a, elle, une dimension comprise entre 1 et 6.

Il faut distinguer :
- `W_commun = intersection_sigma W_sigma` : relations de cycles robustes sous tous les appariements ;
- `W_somme = sum_sigma W_sigma` : espace engendré par les relations disponibles dans au moins un appariement ;
- `W_sigma` individuels : relations propres à un appariement donné.

Le présent calcul ne calcule pas encore W_somme et ne démontre aucun lien avec D_fact.

## 5. Prochaine expérience

1. Calculer `W_somme` et sa dimension exacte.
2. Étudier les fibres où `dim W_commun` est exceptionnellement faible, surtout l'indice 95.
3. Décomposer `W_commun` en vecteurs de circuits minimaux et comparer leurs supports.
4. Comparer les vecteurs de cycles communs aux directions induites par Theta, sans supposer que ces objets vivent naturellement dans le même espace : construire d'abord une application explicite.

## 6. Statut

- Identité `W_commun = ker(stacked(M_sigma^T))` : **[D]**.
- Profil de `dim W_commun` sur les 109 fibres : **[Calc exact]**.
- Corrélation entre `dim W_commun` et d_app : **[Calc exact, corpus fini]**.
- Nouveauté de l'invariant pour les fibres homométriques : **[À vérifier]**.
- Relation à D_fact : **[À construire]**.
- Généralisation à toutes les fibres k=7 ou k quelconque : **[Ouverte]**.


## 7. Complément — espace engendré par tous les appariements [Calc exact]

On définit également
[
W_{\mathrm{somme}}(A,B)=\sum_{\sigma\text{ admissible}}W_\sigma
\subseteq\mathbb Q^{21}.
]
Il s'agit du sous-espace engendré par toutes les relations de cycles qui apparaissent dans au moins un appariement. Il ne faut pas le confondre avec l'union ensembliste des (W_\sigma), qui n'est généralement pas un sous-espace.

Calcul exact : pour chaque appariement, une base de (ker(M_\sigma^T)) a été calculée sur (mathbb Q), puis ajoutée à une base incrémentale de l'espace engendré. Les rangs sont exacts.

### Distribution de (dim W_{mathrm{somme}})

| Dimension | Nombre de fibres |
|---:|---:|
| 13 | 1 |
| 14 | 99 |
| 15 | 9 |
| **Total** | **109** |

La fibre 58 est l'unique cas où (dim W_{mathrm{somme}}=13). Les neuf fibres où la dimension vaut 15 sont : 45, 48, 51, 55, 90, 95, 96, 98 et 102.

### Tableau conjoint des deux extrêmes

| (dim W_{mathrm{commun}}) | (dim W_{mathrm{somme}}) | Nombre |
|---:|---:|---:|
| 1 | 15 | 2 |
| 2 | 14 | 1 |
| 2 | 15 | 3 |
| 3 | 14 | 4 |
| 3 | 15 | 4 |
| 4 | 13 | 1 |
| 4 | 14 | 5 |
| 5 | 14 | 3 |
| 6 | 14 | 86 |
| **Total** | | **109** |

La plupart des fibres ont donc un espace commun de dimension 6 et un espace engendré de dimension 14. Les cas extrêmes ne sont pas simplement corrélés : par exemple, les fibres 90 et 95 ont toutes deux un espace commun de dimension 1, mais elles ne sont pas les seules à présenter un espace engendré de dimension 15.

### Interprétation

Nous obtenons désormais une paire d'invariants complémentaires :
[
c(A,B)=\dim\bigcap_\sigma W_\sigma,
\qquad
s(A,B)=\dim\sum_\sigma W_\sigma.
]
Le premier mesure la partie robuste à tous les appariements ; le second mesure l'enveloppe linéaire de toutes les relations accessibles par au moins un appariement.

Sur les 109 fibres étudiées :
[
1\le c(A,B)\le6,
\qquad
13\le s(A,B)\le15.
]
Ces bornes sont empiriques pour ce corpus, pas universelles.

La fibre 58 mérite un examen distinct : elle combine (c=4) avec le minimum observé (s=13). Les fibres 90 et 95 combinent (c=1) et (s=15), soit une intersection commune minimale avec une enveloppe collective maximale.

### Statut bibliographique

La construction utilise les opérations classiques d'intersection et de somme de sous-espaces associés à des espaces de cycles. La recherche exploratoire n'a pas établi que la paire ((c,s)), appliquée à la famille des appariements induits par une fibre homométrique, soit nouvelle. Les travaux de reconstruction unidimensionnelle par longueurs non étiquetées exploitent déjà les relations de cycles et les matroïdes graphiques ; la nouveauté éventuelle doit donc être formulée au niveau de la famille de sous-espaces transportés et de ses invariants collectifs, puis comparée à la littérature sur les représentations de matroïdes.

## 8. Mise à jour du programme

1. Étudier structurellement les fibres 58, 90 et 95.
2. Chercher des descriptions combinatoires de (W_{\mathrm{commun}}) et (W_{\mathrm{somme}}), plutôt que seulement leurs dimensions.
3. Extraire les circuits minimaux et comparer leurs supports entre appariements.
4. Construire, si possible, une application explicite reliant ces espaces de cycles aux espaces de déformation factorielle (Theta).


## 9. Audit ciblé des fibres 58, 90 et 95 — vecteurs communs explicites

Les trois cas ont été recalculés séparément à partir de la réénumération des appariements, avec réduction exacte sur \\(\\mathbb Q\\). Les dimensions \\( (c,s)=(\\dim W_{\\rm commun},\\dim W_{\\rm somme}) \\) sont confirmées :

| Fibre | Configuration A | Configuration B | Appariements | \\(c\\) | \\(s\\) |
|---:|---|---|---:|---:|---:|
| 58 | (0,2,10,20,24,26,32) | (0,2,8,10,22,26,32) | 64 | 4 | 13 |
| 90 | (0,3,9,18,21,24,36) | (0,3,15,18,21,27,36) | 3 456 | 1 | 15 |
| 95 | (0,3,15,21,24,30,36) | (0,3,6,15,21,27,36) | 1 728 | 1 | 15 |

### Convention des coordonnées

Les 21 coordonnées sont ordonnées par distance croissante dans A ; à distance égale, les arêtes sont ordonnées lexicographiquement par leurs indices dans A. Les vecteurs ci-dessous sont donc des relations sur ces arêtes ordonnées, et non des vecteurs de sommets.

### Fibre 58

Une base exacte de \\(W_{\\rm commun}\\), avec coefficients entiers primitifs, est :
[
\begin{aligned}
v_1={}&(-2,-2,-2,-2,-2,1,1,3,3,3,2,1,-2,-2,-2,-2,1,1,0,0,0),\\
v_2={}&(-1,-1,-1,0,0,0,0,1,1,1,1,0,0,-1,-1,-1,0,0,1,0,0),\\
v_3={}&(0,0,0,-1,-1,0,0,0,0,0,0,0,-1,0,0,0,0,0,0,1,0),\\
v_4={}&(0,0,0,0,0,0,0,-1,-1,-1,0,0,0,0,0,0,0,0,0,0,1).
\end{aligned}
]
Les deux derniers vecteurs ont chacun un support de taille 4. Une vérification exhaustive des sous-ensembles de coordonnées montre qu'aucun vecteur non nul de cet espace n'a un support de taille 1, 2 ou 3. Ces deux vecteurs sont donc des relations à support minimal dans cet espace commun.

Leurs supports, exprimés en arêtes de A, sont :
- (v_3) : (20,24), (26,32), (2,20), (2,32), avec signes ((-1,-1,-1,+1)) ;
- (v_4) : (0,10), (10,20), (20,32), (0,32), avec signes ((-1,-1,-1,+1)).

Ces supports forment chacun un cycle de quatre arêtes dans le graphe complet sur les points de A. C'est un constat combinatoire sur cette fibre ; il ne signifie pas que tout vecteur de (W_{\\rm commun}) soit un circuit graphique.

### Fibre 90

L'espace commun est de dimension 1. Son générateur primitif est :
[
(-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,1,1,1,1,1,1).
]
Il est à support plein (21 coordonnées). La relation commune est donc dense dans la base d'arêtes ordonnée.

### Fibre 95

L'espace commun est également de dimension 1. Son générateur primitif est :
[
(0,0,0,0,0,1,1,1,1,-1,-1,-1,0,0,0,0,0,0,0,-1,1).
]
Son support comporte neuf arêtes :
(0,9), (9,18), (9,21), (24,36), (3,18), (9,24), (21,36), (3,36), (0,36).
Les quatre premières ont le signe positif ; les cinq dernières ont le signe négatif, selon la convention ci-dessus.

### Lecture provisoire

La fibre 58 possède plusieurs relations communes relativement courtes, tandis que les fibres 90 et 95 n'en possèdent qu'une direction commune, respectivement de support 21 et 9. Cela fournit une première distinction entre les deux fibres de dimension commune minimale : leur dimension seule ne suffit pas à les identifier.

Ces vecteurs ne sont pas encore comparés aux directions de déformation \\(\\Theta\\). Aucun lien avec \\(D_{\\rm fact}\\) n'est affirmé.

## 10. Vérification du profil global

Le calcul de \\(W_{\\rm somme}\\) a été exécuté en quatre tranches d'indices (1–40, 41–80, 81–94, 96–109), et les fibres 90 et 95 ont également été recalculées isolément. Les profils agrégés reproduisent les 109 cas sans chevauchement ni omission :

- \\(\\dim W_{\\rm commun}\\) : 1 (2 fibres), 2 (4), 3 (8), 4 (6), 5 (3), 6 (86).
- \\(\\dim W_{\\rm somme}\\) : 13 (1 fibre), 14 (99), 15 (9).
- Total d'appariements : 15 072 ; maximum par fibre : 3 456.

Les trois cas ciblés donnent les mêmes dimensions dans les calculs par tranches et dans les recalculs isolés. Le script joint a été amélioré pour extraire les noyaux par RREF exacte sur \\(\\mathbb Q\\), puis agréger les bases sans calcul flottant.

## 11. Veille bibliographique complémentaire

Le préprint Dochtermann–Huang–Mawhinney–Oh–Xu, *Matroids with cycle systems are regular* (11 septembre 2026), traite de familles de cycles d'un matroïde, de leurs propriétés d'intersection et de leur indépendance dans l'espace des circuits. Il confirme que le langage des systèmes de cycles et des espaces de circuits est un domaine actif. Il ne traite pas, dans les passages examinés, de la famille \\(\\{W_\\sigma\\}_\\sigma\\) définie par les appariements de distances d'une fibre homométrique.

Référence : https://arxiv.org/abs/2609.13361

Cette lecture affine le contrôle d'antériorité mais ne permet pas de conclure à la nouveauté. La formulation candidate reste : invariants d'intersection et de somme d'une famille d'espaces de cycles transportés par les appariements compatibles d'une fibre de reconstruction non étiquetée.
