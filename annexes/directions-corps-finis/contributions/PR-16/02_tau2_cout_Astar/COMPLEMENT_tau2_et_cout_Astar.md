# PR-16 — Complément : la conjecture pour τ ≤ 2, le coût réel des directions de A*, les étoiles passives

Statuts : **[D]** démontré, **[Cl]** classique, **[Conj]** conjectural, **[Calc]** calculé. Ce complément fait suite à `BILAN_LITTERATURE_CONJECTURE_ASTAR.md` et en corrige deux points (§3).

evaluate() est inclus tel quel (`evaluate_ref.inc`), sans modification. Les premiers restent p ∈ {17, 19, 23, 29}.

---

## 1. La conjecture r ≤ ℓ′ + 1 est démontrée pour τ ≤ 2

Notations de `extremal/EXTREMAL_ET_BORNES.md` §0 : support minimal A, T′ = T(A), pins, P1, Q, A₁, A₂, graphe H, τ.

Notations nouvelles :
- **U** est l'ensemble des instants de T′ épinglés par aucun actif ;
- **B** est la réunion des composantes-arbres de H contenues dans A₂.

On suppose **n < p**. C'est toujours le cas pour A* (n ≤ 7 < 17).

### 1.1 Décompte exact [D]

On a T′ = P1 ⊔ Q ⊔ U.

D'abord |P1| ≥ |A₁|, car chaque actif de A₁ a son propre instant de P1.

Ensuite |Q| = |E(H)| ≥ |A₂| − τ, pour la raison suivante :
- un sommet de A₂ n'est jamais isolé dans H : il épingle quelque chose (L1), et ce n'est pas dans P1 ;
- une composante de H qui touche A₁, ou qui contient un cycle, a au moins autant d'arêtes que de sommets de A₂ ;
- une composante-arbre contenue dans A₂ en a exactement une de moins.

Donc :

> **(★) |T′| ≥ r − τ + |U|, c'est-à-dire r ≤ ℓ′ + n + τ − |U|.**

La conjecture r ≤ ℓ′ + 1 découle donc de **|U| ≥ n + τ − 1**.

Le théorème C correspond au cas où l'on utilise seulement U ⊇ D_{Y₀} (|U| ≥ n).

### 1.2 Deux lemmes [D]

**(U1) U ⊇ D_Y pour tout Y ∈ A₂.**
- Par (L4), un instant de visite de Y n'est épinglé par aucun autre actif.
- S'il était épinglé par Y seul, il serait dans P1, donc Y ∈ A₁ : exclu.
- Il ne peut pas être dans Q, car aucune visite n'a lieu aux instants de Q (L3).

Les croisements non-arêtes entre deux membres de B sont aussi dans U. Ils ne sont pas dans Q, car une paire témoin unique épinglée par ses deux membres serait une arête. Ils ne sont pas dans P1, car l'épingleur appartiendrait à la paire et serait donc dans A₁.

**(U2) Des actifs de même ensemble de visites forment un faisceau concourant.**

Soit G_V le groupe des transformations affines x ↦ αx + β qui préservent V.
- Une translation x ↦ x + β (β ≠ 0) qui préserve V forcerait V à être une réunion de classes de F_p modulo ⟨β⟩ = F_p, donc V = F_p. C'est exclu par n < p.
- Le morphisme g ↦ α est donc injectif, et G_V s'identifie à un sous-groupe de F_p^*. Il est cyclique, engendré par un g₀.
- Si G_V ≠ {id}, tous ses éléments non triviaux ont le même unique point fixe x₀, celui de g₀. C'est classique pour un sous-groupe sans translation de AGL(1, p).

Soient maintenant Y et Z deux actifs avec D_Y = D_Z = D. Les applications affines t ↦ Y(t) et t ↦ Z(t) envoient D sur V. Donc g = Z ∘ Y⁻¹ est un élément de G_V, non trivial puisque Y ≠ Z.

Fixons Y₀ dans la classe, et soit t₀ l'instant où Y₀(t₀) = x₀. Tout membre Z = g_Z ∘ Y₀ de la classe vérifie Z(t₀) = g_Z(x₀) = x₀. **La classe est donc un faisceau passant par (t₀, x₀).**

