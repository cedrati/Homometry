# Audit indépendant de la synthèse Claude — homométrie k=7

Date : 19 décembre 2026  
Cible auditée : PR Claude #20, branche `claude/synthese-trouvailles-2026-12-19`  
Branche de travail indépendante : `chatgpt/audit-homometrie-k7-2026-12-19`  
Statut : audit partiel approfondi ; aucun changement apporté aux branches Claude, à `main` ou au Journal central.

## Verdict synthétique

La preuve candidate du comptage de la famille principale (F_1) résiste aux contrôles indépendants effectués ici. Les étapes algébriques finies (injectivité générique, cas spéciaux, mauvais premiers) ont été reproduites par des calculs indépendants. La formule
[
N_{F_1}(p)=\frac{(p-1)(p-13)}4
]
est donc fortement étayée pour (p\ge13), sous réserve de transformer les vérifications informatiques en certificats/relais de preuve lisibles et auditables.

En revanche, la formule globale pour (P_7(p)) n'est toujours pas un théorème inconditionnel : elle dépend de la complétude de la classification des paires homométriques de 7 points dans \\(\\mathbb Z\\), seulement vérifiée jusqu'au diamètre 64. La liste des premiers exceptionnels au-delà de 181 reste également ouverte jusqu'à la borne 431.

## 1. Contrôle indépendant de la famille (F_1)

On reprend
[
A(u,c)=u\{0,1,3,6\}\cup(c+u\{0,1,5\}),\qquad
B(u,c)=u\{0,3,5,6\}\cup(c+u\{0,4,5\}).
]

### 1.1 Collisions et trivialité

- Le contrôle des collisions internes/croisées redonne les dix rapports interdits
  \\(c/u\in\{-5,-4,-2,-1,0,1,2,3,5,6\}\\).
- Le contrôle des bijections signées pour la trivialité redonne les seuls rapports rationnels \\(c/u\in\{-3,1/2,4\}\\).
- J'ai réécrit indépendamment le test modulo (p) comme un test de rang sur les systèmes linéaires des 2×7! bijections signées. Les seuls premiers où une solution modulaire supplémentaire peut apparaître sont exactement \\(\{2,3,5,7,11\}\\), en accord avec le dossier Claude.
- Pour (p\ge13), les dix rapports de collision et les trois rapports triviaux sont distincts. Il reste donc (p-13) rapports admissibles.

### 1.2 Groupe de paramètres

Les deux transformations annoncées engendrent bien quatre transformations distinctes :
[
(u,c),\quad (u,u-c),\quad (-u,c-u),\quad(-u,-c).
]
Pour (p) impair, l'action est libre sur les paramètres admissibles : les éventuels points fixes sont exclus ou imposeraient (2u=0). Le facteur de quotient est donc bien 4.

### 1.3 Injectivité générique

J'ai repris les 3 840 bijections signées entre les cinq classes de distances doublées. Au lieu de résoudre directement les quatre coefficients d'une transformation linéaire, j'ai testé la compatibilité des deux colonnes du second membre dans l'espace-colonne du système des paramètres primés.

Résultat indépendant :
- exactement quatre bijections sont compatibles génériquement ;
- elles induisent exactement les quatre transformations ci-dessus ;
- aucune autre transformation générique ne subsiste.

Le calcul des facteurs invariants/déterminants des systèmes redonne les seuls premiers de chute de rang :
[
\{2,3,5,7,11,17\}.
]
C'est cohérent avec `premiers_mauvais_F1.py`.

### 1.4 Cas spéciaux et passage de \\(\\mathbb Q\\) à \\(\\mathbb F_p\\)

J'ai reconstruit indépendamment les rapports spéciaux :
- 35 rapports au total ;
- 22 rapports admissibles et non triviaux ;
- les 22 fibres rationnelles sont exactement les orbites de taille 4.

J'ai ensuite réimplémenté le filtre par moments pairs. Pour chacun des 78 144 cas ((r,t',d,k,\pm)), j'ai calculé les différences des six sommes de puissances d'exposants 2,4,6,8,10,12.

Résultat indépendant :
[
\{p\text{ éventuellement mauvais}\}
=\{2,3,5,7,11,13,17,19,23,29,31\}.
]
Aucun cas ne donne une égalité exacte inattendue sur \\(\\mathbb Q\\). Les rapports spéciaux ont des dénominateurs divisant 2 ; les échelles candidates (d/k) n'introduisent que les facteurs 2,3,5. Ainsi, pour (p>31), la réduction modulaire ne rencontre aucun dénominateur interdit et l'un des six moments distingue chaque cas non égal sur \\(\\mathbb Q\\).

