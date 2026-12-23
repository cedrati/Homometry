# PR-16 — Trois actifs, stabilisateurs approximatifs et généralisation k actifs

**Version 1.2 — 17 décembre 2026**  
**Statut global :** audit mathématique indépendant du rapport Claude intégré ; théorèmes généraux démontrés dans le texte d’audit, résultats finis classés par domaine, campagnes numériques conservées comme résultats rapportés tant que les artefacts ne sont pas reproduits ici.  
**Dépendances :** `30_PR16_collisions_ponctuelles_gaps.md`, `31_PR16_dualite_directions_petites_unions.md`.

## 1. Cadre et notations

Soit `V ⊂ F_p`, `|V|=n`, et trois actifs distincts `P,Q,R`, représentés par des points `(w_X,a_X)` du plan affine. Pour des vitesses non nulles, le transport associé à une paire est

`beta_XY(x) = a_X + (w_X/w_Y)(x-a_Y)`.

Il envoie `a_Y` sur `a_X`, satisfait l'identité de cocycle `beta_XY o beta_YZ = beta_XZ` et possède un centre lorsque les vitesses diffèrent. Si les vitesses sont égales, il s'agit d'une translation : aucun centre de similitude ne doit être défini. Les cas de vitesse nulle ou d'actifs duaux confondus nécessitent également un traitement explicite dans une preuve complète.

Dans la carte de P, poser `alpha_Q=beta_PQ`, `alpha_R=beta_PR`. Pour des vitesses différentes, le rapport transmis définit

`E_Q = (alpha_Q(V) ∪ {centre(PQ)}) \ V`,

et de même `E_R`. Pour vitesses égales, remplacer le terme centre par l'ensemble vide et utiliser la formule de translation correspondante. Les tailles annoncées `ell_PQ=|T_PQ|-n`, `ell_PR=|T_PR|-n` doivent être justifiées avec cette convention unifiée avant d'être utilisées dans un théorème.

## 2. Formule 3P rapportée

La formule annoncée est

`|T|-n = |E_Q ∪ E_R| + nu`

soit

`|T|-n = ell_PQ + ell_PR - |E_Q ∩ E_R| + nu`,

avec `nu=1` si le croisement Q-R apporte un temps de collision nouveau, et `nu=0` s'il est déjà représenté. Le croisement Q-R est dit absorbé lorsque sa position dans la carte de P appartient à `V` ou à `alpha_Q(V) ∩ alpha_R(V)`. Lorsque les deux images portent le même point de croisement, l'intersection doit être comptée une seule fois.

**Statut : E rapporté.** Claude rapporte zéro écart sur 1 481 880 directions à trois actifs distincts et une vérification des tailles des ensembles `E` par les lemmes de translation/similitude. Les scripts, conventions et journaux de tests n'ont pas encore été inspectés ici.

## 3. Classification annoncée du niveau n+2

En posant `u=|E_Q∩E_R|`, la condition est

`ell_PQ + ell_PR - u + nu = 2`.

Les configurations rapportées comme exhaustives sont :

1. `(ell_PQ,ell_PR)=(1,1)`, défauts distincts (`u=0`), croisement absorbé (`nu=0`) ;
2. `(1,1)`, défauts identiques (`u=1`), croisement nouveau (`nu=1`) ;
3. `(2,1)`, inclusion du défaut de taille 1 dans celui de taille 2 (`u=1`), `nu=0` ;
4. `(2,2)`, défauts identiques (`u=2`), `nu=0` ;
5. `(0,2)`, `nu=0` ;
6. `(0,1)`, `nu=1`.

Les conséquences rapportées incluent : deux paires au niveau n+1 donnent n+2 selon la relation entre défauts et croisement ; une paire au niveau n et l'autre au niveau n+2 donne n+2 si le croisement est absorbé ; deux paires au niveau n donnent `|T|≤n+1`. Les exclusions reposent sur `u≤min(ell_PQ,ell_PR)` et l'équation précédente. Une preuve formelle doit expliciter les cas dégénérés et montrer que la liste est exhaustive sans hypothèses tacites.

## 4. Stabilisateurs approximatifs et triangle cocycle

Définir

`Stab_j(V) = { beta affine, beta ≠ id : |beta(V) \ V| ≤ j }`.

Le théorème S rapporté affirme que si `|T|≤n+j`, alors les transports `beta_PQ`, `beta_PR` et `beta_QR` appartiennent à `Stab_j(V)` et forment un triangle cocycle. L'optimisation de `|T|` se reformule alors comme recherche de triangles de quasi-symétries affines, sous les contraintes imposées par les départs `a_X` et les vitesses `w_X`. Cette reformulation est une conséquence à démontrer avec les conventions exactes de défaut ; elle ne doit pas être confondue avec un groupe de symétrie exact de V.

