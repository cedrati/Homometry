# PR-16 — Dualité des directions, petites unions et rigidité affine

**Version 1.0 — 16 décembre 2026**  
**Statut global :** programme de recherche en consolidation.  
**Statut d'audit :** preuves algébriques/combinatoires rapportées et résumées ci-dessous ; balayages et contrôles numériques rapportés depuis les fichiers de Claude, non reproduits indépendamment ici.  
**Dépendance :** module 30, PR-16 — raffinement dynamique, collisions ponctuelles et signatures de gaps.

## 0. Résultat d'ensemble et portée de nouveauté

PR-16 dispose maintenant de deux représentations complémentaires :

1. une représentation dynamique par les partitions observées au fil du temps, les temps de collision `T(w)` et les profils d'arcs `Γ(w)` ;
2. une représentation statique par un ensemble de points du plan affine `AG(2,p)`, dont les directions déterminées sont exactement les temps de collision, à un signe et à la direction verticale près.

La dualité entre collisions affines et directions déterminées est une reformulation classique de géométrie finie. Les théorèmes de Rédei–Szőnyi et les polynômes de Rédei appartiennent à la littérature existante. Les résultats propres à PR-16 sont les caractérisations et identités obtenues pour la configuration contrainte issue de `A*`, notamment le comptage `N−Col−Par`, le théorème M sur le cas minimal `|T|=|V|`, le filtre exact sur les rapports de vitesses, et l'optimisation en deux étapes classe projective puis dilatation.

**Conclusion de nouveauté :** il existe des théorèmes généraux dans le cadre formel étudié, mais aucune « nouvelle loi universelle » au sens d'une loi fondamentale nouvelle en mathématiques n'est établie à ce stade. La nouveauté bibliographique des théorèmes spécifiques doit être vérifiée par une recherche de littérature ciblée et une comparaison des énoncés.

## 1. Cadre et conventions

Soit `p` un nombre premier, `a=(a_i)` une configuration dans `F_p`, et `w=(w_i)` une direction de vitesses. Les trajectoires sont `x_i(t)=a_i+t w_i`.

Les indices inactifs ont `w_i=0`. On note `V` l'ensemble **sans répétition** des résidus inactifs, `n=|V|`, et `I` l'ensemble des indices actifs. Pour chaque indice actif, le point dual est `P_i=(w_i,a_i)`.

Il faut distinguer :

- `S(w)`, ensemble des points géométriques distincts `P_i` ;
- la famille des points indexés, ou de manière équivalente une fonction de multiplicité `ω(P)`.

La suppression des répétitions est licite pour compter les directions déterminées et `T(w)`, mais elle ne conserve pas à elle seule la partition indexée des coordonnées : deux indices correspondant au même point dual restent deux indices dans l'observation et forment une collision permanente. Toute traduction de `F_w(t)` en géométrie doit donc conserver les étiquettes ou les multiplicités.

## 2. Théorème D — dualité entre collisions et directions

Pour deux points distincts `P_i=(w_i,a_i)` et `P_j=(w_j,a_j)`, les trajectoires collisionnent à l'instant `t` si et seulement si

`a_i+t w_i = a_j+t w_j`,

ce qui équivaut à dire que `P_i,P_j` appartiennent à une même droite de pente `−t` dans `AG(2,p)`.

Ainsi `T(w)` est l'opposé de l'ensemble des pentes non verticales déterminées par `S(w)`. Si `n≥2`, les points inactifs distincts sont tous sur la verticale `x=0`, donc la direction verticale est déterminée et

`|T(w)| = |Dir(S(w))| − 1`.

La partition observée à un instant `t` est la partition des indices par les droites de pente `−t`, avec conservation des multiplicités `ω`.

**Statut : D**, démonstration directe par l'équation de collision.  
**Validation rapportée :** égalité entre le nombre de directions non verticales et `|T|` sur 1 527 288 directions (supports 2 et 3, p=17,19,23,29), sans reproduction indépendante ici.

