# PR-16 — Littérature, conjecture r ≤ ℓ′+1, retour à A*

Statuts : **[D]** démontré ici ou dans une note antérieure, **[Cl]** classique (référence donnée), **[Conj]** conjectural, **[Calc]** calculé (script en annexe). Aucun résultat [Calc] n'est promu en théorème.

evaluate() n'a pas été modifié. Pour A*, on reste sur p ∈ {17, 19, 23, 29}.

---

## 1. Positionnement bibliographique

### 1.1 Le dictionnaire collisions ↔ directions [Cl]

On associe la droite x = a + w·t au point (w, a) du plan affine AG(2, p). Deux droites (w₁, a₁) et (w₂, a₂) avec w₁ ≠ w₂ se croisent au temps t = −(a₁ − a₂)/(w₁ − w₂). C'est, au signe près, la pente du segment qui joint les deux points.

Conséquences :
- T(M) est l'ensemble des **directions non verticales** déterminées par l'ensemble de points {(0, v) : v ∈ V} ∪ M.
- Les passifs sont alignés sur la droite verticale w = 0. Ils déterminent la direction verticale, qui n'est pas un temps.
- Le problème « combien de temps de collision au minimum » est donc le problème classique du **nombre de directions déterminées** (Rédei, Lovász–Schrijver, Szőnyi, Ball…). Voir le survey de Fancsali–Sziklai–Takáts, *Direction problems in affine spaces*.

### 1.2 Ce qui s'applique directement [Cl + dictionnaire]

**Rédei / Lovász–Schrijver.** Un ensemble de p points non alignés détermine au moins (p + 3)/2 directions. L'égalité caractérise le graphe de x^((p+1)/2) (Lovász–Schrijver).

**Szőnyi, petits ensembles, p premier** (survey, Thm 2.13). Un ensemble de k ≤ p points non alignés détermine au moins (k + 3)/2 directions.

Traduction. Soit N = n + (nombre d'actifs distincts) ≤ p.
- Si la configuration n'est pas un faisceau concourant (points non alignés), alors |T| ≥ (N + 3)/2 − 1 = (N + 1)/2. On retire 1 car la direction verticale est déterminée dès que n ≥ 2.
- Si n = 1 et que les actifs ont des pentes w deux à deux distinctes, on a |T| ≥ (N + 3)/2.
- Points alignés sur une droite non verticale : toutes les droites passent par un même point, et |T| = 1.

Ces bornes sont [Cl] modulo la traduction, qui est élémentaire. Les classes A* à |T| = 1 trouvées au §3 (support 5) sont exactement ce cas aligné.

**Critère projectivité → perspectivité** (utilisé dans le théorème P, note extremal/). Une projectivité entre deux ponctuelles distinctes qui fixe leur point commun est une perspectivité. C'est un résultat classique de géométrie projective (cf. Fishback 1969, cité dans l'article Wikipédia *Perspectivity*). Le théorème P (une chaîne de ≥ 3 droites est concourante ⟺ ses temps forment une ψ-orbite) en est une **application** ; la mise en forme en termes de temps de collision est la nôtre.

### 1.3 Ce que nous n'avons pas trouvé dans la littérature

Dans le langage des directions, un « actif libre » est **un point qu'on peut ajouter sans créer de nouvelle direction**.