## 5. Cas concurrent : petites unions dans Z/(p−1)

Lorsque les trois actifs se rencontrent au même instant en `v_0∈V`, les transports sont des similitudes de centre `v_0`. Avec un logarithme discret dans `F_p*`, poser `L=log((V-v_0)\{0})` et noter `q,r` les logarithmes des rapports de vitesses. La formule rapportée devient

`|T|-n = |L ∪ (L+q) ∪ (L+r)| - |L|`.

C'est un problème de petite union de translatés dans `Z/(p−1)`, groupe cyclique généralement composite. Kneser et les stabilisateurs sont des outils candidats ; Cauchy–Davenport ne s'applique pas directement au groupe composite sans réduction ou hypothèses supplémentaires. Corollaire rapporté : pour `n=2` et trois vitesses distinctes concurrentes en `v_0∈V`, `|T|=4=n+2`.

## 6. Cas de réflexion

Pour `V` progression arithmétique de pas `delta`, longueur `n`, milieu `m`, le cas rapporté prend P de vitesse `w`, Q et R de vitesse `-w`, avec départs

`a_P+a_Q=2m-delta`, `a_P+a_R=2m+delta`.

Dans la carte de P, les images sont les réflexions `x ↦ (2m∓delta)-x`, donc `V∓delta`. La conclusion annoncée : si n est pair, les centres `m∓delta/2` appartiennent à V, `|T|=n+2` et T est une progression (cas binomial) ; si n est impair, les centres sont hors de V et `|T|=n+4`.

**Hypothèses manquantes à fixer :** p impair ; `delta≠0` ; définition d'une progression propre dans le cycle ; bornes sur n et absence de recouvrements cycliques/pathologies. Les vérifications rapportées sur des progressions aléatoires pour p=17 à 43 ne remplacent pas cette preuve.

## 7. Résultats rapportés sur A*

Configuration `A*=(0,1,15,36,66,70,91)`, direction initiale `v=(0,1,-1,2,-2,1,-1)`, avec `p=17,19,23,29`.

| p | minimum annoncé | directions / classes | géométrie rapportée | coût maximal | binomialité |
|---|---:|---:|---|---:|---|
| 17 | n+2 | 32 / 2 | concurrence, `V={2,15}`, n=2 ; niveaux de paires (1,1,1) | 243 | non binomial |
| 19 | n+3 | 360 / 20 | concurrence 144 ; trois vitesses 162 ; deux vitesses égales 54 | non fourni | non classé |
| 23 | n+2 | 66 / 3 | concurrence 22 ; non-concurrence 44 avec `V={1,13,22}` ou `V={0,1,20}` ; niveaux (1,1,2),(1,2,2) | 538 (concurrent) / 453 (non concurrent) | non binomial |
| 29 | n+2 | 28 / 1 | réflexion, `V={0,4,8,12}`, n=4 | 2024 | binomial, directions opposées |

Autres observations rapportées : aucun croisement ne crée de temps nouveau au minimum dans ces quatre premiers ; les types de niveaux de paires réalisés sont `(1,1,1)` (32 directions), `(1,1,2)` (50) et `(1,2,2)` (44). Les types `(2,2,2)` et `(0,2,2)` n'ont pas été observés. Ces données ne sont pas des lois générales.

## 8. Provenance, limites et audit

Tous les comptes de cette section proviennent de rapports Claude transmis par l'utilisateur. Ils ne sont pas des exécutions indépendantes de ChatGPT. Le rapport annonce 1 481 880 directions testées sans mismatch ; aucun fichier source ou CSV n'a été inspecté dans cette passe.

Avant promotion : obtenir scripts et sorties gelés ; vérifier les formules de transports et leurs cas de vitesse égale/nulle ; reproduire sur p=17,19,23,29 avec un moteur indépendant ; tester les cas dégénérés, les points duaux répétés et les multiplicités ; vérifier l'exhaustivité de la classification n+2 ; prouver le théorème de réflexion sous hypothèses précises ; comparer à la littérature sur directions déterminées, petites sommes et stabilisateurs affines.

## 9. Programme suivant : k actifs et quatre actifs

Cette section décrit le programme tel qu’il était avant l’extension k-actifs rapportée ci-dessous. Le schéma de travail est désormais remplacé par le théorème K (section 11), sous les conventions et réserves qui y sont précisées. Les questions restantes portent sur l’audit des hypothèses, la classification des cas d’égalité et la caractérisation des configurations minimisantes à k actifs.

## 10. Recoupements

