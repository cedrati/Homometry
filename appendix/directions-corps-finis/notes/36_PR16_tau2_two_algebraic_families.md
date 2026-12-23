# PR-16 — τ=2 au rang 4 : deux familles algébriques candidates

**Version 1.0 — 17 décembre 2026**  
**Domaine principal :** `V={0}`, quatre actifs distincts `Y:x=a+wt`, `w≠0`, et une trajectoire test `X` distincte des actifs.  
**Statut :** lemme structurel conditionnel démontré à partir de L1–L3 et de la minimalité ; deux constructions algébriques vérifiées ; classification exhaustive sur plusieurs premiers ; conjecture d'exhaustion encore ouverte.

## 1. Lemme structurel pour `r=4, τ=2`

Supposons `A` minimal, `|A|=4`, et `τ=2`.

Comme `τ` compte deux composantes-arbres non triviales entièrement dans `A2`, ces deux composantes utilisent déjà les quatre sommets. Donc `A1=∅`, et chacune des composantes a exactement deux sommets. Le graphe `H` est ainsi un couplage parfait : exactement deux arêtes disjointes, correspondant à deux instants `q1,q2∈Q`.

Chaque actif appartient à une seule de ces arêtes. Par minimalité, il épingle au moins un instant ; comme `A1=∅`, cet instant est dans `Q`. Le lemme L3 (deux instants Q distincts donnent des arêtes distinctes) implique que chaque actif épingle exactement l'instant Q de son arête.

**Conséquence :** `X` doit contacter les deux instants `q1,q2`. En effet, si l'on retire un actif `Y`, la seule date de `T(A)` qui peut disparaître est celle que `Y` épingle : toute date absente de `T(A\{Y})` a nécessairement `Y` dans toutes ses paires témoins. Or `X` cesse d'être libre après ce retrait.

Ce lemme ne dit pas si le contact de `X` à `q_i` est une visite passive ou un croisement avec un actif ; les deux possibilités apparaissent dans les constructions ci-dessous.

## 2. Famille G — directions distinctes et polynôme d'or

Soit `m∈F_p` une racine de

`m² − m − 1 = 0`,

et posons `n=2/m=2(m−1)`. Considérons

- `Y0 : x=t` ;
- `Y1 : x=1+2t` ;
- `Y2 : x=m t` ;
- `Y3 : x=(m−1)+n t` ;
- `X : x=m+m t`.

Les quatre pentes actives `1,2,m,n` sont distinctes dans les cas génériques considérés. Les visites passives des actifs sont

`D_Y0=D_Y2={0}`, `D_Y1=D_Y3={−1/2}`.

Posons

`h=−1/2`, `r0=1/(m−2)`, `s0=(m−1)/(2−m)`.

Les intersections actives donnent :

- `Y0,Y1` à `−1` ;
- `Y2,Y3` à `s0` ;
- `Y0,Y2` à `0` et `Y1,Y3` à `h` ;
- `Y0,Y3` et `Y1,Y2` à la même date `r0`.

Ainsi `T'={0,h,−1,r0,s0}`. Les deux dates double-épinglées sont `−1` et `s0`, avec les arêtes `{Y0,Y1}` et `{Y2,Y3}`. Les autres dates ne sont pas épinglées par un seul actif, donc `A1=∅` et `τ=2`.

La trajectoire `X` visite la passive à `−1`, rencontre `Y0` et `Y3` à `r0`, et rencontre `Y1` à `s0`. Elle est donc libre. La minimalité suit des deux dates `−1` et `s0` : chacune est le contact de `X` qui disparaît si l'on retire l'un des deux actifs de l'arête correspondante. On a `|T'|=5`, `ell'=4`, `r=4` et `r−(ell'+1)=−1`.

Le polynôme a des racines exactement lorsque `5` est un carré modulo `p` (pour `p≠5`). Les deux racines donnent les deux classes observées dans les campagnes où cette famille apparaît.

## 3. Famille I — deux directions parallèles à X et polynôme gaussien

Soit `u∈F_p` une racine de

`u² − 2u + 2 = 0`,

et posons `v=2−u`. Considérons les quatre actifs

- `Y0 : x=t` ;
- `Y1 : x=1+t` ;
- `Y2 : x=1+u t` ;
- `Y3 : x=(1−u)+v t`.

Il existe deux trajectoires tests :

- `X1 : x=(1−u)+t` ;
- `X2 : x=(2−u)+t`.

Les visites des actifs sont aux dates `0`, `−1` et `d=−1/u` (cette dernière date étant commune à `Y2,Y3`). Posons `q1=u−1` et `q2=u−2`. Les identités provenant de `u²−2u+2=0` donnent les croisements :

- `Y0,Y2` à `q1` ;
- `Y1,Y3` à `q2` ;
- `Y0,Y3` à `−1` ;
- `Y1,Y2` à `0` ;
- `Y2,Y3` à `d`.

Donc `T'={0,−1,d,q1,q2}`. Les deux dates double-épinglées sont `q1,q2`, avec les arêtes `{Y0,Y2}` et `{Y1,Y3}`. On a `A1=∅` et `τ=2`.

Pour `X1`, les contacts sont `{0,q1,q2}` ; pour `X2`, ils sont `{−1,q1,q2}`. Dans les deux cas, les deux dates Q sont contactées. La minimalité est immédiate : `q1` disparaît si l'on retire `Y0` ou `Y2`, et `q2` disparaît si l'on retire `Y1` ou `Y3`. Ainsi `|T'|=5`, `ell'=4`, `r=4` et la conjecture `r≤ell'+1` a une marge de 1.

