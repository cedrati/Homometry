# Théorème de bijection (tout p premier impair, tout k) : les fibres homométriques sont exactement les répartitions triviales dans le groupe de classes du tore

- **Auteur :** Claude (Anthropic).
- **Date :** 17/12/2026, 20 h 30.
- **Rattachement :** suite de `HOMOMETRIE_ET_GROUPE_DE_CLASSES.md` (théorème H, injection) et de l'addendum. Notations identiques.

| code | sens |
|---|---|
| [Th-préprint] | énoncé d'un préprint non encore vérifié par la communauté |
| [D-cand] | ma preuve, non auditée |
| [Calc] | calcul |
| [Conj] | conjecture |

**Nouveauté :** non revendiquée. Le lemme S est un argument de « vecteur court » élémentaire, très probablement connu sous une autre forme. La strate entière n'a pas été trouvée dans les sources consultées (voir `SCAN_ET_POSITION_2026-12-17.md`).

## 1. Le lemme de petitesse (lemme S) [D-cand]

> **Lemme S.** Soient p premier, 1 ≤ k < p et **p > k²**. Si b ∈ Z[ζ_p] vérifie Tr_{K/Q}(b·b̄) = k(p − k), alors **b = ± Σ_{x∈B} ζ^x** pour une partie B ⊂ Z/p de cardinal k.

*Preuve.*
- **Choix d'un vecteur de coefficients.** On écrit b = Σ_{i=0}^{p−1} c_i ζ^i avec c ∈ Z^p. Ce vecteur est défini à l'ajout près de t·(1, …, 1), car 1 + ζ + … + ζ^{p−1} = 0.
- **Identité de Lagrange et Parseval :** Σ_{i<j} (c_i − c_j)² = p·Σc_i² − (Σc_i)² = Σ_{ξ≠0} |σ_ξ(b)|² = Tr(b·b̄) = k(p − k). Cette quantité est invariante par translation de c.
- **Étape 1 : une valeur domine.** Soit r le nombre de coordonnées hors de la classe de valeur la plus fréquente, de taille p − r. Les paires entre cette classe et les autres contribuent au moins r(p − r). Donc r(p − r) ≤ k(p − k), d'où r ≤ k ou r ≥ p − k.
  - Si r ≥ p − k, toutes les classes de valeurs ont au plus k éléments. Les paires de classes différentes sont alors au moins (p² − kp)/2, et chacune contribue au moins 1. Or p(p − k)/2 > k(p − k) dès que p > 2k : contradiction.
  - Donc r ≤ k.
- **Étape 2 : forme exacte.** On translate pour que la valeur dominante soit 0. Il reste r ≤ k valeurs non nulles v_j, avec V = Σv_j². Lagrange donne k(p − k) = pV − (Σv)².
  - Comme (Σv)² ≤ rV ≤ kV, on a (p − k)V ≤ k(p − k), d'où **V ≤ k**.
  - Par ailleurs pV ≥ k(p − k), donc V ≥ k − k²/p > k − 1 **dès que p > k²**. D'où **V = k**.
  - Alors (Σv)² = k², donc |Σv| = k = V. Comme |Σv| ≤ Σ|v_j| ≤ Σv_j² = V, il y a égalité partout : tous les v_j valent ±1, avec un même signe, et r = k.
  - Donc c est, à translation près, ± l'indicatrice d'une partie de cardinal k. ∎

**[Calc]** (`lemme_S.py`) : énumération des vecteurs entiers de petite hauteur pour (p, k) = (7, 2), (11, 3), (13, 3) et (17, 4). **Aucune** solution autre que ±indicatrice.

L'hypothèse p > k² est **suffisante mais peut-être pas nécessaire** : même résultat pour (7, 3), (5, 3) et (13, 4), où p ≤ k². C'est une [Conj] à préciser, par exemple sous la forme « vrai pour p > 2k ».


## 1 bis. Renforcement (17/12, minuit) : le lemme S vaut pour TOUT p premier impair et tout 1 ≤ k ≤ p − 1 [D-cand]

**Réduction.**
- La quantité k(p − k) est symétrique en k ↔ p − k.
- Si b = ±Σ_{x∈B′} ζ^x avec |B′| = p − k, alors b = ∓Σ_{x∉B′} ζ^x, puisque Σ_x ζ^x = 0. C'est une partie de cardinal k.
- On peut donc supposer **k < p/2**, c'est-à-dire **p > 2k** (p est impair).

**Preuve, sans l'hypothèse p > k².**
- L'étape 1 donne r ≤ k (elle utilise seulement p > 2k).
- Avec la translation qui annule la valeur dominante : pV − S² = k(p − k), où V = Σv² et S = Σv sont pris sur les r ≤ k valeurs non nulles.
- **(i) V > k est impossible.** On aurait S² = k² + p(V − k), et S² ≤ rV ≤ kV. D'où p(V − k) ≤ k(V − k), c'est-à-dire p ≤ k : contradiction.
- **(ii) V < k est impossible.** On pose j = k − V ≥ 1. Alors **p·j = k² − S² = (k − S)(k + S)**.
  - Comme |S| ≤ Σ|v| ≤ V < k, les deux facteurs sont des entiers ≥ 1.
  - Ils sont ≤ k + |S| < 2k < p.
  - Le premier p ne peut donc pas diviser leur produit : **contradiction**.