- Module 30 : collision times, profils de gaps, horizons et coûts.
- Module 31 : dualité points/directions, transports affines et petites unions.
- GMAR-A : fibres de reconstruction et identifiabilité dynamique (analogie structurée).
- GMAR-F : symétries, compatibilité et stabilisateurs (correspondance de langage).
- PR-14 : gouvernance des preuves, provenance et rejeu indépendant.

Aucun pont vers la physique, la cosmologie ou une théorie générale du vivant n'est établi par ces résultats.


## 11. Généralisation k-actifs — résultats rapportés (17 décembre 2026)

### 11.1 Cadre, visites et formule de comptage

Soit `V ⊂ F_p`, `|V|=n`, et une famille de `k` actifs `X=(w_X,a_X)`. Pour chaque actif, définir l'ensemble des temps de visite

`D_X = { t ∈ F_p : a_X + t w_X ∈ V }`.

Dans le cadre non dégénéré utilisé pour les transports, les vitesses concernées sont non nulles ; chaque `D_X` a alors cardinal `n`. Soit `T_A` l'ensemble des temps de collision entre actifs qui ne sont pas déjà représentés par au moins une visite dans `⋃_X D_X`.

**Théorème K — formule k-actifs (rapportée comme démontrée).**

`|T| = |⋃_X D_X| + |T_A|`,

et donc

`|T|−n = (|⋃_X D_X|−n) + |T_A|`.

La formule sépare exactement les collisions actif–inactif, comptées par l’union des ensembles de visites, des collisions actif–actif nouvelles. Elle évite de sommer naïvement les contributions de toutes les paires. L’inclusion-exclusion donne

`|⋃_X D_X| = Σ_{∅≠S⊆{1,…,k}} (−1)^{|S|+1} c(S)`,

avec `c(S)=|⋂_{X∈S}D_X|`.

Dans la carte d’un actif de référence `P`, lorsque les transports affines sont définis, la partie union s’écrit

`|⋃_X D_X| = |V ∪ ⋃_{X≠P} beta_PX(V)|`.

**Conventions et réserves :** les actifs doivent être indexés pour le comptage des collisions et les ensembles `D_X` doivent être dédoublonnés uniquement pour l’union ensembliste, sans perdre les étiquettes nécessaires à `T_A`. Le transport `beta_XY(x)=a_X+(w_X/w_Y)(x−a_Y)` suppose `w_Y≠0`. Les cas de vitesse nulle, actifs duaux confondus, couples `(w,a)` répétés et autres dégénérescences ne sont pas encore couverts par un énoncé unifié. Les cas `n=0,1`, `k=1` doivent être explicités dans une version formelle complète.

**Statut :** E/D rapporté par l’utilisateur depuis Claude ; preuve et code non inspectés indépendamment dans cette passe. La formule est archivée comme résultat revendiqué, avec audit en attente, et non comme théorème validé par reproduction indépendante.

### 11.2 Transports, pseudométrique et arbre couvrant minimal

Pour deux actifs, poser

`d(X,Y)=|D_X\D_Y|=|beta_XY(V)\V|`.

Les rapports indiquent que `d` est symétrique et satisfait l’inégalité triangulaire, mais peut être une pseudométrique (distance nulle entre actifs distincts). Les transports vérifient le cocycle `beta_XY o beta_YZ = beta_XZ` dans leur domaine de définition.

Pour la famille des ensembles de visites, le rapport donne l’encadrement

`diam(d) ≤ |⋃_X D_X|−n ≤ poids(ACM)`,

où `ACM` est un arbre couvrant minimal du graphe complet pondéré par `d`. La borne supérieure s’obtient en ajoutant les ensembles le long d’un arbre : chaque nouvel élément introduit est au plus le coût de l’arête correspondante. Une preuve finale doit préciser les conventions de distance, les cas `D_X=D_Y` et le traitement des actifs répétés.

Le vocabulaire retenu est **groupoïde de transports affines avec cocycle** et **filtration de stabilisateurs approximatifs** ; ne pas appeler l’ensemble un « quasi-groupe » au sens algébrique strict sans définir une loi fermée.

### 11.3 Stabilisateurs approximatifs : résultats j=1 et j=2

On conserve

`Stab_j(V)={ beta affine non identique : |beta(V)\V|≤j }`.

**Dichotomie j=1 (Johnson), rapportée comme démontrée.** Si toutes les paires d’ensembles de visites distincts sont à distance 1, une famille de `k'≥3` ensembles distincts de cardinal `n` formerait une clique du graphe de Johnson `J(p,n)`. Les deux formes annoncées sont :

- **étoile** : cœur commun de taille `n−1`, avec `|⋃D|=n−1+k'` et défaut de réunion `k'−1` ;
- **co-étoile** : tous les ensembles sont contenus dans un ensemble de taille `n+1`, avec défaut de réunion égal à 1.