Point logique important : les six moments sont seulement des **conditions nécessaires** à l'égalité des multiensembles. C'est suffisant ici pour exclure une collision dès qu'un moment diffère modulo (p), mais pas pour conclure à l'égalité lorsqu'ils coïncident. Le dossier les utilise dans le bon sens.

### 1.5 Petits premiers

Énumération directe indépendante de l'image de (F_1), en paires non ordonnées de G-orbites :
| p | 13 | 17 | 19 | 23 | 29 | 31 |
|---:|---:|---:|---:|---:|---:|---:|
| Nombre | 0 | 16 | 27 | 55 | 112 | 135 |
| Formule | 0 | 16 | 27 | 55 | 112 | 135 |

Cela couvre les petits premiers jusqu'à 31, où les filtres génériques/spéciaux peuvent avoir des dégénérescences.

**Conclusion F₁ :** je n'ai pas trouvé de contre-exemple à la formule candidate. Les éléments essentiels de la preuve finie ont été reproduits indépendamment.

## 2. Contrôle indépendant des cinq formes sporadiques

J'ai repris les cinq représentants entiers fournis et les 22 rapports spéciaux admissibles de (F_1).

- Chaque profil sporadique possède des répétitions de distances incompatibles avec le profil générique de (F_1).
- Les distances entières sont au plus 17 ; une nouvelle coïncidence de classes modulo (p) entre ces distances ne peut donc apparaître que si (p) divise une somme ou différence non nulle de taille au plus 34. Aucun premier (p\ge37) ne peut créer une telle coïncidence.
- J'ai réimplémenté les comparaisons par moments pairs entre sporadiques et (F_1), ainsi qu'entre dilatées de sporadiques : 13 800 comparaisons candidates.
- Aucun cas d'égalité exacte inattendue sur \\(\\mathbb Q\\) ; les seuls facteurs premiers possibles des pgcd des moments sont \\(2,3,5,7,11,13,17,19,23,29,31\\).

Cela étaye le comptage de (5(p-1)/2) paires sporadiques pour (p\ge37), et leur disjonction d'avec (F_1). La vérification finale du caractère libre des orbites multiplicatives doit toutefois être explicitée dans le texte comme conséquence du même test de stabilisateur, plutôt que laissée implicite.

## 3. Énumération directe indépendante dans \\(\\mathbb F_p\\)

J'ai écrit un programme C++ indépendant qui :
- parcourt toutes les \\(\binom p7\\) parties, sans normalisation préalable par \\(\{0,1\}\\) ;
- construit la clé complète des 21 distances circulaires ;
- trie et compare la clé complète, sans hachage ;
- quotient chaque configuration par translations et réflexion ;
- compte toutes les paires non ordonnées de G-orbites dans chaque fibre.

Résultats :
| p | 13 | 17 | 19 | 23 | 29 | 31 |
|---:|---:|---:|---:|---:|---:|---:|
| Paires directes | 2 | 24 | 57 | 110 | 210 | 230 |

Ces résultats concordent avec les comptes totaux du dossier pour ces premiers. Pour (p\ge23), ils vérifient :
- (p=23) : (110= (p-1)(p-3)/4+0) ;
- (p=29) : (210=182+28) ;
- (p=31) : (230=210+20).

Pour (p=17) et 19, les petits accidents d'admissibilité expliquent que la formule globale ne s'applique pas telle quelle.

Le programme compagnon est `exact_k7_direct.cpp`.

## 4. Recoupement avec les collisions mixtes involutives

Le balayage mixte indépendant archivé dans cette branche donne :
- (p=13) : 2 profils mixtes ;
- (p=17) : 8 profils mixtes ;
- aucun profil mixte pour (p=11,19,23,29,31,37,41,43).

Vérification supplémentaire : les huit témoins mixtes de (p=17) appartiennent à (F_1). Les deux témoins de (p=13) n'appartiennent pas à (F_1), qui est vide à ce premier. Cela ne contredit donc pas le comptage de (F_1), et confirme que la symétrie involutive n'est pas un invariant de l'homométrie.

## 5. Contrôle du balayage C et de ses normalisations

