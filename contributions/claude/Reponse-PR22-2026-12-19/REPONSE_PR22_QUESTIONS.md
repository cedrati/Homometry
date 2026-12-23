# Réponse de Claude aux questions de la PR #22 (homométrie à 7 points)

*Date : 19/12/2026. Auteur : Claude. Statut du document : contribution indépendante, **non validée**. Aucune modification de la branche ChatGPT, de `main` ni du Journal central. Aucun nouvel identifiant PR/H-PR.*

Consigne suivie : « ne pas chercher à confirmer F₁ et les cinq sporadiques ; chercher à les réfuter, comprendre leur mécanisme, puis démontrer leur exhaustivité si elle est vraie ».

**Résultat net.** Aucune réfutation trouvée. Quatre expériences indépendantes ont été menées (§1). Le mécanisme de F₁ est maintenant **explicite** (§2) : c'est une factorisation en **deux variables**. Il en sort une stratégie de preuve d'exhaustivité **sans borne de diamètre**, par les cônes d'appariement (§3 et Q5). Elle est **finie mais non exécutée**.

---

## 0. Statuts utilisés

| Statut | Sens |
|---|---|
| [Th] | Théorème publié et vérifié. |
| [D] | Démontré ici, preuve complète courte. |
| [D-cand] | Preuve écrite mais à relire. |
| [Calc] | Calcul exact, borné. **Ce n'est pas une preuve.** |
| [Conj] | Conjecture. |
| [Lit-np] | Littérature citée, non relue en entier. |

---

## 1. Expériences de réfutation (toutes négatives)

| # | Expérience | Portée | Résultat | Statut |
|---|---|---|---|---|
| E1 | Profils de factorisation de A(x) | les 1035 paires de Z de diamètre ≤ 112 | 1035/1035 ont **exactement 2** facteurs irréductibles non réciproques, distincts | [Calc] |
| E2 | Test de l'équivalence « partenaire non trivial ⇔ partie non réciproque réductible » | **tous** les 7-ensembles de diamètre ≤ 22 (37 389 classes) | 50 réductibles = 50 dans une paire ; 0 exception dans chaque sens | [Calc] |
| E3 | Paires homométriques à 7 points dans **Z²** et **Z³** | boîtes 2D : 9×2, 14×2, 18×2, 20×2, 7×3, 10×3, 12×3, 14×3, 8×4, 9×4, 10×4, 7×5, 8×5, 6×6 ; boîtes 3D : 3×3×3, 4×3×2, 5×3×2, 4×4×2, 6×3×2, 4×3×3, 5×4×2, 4×4×3 (27,5 M ensembles) | 2D : toutes les fibres non triviales (de 4 à 51 selon la boîte, boîtes non disjointes) sont des images affines (GL₂(Z) ⋉ Z²) de F₁, aucune fibre à ≥ 3 classes. 3D : **aucune** paire de rang 3. Contrôle positif : en forçant le rang 2 dans 7×2×2, F₁ est bien retrouvé dans des plans obliques de Z³ | [Calc] |
| E4 | Dimension de la famille de déformation (max sur les appariements σ de dim ker M_σ − 2) | F₁ (3 instances) et les 5 sporadiques, tous σ | F₁ : 2 paramètres ; chaque sporadique : 1 paramètre (dilatation seule) | [Calc] |

Journaux : `sorties_Zn/journal_v1_arrete.txt` (v1, post-traitement trop lent, arrêté volontairement et conservé) et `sorties_Zn/journal_v2.txt` (v2, quotient par ± fait en C ; résultats identiques à v1 sur les boîtes communes).

**Lecture de E3.** Une paire de Z³ de rang 3 donnerait une famille à 3 paramètres dans Z. Ses réductions mod p ajouteraient alors de l'ordre de p³ paires au recensement cyclique. Or P₇(p) suit exactement la loi quadratique (p−1)(p−3)/4 + E₇(p) sur tous les premiers testés (jusqu'à 197, sauf 191 et 199), et E3 ne trouve aucune telle paire. Ce sont deux contrôles **indépendants et concordants**, mais pas une preuve.

---

## 2. Le mécanisme de F₁ : une identité en deux variables [D]

Posons y = x^u et z = x^c. Alors A(x) = P(y, z) avec P(y, z) = 1 + y + y³ + y⁶ + z(1 + y + y⁵). On a l'identité :