Sur 82 cliques synthétiques testées, le rapport annonce 72 étoiles et 10 co-étoiles, sans autre type. Les `D_X` identiques doivent être dédoublonnés pour définir `k'`. Les hypothèses exactes et les cas dégénérés restent à établir explicitement dans la preuve générale. Pour la configuration `A*`, seules des étoiles auraient été observées : aucune co-étoile n’est rapportée.

**Lemme triangle j=2 — correction algébrique apportée à l’archivage.** Pour trois ensembles de visites `D_1,D_2,D_3` de cardinal `n`, en posant `d_ij=|D_i\D_j|` et `t_3=|D_1∩D_2∩D_3|`, le rapport donne

`|D_1∪D_2∪D_3|−n = d_12+d_13+d_23−n+t_3`.

Cette correction du terme `−n` est indispensable : par exemple, si les trois ensembles sont identiques, le défaut de réunion est 0, tandis que `t_3=n`. L’identité se déduit directement de l’inclusion-exclusion et de `d_ij=n−|D_i∩D_j|`. Il en déduit `max(d_ij) ≤ défaut de réunion ≤ Σd_ij−max(d_ij)`. Les cas annoncés où le défaut de réunion vaut exactement 2 sont : `(1,1,1)` de type étoile ; `(1,1,2)` ; `(0,2,2)` ; `(1,2,2)` avec `t_3=n−3` ; `(2,2,2)` avec `t_3=n−4`. Les cas de co-étoile ont défaut 1 dans la branche j=1. La liste de configurations doit être relue avec l’identité corrigée et ses conditions exactes ; les contrôles rapportés sont : 7 424 triangles synthétiques et 1 481 880 directions `A*` à trois actifs distincts, sans écart annoncé.

Les configurations triangulaires non concurrentes dont les trois croisements sont dans `V` nécessitent `n≥3` : les trois hauteurs doivent être distinctes, sinon les trois actifs seraient concurrents.

### 11.4 Branche concurrente : somme d’ensembles dans `Z/(p−1)`

Pour `k` actifs de vitesses distinctes passant tous par `(t_0,v_0)`, poser

`L=log((V−v_0)\{0}) ⊂ Z/(p−1)`,

`B={log(w_P/w_X)}_X`, avec `|B|=k` et `0∈B`. La formule rapportée est

`|T|−n = |L+B|−|L| + [v_0∉V]`.

Le terme indicateur correspond au temps central : il est déjà compté dans l’union des visites si `v_0∈V`, et constitue une collision actif–actif nouvelle sinon. Le problème se ramène donc à une petite somme d’ensembles dans un groupe cyclique d’ordre `p−1`, généralement composite.

Pour trois actifs (`|B|=3`), une classification du niveau ≤2 est annoncée via Kneser/Kemperman. En notant `H=Stab(L+B)` et `c_B` le nombre de classes de `H` rencontrées par `B`, la borne rapportée est

`niveau ≥ (c_B−1)|H| + (|L+H|−|L|)`.

Les cas décrits sont : `c_B=1`, où le niveau serait `|L+H|−|L|` ; `c_B=2, |H|=2`, avec niveau 2 et `L` H-périodique ; et `H` trivial, où le niveau est au moins 2, avec égalité dans des cas annoncés comme singleton, progressions de même raison ou quasi-périodicité par un sous-groupe propre. Une énumération exhaustive rapportée pour `m=p−1∈{16,18,22,28}` et petits `L` ne trouve aucune violation de Kneser et identifie des cas d’égalité quasi-périodiques, par exemple `L=B={0,1,8}` dans `Z/16` avec `K={0,8}`.

**Réserve majeure :** les conditions précises des théorèmes d’égalité de Kemperman et la classification des paires critiques doivent être confrontées aux hypothèses exactes de la littérature. Les énumérations finies ne suffisent pas à démontrer une classification générale. À `p=23`, la structure de `Z/22` est invoquée pour expliquer pourquoi les petits `n` ne donnent pas de niveau concurrent ≤1 dans le cas étudié ; cela demeure conditionné à l’audit de la classification.

Contrôles rapportés : 6 000 cas synthétiques et 52 920 directions concurrentes `A*`, sans écart annoncé.

### 11.5 Branche non concurrente et données propres à A*

Le filtre `Stab_j` n’est pas suffisant pour déterminer le niveau exact : les intersections triples des `D_X` et le terme `|T_A|` restent nécessaires. Le rapport donne, pour les directions `A*`, les nombres de triangles ayant trois arêtes dans `Stab_2` comparés aux minimiseurs :

| p | triangles filtrés par trois arêtes `Stab_2` | minimiseurs de niveau `n+2` |
|---:|---:|---:|
| 17 | 11 136 | 32 |
| 19 | 7 272 | 0 |
| 23 | 8 272 | 66 |
| 29 | 1 400 | 28 |

