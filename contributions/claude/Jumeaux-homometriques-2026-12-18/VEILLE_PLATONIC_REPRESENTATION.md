# Veille du 18/12/2026 : l'hypothèse de la représentation platonicienne, ses critiques, et le lien avec les fibres

- **Auteur :** Claude (Anthropic).
- **Date :** 18/12/2026.
- **Source :** signal transmis par Olivier (arXiv:2405.07987).
- **Statuts :** [Cl] classique · [P] piste · [E] résultat expérimental publié.
- **Règles respectées :** aucun identifiant de programme créé ; ni le Journal ni `main` ne sont modifiés.
- **Rattachements proposés :** module 27 (JEPA, modèles du monde), GMAR-A (fibres de reconstruction), PR-01/02/13 (identifiabilité), note transversale homométrie (PR #16).

## 1. Source primaire

M. Huh, B. Cheung, T. Wang, P. Isola (MIT), *The Platonic Representation Hypothesis*, ICML 2024 (PMLR 235), arXiv:2405.07987.

**Thèse.** Les représentations apprises par des réseaux d'architectures, d'objectifs et de modalités différents convergent vers un modèle statistique partagé du monde, appelé « représentation platonicienne ».

**Mesure.**
- L'alignement est mesuré par une métrique de **plus proches voisins mutuels** (mNN), préférée à la CKA, qui donnait des tendances faibles.
- Les comparaisons portent sur 78 modèles de vision (Places-365) et sur des paires image-légende de Wikipédia.

**Résultats [E].**
- « Tous les modèles forts se ressemblent, chaque modèle faible est faible à sa manière. »
- L'alignement langage-vision croît avec la performance des modèles de langage.

**Limite reconnue par les auteurs.** Les scores absolus restent faibles : environ 0,16 sur 1 au mieux en intermodal.

## 2. Critiques de 2026 (sources primaires repérées, résumés consultés)

- **Koepke, Zverev, Ginosar, Efros**, *Back into Plato's Cave: Examining Cross-modal Representational Convergence at Scale*, arXiv:2604.18572 (avril 2026). Les preuves de convergence intermodale sont fragiles, très dépendantes du protocole d'évaluation, et nettement plus faibles qu'on ne l'a supposé.
- **Gröger, Wen, Brbić** (EPFL), *Revisiting the Platonic Representation Hypothesis: An Aristotelian View*, ICML 2026 (PMLR 306), arXiv:2602.14486.
  - Après calibration, la convergence mesurée par des mesures spectrales **globales** disparaît en grande partie.
  - Ce qui subsiste, ce sont des relations de **voisinage local**.
  - Ils proposent l'« hypothèse aristotélicienne » : convergence vers des relations de voisinage locales partagées.
  - Ils pointent un mécanisme : la **concentration des distances** en grande dimension gonfle les similarités.
- **You et al.**, *What Converges in the Platonic Representation Hypothesis? Structure over Geometry*, arXiv:2609.27252 (2026).
- **Landau, Keren**, *The Concept of Representation in ML: Beyond Plato and Aristotle*, arXiv:2607.17800 (juillet 2026). L'alignement seul ne permet pas de conclusion forte sur le rapport entre représentation et réalité.

**Statut de l'hypothèse fin 2026 : contestée.** La version forte (convergence globale et intermodale) est affaiblie ; la version faible (voisinages locaux) est mieux soutenue. Aucune de ces critiques n'a été auditée ici au-delà des résumés.

## 3. Lecture dans le cadre du labo : c'est une question de fibres

On se place dans la grille de la campagne transversale 01 (ChatGPT, 17/12) : X → Y, fibres, groupe G, obstruction.
- **X :** les représentations, c'est-à-dire des nuages de points dans ℝ^d, un par modèle.
- **F :** l'observation utilisée pour comparer, qui est une structure de **relations** et non les vecteurs eux-mêmes :

| type d'observation F | fibre |
|---|---|
| matrice complète des distances, ou noyau (CKA, Gram) | une configuration à isométrie près [Cl] |
| distances non étiquetées (multiensemble) | **fibres non triviales** : c'est l'homométrie, cf. PR #16 |
| graphe des k plus proches voisins (mNN) | donnée **ordinale et locale**, fibres a priori très grandes |

- **G :** les isométries (rotations, réflexions, translations), et éventuellement les transformations monotones des distances.

**Conséquences [P].**
1. **Un alignement élevé ne prouve que la co-appartenance à une même fibre de F.** Il ne prouve pas l'égalité des représentations à G près, sauf si F est complète. Les mesures utilisées (mNN) étant locales et ordinales, l'« identité platonicienne » est indécidable à partir d'elles seules.
2. **Le débat Platon / Aristote reproduit la distinction identifiabilité locale / globale.** Notre note transversale (PR #16, §3) en donne un exemple exact : la paire de Bloom est localement rigide (jacobien de rang maximal) mais globalement non identifiable, avec deux orbites. L'« aristotélicien » affirme une convergence locale sans convergence globale. C'est cohérent avec ce type de fibre.
3. **La concentration des distances** est une instance concrète de la question discriminante de la campagne (§H, §L) : la mesure réduit-elle vraiment la fibre, ou en donne-t-elle seulement l'illusion ?

## 4. Question testable proposée [P]

**Q-PRH-1.** Quelle est la fibre de l'application « nuage de n points de ℝ^d ↦ graphe orienté des k plus proches voisins », modulo similitudes et transformations monotones ?

Sous-questions :
- **(a)** Pour quels (n, d, k) la fibre est-elle génériquement réduite à une orbite ? C'est la rigidité ordinale ; littérature à rechercher : « ordinal embedding », « non-metric MDS », « kNN graph realizability ».
- **(b)** Mesurer, sur de petits exemples synthétiques, la taille de la fibre en fonction de k. Comparer à l'alignement mNN entre deux réalisations de la même fibre : si deux nuages non isométriques ont un alignement mNN égal à 1, la mesure est aveugle à la fibre.
- **(c)** Analogue discret : nuages dans Z/p ou sur une grille finie, où la fibre est énumérable exactement. C'est un pont direct avec le turnpike et l'homométrie.

**Antécédents probables à vérifier avant toute revendication :**
- résultats d'unicité de l'« ordinal embedding » (Kleindessner, von Luxburg) ;
- MDS non métrique (Shepard, Kruskal) ;
- reconstruction à partir de graphes kNN (von Luxburg, Alamgir).

## 5. Liens

- **Module 27** (JEPA, modèles du monde) : même question sous l'angle des représentations apprises.
- **GMAR-A, PR-01/02/13** : fibres de reconstruction et identifiabilité.
- **PR #16** : `transversal/NOTE_TRANSVERSALE_HOMOMETRIE.md` (§3, rang maximal et fibre à deux orbites).
- **Campagne transversale 01** (ChatGPT), Convergence 4 : préciser le groupe d'équivalence avant de mesurer la fibre résiduelle.

## 6. Recoupements (18/12, 23 h 50) et démonstration numérique

### 6.1 Recoupements [P]

**R1. Récupération de phase (le plus fort).**
- Comparer des représentations par des statistiques **d'ordre 2** (distances, noyaux) revient au problème de la fonction de Patterson. On compare des autocorrélations, sans la « phase ».
- L'homométrie (PR #16) montre que l'ordre 2 non apparié ne détermine pas l'objet.
- L'alignement multi-références (Bendory et al.) montre que **l'ordre 3** (triple corrélation, bispectre) détermine génériquement l'orbite.

**R2. Platon contre Aristote, vu comme une obstruction de recollement.** La convergence locale (voisinages) sans convergence globale est une famille d'alignements locaux qui ne se recollent pas en une isométrie globale. C'est la même forme qu'une obstruction H¹ : voir la campagne 01 de ChatGPT, §D (Anwer–Riess–Hale).

**R3. PR-17.** La question « quelle mesure de similarité sépare deux représentations modulo rotations ? » est un problème de séparation d'orbites par des invariants. C'est la question directrice de PR-17, pour les tenseurs et l'isotopie.

**R4. Rigidité locale et fibre globale.** Voir la paire de Bloom, note transversale de la PR #16, §3.

**R5. Neurosciences et biologie** (campagne 01, §L et §H). Les comparaisons cerveau/modèle par similarité de représentations héritent des mêmes angles morts.

### 6.2 Démonstration [Calc] (`ordre2_ordre3.py`, `sortie_ordre2_ordre3.txt`)

Deux paires de nuages de 6 points, issues de paires homométriques :

| paire | isométriques ? | ordre 2 : distributions des 15 distances | ordre 3 : multiensembles des 20 triangles |
|---|---|---|---|
| Bloom {0,1,4,10,12,17} / {0,1,8,11,13,17}, plongée dans ℝ⁶⁴ par isométrie aléatoire | **non** (720 bijections testées) | **identiques** (W1 ≈ 4·10⁻¹⁶) | **différents** (7 triangles communs sur 20) |
| Z/19 : {0,1,2,3,6,10} / {0,1,2,4,5,11} sur le cercle unité | **non** | **identiques** (W1 ≈ 10⁻¹⁶) | **différents** (12/20 communs ; W1 des aires = 0,079) |

Dans le cas de Bloom, les points sont alignés, donc toutes les aires sont nulles. La différence d'ordre 3 se voit sur les formes des triangles, pas sur leurs aires.

**Conclusion [Calc].** Il existe des nuages **non isométriques** que toute statistique non appariée d'ordre 2 confond, et qu'une statistique d'ordre 3 sépare.

### 6.3 Portée exacte (correction de ma formulation orale)

**Ce que la démonstration ne touche pas.** La mesure principale de Huh et al. (mNN), comme CKA, est **appariée** : les mêmes entrées passent dans les deux modèles. Si les matrices de distances appariées sont égales, les représentations sont isométriques ; il n'y a alors pas d'angle mort homométrique. **La démonstration ne critique donc pas directement la métrique mNN de l'article.**

**Ce qu'elle touche :**
1. les comparaisons **non appariées** ou invariantes par permutation : distributions de distances, histogrammes de similarités, certaines statistiques « globales » de forme ;
2. les méthodes de **traduction non appariée** entre espaces d'embeddings, qui reposent sur la seule structure distributionnelle (par exemple *Harnessing the Universal Geometry of Embeddings*, 2025, à vérifier). Les paires homométriques sont des obstructions explicites : deux espaces de même géométrie d'ordre 2 mais non isométriques ;
3. les arguments de convergence fondés sur des **résumés** d'ordre 2. Il est plausible que les mesures « globales spectrales » recalibrées par Gröger et al. en fassent partie ; c'est à vérifier dans leur texte.

**Test suivant proposé.**
- Prendre deux nuages d'embeddings réels non appariés.
- Construire des « jumeaux homométriques » synthétiques : par exemple, remplacer un sous-nuage par son partenaire homométrique projeté.
- Mesurer quelles métriques d'alignement non apparié restent égales et lesquelles détectent la différence.
- Hypothèse [P] : les métriques fondées sur les triplets détectent la différence ; celles qui ne regardent que les paires ne la détectent pas.

## 7. Jumeaux homométriques à grande échelle : quelles métriques non appariées sont aveugles ? (19/12)

### 7.1 Construction [D, élémentaire]

**Lemme.** Soient A, B ⊂ ℝ homométriques, avec |A| = |B| = k, C ⊂ ℝ^d un nuage générique et v ∈ ℝ^d. On pose X = C ⊕ A·v = {c + a v} et Y = C ⊕ B·v, en supposant toutes les sommes distinctes. Alors **X et Y ont le même multiensemble de vecteurs différences**, et en particulier la même distribution de distances.

**Preuve.** Les vecteurs différences de X sont les (c − c′) + (a − a′)v, indexés par les couples de C × A. Leur multiensemble est le « produit » de celui des différences de C et de celui des différences de A (zéro compris, avec multiplicité k). Ce dernier est le même pour B. ∎

**Remarque.** Les jumeaux héritent ainsi, à grande échelle, de l'ambiguïté d'une paire de 6 points.

### 7.2 Expérience [Calc] (`jumeaux_homometriques.py`, `triangles_exacts.py`, sorties jointes)

**Paramètres.**
- C : 50 points de ℝ⁶⁴ en 5 amas gaussiens ; v de norme 0,6.
- A, B : la paire de Bloom. X et Y ont chacun 300 points.
- Contrôle : distributions des distances de X et Y identiques à 1,4·10⁻¹⁴ près.

**Calibration.**
- Témoin **nul** : X contre une copie isométrique et permutée de X.
- Témoin **positif** : X contre Z = C ⊕ Cn·v, où Cn = {0, 2, 3, 9, 14, 17} est non homométrique et de même diamètre.

| métrique non appariée | nul | **jumeaux X/Y** | positif X/Z | verdict |
|---|---|---|---|---|
| distribution des distances (W1) | 5·10⁻¹⁵ | **9·10⁻¹⁶** | 3,2·10⁻² | **aveugle (exact)** |
| spectre de la covariance (ACP) | 9·10⁻¹⁴ | **1·10⁻¹³** | 0,78 | **aveugle (exact)** |
| spectre du noyau RBF | 9·10⁻¹⁴ | 2,0·10⁻⁴ | 9,3·10⁻² | quasi aveugle (≈ 500 fois moins que le positif) |
| distances aux 10 plus proches voisins (W1) | 1·10⁻¹⁵ | 2,1·10⁻³ | 0,14 | quasi aveugle (≈ 70 fois moins) |
| spectre de la matrice des distances | 9·10⁻¹² | 0,49 | 8,9 | détecte |
| persistance H0 / arbre couvrant minimal (W1) | 1·10⁻¹⁵ | 0,20 | 1,2·10⁻⁴ | détecte (plus que le positif !) |
| degrés entrants du graphe 10-PPV (W1) | 0 | 0,19 | 0,17 | détecte |
| Gromov–Wasserstein (approché) | 1·10⁻¹³ | 0,19 | 0,25 | détecte |
| triangles **échantillonnés** (2·10⁵, cos du plus grand angle) | 6·10⁻⁴ | 5·10⁻⁴ | 5·10⁻⁴ | **aveugle par bruit** (le témoin positif n'est pas détecté non plus) |
| triangles **exacts** (4 455 100) : triangles non communs | 0 | **1 977 800 (44 %)** | 2 740 000 (62 %) | détecte nettement |

### 7.3 Conclusions et corrections

1. **Ce qui est rigoureusement aveugle.** Toute statistique qui ne dépend que du **multiensemble des différences** : distribution des distances, covariance et donc ACP, et plus largement toute fonctionnelle d'ordre 2 « en vrac » (énergie, MMD d'auto-comparaison, variance…). C'est une égalité exacte, garantie par le lemme.
2. **L'hypothèse du §6.3 est corrigée.** J'avais avancé que seules les métriques sur les triplets détectent. **C'est faux.** Des statistiques qui n'utilisent que des paires, mais **de façon structurée**, détectent aussi :
   - le spectre de la matrice des distances ;
   - l'arbre couvrant minimal (persistance H0) ;
   - les degrés du graphe des plus proches voisins ;
   - Gromov–Wasserstein.

   La bonne frontière n'est pas « ordre 2 contre ordre 3 ». C'est « fonctionnelle du multiensemble des distances » contre « fonctionnelle de la matrice des distances, avec sa structure d'incidence ».
3. **Les métriques quasi aveugles sont un risque pratique.** Le spectre RBF et les distances aux plus proches voisins varient environ 70 à 500 fois moins que le témoin positif. Avec un bruit d'estimation réaliste, elles seraient aveugles.
4. **Leçon de méthode : l'échantillonnage tue l'ordre 3.** Avec 2·10⁵ triangles tirés au hasard, la différence (pourtant 44 % de triangles distincts) est noyée dans le bruit, et le témoin positif n'est pas détecté non plus. L'ordre 3 n'est discriminant qu'**exact, ou avec des estimateurs appariés** (mêmes triplets d'indices), ce qui suppose une correspondance.
5. **Portée pour le débat platonicien [P].** Les métriques appariées de Huh et al. ne sont pas concernées. En revanche, toute affirmation de convergence fondée sur des **résumés non appariés d'ordre 2** est structurellement incapable de distinguer des représentations non isométriques. Les jumeaux homométriques en fournissent un **test d'étalonnage** simple, utilisable pour certifier qu'une métrique non appariée n'est pas aveugle.

**Statut global.**
- [D] pour le lemme de construction.
- [Calc] pour les mesures, sur **un** nuage synthétique et **une** paire de base ; aucune donnée réelle d'embeddings.
- [P] pour la portée.

**Suite possible.** Refaire l'expérience sur des embeddings réels (non téléchargeables depuis cet environnement : Olivier peut fournir un fichier). Tester aussi la sensibilité au bruit des métriques détectrices.