Conséquence : si une classe compte au moins 3 droites, toutes ses paires se croisent au même instant t₀. Cet instant a alors au moins 3 paires témoins, et n'est pas dans Q. Une classe porte donc au plus **une** arête de H, et seulement si elle a exactement 2 membres.

### 1.3 Théorème C₂ [D]

> **τ ≤ 2 ⇒ r ≤ ℓ′ + 1.**

*Preuve.* Pour τ ≤ 1, c'est le théorème C.

Soit τ = 2. Alors B contient deux composantes-arbres d'au moins 2 sommets chacune, soit |B| ≥ 4 et au moins 2 arêtes.

Si tous les membres de B avaient le même ensemble de visites, B serait un faisceau d'au moins 4 droites (U2). Il ne porterait alors aucune arête, ce qui est contradictoire.

Il existe donc Y, Y′ ∈ B avec D_Y ≠ D_{Y′}. Ces deux ensembles ont n éléments chacun, donc |D_Y ∪ D_{Y′}| ≥ n + 1. Par (U1), on a |U| ≥ n + 1 = n + τ − 1, et (★) conclut. ∎

### 1.4 Le cas n = 1 [D]

Pour n = 1 (V = {0}), chaque actif Y visite 0 à un seul instant d_Y. Soit k le nombre de valeurs distinctes de d_Y quand Y parcourt B.

> **Si n = 1 et (k ≥ τ ou k = 2), alors r ≤ ℓ′ + 1. En particulier, n = 1 et τ ≤ 3 ⇒ r ≤ ℓ′ + 1.**

*Preuve.*

**Cas k ≥ τ.** Par (U1), on a |U| ≥ k ≥ τ = n + τ − 1.

**Cas k = 2.** B se partage en deux faisceaux P₁ (par (d₁, 0)) et P₂ (par (d₂, 0)), de tailles m ≤ M.
- Les arêtes vont de P₁ à P₂, car deux droites d'un même faisceau ne se croisent qu'en dᵢ, qui est un instant de visite. Chaque composante-arbre a donc un sommet dans chaque faisceau, d'où τ ≤ m.
- Une droite de P₁ est parallèle à au plus une droite de P₂, puisque les pentes d'un faisceau sont distinctes. Il y a donc au moins mM − m paires croisées.
- Parmi ces paires, |B| − τ = m + M − τ sont des arêtes. Les autres croisent hors de {d₁, d₂}, sinon l'une des droites visiterait 0 hors de son instant. Elles sont dans U par (U1).
- À un instant fixé t ∉ {d₁, d₂}, les droites de P₁ prennent des valeurs distinctes. Ces croisements forment donc un couplage, de taille au plus m.
- Ainsi |U| ≥ 2 + (mM − 2m − M + τ)/m.
- L'inégalité voulue |U| ≥ τ équivaut à (M − τ)(m − 1) ≥ 0, qui est vraie car τ ≤ m ≤ M.

Comme τ ≥ 2 impose k ≥ 2 (par U2), le cas τ ≤ 3 est couvert : soit k = 2, soit k ≥ 3 ≥ τ. ∎

### 1.5 Ce qui reste ouvert [Conj]

- **n = 1** avec 3 ≤ k < τ. Cela demande τ ≥ 4, donc r ≥ 8.
- **n ≥ 2** avec τ ≥ 3. Il faudrait |U| ≥ n + τ − 1, et le lemme (U2) ne donne que n + 1 directement.
- **La forme renforcée (C⁺)** : τ = 2 ⇒ r ≤ ℓ′. Sur les quatre témoins τ = 2 de `abstrait.txt`, on observe |U| = n + 2 (contrôle `tau2_controle.py`), ce qui donne exactement r = ℓ′. La preuve ci-dessus ne fournit que n + 1.

**Portée.** Les données (environ 20 millions de couples abstraits, et toutes les directions de A* à p ≤ 29 et s ≤ 5) n'ont **jamais** présenté τ ≥ 3. **Tous les cas calculés sont donc maintenant couverts par une preuve**, et non plus seulement par le calcul. La conjecture générale reste ouverte.

---