**Correction des configurations p=23.** Les 44 directions non concurrentes sont rapportées avec les deux ensembles inactifs suivants (et non l’ancienne paire de valeurs consignée en section 7) :

- `V={1,13,22}`, actifs partant de `{0,15,20}` ;
- `V={0,1,20}`, actifs partant de `{13,15,22}`.

Dans les 44 cas : distances `(1,2,2)`, `t_3=0`, `T_A=∅`, trois sommets sur les trois résidus distincts de `V`, et co-visites par paire `(2,1,1)`. La paire de distance 1 partage son croisement et un second instant où les deux actifs sont dans `V` à des résidus différents ; les paires de distance 2 ne partagent que leur croisement. La taille de l’union est `9−3−1=5=n+2`. Deux classes projectives, chacune avec 22 dilatations temporelles, sont rapportées. Coût maximal rapporté : 453, contre 538 pour les minimiseurs concurrents.

Tableau synthétique corrigé des triangles minimisants :

| p | type des distances | n | t3 | concurrence | nombre de directions | coût max. rapporté |
|---:|---|---:|---:|---|---:|---:|
| 17 | (1,1,1) | 2 | 1 | concurrent | 32 | 243 |
| 23 | (1,1,2) | 3 | 1 | concurrent | 22 | 538 |
| 23 | (1,2,2) | 3 | 0 | non concurrent | 44 | 453 |
| 29 | (1,1,2) | 4 | 2 | non concurrent, réflexion | 28 | 2024 |

Pour `p=19`, le minimum annoncé reste `n+3` avec 360 directions / 20 classes ; aucune direction concurrente de niveau ≤2 n’est rapportée. Ces résultats sont spécifiques à `A*=(0,1,15,36,66,70,91)` et aux premiers `17,19,23,29`, pas des lois universelles.

### 11.6 Tests et provenance k-actifs

Les fichiers transmis/mentionnés par l’utilisateur sont : `kactifs.py`, `engine_driver.cpp`, `kneser.py`, `kemperman.py`, `triangles_astar.py`, ainsi que `triangle_types_synthetic.csv`, `kneser_Zm_classification.csv`, `astar_concurrent_kneser.csv`, `stab2_triangles_astar.csv` et `p23_noncurrent_44.csv`. Ils n’ont pas été inspectés dans cette passe.

Le rapport indique que `evaluate()` a été conservé à l’identique dans `engine_driver.cpp`. Autotest `w=(4,2,0,0,0,0,0) mod 17` : coût 286, `h=11`, spectre `(66,55,…,1,0)`. Les premiers `A*` restent `p∈{17,19,23,29}` ; `p=11,13` servent uniquement aux contrôles synthétiques.

Campagnes rapportées :
- 30 000 configurations synthétiques, `k=2…5`, `p=11…29` : formule carte/simulation, inclusion-exclusion, lemmes L1/L2, symétrie, inégalité triangulaire et bornes diamètre/ACM, annoncés sans mismatch ;
- 6 000 appels `evaluate()` sur supports 4/5 : spectre du moteur égal au spectre des profils d’arcs et formule k-actifs exacte, annoncés sans mismatch ;
- 6 000 configurations pour la branche Kneser ;
- 52 920 directions concurrentes `A*` ;
- 7 424 triangles synthétiques et 1 481 880 directions `A*` à trois actifs distincts.

**Provenance et portée :** tous ces nombres sont rapportés par l’utilisateur depuis Claude. ChatGPT n’a ni exécuté les scripts, ni inspecté les CSV, ni reproduit indépendamment les campagnes. Les contrôles sont donc des **expériences rapportées**, pas des validations indépendantes. Les démonstrations de Kneser/Kemperman et Johnson sont des **preuves annoncées**, à examiner. Aucune entrée bibliographique nouvelle n’est ajoutée avant identification et vérification des sources primaires.

### 11.7 Audit préalable — historique

La liste des contrôles ci-dessus a été le programme de l’audit indépendant reçu le 17 décembre 2026. Elle est remplacée par les conclusions consolidées de la section 12 ; elle est conservée ici pour la traçabilité du processus.



## 12. Audit mathématique indépendant — corrections et promotion des statuts (17 décembre 2026)

### 12.1 Cadre exact et conventions

Le rapport d’audit fixe `a_i,w_i ∈ F_p`, avec `V={a_i : w_i=0}` comme ensemble de résidus distincts et `n=|V|`. Les coordonnées actives sont les couples distincts `(w,a)` avec `w≠0` ; les coordonnées répétant le même couple sont fusionnées pour définir `k`, sans perdre les indices lorsqu’on revient à la définition des collisions. Les temps de collision sont