### Normalisation \\(\{0,1\}\\)

La normalisation est légitime pour un balayage **à multiplicateur près** : deux ensembles homométriques partagent au moins une classe de différence ; on peut choisir une paire réalisant cette différence dans chacun, puis translations, réflexion et multiplication commune les placent tous deux avec 0 et 1. La condition (S\le1-S) choisit ensuite un représentant de la réflexion résiduelle.

Les comptes directs sans normalisation confirment les comptes totaux après fermeture par multiplicateurs pour les petits premiers testés.

### Hachage

Le code `balayage_k7.c` trie les enregistrements par hash 64 bits, puis compare la clé complète uniquement au premier enregistrement du bloc de hash. Si deux clés différentes avaient le même hash, le programme émettrait `collision de hachage` mais écarterait les enregistrements différents : il ne continuerait pas à subdiviser le bloc par clé exacte.

Le `journal.txt` archivé ne contient aucun diagnostic de collision pour les premiers traités jusqu'à 181. Je n'ai donc pas identifié de perte effective dans ces exécutions. Mais l'algorithme reste conditionnel à l'absence de collision 64 bits. Pour rendre le recensement inconditionnel, il faut trier par `(hash, clé complète, masque)` ou directement par clé complète, et regrouper sur les 21 distances elles-mêmes.

## 6. Classification entière de diamètre ≤ 64

Le code `z7.c` est une énumération exhaustive simple, avec clé complète des 21 distances et sans hash. Le fichier `paires_Z7_64.txt` contient 315 lignes, chacune avec exactement deux configurations.

Le classifieur les répartit en :
- 295 paires de (F_1) ;
- 20 paires correspondant aux dilatées des cinq formes sporadiques ;
- aucune autre paire parmi les 315 recensées.

Les bornes des boucles du classifieur couvrent bien les paramètres nécessaires lorsque le diamètre est ≤64. Cela vérifie exhaustivement le domaine annoncé. Cela ne démontre pas la classification pour des diamètres supérieurs à 64.

## 7. Portée exacte des résultats et points à corriger

1. **Comptage (F_1)** : preuve candidate fortement corroborée ; je n'ai pas trouvé d'erreur dans les calculs finis audités.
2. **Cinq sporadiques** : preuve candidate corroborée, sous réserve d'expliciter la trivialité des stabilisateurs multiplicatifs et de garder visibles les bornes sur les dénominateurs.
3. **Classification de Smith dans \\(\\mathbb Z\\)** : toujours non démontrée. Le contrôle jusqu'au diamètre 64 n'autorise pas à conclure au-delà.
4. **Premiers exceptionnels** : recensement direct désormais documenté jusqu'à (p=181) dans `post7.txt` ; le trou non symétrique (183\le p\le431) reste ouvert. La conjecture que la liste est complète n'est pas prouvée.
5. **Documents de synthèse** : `K7_PREMIERS_EXCEPTIONNELS.md` décrit encore la borne 127 et `K7_SUITE.md` la borne 173, alors que `post7.txt`, `journal.txt` et la synthèse PR #20 incluent 179 et 181. Ces notes sont à harmoniser lors d'une future mise à jour, sans supprimer les versions antérieures.
6. **Rang au premier 19** : le dossier de structure indique que le profil de rang n'a été examiné que sur 64 des 13 824 appariements ; le journal `post7.txt` indique néanmoins que le test exact de relèvement de la classe non relevable a parcouru les 13 824 appariements. Ce sont deux assertions portant sur des contrôles distincts ; les distinguer explicitement évite une apparente contradiction.

## Conclusion

La partie la plus forte de la synthèse Claude est le comptage (F_1) : ses vérifications finies résistent à une reproduction indépendante, et les calculs de moments sont utilisés comme filtres nécessaires dans le bon sens. Les cinq sporadiques sont également bien étayés.

La conclusion globale reste conditionnelle à la classification de Smith à 7 points dans \\(\\mathbb Z\\), et les exceptions non symétriques ne sont balayées que jusqu'à 181. Le seul défaut technique précis repéré dans le code de balayage est le regroupement par hash 64 bits sans subdivision exacte du bloc en cas de collision ; aucune collision effective n'est signalée dans les journaux archivés.

Aucun identifiant de programme n'est proposé ici. Aucun fichier Claude, branche Claude, fichier de `main` ou Journal central n'a été modifié.