## 2. Coût réel des directions de A* [Calc]

**Correction de méthode.** Une première version de cette section évaluait le coût sur **un seul représentant** par classe projective. C'est faux, car le coût n'est pas invariant dans une classe : T(λw) = λ⁻¹·T(w) est une dilatation de T, et ses arcs changent. Seuls |T| et le statut « libre » sont des invariants de classe.

Les chiffres ci-dessous portent sur **toutes les directions** (p − 1 par classe).

Moteur : `astar_cout2.cpp`. Le coût de λw est obtenu par la formule fermée du profil d'arcs (démontrée, phase « profils d'arcs »). Cette formule est recontrôlée contre evaluate() inchangé sur le représentant de chaque classe : **0 écart sur 22 962 828 classes**.

### 2.1 Retirer un actif libre ne change rien

Moteur : `astar_cout.cpp`, evaluate() direct. Pour chaque actif libre X, on remplace ses coordonnées par une copie d'une autre coordonnée, ce qui équivaut à le supprimer de l'observation.

Résultat sur **1 249 692 retraits : 0 écart**, ni sur le coût ni sur le spectre complet.

C'est la confirmation numérique de l'énoncé [D] « X libre ⟺ coordonnée redondante » (lemme des arcs). Ce calcul n'en est pas la preuve.

### 2.2 Coût moyen et coût maximal, sur toutes les directions

| p | s | coût moyen avec / sans actif libre | rapport | coût max (directions ; dont avec libre) |
|---|---|---|---|---|
| 17 | 2 | — / 52,1 | — | 286 (2 ; 0) |
| 17 | 3 | 46,9 / 25,6 | 1,8 | 286 (2 ; 0) |
| 17 | 4 | 24,6 / 14,7 | 1,7 | 364 (2 ; 0) |
| 17 | 5 | 16,0 / 9,8 | 1,6 | 680 (32 ; 32) |
| 19 | 2 | — / 66,9 | — | 298 (2 ; 0) |
| 19 | 3 | 91,7 / 35,5 | 2,6 | 364 (2 ; 0) |
| 19 | 4 | 45,8 / 21,8 | 2,1 | 377 (4 ; 0) |
| 19 | 5 | 29,3 / 15,5 | 1,9 | 969 (18 ; 18) |
| 23 | 2 | — / 144,7 | — | 696 (2 ; 0) |
| 23 | 3 | 201,3 / 81,8 | 2,5 | 575 (4 ; 0) |
| 23 | 4 | 111,4 / 54,1 | 2,1 | 969 (2 ; 0) |
| 23 | 5 | 73,8 / 40,8 | 1,8 | 1 771 (22 ; 22) |
| 29 | 2 | — / 299,3 | — | 1 371 (2 ; 0) |
| 29 | 3 | 366,1 / 190,3 | 1,9 | 2 024 (2 ; 2) |
| 29 | 4 | 246,7 / 142,0 | 1,7 | 1 371 (2 ; 2) |
| 29 | 5 | 195,8 / 118,8 | 1,6 | 2 024 (2 ; 2) |

Contrôle de cohérence : les maxima de support 2 et 3 sont ceux des phases antérieures (286, 364, 696, 575, 1 371, 2 024).

**Lecture.**
- Les directions qui ont un actif libre coûtent en moyenne **1,6 à 2,6 fois plus** que les autres.
- Le maximum est atteint par des directions avec actif libre dans 6 cas sur 16 :
  - à s = 5 pour p = 17, 19, 23, par la concurrence totale (|T| = 1, coût C(p, 3)) ;
  - à p = 29 pour s = 3, 4, 5. Le 2 024 = C(24, 3) de support 3 est le maximum binomial déjà connu, et il contient un actif libre.

### 2.3 Classes de |T| minimal : lien avec M1 et M2 vérifié

Pour ces classes, on calcule le meilleur coût de classe (maximum sur les dilatations) avec `meilleur_cout_Tmin.py`.

