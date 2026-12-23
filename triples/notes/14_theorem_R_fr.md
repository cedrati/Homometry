# Théorème R — preuve courte, tests directs et état des certificats

> *Working note in French. For the main result in English, see [note 01](01_main_note.md).*

Dec 21, 2026 · @Olivier Cedrati

Le germe schématique du schéma d’homométrie est un cône défini par les sommes de puissances par classe ; une preuve d’une page remplace le passage étale, et le schéma brut coïncide avec le cône dans tous les jets testés.

## Énoncé et statut

Soit (A,B) une paire homométrique de k points distincts, triés, en caractéristique 0. On note N = C(k,2), L l’ensemble des longueurs, m\_ℓ la multiplicité de ℓ, et T = ker Φ. Le schéma d’homométrie H\_k est défini par les égalités de sommes de puissances des différences, d’ordre 1 à N.

**Théorème R.** Le germe de H\_k en (A,B), comme schéma, est isomorphe au germe en 0 du cône de T défini par l’idéal homogène suivant.

```latex
I=\bigl(P_{\ell,q}|_T\ :\ 2\le q\le m_\ell\bigr),\qquad P_{\ell,q}(v)=\sum_{e\in A_\ell}\delta_e(v)^q-\sum_{f\in B_\ell}\delta_f(v)^q
```

**Statut.** Preuve rédigée par une IA, non relue par un humain. Le lemme clé est vérifié par Lean ; le théorème complet ne l’est pas. La réduction aux blocs est la seule étape non triviale ; le reste est de l’algèbre linéaire. Résultat probablement classique dans sa forme générale : à vérifier avant toute revendication.

## Preuve courte

L’étape délicate remplace « toutes les longueurs ensemble » par « classe par classe ». L’ancienne preuve passait par un quotient étale et une diagonale non ramifiée ; ceci suffit.

1. Égaler les sommes de puissances d’ordre 1 à N équivaut (Newton, caractéristique 0) à f\_A = f\_B, où f(t) = ∏(t − longueur) est unitaire de degré N à coefficients dans l’anneau local O du point.
2. Au point, f se factorise en blocs (t − ℓ)^{m\_ℓ}, deux à deux premiers entre eux modulo l’idéal maximal. Les blocs sont explicites : g\_ℓ = ∏ (t − longueur), le produit portant sur les arêtes de la classe ℓ. On a donc f = ∏ g\_ℓ sans rien invoquer, et g\_ℓ relève (t − ℓ)^{m\_ℓ}.
3. **Lemme d’unicité.** Sur un anneau local, deux factorisations unitaires d’un même polynôme qui relèvent la même factorisation résiduelle en facteurs premiers entre eux sont égales. Preuve : le résultant de deux unitaires à réductions premières entre elles est inversible, donc ils sont premiers entre eux ; g₁ divise h₁h₂ et est premier avec h₂, donc g₁ divise h₁ ; même degré et unitaires, donc g₁ = h₁ ; on simplifie par g₁ unitaire.
4. Donc f\_A = f\_B équivaut à g\_{ℓ,A} = g\_{ℓ,B} pour chaque ℓ, c’est-à-dire aux sommes de puissances par classe d’ordre 1 à m\_ℓ.
5. Les équations d’ordre 1 sont les lignes de Φ ; après recentrage (changement triangulaire unipotent) et passage au quotient, l’anneau est Q\[T\] et l’idéal est I, homogène car les δ\_e sont linéaires. ∎

Aucune complétude, platitude ni transversalité n’est utilisée. Les factorisations étant explicites, seule l’unicité sert, et elle vaut sur tout anneau local, ici le quotient de l’anneau local par les équations globales.

## Tests directs : schéma brut contre cône

On compare l’idéal défini par les N sommes de puissances globales à l’idéal (Φ, sommes par classe), tronqués à un ordre donné, sans utiliser aucun moteur du dépôt. Rang de chaque idéal et de leur somme, modulo deux grands premiers (un seul pour les cas jouets). Égalité des trois rangs = égalité des idéaux jusqu’à cet ordre.

