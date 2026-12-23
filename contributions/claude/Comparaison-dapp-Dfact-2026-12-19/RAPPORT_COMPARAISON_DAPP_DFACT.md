# Comparaison intrinsèque de d_app et D_fact : 109 fibres, mécanisme et extension

*Date : 19/12/2026. Chantier indépendant, branche dédiée, PR en brouillon. Aucune modification de `main`, des branches existantes ni du Journal central. Aucune fusion.*

**Statuts** : [D] démontré ; [D-cand] preuve écrite, à relire ; [Calc] calcul exact ; [Conj] conjecture ; [À vérifier] ; [Ouvert].

## Réponse courte à la question directrice

**Sur le corpus étudié, l'égalité d_app = D_fact provient d'une véritable correspondance entre deux espaces, et non d'une coïncidence de dimensions.**

- **Correspondance d'espaces [Calc].** Pour chacune des 109 fibres (et des 172 fibres de l'extension), on a vérifié l'**égalité des sous-espaces** Im Θ + ⟨1_A, 1_B⟩ = ker M_σ, pour un appariement σ maximal. C'est une égalité d'espaces, pas seulement de dimensions.
- **Mécanisme général [D, conditionnel au Théorème 3′ des PR #30–#33].** Il est expliqué par deux arguments :
  - pour F₁ : l'injection naturelle Θ (Théorème 2) est surjective (Théorème 3′), puisque (H) est vraie sur tout le lieu admissible de F₁ ;
  - pour les sporadiques : rigidité et invariance par dilatation.
- **Hors de ces deux familles, rien n'est démontré.** Les 109 fibres, comme les paires de diamètre ≤ 112, ne contiennent **que** des membres de F₁ et des dilatations des 5 sporadiques. L'égalité universelle reste [Conj].

---

## Étape 1 : recalcul indépendant de d_app [Calc exact]

**Sources.**

- Les 109 fibres sont **régénérées** avec l'énumérateur C++ de la PR #34 (copie en lecture seule dans `src34/`, commit dans `src34/COMMIT_PR34.txt`).
- Les compteurs reproduits sont identiques à ceux de la PR #34 : 7 967 960 configurations, 3 984 640 classes, 109 fibres.
- **Aucun** résultat de la PR #36 n'est lu.

**Moteur** (`dapp_independant.py`). Arithmétique entière pure, élimination sans fractions, code écrit pour ce chantier ; aucun flottant. Pour chaque fibre :

1. les 21 distances de A et de B, avec vérification de l'égalité des multiensembles ;
2. les bijections entre occurrences de distances égales (∏ m_d! appariements) ;
3. les lignes de M_σ, de la forme e_j − e_i − (f_l − f_k) ;
4. dim ker_Q = 14 − rang ;
5. d_app = max_σ dim ker − 2 ;
6. un témoin : le σ maximal (liste des couples appariés) et une base entière de son noyau, dans `resultats_109.json`.

**Signes admissibles [D].** Les étiquettes sont croissantes, donc a_j − a_i > 0 et b_l − b_k > 0. L'égalité signée a_j − a_i = ε(b_l − b_k) **impose** ε = +1. L'orientation opposée donne la même ligne, au signe près.

*Contrôle.* On a refait tout le calcul avec le partenaire réfléchi D − B, ce qui renverse le signe global : on obtient le même d_app dans **109 cas sur 109**.

| d_app | Fibres |
|---|---|
| 1 | 7 |
| 2 | 102 |

Au total, 15 072 appariements, au plus 3 456 pour une même fibre. Le temps de calcul de d_app est de 4,1 s pour les 109 fibres.

## Étape 2 : comparaison exhaustive [Calc exact]

D_fact est recalculé par le moteur rationnel de la PR #27 (`deps/noyau_theta.py`). On prend la définition intrinsèque, dim(Im Θ + ⟨1_A, 1_B⟩) − 2, maximisée sur les choix F = f·R. Ce calcul est indépendant du moteur d'appariement.

**Tableau croisé.**

| | D_fact = 1 | D_fact = 2 |
|---|---|---|
| **d_app = 1** | **7** | 0 |
| **d_app = 2** | 0 | **102** |

- **Désaccords d_app ≠ D_fact : aucun.**
- **Accord avec les valeurs publiées par la PR #36** (D_fact = 1 exactement pour les 7 représentants listés) : **109 sur 109**.
- **Cas interrompus ou non résolus : aucun.**

**Profils de multiplicité des distances** (multiplicité : nombre de distances).

| Profil | Fibres |
|---|---|
| {1 : 11, 2 : 5}, F₁ générique | 86 |
| {1 : 6, 2 : 6, 3 : 1} | 6 |
| {1 : 9, 2 : 6} | 4 |
| {1 : 8, 2 : 5, 3 : 1} | 4 |
| {1 : 7, 2 : 4, 3 : 2} | 2 |
| {1 : 5, 2 : 5, 3 : 2} | 2 |
| {1 : 7, 2 : 7}, S2 | 2 |
| autres | 3 |

Le détail fibre par fibre est dans `resultats_109.json` et `journal_109.txt`.

**Temps de calcul.** d_app : 4,1 s au total. D_fact : 95 s au total (factorisation et Θ).

## Étape 3 : les sept fibres critiques [Calc exact + D]

| Représentant A | Partenaire B | Identification | Appariements (tous de noyau de dim 3) |
|---|---|---|---|
| {0,2,14,18,22,24,30} | {0,2,6,8,18,22,30} | **2 · S2** | 128 |
| {0,4,6,14,18,20,30} | {0,4,14,16,18,24,30} | **2 · S4** | 384 |
| {0,2,10,20,24,26,32} | {0,2,8,10,22,26,32} | **2 · S5** | 64 |
| {0,4,8,14,22,24,34} | {0,4,14,18,24,26,34} | **2 · S1** | 96 |
| {0,3,15,21,24,30,36} | {0,3,6,15,21,27,36} | **3 · S3** | 1 728 |
| {0,3,21,27,33,36,45} | {0,3,9,12,27,33,45} | **3 · S2** | 128 |
| {0,6,21,24,27,36,45} | {0,6,9,21,27,30,45} | **3 · S4** | 384 |

**Description explicite des directions admissibles.**

- Pour **tous** les appariements réalisés, et pas seulement le maximal, ker M_σ = ⟨1_A, 1_B, X⟩, où X = (A, B).
- La **seule** direction admissible hors translations est donc la **dilatation** de la paire.

**Pourquoi la dimension vaut 1 [D].**

1. Les sept fibres sont des **dilatations** λ·S_i des sporadiques, avec λ = 2 ou 3.
2. **Invariance par dilatation.** La dilatation est injective sur les distances. λX et X ont donc les mêmes classes de distances égales, donc les mêmes appariements réalisés, les mêmes matrices M_σ et les mêmes noyaux.
3. **Rigidité.** d_app(S_i) = 1 (PR #23, E4 ; recalculé ici).
4. Par Proposition G (PR #30), la variété est localement la réunion des noyaux réalisés, ici une seule droite de dilatation modulo translations.

**Côté factoriel.** Pour les choix factoriels, dim E = 3 et dim Im Θ = 2. On obtient Im Θ + ⟨1_A, 1_B⟩ = ⟨1_A, 1_B, X⟩, égalité d'espaces vérifiée.

## Étape 4 : recherche d'un mécanisme général

### 4.1 L'application naturelle

L'application est **Θ : E(F, G) → Q^A × Q^B** (PR #27, Théorème 2).

**Énoncé [D].** Θ induit une **injection**

> E / (ker Θ + ⟨translation commune⟩) ↪ ker M_{σ₀} / ⟨1_A, 1_B⟩,

pour un appariement σ₀ réalisé. D'où d_fact ≤ d_app **en toute généralité**.

**Surjectivité.** C'est le Théorème 3′ (PR #30–#33) : elle vaut si F est un choix compatible, (H) est vraie et (Max_σ) est vraie.

### 4.2 Ce qui est vérifié sur le corpus [Calc exact]

| Propriété | Résultat sur les 109 fibres |
|---|---|
| Égalité des **espaces** Im Θ + ⟨1_A, 1_B⟩ = ker M_σ, pour un σ maximal et un choix F réalisant D_fact | **109/109** |
| dim ker Θ, pour **tous** les choix admissibles | **1 partout** (glissement relatif des facteurs) |
| Appartenance à une famille | **102 membres de F₁**, avec (u, c) identifié, et **7 dilatations de sporadiques** ; **0 autre** |

**L'isomorphisme est donc constaté espace par espace, et pas seulement en dimension.** Il s'explique entièrement par des résultats démontrés :

- **Fibres F₁ (102) [D | Théorème 3′].** Les quatre hypothèses sont réunies : (H) est vraie sur tout le lieu admissible de F₁ (PR #29, axe 2, deux certificats) ; F = T(x^u) est compatible et irréductible pour tout u (PR #33, Capelli certifié) ; σ est maximal (dimension 4) ; on applique le Théorème 3′. **Égalité des espaces.**
- **Fibres sporadiques (7) [D].** d_fact ≤ d_app = 1 (Théorème 2), et d_fact ≥ 1 par la direction de dilatation (φ, ψ) ↦ λ(φ, ψ), qui est dans E et dont l'image contient X. Donc les deux valent 1, et les espaces sont égaux à ⟨1_A, 1_B, X⟩.

### 4.3 Graphes bipartis de coïncidences : un affinement du Théorème 2(a)

Le script `connexite_detail.py` examine les 218 choix F = f (avec R = 1) des 109 fibres.

- **G₁** (arêtes des groupes de coefficient 1 seulement, critère suffisant du Théorème 2(a)) : **connexe dans 206 choix sur 218**, déconnexe dans **12** (de 2 à 10 composantes). Exemples : F₁(1, −24), F₁(5, −1), 2·S2, 3·S2.
- **G₀** (tous les groupes, y compris de coefficient nul) : **connexe dans 218 choix sur 218**.
- Pourtant **dim ker Θ = 1 partout**.

**Conséquences.**

- La connexité de G₁ est **suffisante mais non nécessaire** pour dim ker Θ = 1 : il y a 12 contre-exemples à la nécessité [Calc]. Ce sont les groupes de coefficient nul (les annulations) qui « recollent » les composantes. C'est un rôle **structurel** des termes qui s'annulent, déjà pressenti dans la PR #27.
- **[D-cand]** La connexité de G₀ serait **nécessaire** pour dim ker Θ = 1 : chaque composante supplémentaire donnerait un glissement indépendant. La preuve doit encore traiter l'interaction avec la réflexion étiquetée, qui couple les extrémités de F.
- **[Conj]** G₀ connexe ⇔ dim ker Θ = 1.

### 4.4 Réponse à la question « injective, surjective, ou seulement de rang égal ? »

| Propriété | Statut |
|---|---|
| Injective (modulo ker Θ et translation commune) | **[D] en général** |
| Surjective | **[D]** sous (H) + (Max_σ) + choix compatible (Théorème 3′) ; **[Calc]** espace par espace sur les 109 + 172 fibres |
| « Seulement de rang égal » | **écarté** sur le corpus : les espaces coïncident |

## Étape 5 : extension ciblée

| Domaine | Nature | Paires | (d_app, D_fact) | Espaces égaux | Familles |
|---|---|---|---|---|---|
| Diamètres 26–45 : contrôle croisé de la PR #34 contre la liste z7b (PR #21) | **exhaustif**, deux énumérations indépendantes | 109 = 109 | — | — | ensembles de fibres **identiques** |
| Diamètres 46–60 (liste z7b) | **exhaustif** sur ce domaine | 132 | (2,2) × 126 ; (1,1) × 6 | 132/132 | F₁ 126, sporadiques 6 |
| Diamètres 61–112 | **sondage** (40 paires, graine 20261219) | 40 | (2,2) × 38 ; (1,1) × 2 | 40/40 | F₁ 38, sporadiques 2 |
| Configurations **non ambiguës** (diamètres 26–45) | **sondage** (20) | — | D_fact **non défini** : aucun choix factoriel ne produit un partenaire non trivial ; d_app(A, A) = d_app(A, D − A) = 6 (paires triviales) | — | — |

**Lecture des configurations non ambiguës.** L'invariant D_fact n'a de sens que pour une paire **non triviale**. Pour une configuration sans partenaire, il n'existe aucun choix admissible. C'est cohérent avec la Proposition L (PR #29) : la partie non réciproque est irréductible. Les paires triviales ont d_app = 6, soit 7 − 1 : B = A + s est libre. La comparaison n'y est **pas** pertinente, et ces cas ne sont **pas** des contre-exemples.

## Contre-exemples

- **Aucun contre-exemple à d_app = D_fact** sur les 109 + 132 + 40 fibres.
- **Contre-exemple à la nécessité du critère « G₁ connexe »** : 12 choix sur 218 [Calc].
- **Rappel des contre-exemples antérieurs, non contredits.** d_fact **par choix** peut être strictement inférieur à d_app : c'est le cas de Φ₇ mal placé (PR #27, #29). L'égalité porte sur le **maximum** D_fact.

## Proposition de théorème (justifiée par ce qui précède)

**Théorème (sur F₁ et les dilatations des sporadiques) [D | Théorème 3′].** Pour toute paire homométrique non triviale à 7 points (A, B) appartenant à F₁ (point admissible) ou dilatation d'un des 5 sporadiques :

- D_fact(A, B) = d_app(A, B) ;
- plus précisément, pour un choix compatible F et un appariement σ maximal, Θ induit un **isomorphisme** E / (ker Θ + translation commune) ≅ ker M_σ / ⟨1_A, 1_B⟩.

**Hors de ces familles.** C'est l'objet de la conjecture C2′ [Conj]. Il n'existe à ce jour **aucun** exemple de paire à 7 points hors de ces familles. Le théorème couvrirait donc toutes les paires à 7 points si la **classification** (F₁ + 5 sporadiques) était vraie. Cette classification est démontrée jusqu'au diamètre 112 et conjecturale au-delà.

**Réponse à la question directrice.** Sur toutes les configurations connues, l'égalité vient d'une **correspondance démontrée** : l'injection naturelle Θ est surjective. Ce n'est pas une coïncidence. Son extension à d'éventuelles paires hors classification est **ouverte**.

## Fichiers et reproduction

**Scripts.**

| Script | Rôle |
|---|---|
| `dapp_independant.py` | Étapes 1, 2 et 4 |
| `fibres_critiques.py` | Étape 3 |
| `connexite_detail.py` | Étape 4.3 |
| `extension.py` | Étape 5 |

**Données.**

- `fibres_ambigues_k7_D26_45.json`, régénéré à partir de `src34/`.
- `resultats_109.json`, `resultats_z7b_46_60.json`, `resultats_sondage_61_112.json`, `resultats_non_ambigus.json`.
- Les journaux `journal_*.txt` et les sorties `sortie_*.txt`.
- Les dépendances dans `deps/` : `noyau_theta.py` (PR #27) et `z7b_6_112.txt` (PR #21).

**Reproduction.** `REPRODUIRE.sh` régénère tout dans un dossier séparé, compare aux références **sans les écraser**, et sort avec un code non nul en cas d'écart. Le manifeste est `EMPREINTES_SHA256.txt`.