- À s = 4 et p ∈ {17, 19}, les classes de |T| minimal sont **toutes** concourantes sur V et **sans actif libre**. Ce sont les étoiles M1 de la phase quatre actifs.
- À p = 29, s = 5, on trouve 42 classes concourantes sur V et 9 non concourantes avec actif libre. Cela correspond au décompte M1 / M2 de `k4/SYNTHESE_quatre_actifs.md`.
- **Ce n'est pas un théorème.** À p = 19, s = 3, il y a des classes non concourantes sans actif libre, et une classe concourante hors de V.
- **Correction de la première version.** Celle-ci affirmait que les M1 étaient bon marché. C'était un artefact du représentant unique. Au contraire, à s = 4, le **maximum global** est atteint par une étoile M1 :
  - 364 à p = 17 (T progression, borne atteinte) ;
  - 377 à p = 19 (T non progression, borne 455 non atteinte) ;
  - 969 à p = 23 (T progression, borne atteinte).

  Le §4 explique ces cas.

---

## 3. Corrections au bilan précédent

1. **Théorème E.** L'égalité coût = C(p − |T| + 1, 3) a lieu ssi **T est un arc**, c'est-à-dire des instants consécutifs, pour la direction considérée. « T est une progression arithmétique » est la condition pour que la **classe** contienne une direction qui atteint la borne : théorème B de `SYNTHESE_reciproque.md`, démontré. Un erratum a été ajouté dans le bilan.
2. **« Le pont manquant ».** La caractérisation nécessaire et suffisante du profil binomial **existait déjà** : théorèmes A (forme fenêtre) et B (forme projective) de `SYNTHESE_reciproque.md`. Ce qui manquait, c'était sa lecture géométrique. Le §4 la donne pour les étoiles passives.
3. **Redondance et coût.** C'est désormais mesuré sur toutes les directions (§2.2), et le sens est confirmé.
4. **La conjecture.** Elle est démontrée pour τ ≤ 2, et pour n = 1 avec τ ≤ 3 (§1). Elle reste conjecturale pour τ ≥ 3.

---

## 4. Étoiles passives : formule exacte de T et critère de coût maximal

### 4.1 Théorème S [D]

> Si tous les actifs passent par un même point (t₀, v₀) avec v₀ ∈ V, et ont l'ensemble de vitesses W, alors
>
> **T = t₀ + X, avec X = {0} ∪ (V − v₀)·W⁻¹.**
>
> En conséquence :
> - |T| = |X| ;
> - la classe projective contient une direction de coût C(p − |X| + 1, 3) **ssi X est une progression arithmétique** ;
> - le meilleur coût de la classe vaut alors exactement cette valeur.

*Preuve.*
- Deux actifs ne se croisent qu'en t₀, et t₀ est un instant de visite de v₀.
- L'actif de vitesse w visite v à l'instant t₀ + (v − v₀)/w.
- Deux passives ne se croisent pas.
- Donc T = t₀ + X.
- Pour la seconde partie : |T| = |X| par translation, puis on applique les théorèmes B et E. Une progression reste une progression par translation. ∎

**Pour A\*.** Si t₀ ≠ 0, la vitesse de la coordonnée i est wᵢ = (v₀ − aᵢ)/t₀. On a donc W⁻¹ = t₀·S avec S = {(v₀ − aᵢ)⁻¹}, et le critère ne porte plus que sur les résidus de A* :

> **X ∼ {0} ∪ (V − v₀)·S, avec S = {(v₀ − aᵢ)⁻¹ : i actif}.**

C'est un **ensemble produit** dans F_p. On regroupe ainsi deux objets classiques :
- une géométrie d’étoile, proche de l’étoile de Johnson de la classe d’égalité E1 (rapprochement, pas identité) ;
- le problème des ensembles produits A·B qui sont des progressions.

**Cas n = 2** (V = {v₀, v₁}). Ici X = {0} ∪ (v₁ − v₀)·S. On a |T| = 1 + |S|, et le meilleur coût vaut C(p − |S|, 3) **ssi {0} ∪ S est une progression**.

Exemple à p = 17, s = 4, avec I = {0, 2, 4, 6} et v₀ = 2 :
- les différences v₀ − aᵢ valent {2, 4, 13} ;
- leurs inverses forment S = {9, 13, 4} ;
- {9, 13, 0, 4} est une progression de raison 4.