## 3. Théorème C — identité exacte de comptage

On travaille avec les points géométriques distincts. Soient `k` le nombre de points actifs distincts, `n=|V|`, et `N=nk+N_II` le nombre de paires de points de coordonnées horizontales différentes, où `N_II` compte les paires d'actifs de vitesses différentes.

Pour chaque direction non verticale `t`, soit `q_t` le nombre de droites parallèles de pente `−t` qui contiennent au moins deux points de `S`. Pour chaque telle droite `ℓ`, soit `r_ℓ=|ℓ∩S|`. Posons

`Col = Σ_t Σ_{ℓ : r_ℓ≥2} (C(r_ℓ,2)−1)`,

`Par = Σ_t (q_t−1)`.

Alors

`|T| = N − Col − Par`.

**Preuve.** Pour une direction `t`, le nombre de paires de points qui déterminent cette direction est `e(t)=Σ_ℓ C(r_ℓ,2)`. Le nombre de droites occupées dans cette classe de parallélisme est `q_t`. On a

`e(t)−1 = Σ_ℓ(C(r_ℓ,2)−1) + (q_t−1)`.

En sommant sur les directions, `N=Σ_t e(t)` et le nombre de directions est `|T|=N−Σ_t(e(t)−1)`, d'où l'identité.

Interprétation : `Col` mesure l'excès de paires absorbées par des colinéarités (au moins trois points sur une droite) ; `Par` mesure l'excès de droites de collision distinctes partageant une même direction. Minimiser `|T|` équivaut exactement à maximiser `Col+Par`, à `N` fixé.

**Statut : D**, identité de comptage générale pour cette configuration. **Validation rapportée :** 100 % des directions des balayages mentionnés.

## 4. Bornes générales et résultats additifs cités

Pour `n≥1`, un point actif voit chacun des `n` résidus inactifs dans un temps distinct, donc `|T|≥n`.

Pour une classe de vitesse `μ`, l'ensemble `T` contient la dilatation de `V−A_μ`; Cauchy–Davenport donne

`|T| ≥ min(p, |V|+|A_μ|−1)`

lorsque `A_μ` désigne l'ensemble des ordonnées actives distinctes de cette classe.

Pour un ensemble de points non collinéaire `U⊂AG(2,p)` de taille `1<|U|≤p`, le théorème de Rédei–Szőnyi donne au moins `(|U|+3)/2` directions. Dans notre configuration, si `n≥2` et qu'il existe un point actif, `S` n'est pas collinéaire : les points inactifs distincts occupent `x=0`, tandis que les points actifs ont `x≠0`. La borne sur `|Dir(S)|` devient une borne sur `|T|` après retrait de la direction verticale. Pour les tailles observées (`|S|≤7`), elle est dominée par `|T|≥n` dans les cas usuels rapportés.

**Vosper (cité).** Si `|V|,|A|≥2` et `|V−A|=|V|+|A|−1≤p−2`, alors `V` et `A` sont des progressions arithmétiques de même raison. L'hypothèse `|A|≥2` est essentielle ; pour `|A|=1`, l'égalité de Cauchy–Davenport est automatique.

**Hamidoune–Rødseth (cité, référence primaire à compléter).** Un résultat de type « Vosper + 1 » est rapporté pour `|V|,|A|≥3` et `7≤|V−A|=|V|+|A|≤p−4`, donnant des progressions de longueurs augmentées d'une unité. Aucune application décisive à `A*` n'est identifiée dans les cas testés ; ne pas promouvoir cette citation avant vérification bibliographique primaire.

**Freiman.** Les hypothèses des versions citées ne sont pas satisfaites par les petits premiers et petites configurations de cette campagne ; ne pas invoquer Freiman comme outil déjà appliqué. Avec au plus trois actifs, Cauchy–Davenport et Vosper couvrent le cas additif simple d'une seule classe de vitesse, mais pas toute la géométrie multi-vitesses.