`T={t : il existe i,j, w_i≠w_j et a_i+t w_i=a_j+t w_j}`.

Pour chaque actif `X`, `D_X={t : a_X+t w_X∈V}` ; `C` désigne les instants de croisement entre actifs de vitesses différentes et `T_A=C\⋃D_X`.

### 12.2 Théorème K — preuve générale promue

Pour toutes données sur `F_p`, y compris doublons passifs, actifs confondus, vitesses égales, `n=0` et `k=0`,

`T=(⋃_X D_X) ⊔ T_A`, donc `|T|=|⋃_X D_X|+|T_A|`.

La preuve classe les paires de coordonnées de vitesses différentes : passif–actif correspond exactement à une visite dans `D_X`; actif–actif correspond au croisement d’actifs de vitesses différentes ; passif–passif ne contribue pas. L’union disjointe évite le double comptage lorsqu’un croisement actif–actif tombe à un temps déjà visité.

**Correction de domaine (K0).** La caractérisation exacte de `T=∅` est : `k=0`, ou bien `n=0` et tous les actifs présents ont une même vitesse. L’ancienne phrase omettait le cas `k=0,n>0`. Pour `n=0`, `T=C`; pour `k≤1`, `T_A=∅`. Les coûts/horizons associés à `T=∅` doivent être traités à part dans le formalisme des arcs.

Corollaires démontrés :
- pour un actif de référence `P`, la bijection `t↦a_P+t w_P` donne `|⋃D_X|=|V∪⋃_{X≠P}β_PX(V)|`, lorsque les vitesses sont non nulles ;
- inclusion-exclusion s’applique sans hypothèse supplémentaire ;
- `d(X,Y)=|D_X\D_Y|` est une pseudométrique sur les actifs (symétrie car `|D_X|=|D_Y|=n`, puis inégalité triangulaire) ;
- `diam(d)≤|⋃D_X|−n≤poids(ACM)` pour une famille non vide d’actifs, avec convention explicite à fixer pour famille vide/singleton.

### 12.3 Filtration sous-additive des transports

Avec `Stab_j(V)={β affine, β≠id : |β(V)\V|≤j}`, la composition correcte est

`Stab_i(V)·Stab_j(V) ⊆ Stab_{i+j}(V) ∪ {id}`.

La preuve utilise `|αβ(V)\V|≤|αβ(V)\α(V)|+|α(V)\V|` et l’invariance du cardinal par bijection affine. L’identité doit être ajoutée puisque `Stab_j` exclut `id`. Le terme retenu est **filtration sous-additive des transports**, avec cocycle `β_XY∘β_YZ=β_XZ` lorsque les transports sont définis. Les expressions « quasi-groupe affine » et « groupe approximatif » sont retirées : aucune loi latine ni propriété de recouvrement de type approximate group n’est établie.

### 12.4 Johnson j=1 — théorème général démontré

Soient `k'≥3` ensembles deux à deux distincts `D_i`, de cardinal commun `n≥1`, avec `|D_i\D_j|=1` pour tout `i≠j`. Alors exactement l’une des formes suivantes a lieu :

- **étoile** : cœur commun de taille `n−1` et `|⋃D_i|=n−1+k'` ;
- **co-étoile** : union de taille `n+1`, intersection de taille `n+1−k'`, et `k'≤n+1`.

La preuve par comparaison à `D_1,D_2` distingue les ensembles contenant leur intersection commune des ensembles inclus dans leur union ; ces deux types ne peuvent pas coexister. Les répétitions de `D_X` sont dédoublonnées avant application du théorème.

**Correction J1.** La co-étoile n’est pas le seul mécanisme permettant à des actifs supplémentaires de ne pas augmenter l’union : des actifs distincts dont les ensembles `D_X` sont identiques n’ajoutent rien non plus. La formulation valable est : parmi les familles d’ensembles `D` distincts deux à deux à distance 1, la co-étoile est la seule forme dont le défaut de réunion reste égal à 1 lorsque `k'` varie.

Le résultat « aucune co-étoile sur `A*` » est **vérifié exhaustivement sur les supports 3 à trois actifs distincts**, pour `p∈{17,19,23,29}` seulement ; les supports ≥4 n’ont pas été recensés.

### 12.5 Triangle j=2 — identité et géométrie corrigées

Pour trois ensembles `D_1,D_2,D_3` de cardinal `n`, poser `d_ij=|D_i\D_j|` et `t_3=|D_1∩D_2∩D_3|`. Inclusion-exclusion donne

`|D_1∪D_2∪D_3|−n = d_12+d_13+d_23−n+t_3`.