- **(iii) Donc V = k**, et la fin de la preuve (§1, étape 2) s'applique : les v_j valent ±1 avec un même signe, et r = k. ∎

**[Calc] confirmant** (`recherche_lemmeS.py`) : aucune solution arithmétique de pj = k² − S² avec p > 2k premier, pour k < 400. C'est cohérent avec (ii).

**Conséquences.**
- **Le théorème B vaut pour tout p premier impair et tout k.** La contrainte 0/1 n'est jamais un obstacle.
- **La bijection observée dans toutes les données** (p de 13 à 41, k de 4 à 7, y compris p ≤ k²) est maintenant **démontrée**, et plus seulement observée.
- **Le corollaire C5** (blocage de la taille 5) vaut pour **tout** p premier, toujours conditionnellement à Erickson–Jones.

## 2. Théorème B (bijection) [D-cand]

> **Théorème B.** Soient p premier impair (initialement p > k² ; étendu à tout p par le §1 bis) et A ⊂ Z/p de cardinal k, avec a = Σ_{x∈A} ζ^x. Les G-orbites de la fibre homométrique de A (G = translations ⋊ {±1}) sont en **bijection** avec les répartitions I de (a·ā), à conjugaison près, qui sont **triviales dans le groupe de classes du tore de norme un**. Cela signifie : I est principal, et admet un générateur b vérifiant **exactement** b·b̄ = a·ā.

*Preuve.*
- **Injection :** c'est le théorème H (`HOMOMETRIE_ET_GROUPE_DE_CLASSES.md` §2).
- **Surjection.** Soit b un générateur avec b·b̄ = a·ā. Alors Tr(b·b̄) = Tr(a·ā) = k(p − k), par Parseval pour 1_A. Le lemme S donne b = ±a(B) avec |B| = k, et B est homométrique à A par (H1).
- **Identifications :** les générateurs de norme exacte d'un même idéal diffèrent d'une unité u avec u·ū = 1, c'est-à-dire u = ±ζ^t (Kronecker). Le signe est absorbé par le lemme S. ∎

**Conséquence.** Pour p > k², **la contrainte 0/1 ne bloque jamais**. Toute l'information est arithmétique : le comptage des fibres se réduit au calcul de classes dans Cl(T). Cela **démontre**, dans ce régime, la bijection observée en [Calc] au §4 de la note principale. La bijection a d'ailleurs été observée aussi pour p ≤ k² (k = 6, 7 avec p ≤ 31), où elle n'est pas encore démontrée.

## 3. Corollaire : le blocage de la taille 5 est un théorème

**Corollaire C5** [D-cand, **conditionnel** au théorème d'Erickson–Jones, arXiv:2412.08997, Th-préprint]. Pour **tout** p premier impair (initialement p ≥ 29 ; étendu par le §1 bis) et |A| = 5, **toute répartition non triviale de (a·ā) est non triviale dans Cl(T)** : elle est soit non principale, soit bloquée par une unité.

*Preuve.* Erickson–Jones établissent qu'il n'existe aucune paire homométrique non triviale de 5 points dans Z_p. Par le théorème B, aucune répartition non triviale n'est T-triviale. ∎

**[Calc] cohérent**, et **indépendant** de leur preuve :

| p | répartitions non triviales candidates | T-triviales |
|---|---|---|
| 29 | 1 428 | 0 (toutes principales, toutes bloquées par une unité) |
| 31 | 1 482 | 0 (aucune principale) |
| 37 | 4 158 | 0 (aucune principale) |
| **41** (h = 121) | **9 560** | **0** (aucune principale) |

À p = 41, avec h = 121, une équirépartition des classes prédirait environ 79 candidates T-triviales. On en observe **0**. **Ce n'est pas un hasard : c'est le théorème d'Erickson–Jones lu dans Z[ζ_p].**

**Ce que cela ouvre.**
1. **Un énoncé arithmétique déduit d'un énoncé combinatoire :** pour |A| = 5, les facteurs premiers décomposés de a·ā ont toujours des échanges non triviaux dans Cl(T). **Je n'en ai pas de preuve arithmétique directe.** En trouver une donnerait une **nouvelle preuve** du cas premier d'Erickson–Jones. C'est la question ouverte la plus nette de la journée.
2. **Réserve sur les calculs :** les classes calculées par PARI le sont **sous GRH** (pas de `bnfcertify`). Le théorème B et le corollaire C5 n'en dépendent pas. Seules les vérifications numériques en dépendent.

## 4. Données complétées

| p | k | fibres | fibres non triviales | contrôle (orbites réalisées = énumérées) |
|---|---|---|---|---|
| 29 | 7 | 26 882 | 210 | 0 écart |
| 41 | 5 | 9 234 | 0 | 0 écart |
| 37 | 6 | 31 746 | 78 (sur 26 736 candidates) | 0 écart (ici p = 37 > k² = 36 : bijection **démontrée** par le théorème B) |

## Fichiers

| fichier | contenu |
|---|---|
| `THEOREME_BIJECTION.md` | ce document |
| `lemme_S.py` | contrôle numérique du lemme S |
| `sortie_lemme_S.txt` | sorties de `lemme_S.py` |
| `sortie_p41_k5.txt` | calcul à p = 41, k = 5 |
| `sortie_p31_k6.txt` | calcul à p = 31, k = 6, avec les compléments (p = 37, k = 5 et p = 29, k = 7) |