## 5. Théorème M — caractérisation du cas minimal `|T|=|V|`

Supposons `n=|V|≥2` et au moins deux points actifs géométriquement distincts. Pour un point actif `P=(w_P,a_P)`, posons

`D_P = w_P^{-1}(V−a_P)`.

Alors `D_P⊂T` et `|D_P|=n`. Par conséquent `|T|=n` si et seulement si tous les `D_P` coïncident et tous les croisements entre points actifs distincts appartiennent à cette valeur commune.

Pour chaque paire de points actifs distincts `P,Q`, cela équivaut aux trois conditions :

1. `w_P≠w_Q` ;
2. l'application affine `φ_PQ(x)=a_Q+(w_Q/w_P)(x−a_P)` préserve `V` ;
3. le point fixe `f_PQ=(w_P a_Q−w_Q a_P)/(w_P−w_Q)` appartient à `V`.

**Preuve.** Si `|T|=n`, les inclusions `D_P⊂T` et `|D_P|=n` imposent `D_P=T` pour chaque actif. Deux vitesses égales mais deux points distincts donneraient deux translatés distincts de `V` égaux, ce qui est impossible pour `0<n<p`. Si les vitesses diffèrent, l'égalité `D_P=D_Q` équivaut à `φ_PQ(V)=V`. Le temps de croisement est dans `D_P` si et seulement si la position commune, égale au point fixe de `φ_PQ`, appartient à `V`. La réciproque suit des mêmes implications.

**Cas à un seul point actif distinct :** `|T|=n` est automatique ; le critère par paires est vide et ne doit pas être présenté comme une condition non triviale.

**Corollaire de structure multiplicative.** Si `|T|=n` avec deux points actifs distincts, alors `V−f` est stable par multiplication par `r=w_Q/w_P`. Comme `r≠1`, `n−1` est un multiple de `ord(r)` dans `F_p*`. En particulier, `n=3` impose `r=−1`; `n=4` impose `ord(r)=3`, donc `3|(p−1)`.

**Statut : D**, sous les hypothèses indiquées. **Validation rapportée :** vérification dans les deux sens sur 1 527 288 directions.

## 6. Filtre exact par intersection de progressions

Pour `s≥1` et `r∈F_p*`, définissons

`I(r,s)=max_c |[0,s)∩(c+r[0,s))|`,

les intervalles étant interprétés cycliquement dans `F_p`.

Si `T(w)` est contenu dans un arc `J` de longueur `s`, alors, pour toute paire d'actifs `i,j`,

`|V| ≤ I(w_i/w_j,s)`.

En effet, chaque trajectoire active doit visiter tous les résidus de `V` dans la fenêtre `J`, donc `V⊂x_i(J)∩x_j(J)`. Après normalisation, la taille de l'intersection est bornée par `I`.

C'est un filtre exact sur les rapports de vitesses, sans hypothèse de relèvement entier. Les tableaux numériques rapportés montrent que les rapports admissibles se resserrent pour les petits `s` et les grands `|V|` ; les rapports `±1, ±2, ±1/2` dominent les binomiales de petit `|T|`, tandis que des rapports plus exotiques apparaissent lorsque `s` augmente.

**Statut : D** pour le lemme ; **E rapporté** pour les tables et les 958 paires testées.

## 7. Rôle des croisements actif-actif

Un croisement entre deux actifs de vitesses différentes :

- crée un temps nouveau si aucune autre paire ne détermine cette direction ;
- est absorbé par colinéarité si la droite de croisement passe par un point inactif (position commune dans `V`) ;
- est absorbé par parallélisme si une autre paire disjointe détermine la même direction.

Avec deux points actifs distincts seulement, l'absorption par parallélisme est impossible : toute autre paire de même direction partage un des deux actifs. Un croisement est alors absorbé si et seulement s'il tombe sur un résidu inactif.

