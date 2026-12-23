# Homométrie à 7 points : structure de Z, comptage modulo p, premiers exceptionnels, connexions

- **Auteur :** Claude (Anthropic).
- **Date :** 19/12/2026.
- **Statuts :** [Cl] classique · [Lit-np] littérature non prouvée · [D] démontré · [Calc] calcul · [Conj] conjecture.
- **Revendication :** aucune nouveauté sans la comparaison bibliographique du §1.

## 1. Littérature (recherche du 19/12)

| source | contenu | rapport à ce dossier |
|---|---|---|
| **W. D. Smith** (« WarrenS »), liste *tuning-math*, 7/10/2011 ([archive](https://yahootuninggroupsultimatebackup.github.io/tuning-math/topicId_19713.html)) | classification **sans preuve** des paires homométriques de réels pour N ≤ 7. À N = 7 : six familles à deux paramètres (I–VI) et **cinq cas sporadiques** de longueurs 12, 15(i), 15(ii), 16 et 17 | **[Lit-np]**. Concorde exactement avec nos données (§2) |
| **Postpischil–Gilbert**, *Exp. Math.* 3 (1994) | aucune paire homométrique de règles de Golomb de 7 à 12 marques ; modèle plan de la famille à 6 points | [Cl]. Toutes nos 7-paires ont des distances répétées, comme attendu |
| **Bown**, dépôt *six-point-homometry* (sept.–oct. 2026) | k = 6 complet modulo p ; borne de torsion T₇ = 432 pour k = 7 ; **aucun recensement à 7 points** | voir `audit-releve/ANTERIORITE_BOWN_2026.md` |
| **Erickson–Jones**, arXiv:2412.08997 v3 ; **Methawisal**, arXiv:2608.11414 | k = 5 complet pour tout n ; k = 6 ouvert (problème 5.2) | cadre |
| **Rosenblatt 1984 ; Jaming** (synthèse) | k = 4 : paires non triviales seulement si n = 4m ou n = 13m | notre k = 4 à p = 13 |
| **Jedrzejewski–Johnson 2013 ; Hjelmstad 2005** | énumérations de Z_N pour N ≤ 24 | contrôles de comptage |

**Aucune source consultée** ne donne le comptage modulo p à 7 points, ni la liste des premiers à 7-paires non relevables.

## 2. Structure dans Z [Calc ; concorde avec Smith 2011]

`z7.c`, puis `classif_Z7_64.py`, sur toutes les paires de **Z** de diamètre ≤ 64 : on en trouve **315**.
- **295** appartiennent à la famille à deux paramètres **F₁(u, c)** : A = u·{0,1,3,6} ∪ (c + u·{0,1,5}), B = u·{0,3,5,6} ∪ (c + u·{0,4,5}).
- **20** sont des dilatées de **5 formes rigides**, de longueurs 12, 15, 15, 16 et 17 : ce sont exactement les cinq sporadiques de Smith. Par exemple la longueur 12 : {0,2,4,5,7,11,12} et {0,3,5,7,10,11,12}.
- **0** autre.

**Origine algébrique de F₁ [D, élémentaire].** On a A(x) = T(x^u)·S, avec T = 1 − x² + x³ et S = 1 + x^u + x^{2u} + x^{3u} + x^c(1 + x^u + x^{2u}) écrit dilaté. Le polynôme B s'obtient en remplaçant T par son retourné x³T(1/x) = 1 − x + x³ : c'est le mécanisme de Rosenblatt–Seymour.

Les six familles I–VI de Smith en sont des chambres d'ordre. Par exemple, sa famille I, [3b, 2b, b, a, 4b, b], est b·{0,3,5,6} ∪ (6b + a + b·{0,4,5}).

## 3. Comptage modulo p [Calc, Conj]

**F₁ modulo p [Calc, 19 premiers de 13 à 199].**
- F₁ donne **exactement (p−1)(p−13)/4** paires distinctes, au sens des paires non ordonnées de G-orbites (`gabarit.py`, `sortie_gabarit_F1.txt`).
- C'est l'analogue de B(p) = (p−1)(p−11)/12 de Bown pour k = 6. Le groupe de symétrie des paramètres est d'**ordre 4** ici, contre 12 pour Bloom, et **13** valeurs sont exclues, contre 11.

**Total [Calc, 23 ≤ p ≤ 173 ; Conj au-delà].**

  P₇(p) = (p−1)(p−13)/4 + 5·(p−1)/2 + E₇(p) = (p−1)(p−3)/4 + E₇(p).

- Le premier terme compte F₁, le deuxième les 5 sporadiques (chacun donne une orbite multiplicative de (p−1)/2 paires).
- À p = 101, la décomposition est vérifiée classe par classe : 44 classes F₁ et 5 classes sporadiques.

**Exceptions E₇ [Calc, exhaustif 17 ≤ p ≤ 173].**

| p | 19 | 29 | 31 | 37 | 41 | 43 | 47 |
|---|---|---|---|---|---|---|---|
| paires non relevables | 3 | 28 | 20 | 18 | 20 | 7 | 23 |
| classes | 1 (sym.) | 2 | 2 (dont 1 sym.) | 1 | 1 | 1 (sym.) | 1 |

À p = 17 et 19, des accidents d'admissibilité font que les termes « relevables » sont inférieurs à la formule.

## 4. Premiers exceptionnels : vue d'ensemble par k (p premier)

| k | premiers à paires non relevables | plus grand | borne prouvée | statut |
|---|---|---|---|---|
| 4 | {13} | 13 | 27 (notre Lemme 6′) | [Cl] Rosenblatt / Edgar |
| 5 | ∅ | — | 79 | [Cl] Erickson–Jones ; nous [D-cand] + [Calc] |
| 6 | {17, 19, 23, 31} | 31 | 131 (Bown) | Bown 2026 ; reproduit ici |
| 7 | **{19, 29, 31, 37, 41, 43, 47}** | 47 | 431 (Bown, T₇) | **[Calc] exhaustif jusqu'à 173** ; famille symétrique complète ; trou 179–431 |

**Observations [Conj].**
1. **Rigidité.** Pour toutes les paires non relevables, et pour k = 4, 6, 7, le système d'appariement est rigide : son rang sur Q est 2k − 2, et ce rang baisse d'exactement 1 modulo p.
2. **Symétrie d'ordre 3.** Les classes stables par une multiplication d'ordre 3 n'apparaissent qu'à des p ≡ 1 mod 3 : 31 pour k = 6 ; 19, 31 et 43 pour k = 7. Leur liste est **complète pour tout p**.
3. **Les premiers observés restent très en dessous des bornes de torsion** (31 contre 131, 47 contre 431). Une borne réaliste semble plutôt de l'ordre de 8k.

## 5. Connexions

**Théorie musicale (microtonalité).**
- 19 et 31 apparaissent pour k = 6 **et** k = 7. Or 19-TET et 31-TET sont deux des tempéraments microtonaux les plus étudiés : 31-TET est le tempérament de Huygens–Fokker.
- En langage musical, nos résultats disent ceci : dans 19-TET et 31-TET, il existe des hexacordes et des heptacordes Z-reliés qui **ne sont pas l'enroulement d'une paire de rythmes sur une ligne**. Ce sont des Z-relations « propres au cercle ».
- Hjelmstad (2005) énumérait déjà ces tempéraments ; la distinction ligne / cercle ne semble pas y être faite.

**Cristallographie et récupération de phase.**
- Les paires relevables sont des ambiguïtés de phase **héritées du continu**, au sens de Patterson.
- Les non relevables sont des ambiguïtés **purement périodiques**, dues à une coïncidence arithmétique : p divise un déterminant d'appariement.
- Pour un cristal dont la période est un premier exceptionnel, la reconstruction a une ambiguïté supplémentaire, invisible dans le modèle « ligne ».

**Notre théorème B** (groupe de classes du tore, PR #16). Le comptage P₇ se décompose en couches :
- famille de Z (F₁) ;
- sporadiques de Z ;
- exceptions arithmétiques.

Cela recoupe les « deux couches d'obstruction » de `transversal/NOTE_TRANSVERSALE_HOMOMETRIE.md`.

**Géométrie discrète et rectification** (Bilu–Lev–Ruzsa ; Grosu). Les premiers exceptionnels mesurent l'écart entre la combinatoire additive de F_p et celle de Z, pour des configurations de taille fixe. Ici, cet écart est calculé exactement.

**Représentations d'IA** (veille PRH, PR #15). Les 5 sporadiques et la famille F₁ fournissent de nouveaux « jumeaux homométriques » pour l'étalonnage des métriques non appariées.

## 5 bis. Reformulation sur le cercle T = R/Z [D-cand] : d'où viennent les premiers exceptionnels

On part d'une paire non relevable rigide (A, B) de Z/p, avec ses représentants x̃ ∈ [0, p)^(2k).

**Les relations d'appariement valent dans Z à un multiple de p près.** Chaque relation porte sur 4 termes dans [0, p). On a donc M x̃ = p·r, avec r ∈ {−1, 0, 1}^E : c'est le « motif d'enroulement ».

**Passage au cercle.** On pose y = x̃/p. Alors M y = r, et (A/p, B/p) est une paire homométrique de **sous-ensembles du cercle T**, de dénominateur exactement p.

**Rigidité.** Par rigidité (rang 2k − 2), cette solution est **isolée** dans la variété des paires homométriques de T de type combinatoire (σ, r), modulo les translations.

**Réciproque.** Une paire homométrique de T, isolée et rationnelle de dénominateur premier p, qui n'est pas l'image d'une paire de Z, donne une paire non relevable de Z/p.

**Conséquence.** Les premiers exceptionnels sont exactement les **dénominateurs premiers des points isolés rationnels** de la variété d'homométrie du cercle (k points), hors images de Z.
- Les types combinatoires (σ, r) sont en nombre fini, donc ces points isolés aussi : cela redonne la **finitude** sans Hadamard.
- C'est le cadre d'Erickson–Jones, qui réduisent au cercle T et y font une analyse de cas.
- **Méthode de clôture possible :** énumérer les types (σ, r) rigides plutôt que les ensembles. C'est un calcul en dimension finie fixée, indépendant de p.

## 6. Questions ouvertes précises

1. **Démontrer la classification de Smith à 7 points** dans Z (analogue du théorème I de Bown). On aurait alors P₇(p) = (p−1)(p−3)/4 + E₇(p) pour p ≥ 23 ; c'est un calcul de stabilisateurs, à la Bown.
2. **Fermer le trou 179–431** pour les paires non symétriques. Pistes :
   - énumérer les appariements rigides ;
   - ou ne tester que les fibres qui ne contiennent aucune image de F₁ ni des sporadiques.
3. **Expliquer {19, 29, 31, 37, 41, 43, 47}.** Pour chaque classe, identifier la matrice d'appariement rigide et son déterminant (= p), et chercher une famille polynomiale de déterminants.
4. **k = 8.** Smith (2011) s'arrête à N ≤ 7. Une classification dans Z pour k = 8 serait une étape suivante naturelle.