On obtient le coût 364 = C(14, 3), qui est le maximum global à s = 4.

### 4.2 Vérification exhaustive sur A* [Calc]

Script : `etoiles_sur_V.py`. Les étoiles passives de A* sont en nombre fini et petit : au plus un choix (I, v₀) par classe, soit 20 à 140 par couple (p, s). Le script contrôle :
- T recalculé directement contre la formule t₀ + X : **0 écart** ;
- « X est une progression » contre « meilleur coût = borne » : **0 écart**.

| p | s | étoiles | X progression | meilleur coût d'étoile | max global (§2.2) | atteint ? |
|---|---|---|---|---|---|---|
| 17 | 2 | 65 | 1 | 286 | 286 | oui |
| 17 | 3 | 80 | 1 | 286 | 286 | oui |
| 17 | 4 | 55 | 1 | 364 | 364 | oui |
| 17 | 5 | 20 | 3 | 680 | 680 | oui |
| 19 | 2 | 85 | 0 | 298 | 298 | oui |
| 19 | 3 | 110 | 0 | 203 | 364 | non |
| 19 | 4 | 80 | 0 | 377 | 377 | oui |
| 19 | 5 | 31 | 1 | 969 | 969 | oui |
| 23 | 2 | 85 | 0 | 500 | 696 | non |
| 23 | 3 | 110 | 0 | 538 | 575 | non |
| 23 | 4 | 80 | 1 | 969 | 969 | oui |
| 23 | 5 | 31 | 2 | 1 771 | 1 771 | oui |
| 29 | 2 | 105 | 0 | 1 371 | 1 371 | oui |
| 29 | 3 | 140 | 0 | 1 026 | 2 024 | non |
| 29 | 4 | 105 | 0 | 1 082 | 1 371 | non |
| 29 | 5 | 42 | 0 | 1 793 | 2 024 | non |

**Lecture [Calc].** Dans **10 cas sur 16**, le coût maximal de toutes les directions de A* est atteint par une étoile passive. Pour ces cas, le Théorème S calcule ce maximum à partir des seuls résidus, en examinant au plus 140 configurations au lieu de 10⁴ à 10⁷ classes.

Les 6 autres maxima sont non concourants. Ce sont les configurations « ±d » de la phase profils d'arcs, dont le maximum 2 024 de p = 29 (vitesses (4, −4, −4), V = {0, 4, 8, 12}).

**Ce que ce n'est pas.** Il n'y a pas de théorème disant que le maximum est une étoile. C'est un constat sur 16 cas, avec 6 exceptions.

### 4.3 Question ouverte, formulée précisément

Pour les maxima non concourants, la structure observée est faite de deux faisceaux de vitesses opposées ±d. L'analogue du Théorème S serait une formule de T pour une **réunion de deux étoiles**, de centres (t₁, x₁) et (t₂, x₂). Elle ferait apparaître :
- deux ensembles produits ;
- plus les croisements entre les deux faisceaux, qui forment une famille de Möbius au sens du lemme de propagation.

C'est la prochaine cible naturelle. Elle couvrirait les 6 cas restants si l'observation « ±d » se confirme.

---

## Annexe — fichiers

- `astar_cout.cpp` : inclut `evaluate_ref.inc` tel quel. Compilation : `g++ -O2 -o astar_cout astar_cout.cpp`. Usage : `./astar_cout p s`. Il calcule le coût, vérifie les retraits et donne la géométrie des |T| minimaux. Durée totale : environ 4 min.
- `astar_cout.txt` : sortie complète, avec les listes des classes de |T| minimal. **Attention** : la colonne « cout » y est celle du représentant de classe seulement.
- `astar_cout2.cpp` et `astar_cout2.txt` : coût sur toutes les directions (formule fermée contrôlée contre evaluate()). Durée : environ 8 min.
- `meilleur_cout_Tmin.py` : meilleur coût de classe des |T| minimaux.
- `etoiles_sur_V.py` : Théorème S, contrôle exhaustif des étoiles passives.
- `tau2_controle.py` (avec `epinglage.py`) : contrôle des témoins τ = 2. Il ne sert pas de preuve.
- `SHA256SUMS_complement.txt`.