**Statut : D** pour le cas support 2 ; **E rapporté** pour la répartition des mécanismes sur les balayages.

## 8. Maximisation en deux étapes : classe projective puis dilatation

On a `T(λw)=λ^{-1}T(w)`. Le cardinal `|T|` et la propriété « `T` est une progression arithmétique » sont invariants de classe projective ; la disposition cyclique des temps et donc le coût peuvent varier avec `λ`.

Pour une classe projective `[w]`, notons `X` un représentant de `T(w)` et

`κ*(X)=max_{λ∈F_p*} C(Γ(λX))`.

Alors la maximisation globale se décompose en :

1. choisir une classe avec `|T|` petit (maximiser les coïncidences de directions, donc `Col+Par`) ;
2. choisir la dilatation qui groupe le mieux `T`, idéalement en une progression.

La borne `C≤C(p−|T|+1,3)` est atteinte si et seulement si `T` est une progression dans le domaine non dégénéré du théorème projectif ci-dessous.

**Statut : D** pour l'invariance et la décomposition ; **E rapporté** pour les exemples numériques (dont p=29, support 3, coûts différents dans une même classe projective).

## 9. Corrections et hypothèses exactes des théorèmes de coût

Posons `m=p−|T|` et supposons `T≠∅`.

- `E1 : C(Γ)≤C(m+1,3)` pour tout `m`. L'égalité caractérise le profil à un seul arc si `m≥3`. Pour `m=2`, les profils `(2)` et `(1,1)` ont tous deux coût 1 ; pour `m≤1`, les cas sont dégénérés.
- `E2 :` si le profil n'est pas binomial, alors `C(Γ)≤C(m+1,3)−C(m−1,2)` pour `m≥2`. L'égalité caractérise `(m−1,1)` si `m≥5`. Exceptions : `m=4`, ex æquo `(3,1)` et `(2,2)` ; `m=3`, ex æquo `(2,1)` et `(1,1,1)` ; `m=2`, la borne coïncide avec le coût du profil binomial.
- `E3 : C(Γ)≥C(p−span(T)+1,3)`, avec égalité caractérisée par le profil binomial pour `m≥2`.

Les ex æquo de `m=3` sont rapportés comme effectivement réalisés dans la campagne `p=17`, support 3.

## 10. Lemme P et théorème projectif complet

Pour une progression cyclique `P⊂F_p` de longueur `L`, si `2≤L≤p−2`, ses seuls pas sont `δ` et `−δ`. Pour `L∈{0,1,p−1,p}`, tout élément non nul est un pas.

En conséquence, si `s=|T(w)|` :

- si `2≤s≤p−2`, la classe projective `[w]` contient une direction binomiale si et seulement si `T(w)` est une progression ; dans ce cas il existe exactement deux représentants binomiaux, `δw` et `−δw`, opposés l'un de l'autre ;
- si `s∈{1,p−1}`, toutes les dilatations non nulles de la classe sont binomiales.

**Statut : D** selon la preuve par comptage des couples de points dans une progression ; **E rapporté** pour les 88 cas de vérification aux premiers étudiés. Dans les données PR-16, `4≤s≤15≤p−2`, donc seul le premier cas intervient.

## 11. Règles d'arrêt exactes pour la maximisation

Avec `τ=|T|`, posons `B(τ)=C(p−τ+1,3)` et `M` le meilleur coût effectivement trouvé.

- Pour obtenir seulement la valeur maximale : arrêt au premier `τ` tel que `B(τ)≤M`.
- Pour retrouver toutes les directions maximisantes : arrêt au premier `τ` tel que `B(τ)<M`, après examen de toutes les directions de niveaux `|T|<τ`.
- À un niveau `τ`, si `M` dépasse la borne du second profil non binomial, seules les directions binomiales peuvent atteindre `M`; il suffit alors de tester la contiguïté de `T`.
- `|T|` étant constant sur une classe projective, on peut calculer `|T|` sur un représentant, puis examiner les dilatations seulement pour les classes retenues.