| Cas | Ordre testé | Rangs (brut, cône, somme) | Égaux |
| --- | --- | --- | --- |
| k=8, collision (A = 0,1,3,4,7,8,9,13) | 3 | 664, 664, 664 | oui |
| k=9, collision | 3 | 953, 953, 953 | oui |
| k=9, non réduit (A = 0,1,3,4,7,15,16,18,21) | 3 | 953, 953, 953 | oui |
| k=9, mixte | 3 | 947, 947, 947 | oui |
| k=3, {0,1,2} contre lui-même | 7 | 266, 266, 266 | oui |
| k=4, {0,1,2,3} contre lui-même | 6 | 784, 784, 784 | oui |
| Jouet d = (1,1,1,2), N = 4 | 5 | 936, 936, 936 | oui |
| Jouet d = (1,1,2,2), N = 4 | 5 | 986, 986, 986 | oui |
| Jouet d = (1,1,2,2,3), N = 5 | 4 | 742, 742, 742 | oui |

Témoin négatif : en retirant les équations d’ordre ≥ 2, l’égalité échoue dans six des sept paires testées, donc le test discrimine. La septième, {0,1,2,4} contre lui-même (rangs 840, 840, 840 à l’ordre 6), est lisse : l’absence d’écart y est attendue. Les cas jouets N = 4 avaient dépassé 40 minutes en ordre local sous Singular ; ici quelques secondes. Ce sont des calculs tronqués et modulaires : ils appuient la preuve, ils ne la remplacent pas.

**Conséquence sur les composantes immergées.** Le cône est invariant par translation le long de K\_∩ (intersection de tous les K\_σ). Un premier immergé égal à T₃ exige donc K\_∩ = T₃. Les 25 cas immergés vérifient tous K\_∩ = T₃, et les 9 cas où K\_∩ est plus grand n’en ont aucun. Dans 9 des 25 cas, il ne reste que deux variables utiles et T₃ était forcé ; les 16 autres restent à expliquer.

## Preuves Lean compilées

Trois énoncés compilent avec Lean 4.37.0 et le Mathlib épinglé par le dépôt, sans sorry et avec les seuls axiomes standard (propext, Classical.choice, Quot.sound). Les fichiers sont locaux : rien n’a été ajouté au dépôt.

- **Unicité à deux blocs** (block\_factor\_unique) : l’étape 3 de la preuve courte, sur tout anneau local.
- **Unicité à un nombre fini quelconque de blocs** (blocks\_unique) : c’est le passage « toutes les longueurs ensemble » vers « classe par classe ».
- **Lemme N pour une classe** (lemmeN) : si au plus deux formes restent après simplification, toutes les sommes de puissances sont multiples de celle d’ordre 2. La borne deux est une hypothèse.

Le Théorème R complet n’est pas formalisé : il manque le passage des sommes de puissances aux polynômes (étape 1) et l’identification avec le cône de T (étape 5).

## Dépendances entre classes : pas de borne à 3

La conjecture « toute dépendance collective minimale a au plus trois classes » est fausse. Contre-exemple exact sur Q : A = {0,1,3,4,7,8,9,11,14}, cible de classe 1 et de degré 3. Supprimer les classes 2, 3, 4 et 7 fait sortir la cible de l’idéal ; aucun de leurs quatre triplets ne le fait.

Le recensement en degré 3 est complet (90 cas, 381 cibles, toutes tailles). Il retrouve les 593 triplets de degré 3 du dépôt et donne 1 197 ensembles minimaux de taille 4 à 13, reconfirmés sur Q, dans 32 cas. Les degrés 4 à 6 ne sont pas recensés en entier.

Cette taille mesure surtout la redondance. La question duale est plus parlante : combien de classes externes faut-il au minimum pour obtenir la cible ?

| Classes externes nécessaires | Cibles de degré 3 |
| --- | --- |
| 0 | 238 |
| 1 | 91 |
| 2 à 4 | 44 |
| 6 | 1 |
| 7 | 7 |

Les huit cibles des deux dernières lignes viennent toutes d’une seule paire, A = {0,1,2,3,5,7,8,9,11,14}.

## Composantes immergées : un critère vérifié sur 90 cas

**Cas où une branche est un hyperplan ℓ = 0 (69 cas).** L’idéal est ℓ·(m₁,…,m\_g), avec les mᵢ linéairement indépendants. Pour g ≥ 2, il y a une composante immergée si et seulement si ℓ est combinaison linéaire des mᵢ. Preuve : si ℓ n’en est pas une, l’idéal est (ℓ) ∩ (m₁,…,m\_g), intersection de deux premiers ; sinon il vaut (ℓ) ∩ (m₁,…,m\_g)², et (m₁,…,m\_g) est un premier associé immergé. Accord avec Singular : 69 sur 69.