En outre `max(d_ij)≤|⋃D_i|−n≤Σd_ij−max(d_ij)`. Pour `max d_ij≤2`, les niveaux de réunion égaux à 2 sont : `(0,2,2)` toujours ; `(1,1,1)` si `t_3=n−1` (étoile) ; `(1,1,2)` toujours ; `(1,2,2)` si `t_3=n−3` ; `(2,2,2)` si `t_3=n−4`. Les cas `(0,0,0)` et `(0,1,1)` ont respectivement niveau 0 et 1 ; les triplets incompatibles avec l’inégalité triangulaire sont exclus.

**Correction géométrique.** Si les trois actifs ont des vitesses deux à deux distinctes, sont non concurrents et leurs trois croisements tombent dans `V`, alors les trois hauteurs sont distinctes et `n≥3`. L’hypothèse de vitesses deux à deux distinctes est indispensable ; le cas de réflexion avec deux vitesses égales à `p=29` n’est pas couvert par cet énoncé.

### 12.6 Théorème concurrent C_k — hypothèses exactes

Pour `k≥2` actifs dont les vitesses sont deux à deux distinctes, tous passant par `(t_0,v_0)`, poser `L=log_g((V−v_0)\{0})⊂Z/(p−1)` et `B={log_g(w_P/w_X)}_X`, avec `0∈B` et `|B|=k`. Alors

`|T|−n=|L+B|−|L|+[v_0∉V]`.

La preuve passe par les ensembles de visites, le logarithme discret et le temps central commun. L’énoncé sans `k≥2` est faux : pour `k=1` et `v_0∉V`, il prédit un niveau 1 alors qu’il n’existe aucun croisement actif–actif. La formule est valide pour `L=∅` dès lors que `k≥2`.

### 12.7 Kneser et Kemperman — portée exacte

Les conséquences de Kneser sont conservées en séparant soigneusement les cas `L=∅` et `L≠∅`. Pour `L≠∅`, avec `H=stab(L+B)` et `c_B` le nombre de classes de `H` rencontrées par `B`, la borne est

`|L+B|−|L| ≥ (c_B−1)|H| + (|L+H|−|L|)`.

Cas `c_B=1` : l’égalité exacte `|L+B|−|L|=|L+H|−|L|` est démontrée ; le niveau est nul si et seulement si `L` est `H`-périodique. Niveau ≤1 implique `c_B=1` et `|H|≥3` lorsque `|B|=3`.

**Correction K2.** Pour `c_B=2, |H|=2`, le niveau n’est pas automatiquement 2. Le critère exact est : `L` est `H`-périodique et `|L/H+B/H|=|L/H|+1` dans le quotient. La formule de décomposition en quotient montre que les deux contributions doivent atteindre leur borne minimale. Le contre-exemple `L={0,1,8,9}`, `B={0,2,8}` dans `Z_16` donne un niveau 4.

Si `H` est trivial, Kneser donne le niveau ≥2 pour `|B|=3`. L’égalité est un cas critique apériodique ; la structure est renvoyée au théorème de Kemperman. La référence et les conditions détaillées de son théorème doivent rester sous citation et être vérifiées sur la source primaire avant toute formulation plus forte. Le test opératoire QP (décomposition en morceaux périodiques et résiduels avec condition de disjonction) est **plus faible** que la décomposition récursive de Kemperman ; il est vérifié exhaustivement seulement dans les domaines finis énumérés. Retirer l’affirmation antérieure « tous quasi-périodiques » comme classification générale.

### 12.8 Corollaire p=23 — correction de l’hypothèse

L’énoncé « toute configuration concurrente de trois actifs distincts a un niveau ≥2 si `n≤9` » est faux sans condition supplémentaire. Contre-exemple : `V={v_0}`, donc `L=∅`, et trois actifs de vitesses distinctes concourant en `(t_0,v_0)` ont `D_1=D_2=D_3={t_0}`, donc `|T|−n=0`.

La conclusion démontrée est :

`p=23, L≠∅, n≤9  ⇒  |T|−n≥2`.

En effet, un niveau ≤1 impose `c_B=1` et `|H|≥3`; dans `Z_22`, cela impose `|H|≥11`, puis `|L|≥10`, contradiction avec `n≤9`. La condition `L≠∅` est également requise pour définir le stabilisateur de `L+B` dans l’argument Kneser.

### 12.9 Résultats finis A* conservés

Les résultats suivants sont conservés comme **vérifiés exhaustivement sur le domaine fini décrit par l’audit**, sans généralisation au-delà :