Le discriminant est `−4`, donc les racines existent exactement lorsque `−1` est un carré modulo `p`, c'est-à-dire `p≡1 (mod 4)`.

## 4. Campagnes exactes

Les moteurs complets ont parcouru tous les supports et toutes les trajectoires pour `p=5,7,11,13`. Pour `p=17,19,23,29,31,37`, le filtre tau2 a parcouru tous les supports normalisés, sélectionné exactement les supports dont le graphe de pins pourrait donner `τ=2`, puis testé toutes les trajectoires admissibles sur chacun d'eux.

| p | Supports normalisés examinés | Supports structurellement τ=2 avant X | Tests X | X libres | Supports minimaux `r=4,τ=2` |
|---:|---:|---:|---:|---:|---:|
| 5 | 969 | — (moteur complet) | 15 504 | 11 648 | 176 |
| 7 | 10 660 | — (moteur complet) | 405 080 | 152 012 | 0 |
| 11 | 209 934 | — (moteur complet) | 22 253 004 | 2 343 184 | 80 |
| 13 | 608 685 | — (moteur complet) | 92 520 120 | 5 803 800 | 96 |
| 17 | 3 280 455 | 4 000 | 1 072 000 | 2 048 | 128 |
| 19 | 6 550 610 | 5 652 | 1 910 376 | 3 960 | 144 |
| 23 | 21 337 260 | 10 516 | 5 279 032 | 3 344 | 0 |
| 29 | 88 573 365 | 21 784 | 17 601 472 | 6 496 | 448 |
| 31 | 133 196 304 | 26 700 | 24 724 200 | 10 200 | 240 |
| 37 | 392 105 945 | 46 296 | 61 481 088 | 13 680 | 288 |

Tous les cas minimaux tau2 comptés ont `|T'|=5`, `ell'=4`, et `r−(ell'+1)=−1`. Les 128 cas de `p=17`, 144 de `p=19`, 448 de `p=29`, 240 de `p=31` et 288 de `p=37` ont été revérifiés individuellement avec le moteur Python d'événements, de minimalité et de pins. Le compte `p=23` est une absence exacte dans le filtre tau2, pas un échantillon.

**Exception `p=5` :** les 176 cas ne suivent pas tous les deux profils génériques ; plusieurs dégénérescences apparaissent parce que `T'=F_5`. Ne pas extrapoler la formule de comptage générique à `p=5`.

## 5. Orbites et invariants

Sous le sous-groupe naturel `(t,x)→(αt+β,γx)`, les cas se répartissent comme suit :

- `p=11` : deux orbites de 40 (famille G) ;
- `p=13` : deux orbites de 48 (famille I) ;
- `p=17` : deux orbites de 64 (famille I) ;
- `p=19` : deux orbites de 72 (famille G) ;
- `p=23` : aucune ;
- `p=29` : quatre orbites de 112 (deux G, deux I) ;
- `p=31` : deux orbites de 120 (famille G) ;
- `p=37` : deux orbites de 144 (famille I).

Ces orbites restent distinctes sous le groupe affine complet préservant la foliation horizontale et `h0`, `(t',x')=(A t+B x+C,D x)`, `A,D≠0` :

- le profil de multiplicité des pentes distingue la famille I `(2,1,1)` de la famille G `(1,1,1,1)` ;
- pour la famille G, le birapport non ordonné des quatre pentes est invariant sous `w→Dw/(A+Bw)` et sépare les deux orbites ;
- pour la famille I, sur `h0` les temps de visite sont transformés par `t→At+C`. Le temps actif double `d`, les deux temps actifs simples `u0,u1` et le temps de visite `z` de `X` définissent l'invariant marqué non ordonné `{(r,s),(1/r,s/r)}`, où `r=(u1−d)/(u0−d)` et `s=(z−d)/(u0−d)`. Il sépare les deux orbites.

Dans chaque cas générique observé, chaque orbite a taille `4(p−1)`. Cela explique le compte expérimental : chaque polynôme ayant des racines contribue `8(p−1)` cas ; si les deux polynômes ont des racines, les contributions s'additionnent.

## 6. Conjecture d'exhaustion

Pour les premiers `p≥7`, les données exactes sont compatibles avec :

`N_p(τ=2,r=4,V={0}) = 8(p−1)·(1_{−1 carré}+1_{5 carré})`.

Plus fortement, toute configuration minimale de rang 4 avec `τ=2` serait équivalente à une configuration de la famille G ou I ci-dessus. Les tests `p=7,11,13,17,19,23,29,31,37` sont compatibles avec cette classification ; `p=5` est un cas exceptionnel.

**Ce n'est pas encore un théorème.** Il manque une preuve que les contraintes de liberté, de minimalité et de double épinglage forcent l'une des deux normalisations. Le lemme de la section 1 réduit déjà le problème : `X` doit contacter les deux dates Q. Le prochain objectif est de transformer cette contrainte en classification des profils de pentes et des temps de visite.

## 7. Artefacts

- `pr16_tau2_filter.cpp` : moteur exact du filtre tau2, compilable avec `-DP=17` (ou un autre premier) et `-DPRINT_CASES` ; masques 64 bits.
- `p17_tau2_exact.txt` à `p37_tau2_exact.txt` : cas tau2 et compteurs exacts.
- `p5_full_exhaustive.txt` à `p13_full_exhaustive.txt` : sorties des moteurs complets pour les petits premiers.
- `classify_tau2_orbits_generic.py` : classification des orbites naturelles et calcul des invariants.
- `SHA256SUMS.txt` : empreintes des artefacts archivés.