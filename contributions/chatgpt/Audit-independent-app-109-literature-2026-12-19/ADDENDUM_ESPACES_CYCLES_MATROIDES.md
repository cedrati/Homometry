# Addendum — cycle spaces, graphic matroids and the matching matrices

Date : 19 décembre 2026  
Complément à `VEILLE_ET_AUDIT.md`. Aucun fichier antérieur n'est remplacé.

## 1. Identité structurelle [D]

Fixons deux ensembles ordonnés A et B de cardinal 7 et un appariement admissible `sigma` des 21 arêtes de K_7(A) vers les 21 arêtes de K_7(B), qui préserve les longueurs.

Choisissons les orientations croissantes sur les deux copies de K_7. Soient
`D_A,D_B : Q^{21} -> Q^7`
les matrices d'incidence orientées (une colonne par arête). Pour une arête e=(i,j) appariée à f=(k,l), la ligne de M_sigma est
`(e_j-e_i, -(e_l-e_k))` dans Q^7 direct-somme Q^7.

Un vecteur lambda dans Q^21 appartient à ker(M_sigma^T) si et seulement si
`D_A lambda = 0` et `D_B P_sigma lambda = 0`,
où P_sigma transporte les coordonnées d'arêtes selon l'appariement (avec la convention d'orientation correspondante).

En notant Z_A=ker(D_A) et Z_B=ker(D_B) les espaces de cycles, cela donne
[
\ker(M_\sigma^T)\simeq Z_A\cap P_\sigma^{-1}Z_B.
]
Par le théorème du rang,
[
\operatorname{rank}(M_\sigma)
=21-\dim(Z_A\cap P_\sigma^{-1}Z_B).
]
Puisque `d_app(sigma)=14-rank(M_sigma)-2`,
[
\boxed{d_{\rm app}(\sigma)
=\dim(Z_A\cap P_\sigma^{-1}Z_B)-9.}
]
Les deux espaces de cycles ont chacun dimension `21-7+1=15`, car K_7 est connexe. Leur intersection a dimension au moins `15+15-21=9`, ce qui donne aussi `d_app(sigma)>=0`.

Cette identité est une conséquence linéaire exacte des matrices d'incidence ; elle n'est pas une nouvelle caractérisation de l'homométrie.

## 2. Antériorité trouvée : reconstruction et matroïde graphique

Connelly, Gortler et Theran, *Reconstruction in One Dimension from Unlabeled Euclidean Lengths*, Combinatorica 44 (2024), 1325–1351, utilisent explicitement :
- les relations de cycles comme relations entières entre longueurs ;
- l'espace linéaire engendré par les relations de cycles ;
- la reconstruction du graphe ordonné via l'algorithme de Seymour pour le matroïde graphique.

Référence : https://doi.org/10.1007/s00493-024-00119-x

L'article porte sur la reconstruction probabiliste de graphes ordonnés et de configurations depuis des longueurs non étiquetées, pour des graphes 3-connexes (et 2-connexes dans le cas étiqueté). Il ne formule pas, dans les passages examinés, l'intersection `Z_A ∩ P_sigma^{-1} Z_B` entre les espaces de cycles de deux réalisations fixées du graphe complet, ni son lien avec `d_app` et `D_fact`.

**Conséquence de priorité :** le lien entre reconstruction unlabelled, relations de cycles et matroïde graphique est déjà établi. Notre contribution candidate doit être formulée plus étroitement : l'étude de l'intersection des deux espaces de cycles sous les permutations d'arêtes induites par les appariements compatibles, et son interprétation comme dimension du noyau de déformation.

## 3. Piste de recherche précisée

Pour chaque appariement admissible `sigma`, calculer l'espace
[
W_\sigma=Z_A\cap P_\sigma^{-1}Z_B\subseteq\mathbb Q^{21}.
]
Puis étudier :
1. le profil des dimensions `dim W_sigma` sur les appariements d'une fibre ;
2. les intersections `W_sigma ∩ W_tau` pour deux appariements ;
3. l'espace engendré par l'union des `W_sigma` et l'espace commun `∩_sigma W_sigma` ;
4. les bases de cycles qui survivent à plusieurs appariements ;
5. les éventuels liens avec les circuits communs des deux matroïdes graphiques transportés.

Attention : `W_sigma` est une intersection d'espaces de cycles représentés sur un même ensemble d'arêtes après transport. Il faut distinguer cette intersection linéaire de l'intersection ensembliste de leurs familles de circuits. Les deux notions ne sont pas interchangeables pour un corps quelconque ; sur Q, les espaces sont les enveloppes linéaires des vecteurs de cycles orientés.

## 4. Statut épistémique

- Identité `d_app(sigma)=dim(W_sigma)-9` : **[D]**, preuve directe par noyau de la transposée et rang.
- Dimension 15 de chaque espace de cycles de K_7 : **[D]**.
- Usage des espaces de cycles et matroïdes graphiques en reconstruction unlabelled : **[Publié, Connelly–Gortler–Theran 2024]**.
- Nouveauté de l'étude systématique des intersections transportées `W_sigma` pour les fibres homométriques : **[À vérifier]**.
- Relation avec `D_fact` au niveau de ces sous-espaces : **[À construire / conjectural]**.
- Égalité universelle `d_app=D_fact` : **[Ouverte]**.