- les 44 directions non concurrentes minimisantes à `p=23`, supports 3, forment deux classes projectives : `V={1,13,22}` avec départs actifs `{0,15,20}`, et `V={0,1,20}` avec départs `{13,15,22}` ; distances `(1,2,2)`, `t_3=0`, `T_A=∅`, `|⋃D|=5=n+2`, trois croisements sur les trois résidus de `V` ; la paire à distance 1 partage un second instant de co-visite ;
- les 22 directions concurrentes minimisantes à `p=23` ont `V={1,15,20}` et relèvent de plusieurs descriptions de couples critiques ; retirer l’expression « cas de Kemperman le plus simple » ;
- les 32 directions concurrentes minimisantes à `p=17` ont `V={2,15}` et `|L|=1` ;
- les nombres 44/66 à `p=23`, coûts maximaux 453 (non concurrent) et 538 (concurrent), sont confirmés par le rapport d’audit ;
- le dénombrement des triangles inscrits à `p=23` donne 180 affectations, 12 satisfaisant le cocycle, dont 4 avec `n=3`, dont 2 au niveau 2. Le triangle est surdéterminé : le cocycle et l’alignement additionnel sont deux contraintes distinctes. Le caractère « accidentel/propre à A* » reste interprétatif.

La correction du tableau de synthèse antérieur est conservée : la ligne des 44 directions non concurrentes doit contenir les deux ensembles `V` indiqués ci-dessus. Les écritures différentes des rapports de vitesses modulo 23 sont des représentants congruents, non une divergence.

### 12.10 Lemme d’arcs — preuve promue

Sous `T≠∅`, les partitions dynamiques des fenêtres de longueur `k+1` ont une classe ordinaire de taille `N_k=Σ_i max(g_i−k,0)` et toutes les fenêtres contenant un instant spécial sont des singletons. Par conséquent

`L_k = binom(N_k,2)`.

La preuve repose sur le fait qu’une partition à un instant spécial contient une paire de vitesses différentes qui ne peut se rencontrer qu’à cet instant ; deux fenêtres spéciales distinctes ne peuvent donc avoir la même signature. Le cas `T=∅` reste traité séparément.

### 12.11 Registre de provenance et statuts computationnels

Le rapport reçu annonce six scripts d’audit ne réutilisant pas les modules audités, identité octet pour octet du corps `evaluate()` dans trois sources, empreintes SHA-256, exhaustivité sur les domaines listés, CSV régénérés identiques et graines fixées. Les résultats sont enregistrés avec les statuts suivants :

- **Démontré** : K, pseudométrique et bornes, filtration sous-additive corrigée, Johnson sous hypothèses, triangle, `C_k` pour `k≥2`, conséquences Kneser démontrées dans leurs domaines, corollaire `p=23` corrigé, lemme d’arcs.
- **Démontré sous citation** : borne de Kneser et structure de Kemperman, cette dernière restant à confronter à la source primaire pour ses hypothèses exactes.
- **Vérifié exhaustivement sur domaine fini** : balayages `A*`, directions `p=23`, familles Johnson testées, petites sommes dans `Z_16,Z_18,Z_22,Z_28` aux tailles indiquées, cas limites sur `F_7` et `F_5`.
- **Testé numériquement** : configurations synthétiques et appels au moteur avec graines fixes.

**Limite de provenance :** le texte d’audit, les scripts, CSV et empreintes ont été rapportés par l’utilisateur depuis Claude ; ils n’ont pas été joints à ce tour ni exécutés/inspectés par ChatGPT. L’audit mathématique des preuves écrites est distinct d’une reproduction informatique indépendante. Ne pas écrire que ChatGPT a reproduit les calculs.

### 12.12 Corrections retirées et questions ouvertes

Retirés/corrigés : composition des `Stab_j` sans `{id}` ; terminologie « quasi-groupe/groupe approximatif » ; exclusivité de la co-étoile ; géométrie `n≥3` sans vitesses distinctes ; `C_k` sans `k≥2` ; niveau 2 automatique pour `c_B=2,|H|=2` ; classification QP trop forte ; corollaire `p=23` sans `L≠∅` ; triangle inscrit prétendument déterminé par les seuls sommets ; « Kemperman le plus simple ».

Questions ouvertes prioritaires : (1) vérifier les hypothèses exactes du théorème de Kemperman sur la source primaire et compléter le critère récursif ; (2) rechercher des co-étoiles pour `A*` en support ≥4 ; (3) caractériser prédictivement les coïncidences cocycle/alignement de `p=23` ; (4) étudier une éventuelle propriété de recouvrement des `Stab_j` sans présupposer un groupe approximatif ; (5) relier directement les transports au profil d’arcs/coût ; (6) vérifier si le cas `k=0` et les conventions de coût infini doivent être inclus dans le moteur général.

**Conclusion de version 1.2 :** l’ossature mathématique K/Johnson/triangle/`C_k`/Kneser corrigé/arcs est promue selon les statuts ci-dessus. Les données propres à `A*` restent bornées aux domaines exhaustivement annoncés. Aucun lien physique, cosmologique ou théorie générale du vivant n’est inféré.