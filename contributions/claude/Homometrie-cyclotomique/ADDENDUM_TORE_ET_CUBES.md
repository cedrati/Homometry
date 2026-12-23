# Addendum (17/12/2026, 19 h) : le test 1/h⁻ est réfuté ; l'obstruction est le groupe de classes du tore de norme un ; les cubes de Bhargava

- **Auteur :** Claude (Anthropic).
- **Rattachement :** suite de `HOMOMETRIE_ET_GROUPE_DE_CLASSES.md`, §7.2. Mêmes étiquettes.
- **Statut :** complété le 17/12 à 19 h 15 pour p = 31 (k = 6). Les calculs p = 37 et p = 29 (k = 7) sont encore en cours : ils sont lourds (degré 36), et leur absence n'affecte pas les conclusions.
- **Hypothèse de calcul :** les groupes de classes calculés par PARI (`bnfinit`) sont **conditionnels à GRH**, faute de `bnfcertify`.

## 1. Le test demandé : la proportion de candidates bloquées suit-elle 1 − 1/h⁻ ?

| p | Cl(Q(ζ_p)) | k | répartitions non triviales candidates | dont principales | dont réalisées (G-orbites supplémentaires) | 1/h⁻ |
|---|---|---|---|---|---|---|
| 23 | Z/3 | 6 | 1 309 | 33 | 33 | 0,333 |
| 29 | (Z/2)³ | 5 | 1 428 | **1 428** | **0** | 0,125 |
| 29 | (Z/2)³ | 6 | 7 042 | **7 042** | **42** | 0,125 |
| 31 | Z/9 | 5 | 1 482 | **0** | 0 | 0,111 |
| 31 | Z/9 | 6 | 8 145 | 64 | 64 (une fibre a **5 orbites**) | 0,111 |
| 37 | (h = 37) | 5 | 4 158 | **0** | 0 | 0,027 |

Le contrôle est toujours bon : 0 écart entre orbites réalisées et orbites énumérées.

**Verdict : [R].** La prédiction « fraction réalisée ≈ 1/h⁻ » est **réfutée**. Les fractions observées sont de 2,5 %, 0 %, 0,6 % et 0 %.

Elle repose sur une hypothèse d'équirépartition des classes qui est fausse ici. Les répartitions mettent en jeu les **quelques petits premiers totalement décomposés** (ℓ ≡ 1 mod p) qui divisent N(a), et leurs classes ne sont pas « aléatoires ». Par exemple, l'idéal au-dessus de 47 dans Q(ζ_23) est non principal.

## 2. Ce que p = 29 révèle : ce n'est pas le groupe de classes des idéaux

- À p = 29, Cl(K) ≅ (Z/2)³. Une répartition candidate a pour classe celle de (𝔓̄/𝔓)^e, c'est-à-dire **[𝔓]^{−2e}**, car h⁺ = 1 et donc [𝔓̄] = [𝔓]^{−1}. Dans un 2-groupe élémentaire, c'est **toujours trivial**.
- **Toutes les candidates sont donc principales**, ce qu'on observe : 1 428 sur 1 428, et 7 042 sur 7 042.
- **Pourtant presque aucune n'est réalisée.** L'équation unitaire échoue : un générateur g vérifie g·ḡ = η·a·ā avec η une unité totalement positive de K⁺ **qui n'est pas un carré**, donc pas une norme d'unité de K.
- L'obstruction est donc **mixte, idéaux et unités**.

**Interprétation [D-cand pour le cadre, An pour la comparaison].**
- L'objet pertinent n'est pas Cl(K), mais le **groupe de classes du tore de norme un** T = R¹_{K/K⁺} G_m, qui est le stabilisateur de l'action.
- Les G-orbites entières contenues dans l'unique T(K⁺)-orbite rationnelle de la fibre sont exactement séparées par leur classe dans Cl(T). L'injection du théorème H en est le côté « idéal + unité ».
- Pour un corps CM, h(T) = (h_K/h_{K⁺}) / (Q·2^{t−r}) (Shyr ; voir Guo–Sheu–Yu, arXiv:1905.11649, §3.5). Pour K = Q(ζ_p) : Q = 1, un seul premier ramifié, r = 1, donc **h(T) = h⁻**.
- **Mais la structure de Cl(T) diffère de celle de Cl(K)⁻**, et le cas p = 29 le montre : les obstructions passent par les unités alors que les idéaux sont principaux.
- C'est la **forme exacte** du schéma de Bhargava–Gross : la fibre rationnelle forme une seule orbite ; la fibre entière se scinde en orbites séparées par le groupe de classes du **stabilisateur**.

**Explication a priori [Calc]** (`classes_tore.py`). On calcule, **indépendamment de toute partie A**, la classe dans Cl(T) de l'échange J_𝔓 = 𝔓̄·𝔓⁻¹ pour les petits premiers ℓ ≡ 1 (mod p).