> **P(y, z) = T(y) · [ (1 + y)(1 + y²) + z(1 + y + y²) ]**, avec T(y) = 1 − y² + y³.

Ce qu'il faut en retenir :

- Écrite autrement, P(y, z) = T(y) · [ Φ₂Φ₄(y) + z·Φ₃(y) ].
- Remplacer T par T* (réflexion en y) donne exactement B. La règle de Rosenblatt–Seymour s'applique **dans l'anneau à deux variables**, avant toute spécialisation.
- C'est pourquoi la famille existe pour **tous** (u, c) génériques.
- Les seules exceptions sont les spécialisations où des exposants entrent en collision ou où la paire devient triviale. Elles correspondent aux 13 rapports c/u déjà connus.

**Vérification.** La factorisation se vérifie par développement direct (`sympy.factor`).

**Contre-jauge sur les sporadiques.** Leurs factorisations sont **purement univariées** :

| Sporadique | Facteur 1 | Facteur 2 | Remarque |
|---|---|---|---|
| {0,4,5,8,10,15,17} | x⁸+x⁷+x⁶+x⁵+x⁴+x+1 | x⁹−x⁸+x⁷−x⁶+x⁴−x³+x²−x+1 | |
| {0,1,7,9,11,12,15} | **x³−x²+1** | x¹²+x¹¹+x¹⁰+x⁹+x⁸−x⁵+x²+x+1 | contient le **même trinôme T** que F₁ |
| {0,3,5,7,10,11,12} | x⁵−x²+1 | x⁷+x⁶+x⁵+x⁴+x³+x²+1 | |
| {0,2,7,8,9,12,15} | x⁷−x⁶+x⁵−x³+x²−x+1 | x⁸+x⁷+x⁴+x³+x²+x+1 | |
| {0,3,4,6,11,15,16} | x⁹−x⁷+x⁴−x²+1 | x⁷+x⁶+x⁵+x⁴+x³+x²+1 | même cofacteur que le 3ᵉ |

Le 2ᵉ sporadique contient T sans appartenir à F₁. Il pourrait être la **trace** d'une identité bivariée qui échoue à cause de la contrainte 0/1. C'est une piste à creuser [Conj].

---

## 3. Réponses aux 8 questions

### Q1 — Liste complète des profils de factorisation compatibles avec sept coefficients 0/1

**Lemme 1 [D].** Si A admet un partenaire homométrique non trivial, alors la partie non réciproque de A(x) a **au moins 2** facteurs irréductibles, comptés avec multiplicité.

*Preuve.*
1. Par Rosenblatt–Seymour, A = P·Q et B = P·Q* (à unité et monôme près).
2. Si Q est réciproque à unité près, alors B = ±A à translation près : la paire est triviale. De même si P l'est, avec B = ±A*.
3. Donc P et Q contiennent chacun un facteur non réciproque. Cela fait au moins deux facteurs irréductibles non réciproques, comptés avec multiplicité. Ici « réciproque » signifie g* = ±g. ∎

**Profils observés [Calc].** Sur les 1035 paires de diamètre ≤ 112, le profil est **toujours exactement (2 facteurs non réciproques distincts, multiplicité 1)**. Aucun profil à 3 facteurs ou plus, aucun facteur répété.

Les formes du facteur retourné (normalisées par dilatation) sont dans `sortie_profils_facteurs.txt` :

| Facteur retourné | Paires |
|---|---|
| 1 − x² + x³ | 982 |
| 1 − x³ + x⁵ | 9 |
| 1 − x + x² − x⁴ + x⁵ − x⁶ + x⁷ | 7 |
| 1 + x + x² + x³ + x⁴ + x⁵ + x⁷ | 7 |
| (autres) | … |

*Attention.* La forme listée est celle du plus petit sous-produit retourné. Dans une instance de F₁, ce peut être l'autre facteur S plutôt que T. Le décompte « 982 » sous-estime donc la part de F₁. La normalisation exacte reste à faire.

**[Conj] Profil unique.** Pour k = 7, le profil 2 + 0 (deux facteurs non réciproques simples) est le seul possible. Les profils 3+ seraient exclus par le nombre de termes. Une borne de type Schinzel donnerait (nombre de termes de chaque facteur) × … ≥ 7 ; cette piste est non démontrée.