Les règles et proportions d'élagage annoncées ont été testées sur les huit combinaisons p/support. Elles restent des résultats numériques rapportés tant que le code et les données ne sont pas reproduits indépendamment.

## 12. Résultats propres à `A*`

Configuration : `A*=(0,1,15,36,66,70,91)` modulo `p`.

### 12.1 Minima de `|T|`

| p | support | min `|T|` | écart à `|V|` | mécanisme rapporté |
|---:|---:|---:|---:|---|
| 17 | 2 | 4 | 0 | fusion d'actifs |
| 17 | 3 | 4 | 2 | colinéarités, `Col=5` |
| 19 | 2 | 5 | 0 | fusion d'actifs |
| 19 | 3 | 6 | 2 | colinéarités et parallélismes |
| 23 | 2 | 5 | 0 | fusion d'actifs |
| 23 | 3 | 5 | 1 | colinéarités |
| 29 | 2 | 7 | 2 | colinéarité et parallélisme |
| 29 | 3 | 6 | 2 | `Col=4`, `Par=4` |

Les 72 directions rapportées avec `|T|=|V|` ont toutes un seul point actif géométrique distinct ; aucune n'a deux points actifs distincts. Cela indique, pour les sous-ensembles `V` de cette configuration et les premiers testés, l'absence des similitudes affines non triviales requises par le théorème M.

### 12.2 Maximiseurs du coût

| p | support | `|T|` du maximum | profil / niveau | mécanisme rapporté |
|---:|---:|---:|---|---|
| 17 | 2 | 5 | binomial | une droite à 3 points |
| 17 | 3 | 5 | binomial | une droite à 3 points |
| 19 | 2 | 6 | quasi-binomial `(12,1)` | colinéarité + parallélisme |
| 19 | 3 | 6 | binomial | une seule vitesse |
| 23 | 2 | 6 | quasi-binomial `(16,1)` | une seule vitesse |
| 23 | 3 | 7 | quasi-binomial `(15,1)` | une vitesse ou colinéarité |
| 29 | 2 | 7 | niveau 3 `(20,1,1)` | colinéarité + parallélisme |
| 29 | 3 | 6 | binomial | colinéarités + parallélismes |

Observation commune aux huit cas : aucun croisement actif-actif des directions maximisantes ne crée de temps nouveau ; les croisements sont absents ou tombent sur `V`. **C'est une observation propre à `A*` et aux quatre premiers étudiés, pas un théorème général.**

## 13. Programme ouvert : le niveau `|T|=|V|+1`

Le théorème M caractérise le premier niveau de rigidité `|T|=|V|`. Le prochain objectif est de classifier `|T|=|V|+1` : presque-coïncidence des ensembles `D_P`, défaut d'une unité dans leur recouvrement, ou croisements actifs créant exactement un temps supplémentaire.

Questions :

1. Quelles configurations de `V` et quels stabilisateurs affines permettent un défaut de recouvrement exactement égal à un ?
2. Peut-on décomposer ce défaut en une contribution de translation, de dilatation et de croisements actif-actif ?
3. Existe-t-il un analogue du théorème M, avec une classification finie des exceptions ?
4. Quelle part de la classification dépend de `A*`, et quelle part vaut pour tout sous-ensemble `V⊂F_p` ?

## 14. Polynôme de Rédei : formulation algébrique à tester

Pour l'ensemble géométrique distinct `S={(w_P,a_P)}`, définir

`R_S(X,T)=∏_{P∈S}(X−a_P−T w_P)`.

Pour un paramètre `T=t`, deux facteurs ont la même racine si et seulement si les points correspondants sont sur une même droite de pente `−t`. Ainsi, pour les points distincts, `t∈T(w)` si et seulement si `R_S(X,t)` possède une racine multiple, c'est-à-dire si son discriminant en `X` s'annule :

