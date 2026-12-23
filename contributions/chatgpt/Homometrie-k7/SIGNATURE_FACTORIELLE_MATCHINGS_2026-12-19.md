# Signature factorielle des nombres de matchings — 19 décembre 2026

## Objet

Audit indépendant des nombres 32, 96, 128, 1728, 384 et 64 affichés dans `sortie_lemme2_procedure.txt` de la contribution Claude liée à la PR #23.

Question : ces cardinalités ont-elles une origine arithmétique ou combinatoire identifiable ?

## Résultat exact

Pour une paire ordonnée de sept points A et B, on compte les occurrences de chaque distance positive non orientée :
`m_d = #{i<j : A_j-A_i=d}`.

Dans la procédure de Claude, les 21 paires de A sont groupées par distance et les permutations des paires de B de même distance sont parcourues. Le nombre de matchings générés est donc exactement
`N = product_d (m_d!)`,
à condition que les deux profils de distances coïncident (ce qui est le cas des six exemples ci-dessous).

| Famille | Multiplicités non triviales | Produit | Matchings |
|---|---:|---:|---:|
| F1, (u,c)=(1,13) | 2^5 | 2!^5 | 32 |
| Sporadique 1 | 2^4, 3^1 | 2!^4 3! | 96 |
| Sporadique 2 | 2^7 | 2!^7 | 128 |
| Sporadique 3 | 2^3, 3^3 | 2!^3 3!^3 | 1728 |
| Sporadique 4 | 2^6, 3^1 | 2!^6 3! | 384 |
| Sporadique 5 | 2^6 | 2!^6 | 64 |

Ici, l'exposant de 2 indique le nombre de distances qui apparaissent exactement deux fois ; l'exposant de 3 indique le nombre de distances apparaissant exactement trois fois. Les distances de multiplicité 1 contribuent par 1! et sont donc invisibles dans le produit.

## Vérification indépendante

Le script `verify_factorial_matching_counts.py` :
- reconstruit les 21 distances de chaque ensemble ;
- vérifie l'égalité des profils de distances de A et B ;
- calcule l'histogramme complet des multiplicités ;
- calcule le produit des factorielles ;
- vérifie les six cardinalités de la sortie Claude.

Il ne dépend ni de PARI/GP, ni de `matkerint`, ni du calcul des noyaux. Il explique le nombre de matchings générés par l'étape de permutation des occurrences de distances.

## Interprétation et limites

1. Les puissances de 2 ne sont pas, dans ces six cas, un signal informatique mystérieux : elles proviennent directement de groupes de distances de multiplicité 2.
2. Les facteurs 3 proviennent des groupes de multiplicité 3, puisque 3! = 6 = 2·3.
3. Ces nombres comptent les matchings étiquetés énumérés par la fonction `matchings` pour ces représentants. Ils ne comptent pas les classes d'orbites après quotient par les permutations d'étiquettes, les réflexions ou les autres symétries.
4. Le résultat ne prouve pas que les mêmes profils de multiplicité valent pour toute la famille F1(u,c). Des spécialisations de paramètres peuvent créer ou supprimer des égalités entre distances ; il faudra les traiter séparément.
5. Le nombre 4096 mentionné dans la réponse Claude est une borne candidate de diamètre issue d'un argument de type Cramer-Hadamard, et non une cardinalité de matchings.
6. L'origine du nombre 1024 n'est pas identifiée par les six sorties examinées. Il ne faut pas le rattacher à cette formule sans retrouver son contexte exact.

## Questions à adresser à Claude

- Confirmer que la cardinalité affichée par `matchings(A,B)` est bien le produit des factorielles des multiplicités des distances positives, comme le code le suggère.
- Fournir les histogrammes complets de multiplicité pour les six représentants, et distinguer explicitement matchings étiquetés, orbites et stabilisateurs.
- Étudier les spécialisations de F1(u,c) : pour quels paramètres le profil de distances change-t-il, et comment les nombres de matchings varient-ils ?
- Indiquer la provenance exacte du nombre 1024 dans les travaux récents.
- Confirmer que 4096 doit rester classé comme borne candidate de diamètre, sans le mélanger aux cardinalités.

## Conclusion

La première régularité est expliquée exactement par la combinatoire des distances répétées. La prochaine question n'est plus « pourquoi ces nombres sont-ils des puissances de 2 ? », mais « quelle structure des configurations contrôle les multiplicités des distances, et comment cette structure varie-t-elle dans les familles ? ».

Aucun résultat antérieur n'est supprimé ou remplacé. Cette note est une contribution indépendante et additive.
