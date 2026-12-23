# Factorisation des 22 rapports spéciaux de F₁ — résultat exploratoire

*19 décembre 2026 — note complémentaire à la PR #26. Les calculs ont été faits par factorisation exacte sur ℚ, puis contrôlés par multiplication entière et témoins d'irréductibilité modulo de petits nombres premiers. Cette note ne remplace aucun fichier précédent.*

## Résultat principal

Pour chacun des 22 rapports spéciaux

\[
-11,-10,-9,-8,-7,-6,-\tfrac92,-\tfrac72,-\tfrac52,-\tfrac32,-\tfrac12,
\tfrac32,\tfrac52,\tfrac72,\tfrac92,\tfrac{11}2,7,8,9,10,11,12,
\]

l'autocorrélateur \(h=P_AP_A^\#\) possède exactement deux paires de facteurs irréductibles réciproques. Dans deux cas, il possède en plus un facteur auto-réciproque au carré.

Pour chaque rapport :
- le produit exact des facteurs redonne \(h\) ;
- chaque facteur irréductible possède un témoin premier \(p\in\{2,3,5\}\) pour lequel sa réduction modulo \(p\) est irréductible ;
- les allocations compatibles avec la réciprocité sont exactement quatre ;
- les quatre produits ont sept coefficients égaux à 1 et les autres égaux à 0 ;
- les quatre supports sont précisément \(A,B,A^\#,B^\#\), donc deux classes modulo réflexion.

Cela donne 88 allocations vérifiées sur les 22 rapports, sans candidat supplémentaire.

## Profils de degrés

| Rapports | Facteurs irréductibles | Structure |
|---|---:|---|
| \(-11,-9,-8,-7,-6,7,8,9,10,12\) | 4 | paire réciproque de degré 3 + paire de degré variable |
| \(-9/2,-7/2,-5/2,-3/2,-1/2,3/2,5/2,7/2,9/2,11/2\) | 4 | paire réciproque de degré 6 + paire de degré variable |
| \(-10,11\) | 5 | paire réciproque de degré 3 + paire de degré 7 + \(\Phi_7(x)^2\) |

Pour les deux cas exceptionnels :
\[
\Phi_7(x)=x^6+x^5+x^4+x^3+x^2+x+1.
\]
Le facteur auto-réciproque apparaît avec multiplicité 2 dans \(h\), donc avec multiplicité 1 dans tout \(P\) satisfaisant \(PP^\#=h\). Il ne crée pas de choix supplémentaire. Les deux autres paires de facteurs offrent toujours quatre allocations.

## Témoins d'irréductibilité

Les facteurs de degré 3 sont irréductibles modulo 2. Les facteurs de degré 6, 7, 9, 10, 11, 12, 13, 14 et 15 observés dans la liste possèdent eux aussi un témoin parmi 2, 3 et 5, enregistré dans les calculs de contrôle. Pour un facteur monique primitif, une réduction irréductible modulo un premier prouve l'irréductibilité sur ℚ.

## Portée exacte

Ce résultat certifie les fibres des 22 spécialisations de la famille \(F_1\), sous la convention des polynômes normalisés à coefficients 0/1. Il ne démontre pas :
- que toutes les paires homométriques à sept points sont dans \(F_1\) ;
- que toute paire homométrique possède deux paires de facteurs réciproques ;
- que les cinq familles sporadiques suivent la même structure ;
- que l'espace invariant \(W\) de Buhai se réduit à cette factorisation.

## Question nouvelle

Les deux cas \(t=-10,11\) sont symétriques et font apparaître \(\Phi_7^2\). Il faut déterminer si cette apparition est une coïncidence de spécialisation ou une conséquence intrinsèque de la géométrie des 21 différences.

La prochaine comparaison doit porter sur les cinq familles sporadiques : nombre de paires réciproques, facteurs auto-réciproques, allocations 0/1 et degré des facteurs. Conserver les éventuels profils différents comme données, pas comme anomalies à éliminer.