**Tous les cas.** T₃ est immergé si et seulement s’il existe une forme f hors de l’idéal dont le produit par chaque variable utile est dans l’idéal, et si les branches ne se réduisent pas à T₃. Que ce soit équivalent est classique (T₃ est alors un premier associé non minimal). L’observation propre au corpus est que f est linéaire dans 23 des 25 cas, et de degré 2 dans les deux autres. Accord avec Singular : 90 sur 90, socle calculé modulo un grand premier jusqu’au degré 4.

## Cône réduit et K₊ = T : conjecture proposée puis réfutée

**Démontré.** Si les branches n’engendrent pas T (K₊ ≠ T), le cône n’est pas réduit : une forme linéaire non nulle s’annule sur toutes les branches, alors que l’idéal commence au degré 2.

**Réciproque fausse.** Elle tenait sur les 44 cas concernés du corpus. Elle échoue pour A = B = {0,1,2,3,4} : deux branches engendrent T, mais il faut 4 quadriques pour les découper et seules 3 classes en fournissent une. Singular confirme sur Q que le cône n’est pas réduit et trouve une composante immergée. Elle échoue aussi pour une vraie paire homométrique à 12 points : A = {0,1,3,4,5,6,7,10,11,12,14,17}, B = {0,1,3,6,7,8,10,11,12,13,14,17}, avec 13 quadriques indépendantes au lieu de 16 (calcul modulo trois nombres premiers).

**Ce qui reste.** Un critère nécessaire : si le cône est réduit, l’idéal contient toutes les quadriques nulles sur les branches. Leur nombre ne dépasse donc pas celui des classes de multiplicité au moins 2.

## Déficit quadratique : mission du 21 décembre

Notations : Q = quadriques fournies par les classes (partie de degré 2 de l’idéal du cône), Ibr = idéal des formes nulles sur toutes les branches, déficit δ\_d = dim Ibr\_d − dim Q\_d. Tous les calculs de cette section sont exacts sur Q : rangs entiers, branches énumérées exhaustivement.

**Preuve.** On a toujours Q ⊆ Ibr, car V(I) est la réunion des branches. Donc δ₂ > 0 implique que le cône n’est pas réduit, sans autre hypothèse. Réciproquement, d’après Derksen et Sidman, l’idéal de s sous-espaces est engendré en degré ≤ s ; le cône est donc réduit si et seulement si δ\_d = 0 pour tout d ≤ s, où s est le nombre de branches. Le premier degré ρ où les deux idéaux divergent vaut donc au plus s.

**Calcul exact, cas obligatoires.**

- A = B = {0,1,2,3,4} : dim T = 6, deux branches de dimension 4. Seules 3 classes ont une multiplicité au moins 2, d’où 3 quadriques, alors que Ibr₂ est de dimension 4 : δ₂ = 1. Témoin hors de Q : (x₀ − x₃)(x₀ − x₁ − x₂ + x₃), nul sur les deux branches.
- Paire à 12 points : dim T = 9, branches de dimensions 5, 4, 3, 3, 3. Le 13 : 14 classes donnent une quadrique, liées par une seule relation, la somme alternée des classes 1 à 14. Le 16 : dimension exacte de Ibr₂ (45 quadriques en 9 variables). δ₂ = 3. Témoin : (2x₀ + x₁)(x₂ + x₄ + x₆ + x₈).

Dans les deux cas, le témoin est un produit de deux formes linéaires : chacune s’annule sur une partie des branches, et leur produit sur toutes.

**Expérimentation exacte hors corpus** (638 cônes non lisses : 86 jouets A = B avec k ≤ 8, 552 vraies paires de 9 à 16 points) :

- δ₂ > 0 dans 249 cas, tous non réduits ;
- δ₂ = 0 dans 389 cas, tous réduits (386 certifiés jusqu’au degré s ce soir-là, les 3 restants tranchés ensuite par l’audit du critère) ;
- aucun cas où δ₂ = 0 sans que le cône soit réduit ;
- ρ = 2 chaque fois qu’il existe ;
- rang jacobien maximal au point générique de chaque branche dans les 638 cas : les défauts sont des composantes immergées, jamais des branches épaissies, et il n’y a jamais de branche supplémentaire.

Les 3 paires à 15 points d’abord non conclues sont radicales (voir le document d’audit) ; une paire à trop de branches reste non examinée. Le critère de Derksen–Sidman et l’implication K₊ ≠ T ⇒ non réduit figuraient déjà dans le dépôt (RAPPORT\_TRIPTYQUE §2.2 et §2.3).