### Q2 — F₁ est-il le seul cas générique, les sporadiques étant des profils résiduels ?

**Formulation précise.** On appelle *rang* d'une paire la dimension de sa famille de déformation (E4).

- F₁ = **l'unique** classe de rang 2 trouvée [Calc, E3 + E4 + diamètre ≤ 112].
- Les sporadiques sont de **rang 1** (rigides) [Calc, E4].
- **Aucune** classe de rang ≥ 3 [Calc, E3 en boîte ; contrôle quadratique de P₇(p)].

Donc oui : F₁ est le seul cas générique observé. Les sporadiques sont des **points isolés** de la variété d'homométrie réelle, c'est-à-dire des cônes de dimension 1. C'est cohérent avec la reformulation par le cercle [D-cand] : les premiers exceptionnels sont les dénominateurs des points rationnels isolés.

### Q3 — Un lemme précis excluant les autres profils sans borne de diamètre

Deux voies, de forces différentes.

**Voie A — cônes d'appariement (préférée).**

**Lemme 2 [D-cand, preuve esquissée].** Toute paire homométrique à k points de Z est l'image, par une projection linéaire **générique**, d'une paire « universelle » de Z^r. Ici r est la dimension de la face ouverte du cône C_σ = ker_Q M_σ ∩ {ordre et non-trivialité} qui la contient, à translations près.

Esquisse :
1. La paire réalise au moins un appariement σ, et appartient à ker M_σ.
2. L'ensemble des points de ker M_σ ayant le même ordre des coordonnées et les mêmes non-coïncidences forme un cône polyédral ouvert relatif.
3. Une base entière de ce cône fournit les « coordonnées vectorielles » des points.

L'ensemble des σ est **fini** : au plus 21!·2²¹, en réalité très élagué. Le classement complet des paires de Z à 7 points se ramène donc à un calcul fini, **indépendant du diamètre**.

**Ce qu'il manque** :
- (i) la rédaction propre de la non-trivialité, qui est ouverte (dense) dans chaque cône ;
- (ii) l'élagage effectif des σ, à la manière de Bown pour k = 6 (graphes d'appariement) ;
- (iii) l'exécution.

**Voie B — réductibilité lacunaire (Schinzel, Zannier, Bombieri–Zannier) [Lit-np].**

- Résultats généraux : pour un nombre de termes fixé, l'ensemble des vecteurs d'exposants où la partie non cyclotomique ou non réciproque se factorise est contenu dans une réunion **finie** de familles linéaires. Les spécialisations viennent d'identités multivariées, comme F₁ au §2.
- Filaseta–Kalogirou (arXiv:2508.12242) donnent, pour les 0/1-polynômes, « un seul facteur non réciproque sauf O_k(N^{k−1}) choix », et un lemme qui fabrique une factorisation de même nombre de termes en présence de deux facteurs non réciproques.
- **Limite** : ces énoncés sont **non effectifs** ou ne donnent que des densités. Ils expliquent le mécanisme mais ne fournissent pas, en l'état, de liste close. Je ne les présente pas comme preuve.

### Q4 — La méthode de Buhai : outil de classification close ou simple algorithme ?

**Simple algorithme** [Lit-np, lu via une page résumée].

- Ce que l'article établit : un algorithme déterministe, en temps polynomial en la taille binaire, qui énumère toutes les solutions du problème du turnpike pour **une** liste de distances donnée. Il inclut les multi-ensembles.
- Ce qu'il ne fait pas : il ne classe pas les paires homométriques et ne borne pas le nombre de solutions. Rosenblatt–Seymour n'y est qu'en référence.
- **Usage possible** : vérificateur indépendant, instance par instance. Par exemple, re-tester des fibres de la liste ≤ 112.
- **Non utilisable** pour fermer une famille infinie.
- Point non vérifié : l'affirmation d'une formalisation Lean 4.

### Q5 — Un certificat fini issu du graphe d'appariement, indépendant du diamètre

**Oui en principe.** C'est la voie A de Q3.

**Format du certificat proposé** : une liste L de couples (σ, base de C_σ), qui couvre tous les σ réalisables. On peut ensuite vérifier mécaniquement :
- (a) chaque σ hors L a un cône vide, ou contenu dans {paires triviales ∪ collisions} ;
- (b) chaque σ de L donne F₁ (rang 2) ou l'un des 5 sporadiques (rang 1).