La littérature étudie cette question pour les **grands** ensembles. Le théorème d'extension de Szőnyi (et Sziklai) dit qu'un ensemble de q − k points, avec k petit (de l'ordre de √q/2), qui détermine peu de directions se complète en un ensemble de q points qui n'en détermine pas davantage. Voir le survey, ainsi que *The number of directions determined by less than q points* (Thm 18, conjectures 20 et 21).

Notre régime est celui des **petits** ensembles : V plus quelques actifs, et |T| ≤ p − 2. Nous n'avons trouvé nulle part :
- la notion de rang de support d'un point ajoutable ;
- la décomposition en faisceaux / forêt d'épinglage ;
- la classification de l'égalité (étoile de Johnson, famille de Möbius B) ;
- R(p) = Θ(p).

Ceci reflète **l'état de notre recherche**, pas une certitude de nouveauté. Avant toute publication, il faudrait une vérification par un spécialiste du domaine (Szőnyi, Sziklai, Ball, Takáts).

### 1.4 Travaux voisins sans recouvrement

*Positional Identifiability from Pairwise Collision Data* (arXiv 2605.23073) étudie l'identifiabilité de positions à partir de données de collisions. Son cadre est différent du nôtre :
- trajectoires réelles et continues ;
- au plus une collision par instant ;
- pas de formule de temps de collision ;
- pas d'analyse de coût.

Le thème est proche, mais il n'y a pas de résultat commun.

Le Kneser non abélien (DeVos, *The Structure of Critical Product Sets*) avait été envisagé pour Φ(M). Les formes naïves ont été réfutées (note phi/), et il ne sert pas ici.

---

## 2. La conjecture r ≤ ℓ′ + 1

### 2.1 Rappel de ce qui est démontré [D]

**Théorème C** (note extremal/) : r ≤ ℓ′ + max(1, τ).

La conjecture équivaut donc à : **τ ≥ 2 ⇒ r ≤ ℓ′ + 1**. Ici τ est le nombre de composantes arborescentes de H contenues dans A₂.

### 2.2 Vérification exhaustive dans le modèle abstrait [Calc]

Le moteur est `rang.cpp`, mode `abstract`. La normalisation de M est sans perte de généralité, car les changements affines de t préservent V : on fixe V ∈ {{0}, {0, 1}, {0, 1, x}} et (1, 0) ∈ M.

On énumère toutes les configurations avec |M| ≤ k_max et |T| ≤ p − 2, et pour chacune tous les X libres hors de M. On calcule pour chaque X :
- un support minimal (par taille croissante) ;
- ℓ′ ;
- les épinglages, le graphe H et τ.

| domaine | couples (M, X) | τ = 1 | τ = 2 | max r − (ℓ′+1) quand τ = 2 | violations |
|---|---|---|---|---|---|
| p=11, n=1, \|M\|≤4 | 2 273 697 | 840 | 80 | **−1** | 0 |
| p=13, n=1, \|M\|≤4 | 5 863 420 | 2 928 | 96 | **−1** | 0 |
| p=11, n=2, \|M\|≤4 | 2 417 841 | 10 449 | 344 | **−1** | 0 |
| p=11, n=3, \|M\|≤4 | 9 273 411 | 155 227 | 4 548 | **−1** | 0 |
| p=7, n=1, \|M\|≤5 | 17 516 | 228 | 0 | — | 0 |
| p=7, n=2, \|M\|≤5 | 1 363 | 7 | 0 | — | 0 |
| p=7, n=3, \|M\|≤4 | 565 | 22 | 0 | — | 0 |

Contrôle de cohérence : on retrouve les 408 cas de rang 4 (p = 7, n = 1) du moteur Python antérieur.

Exemple typique avec τ = 2 : p = 11, V = {0}, M = {(1,0), (2,1), (3,0), (6,3)}, X = (2,10), avec r = 4 et ℓ′ = 4.

**Lecture.**
- Aucune violation.
- Plus fort : dès que τ = 2, on observe **r ≤ ℓ′**, soit une marge d'au moins 1.
- τ ≥ 3 n'apparaît jamais dans ces domaines.

### 2.3 Statut

La conjecture reste **[Conj]**. La forme renforcée suivante est également **[Conj]** :

> **(C⁺)** r ≤ ℓ′ + 1, et τ ≥ 2 ⇒ r ≤ ℓ′.

**Piste de preuve, non aboutie.** Soit B la réunion des actifs des composantes arborescentes de A₂.
- Les temps de T(B) non épinglés à l'intérieur de B restent dans l'ensemble des temps à couvrir.
- Il suffirait donc d'établir |T(B)| ≥ |B| + n − 1.
- Pour n = 1 et deux faisceaux, un décompte des croisements entre les deux faisceaux semble donner ≥ τ temps supplémentaires. Ce décompte utilise au plus min(s₁, s₂) croisements par droite verticale, plus les 2 temps de visite.
- Le cas général (argument de type Hall) **n'est pas écrit**, et nous ne le présentons pas comme démontré.

### 2.4 Sur A*, la question ne se pose pas [Calc + D]

Sur toutes les directions de A* calculées au §3, on trouve **τ ≤ 1** pour tout actif libre. Il n'y a qu'une poignée de cas τ = 1 (4, 28, 2 et 6 cas). Le théorème C donne alors directement r ≤ ℓ′ + 1 : sur ce domaine, la borne est un fait démontré, sans recours à la conjecture.

---

## 3. Retour au problème d'origine : le coût des directions de A*

### 3.1 Interprétation [D]

Rappel (phase arcs, démontré) : le coût de reconstruction d'une direction w ne dépend que de T(w) (lemme des arcs). Théorème E : coût ≤ C(p − |T| + 1, 3), avec égalité ssi T est un arc (instants consécutifs). *Erratum (voir COMPLEMENT §3) : la version antérieure disait « progression arithmétique », ce qui n'est juste qu'au niveau de la classe projective (théorème B de SYNTHESE_reciproque : la classe contient une direction binomiale ssi T est une progression).*

Pour un actif X (coordonnée i avec wᵢ ≠ 0), on a :

> **X libre** ⟺ T(M \ X) = T(M) ⟺ supprimer la coordonnée X de l'observation **ne change ni T, ni le coût, ni le spectre**.

L'observation de X est alors redondante. Son **rang** r est le nombre minimal d'autres actifs qu'il faut conserver pour qu'elle le reste.

**Corollaire [D]** (théorème C appliqué au support minimal A, qui vérifie T(A) ⊆ T(M)). Si X est libre de rang r et τ ≤ 1, alors

  |T| ≥ |T′| = n + ℓ′ ≥ n + r − 1,

donc **coût ≤ C(p − n − r + 2, 3)**.

Une redondance « profonde » (r grand) force donc beaucoup de temps de collision, et plafonne le coût. Inversement, une direction de coût maximal ne peut contenir que des redondances de petit rang.

### 3.2 Calcul exhaustif sur A* [Calc]

Le moteur est `rang.cpp`, mode `astar`. On parcourt toutes les classes projectives : pour un support donné, la première composante non nulle vaut 1. C'est légitime car T(λw) = λ⁻¹T(w), donc |T| et le coût sont invariants.

On prend p ∈ {17, 19, 23, 29} et des supports de 2 à 5. Les résidus de A* se confondent parfois mod p (par exemple 15 ≡ 66 et 36 ≡ 70 mod 17), d'où n < 7 − s dans certains cas.

| p | s | classes | % avec actif libre | \|T\| moyen avec / sans libre | rangs des actifs libres | \|T\| min (classes ; dont avec libre) |
|---|---|---|---|---|---|---|
| 17 | 2 | 336 | 0 | — / 7,88 | — | 4 (2 ; 0) |
| 17 | 3 | 8 960 | 1,52 | 8,22 / 10,11 | r=2 : 136 | 4 (2 ; 0) |
| 17 | 4 | 143 360 | 8,30 | 10,15 / 11,59 | 1:364, 2:2 868, 3:9 752 | 4 (12 ; 0) |
| 17 | 5 | 1 376 256 | 19,95 | 11,28 / 12,51 | 1:6 492, 2:68 567, 3:108 025, 4:135 620 | 1 (2 ; 2) |
| 19 | 2 | 378 | 0 | — / 8,76 | — | 5 (1 ; 0) |
| 19 | 3 | 11 340 | 0,67 | 7,58 / 11,04 | r=2 : 77 | 6 (26 ; 8) |
| 19 | 4 | 204 120 | 4,12 | 10,16 / 12,53 | 2:2 646, 3:6 091 | 5 (10 ; 0) |
| 19 | 5 | 2 204 496 | 9,76 | 11,58 / 13,42 | 1:7 775, 2:71 571, 3:75 558, 4:75 349 | 1 (1 ; 1) |
| 23 | 2 | 462 | 0 | — / 9,00 | — | 5 (1 ; 0) |
| 23 | 3 | 16 940 | 0,42 | 7,49 / 11,55 | r=2 : 74 | 5 (4 ; 3) |
| 23 | 4 | 372 680 | 1,79 | 10,20 / 13,27 | 2:2 356, 3:4 527 | 5 (16 ; 6) |
| 23 | 5 | 4 919 376 | 4,33 | 11,94 / 14,31 | 1:9 357, 2:65 895, 3:71 561, 4:76 276 | 1 (1 ; 1) |
| 29 | 2 | 588 | 0 | — / 9,89 | — | 7 (7 ; 0) |
| 29 | 3 | 27 440 | 0,25 | 8,74 / 12,43 | r=2 : 69 | 6 (1 ; 1) |
| 29 | 4 | 768 320 | 1,34 | 10,94 / 14,06 | 1:558, 2:2 559, 3:7 376 | 6 (2 ; 2) |
| 29 | 5 | 12 907 776 | 3,26 | 12,25 / 15,03 | 2:152 542, 3:134 553, 4:151 098 | 6 (51 ; 9) |

Autres résultats du même calcul :
- Aucune violation de r ≤ ℓ′ + 1 sur A* ; τ ≤ 1 partout.
- Cas d'égalité r = ℓ′ + 1 non triviaux (r ≥ 2) : 516 à p = 17, s = 5, et 1 494 à p = 29, s = 5. Tous les autres cas d'égalité ont r = 1.
- Le détail complet est dans `astar_libres.txt`, avec les histogrammes de |T|.

### 3.3 Ce que cela dit sur A* [Calc, lecture]

1. **La redondance est rare et se raréfie quand p croît.** À support 5, la proportion de classes avec un actif libre passe de 20 % (p = 17) à 3,3 % (p = 29). À support 2, il n'y en a jamais.
2. **La redondance va avec les directions coûteuses.** À p et s fixés, les classes qui ont un actif libre ont en moyenne 1,2 à 4,1 temps de collision de moins. D'après le théorème E, ce sont donc les directions à plafond de coût élevé. C'est cohérent avec le §3.1 : un actif libre est un actif qui n'ajoute pas de temps.
3. **Le rang maximal possible est atteint.** On observe r = s − 1 (tous les autres actifs nécessaires) pour s = 3, 4, 5 et pour chaque p. Le corollaire du §3.1 ne devient donc contraignant que pour les supports plus larges.
4. **Les minima de |T| ne sont pas tous redondants.** À s = 4 et p ∈ {17, 19}, les classes de |T| minimal (4, respectivement 5) n'ont **aucun** actif libre. Le coût maximal n'est donc pas expliqué par la seule redondance. Il vient de coïncidences de temps qui impliquent tous les actifs, par exemple, vraisemblablement, l'étoile concurrente M1 de la phase quatre actifs (lien non vérifié ici).
5. **|T| = 1 à support 5** (p = 17, 19, 23) : les 7 droites sont concourantes. C'est le cas aligné de Szőnyi, où tout actif est libre.

### 3.4 Ce qui reste ouvert pour le coût de A*

Nous ne savons toujours pas prédire, à partir de la seule géométrie (faisceaux, Möbius), **quelles** directions de A* atteignent le coût maximal. La borne du §3.1 et celle de Szőnyi sont des bornes inférieures sur |T|, donc des plafonds de coût. Elles ne sont atteintes que dans les configurations très structurées. Le pont manquant est un critère du type « T est une progression arithmétique » (cas d'égalité du théorème E) en termes des faisceaux. *Erratum (voir COMPLEMENT §3–4) : la caractérisation nécessaire et suffisante existait déjà (théorèmes A et B de SYNTHESE_reciproque) ; le complément en donne la lecture explicite pour les étoiles passives.*

---

## 4. Bilan

| énoncé | statut |
|---|---|
| collisions = directions non verticales | [Cl] |
| \|T\| ≥ (N+1)/2 hors faisceau concourant (N ≤ p) | [Cl] (Szőnyi) + traduction |
| théorème P (chaîne concourante ⟺ ψ-orbite) | [D], fondé sur [Cl] (projectivité → perspectivité) |
| r ≤ ℓ′ + max(1, τ), classification de l'égalité pour Q = ∅ | [D] (note extremal/) |
| r ≤ ℓ′ + 1 en général | **[Conj]**, aucune violation sur ~20 millions de couples |
| τ ≥ 2 ⇒ r ≤ ℓ′ | **[Conj]**, marge −1 observée partout |
| r ≤ ℓ′ + 1 sur A* (p ≤ 29, s ≤ 5) | [Calc] τ ≤ 1, puis [D] par le théorème C |
| X libre ⟺ coordonnée redondante pour le coût | [D] (lemme des arcs) |
| rang r, τ ≤ 1 ⇒ coût ≤ C(p−n−r+2, 3) | [D] |
| redondance rare, concentrée sur les directions coûteuses de A* | [Calc] |

## Annexe — fichiers

- `rang.cpp` : moteur C++ avec deux modes, `abstract p n kmax` et `astar p s`. Compilation : `g++ -O2 -o rang rang.cpp`.
- `abstrait.txt` : sortie des domaines abstraits du §2.2.
- `astar_libres.txt` : sortie A* complète (p = 17…29, s = 2…5).
- `resume_astar.py` : produit le tableau du §3.2 à partir de `astar_libres.txt`.
- `SHA256SUMS_final.txt`.

Sources :
- [Fancsali, Sziklai, Takáts — Direction problems in affine spaces (arXiv 1409.6960)](https://arxiv.org/pdf/1409.6960)
- [The number of directions determined by less than q points (arXiv 1407.5638)](https://arxiv.org/pdf/1407.5638)
- [Perspectivity — Wikipédia (critère projectivité/perspectivité, Fishback 1969)](https://en.wikipedia.org/wiki/Perspectivity)
- [DeVos — The Structure of Critical Product Sets (arXiv 1301.0096)](https://arxiv.org/pdf/1301.0096)
- [Positional Identifiability from Pairwise Collision Data (arXiv 2605.23073)](https://arxiv.org/pdf/2605.23073)