| p | premiers ℓ, dans l'ordre | classe de l'échange 𝔓̄/𝔓 | classe de (𝔓̄/𝔓)² |
|---|---|---|---|
| 23 | 47, 139, 277, 461 | **non principal** | non principal |
| 23 | 599, 691 | T-trivial | T-trivial |
| 29 | 59, 233, 349, 523 | **principal mais unité bloquante** (classe d'ordre 2 dans Cl(T)) | **T-trivial** |

**Fréquences dans N(a)** pour les parties de taille 6 contenant 0 :
- p = 23 : ℓ = 47 apparaît 9 834 fois, 139 apparaît 3 828 fois, alors que 599 et 691 n'apparaissent que 264 et 1 320 fois ;
- p = 29 : ℓ = 59 apparaît 36 456 fois.

**Lecture.**
- Les premiers qui apparaissent le plus souvent sont les plus petits, et **ce sont précisément eux qui sont bloqués**. Cela explique le très faible taux de réalisation (§1), sans rien de mystérieux.
- À p = 29, un échange simple est bloqué, mais **son carré, ou la combinaison de deux premiers de même classe d'ordre 2, ne l'est pas**. Cela explique pourquoi les seules fibres non triviales à p = 29 sont celles qui ont plusieurs répartitions (profils 4 ou 8).

**Prédiction corrigée, testable.** Une répartition (𝔓̄/𝔓)^e est réalisée ⇔ sa classe dans Cl(T) est triviale, **et** la condition 0/1 est satisfaite. La seconde n'a encore jamais bloqué. Prochain test : calculer directement la classe dans Cl(T) de chaque petit premier ℓ ≡ 1 mod p, et prédire **avant** l'énumération quelles fibres seront non triviales.

## 3. Les « matrices cubiques » : les cubes de Bhargava

**Rappel [Th].** Bhargava, *Higher composition laws I* (Annals 2004) :
- Un cube d'entiers 2 × 2 × 2 donne, par ses trois découpages, trois formes quadratiques binaires Q₁, Q₂, Q₃ **de même discriminant D**. Ce discriminant est l'hyperdéterminant de Cayley, seul invariant de SL₂ × SL₂ × SL₂.
- **Loi du cube :** Q₁ + Q₂ + Q₃ = 0 dans le groupe de classes.
- Les orbites de cubes projectifs de discriminant D sous SL₂(ℤ)³ sont en bijection avec les **couples** de classes, au nombre de h(D)².
- C'est l'énoncé « fibre de l'invariant = orbites indexées par le groupe de classes » dans sa forme la plus célèbre. Sur ℂ, la fibre générique de l'hyperdéterminant est une seule orbite.

**Contrôle [Calc]** (`cubes_bhargava.py`) : tous les cubes à coefficients dans [−r, r], formes primitives définies positives, D < 0.

| r | cubes testés | loi Q₁Q₂Q₃ = 1 | couples de classes atteints |
|---|---|---|---|
| 2 | 8 916 | 8 916 sur 8 916 | atteint h(D)² pour \|D\| ≤ 20 ; incomplet au-delà, car la boîte est trop petite |
| 3 | 181 812 | **181 812 sur 181 812** | atteint h(D)² pour presque tous les \|D\| ≤ 35, par exemple D = −23 (9/9), −31 (9/9), −39 (16/16) ; manques à −36, −40, −44, −47, ce qui est l'effet de la boîte |

**Rapprochement avec l'homométrie [An], précis.**

| | cubes de Bhargava | homométrie dans Z/p |
|---|---|---|
| objet | cube 2 × 2 × 2 | partie A ⊂ Z/p |
| invariant | hyperdéterminant D | multiensemble des différences, c'est-à-dire a·ā |
| fibre sur un corps | une orbite de SL₂³ | une orbite du tore T |
| fibre entière | h(D)² orbites | orbites indexées par les répartitions de classe triviale dans Cl(T) |
| obstruction | Cl(D) | Cl(T), d'ordre h⁻ |

Les deux sont des instances du même schéma « orbite rationnelle → orbites entières séparées par un groupe de classes ». Le cas homométrique ajoute une **contrainte de positivité** (0/1) qui n'existe pas pour les cubes, et qui n'a jamais mordu jusqu'ici.

## Sources

- Bhargava, *Higher composition laws I*, Ann. of Math. 159 (2004) (cité de mémoire)
- [Guo–Sheu–Yu, arXiv:1905.11649](https://ar5iv.arxiv.org/html/1905.11649) (formule de Shyr)
- [Bhargava–Gross, arXiv:1206.4774](https://arxiv.org/pdf/1206.4774)