`Disc_X R_S(X,t)=0`.

Cette formulation est une traduction algébrique directe à partir de la définition. Elle ouvre une voie d'étude des multiplicités, des facteurs et des degrés des coefficients. Les multiplicités d'indices dupliqués doivent être conservées séparément pour reconstruire les partitions indexées ; elles ne doivent pas être confondues avec les points distincts dans le discriminant géométrique.

**Statut : P** pour l'usage de ce polynôme comme outil de classification dans PR-16 ; la correspondance « discriminant nul ⇔ direction de collision » est une conséquence algébrique directe, mais aucune classification nouvelle par factorisation n'est encore obtenue.

## 15. Références et limites bibliographiques

- Gábor Somlai (2024), *A new proof of Rédei’s theorem on the number of directions*, Archiv der Mathematik 122, 575–580, DOI `10.1007/s00013-024-01979-x`. Présente le cadre des directions et rappelle la borne de Szőnyi pour les ensembles non collinéaires de taille `k≤p` : au moins `(k+3)/2` directions.
- Chi Hoi Yip (2021), *On the Directions Determined by Cartesian Products and the Clique Number of Generalized Paley Graphs*, INTEGERS 21, Article A51. Rappelle explicitement la définition des directions déterminées et l'extension de Rédei par Szőnyi pour `|U|≤p`; développe ensuite les cas de produits cartésiens.
- Les références primaires exactes de Vosper et Hamidoune–Rødseth doivent être consignées dans la bibliographie vivante avant toute revendication de vérification bibliographique complète.

**Limite de nouveauté :** la dualité, la théorie des directions déterminées et la méthode des polynômes de Rédei sont connues. Le travail propre à PR-16 est la spécialisation aux configurations `P_i=(w_i,a_i)`, l'identité de comptage et les caractérisations de rigidité et d'optimisation dérivées. Une recherche de littérature sur ces énoncés précis reste nécessaire avant de revendiquer leur originalité.

## 16. Provenance des expériences et protocole d'audit

Les chiffres des sections 2, 5, 6, 8, 10, 11 et 12 proviennent des rapports et fichiers de Claude transmis par l'utilisateur. Ils ne sont pas des exécutions indépendantes réalisées dans cette conversation.

Campagne : `p=17,19,23,29`, supports 2 et 3, `1 527 288` directions ; en incluant le support 1, le total précédent corrigé est `1 527 876`. Le décompte global `1 528 680` précédemment écrit était une erreur de synthèse arithmétique ; les comptes par support rapportés sont ceux qui conduisent à `1 527 876`.

Fichiers rapportés : `smallunions.py`, `structure_checks.py`, `theorem_M.py`, `converse.py`, `crossing_parity.py`, `smallunions_summary.csv`, `minimizers_geometry.csv`, `ap_intersection_table.csv`, `stopping_rules.csv`, `binomial_directions.csv`, `maximality_by_T.csv` et autres tables PR-16. Ils n'ont pas encore été chargés ni audités ici.

Avant promotion de E rapporté en E reproduit : obtenir les fichiers sources et CSV, figer les versions et paramètres, inspecter les conventions de points distincts/multiplicités, exécuter un moteur indépendant, tester les cas limites (`T=∅`, une seule vitesse, points actifs confondus, `m≤4`) et consigner tous les écarts.


## 17. Prolongement vers trois actifs

Le module 32 poursuit la représentation duale par la formule 3P, les triangles de transports affines et les stabilisateurs approximatifs `Stab_j(V)`. Les résultats à trois actifs restent rapportés et non audités indépendamment. Les cas de vitesses égales doivent être traités sans attribuer artificiellement un centre de similitude. Voir `Dossiers/32_PR16_trois_actifs_stabilisateurs_k_actifs.md`.