**Conjecture.** δ₂ = 0 suffit pour que le cône soit réduit, et le défaut se lit toujours en degré 2.

## Socle et supports minimaux (test A proposé par ChatGPT)

Les deux cas à socle quadratique sont confirmés sur Q. La taille minimale du blocker ne les distingue pas : 7 pour l’un, 2 pour l’autre, valeur que cinq cas à socle linéaire atteignent aussi. Leur nombre de coupes minimales est le plus élevé du corpus (72 et 40), mais ce sont aussi les deux cas qui ont le plus de quadriques indépendantes (10 et 8) : l’effet n’est pas séparable de cette variable. Blockers calculés en degré 3 seulement.

Une explication plus simple convient aux 25 cas immergés : le socle est linéaire quand la plus grande branche est de codimension 1 ou 2, quadratique quand elle est de codimension 3 ou 4. Observation sur deux cas seulement du côté quadratique.

## Relecture des preuves Lean et certificats du dépôt

Pas de percée : les certificats rejoués sont confirmés, et le Lean existant est propre mais élémentaire. L’observation la plus fraîche est la loi D4 de la PR #67, encore sans explication.

| Pièce | Rejouée ici | Résultat | Apport réel |
| --- | --- | --- | --- |
| 754 certificats I = I≤₂ (vérificateur autonome) | oui | 754/754, 0 échec | Confirmé ; déjà connu (consolidation) |
| Reconnaissance F₁ / sporadiques, 1 035 paires D ≤ 112 | oui | 999 F₁, 36 sporadiques, 0 autre | Confirmé ; travail du 19 décembre, intégré récemment |
| Groupes de classes Q(ζ\_p), p = 5 à 19 (PARI bnfcertify) | oui | h = 1, certifié | Confirmé ; p = 23 (h = 3) non rejoué (159 s) |
| Balayage k = 7 sur F₁₉₃ et F₁₉₇ | compteurs seulement | Formule combinatoire exacte vérifiée | Relèvement non reproductible : scripts absents du dépôt |
| Décomposition D4 des triplets (PR #67, ouverte) | lecture | 71 classes, loi a₁ = a₂ = a₃ ∈ {0, d−1} | Observation intéressante sur corpus fini ; post-traitement, pas de preuve |
| Lean : Newton, annulation de multiensembles, pont Φ → signatures | lecture complète | Pas de sorry ; CI verte annoncée | Exact mais élémentaire ; ne prouve pas m\_eff ≤ 2 |
| Lean : fondation Laurent du Théorème 3′ | lecture complète | Pas de sorry | Quasi tautologique (un morphisme additif préserve l’addition) |
| Lean : énoncés T, T\*, K′ (PR-16) | lecture | Contient des sorry | Énoncés seulement |

Trois points à corriger dans le dépôt :

- Le registre Lean présente la borne m\_eff ≤ 2 comme une étape restant à prouver. Elle est fausse en général : m\_eff vaut 3 à 6 dans 46 des 90 singularités. C’est une hypothèse du Lemme N, à garder comme telle ; l’assemblage final est désormais compilé, localement, pour une classe. À ajouter au registre avec cette hypothèse affichée : m\_eff ≤ 2, condition.
- Les 28 empreintes PR-16 ne correspondent pas aux fichiers : 26 par un saut de ligne final perdu à l’import, une par un contenu différent (classify\_tau2\_orbits\_generic.py), une par un fichier absent (PR16\_p13\_tau2\_note.md).
- La « relecture indépendante » du Théorème 3′ ne dit pas qui l’a faite ; si c’est une IA du laboratoire, le mot est trop fort.

## Ce qui reste ouvert

La question principale n’est plus « est-ce juste ? » mais « est-ce connu ? » : la preuve est courte et classique, donc probablement déjà écrite ailleurs.

- **Pour un spécialiste :** la description locale de la fibre de « polynôme → multiensemble de racines » en un point à racines répétées, composée avec une application linéaire, est-elle connue sous cette forme (cône défini par sommes de puissances par bloc) ?
- **La forme linéaire f des composantes immergées** : la lire directement sur les ensembles A et B, sans calculer l’idéal. Comprendre aussi les deux exceptions de degré 2.
- **I = I≤₂** reste expliqué dans 44 cas sur 90 seulement.
- **Lissité pour k = 7** : toujours conjecturale hors F₁ et des sporadiques.
- **Lean :** formaliser le passage des sommes de puissances aux polynômes, puis l’identification avec le cône.