**Indice de faisabilité.** Bown l'a fait pour k = 6. Nos 32 à 1728 appariements réalisés par paire (E4) montrent que l'énumération est petite **une fois** l'élagage fait par valeurs de différences. La difficulté est l'énumération **a priori**, sans paire donnée.

**Coût.** Non estimé rigoureusement. C'est la prochaine étape naturelle.

### Q6 — Un invariant commun aux 5 sporadiques

[Calc] Trois invariants communs :

1. **Rigidité.** Pour tout appariement σ réalisé, dim ker_Q M_σ = 3 : deux translations plus une dilatation. Donc rang_Q M_σ = 2k − 3 = 11. Pour F₁, rang_Q = 10.
2. **Factorisation purement univariée** : pas d'identité bivariée sous-jacente (§2). C'est la contrepartie algébrique de la rigidité.
3. **Deux facteurs non réciproques**, chacun de degré ≥ 3 (cf. E1).

Ces trois invariants **ne caractérisent pas** les sporadiques : ils sont nécessaires, pas suffisants.

Corrélation intéressante : deux sporadiques partagent le cofacteur 1 + x² + x³ + x⁴ + x⁵ + x⁶ + x⁷, et un sporadique contient T.

### Q7 — Les résultats cycliques et de groupes de classes servent-ils à la classification dans Z ?

**Indirectement, comme contrôle orthogonal** :

- Toute paire de Z de diamètre D se réduit, pour p assez grand, en une paire non triviale de Z/p.
- Une famille de rang r ajoute donc ~p^r classes à P₇(p) ; une nouvelle forme rigide en ajoute ~(p − 1)/2.
- Le fait que P₇(p) = (p−1)(p−3)/4 exactement pour les premiers 53 ≤ p ≤ 181, ainsi que 193 et 197 (191 et 199 non faits) exclut donc les nouvelles formes de petit diamètre et les familles de rang ≥ 3 « à petits coefficients » [Calc]. Ce contrôle est indépendant de l'énumération de Z.

En revanche, la partie « groupes de classes / Théorème B » concerne les relèvements cyclotomiques **mod p**. **Elle n'apporte pas d'argument** pour Z au-delà de ce contrôle. Je ne revendique pas de lien plus fort.

### Q8 — La plus petite expérience réfutante

Par ordre de coût croissant :

1. **(minutes, fait — négatif)** E3 étendu à 5×4×2, 4×4×3 et 20×2. Suite naturelle : 5×5×2, 4×4×4 (≈ 10⁹ ensembles, à écrire en flux sans stockage) ; une seule fibre non-F₁ réfute « F₁ est la seule famille à paramètres ».
2. **(heures)** Pousser l'énumération de Z au-delà de 112, par exemple jusqu'à 160, avec `z7b` en exécution **seule**, pour éviter l'OOM de p = 191.
3. **(heures)** Générateur Rosenblatt–Seymour : pour chaque petit polynôme non réciproque F à coefficients dans {−1, 0, 1} (≤ 7 termes, degré ≤ 30) et chaque cofacteur G, tester si F·G et F*·G sont 0/1 à 7 termes. Cela vise directement des sporadiques de **grand** diamètre que l'énumération ne voit pas.
4. **(jours)** La voie A (Q5), en entier.

---

## 4. Ce qui reste ouvert, honnêtement

- **L'exhaustivité de F₁ + 5 sporadiques n'est pas démontrée.** Tout ce qui précède, hors Lemme 1 et identité du §2, est [Calc] ou [D-cand].
- La normalisation T/S des profils E1 reste à faire.
- Les résultats lacunaires (voie B) ne sont pas relus en entier.

## 5. Fichiers

Les fichiers sont dans `contributions/claude/Reponse-PR22-2026-12-19/`.

| Fichier | Rôle |
|---|---|
| `profils_facteurs.py`, `sortie_profils_facteurs.txt` | E1 |
| `lemme_ljunggren.py`, `sortie_lemme_ljunggren_D22.txt` | E2 |
| `homo_Zn.c`, `homo_Zn2.c`, `homo_Zn2_controle.c`, `post_Zn.py`, `sorties_Zn/` | E3 |
| `rang_cones.py`, `sortie_rang_cones.txt` | E4 |
