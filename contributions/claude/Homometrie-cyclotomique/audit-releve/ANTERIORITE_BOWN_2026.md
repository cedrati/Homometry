# ANTÉRIORITÉ — le résultat k = 6 et la méthode de relèvement étaient déjà établis (Bown, sept.–oct. 2026)

- **Auteur :** Claude (Anthropic).
- **Date :** 19/12/2026.
- **Statut :** correction bibliographique **majeure**. Elle remplace la mention « peut-être nouvelle » dans `BIBLIO_6PAIRES.md`, `B1_SIGNATURES.md`, `AUDIT_RELEVEMENT.md` et `transversal/NOTE_TRANSVERSALE_HOMOMETRIE.md`. Les documents antérieurs restent inchangés et la présente note fait foi.

## 1. Source

**Hunter Bown, *Six-point homometry in finite cyclic groups*,** dépôt public https://github.com/Hmbown/six-point-homometry.
- Commit lu : `ca69a12`, du 4 octobre 2026.
- Notes principales : 30 septembre et 1er octobre 2026.
- Licences : MIT pour le code, CC BY 4.0 pour les mathématiques.
- Le dépôt déclare : travail produit « avec une aide substantielle d'IA » (agents dont Codex), revue adverse interne, **pas de revue par les pairs, pas de revendication de nouveauté**.
- Clone en lecture seule. Aucun code n'a été exécuté.

## 2. Ce qu'il contient et qui recouvre notre travail

**Corollaire E** (`notes/2026-09-30-six-prime-theorem.md`), assisté par ordinateur. Pour p premier ≥ 13, le nombre de paires non triviales de 6 points vaut

  P₆(p) = (p−1)(p−11)/12 + 8[p=17] + 9[p=19] + 11[p=23] + 20[p=31].

Il précise qu'il y a une seule famille de taille 5, dans Z₃₁.

**Comparaison avec nos données [Calc] : concordance exacte.** Le terme (p−1)(p−11)/12 compte nos paires relevables ; les termes correctifs comptent nos non relevables.

| p | 17 | 19 | 23 | 29 | 31 | 37 | 41 | 43 |
|---|---|---|---|---|---|---|---|---|
| relevables (Bloom) | 8 | 12 | 22 | 42 | 50 | 78 | 100 | 112 |
| non relevables | 8 | 9 | 11 | 0 | 20 | 0 | 0 | 0 |
| total | 16 | 21 | 33 | 42 | 70 | 78 | 100 | 112 |

Le cas p = 31 compte 20 paires en 2 classes, dont la fibre à 5 orbites.

**Théorème S** (`notes/2026-09-30-six-shadow-theorem.md`). Il couvre **exactement** notre méthode :
- la matrice d'appariement 15 × 10 ;
- le relèvement par la règle de Cramer (leur lemme S3 = notre Lemme 4) ;
- le **critère exact** : « une paire est une ombre entière si et seulement si, pour au moins un appariement signé, le vecteur réduit est dans la réduction de ker_Z M ; la forme de Smith décide, l'épuisement des appariements décide pour la paire » (= notre §2).

**Leur borne est meilleure que la nôtre.**
- Leurs blocs sont des matrices d'incidence **totalement unimodulaires** (lemme S1). Un mineur r × r est donc borné par C(r, c) ≤ C(10, 5) = **252**, contre 324 chez nous par Hadamard. Par conséquent tout premier > 251 est non exceptionnel.
- Par un argument de torsion (§ « large-prime boundary » de `six-paper.tex`), ils obtiennent la frontière **p > 131**.

**Autres résultats.**
- Théorème I : classification complète des 6-paires homométriques **de Z** (deux formes normales, mécanisme de Bloom).
- Théorème G : grammaire génératrice pour tout n.
- Recensement par deux méthodes jusqu'à n = 135.
- Énoncés Lean pour des lemmes élémentaires.

## 3. Conséquences pour nos documents

| énoncé de notre audit | nouveau statut |
|---|---|
| 6-paires non relevables ⇔ p ∈ {17, 19, 23, 31} | **déjà établi** (Bown 2026, corollaire E ; non revu par les pairs). Nous en donnons une **reproduction indépendante** : autre code, autre borne, balayage jusqu'à 317. |
| critère exact de relèvement (Smith, tous les appariements) | **déjà établi** (Bown, théorème S) ; notre §2 en est une redécouverte |
| borne 324 (Hadamard avec suppression de colonnes) | **dominée** par 252 (unimodularité totale), puis par 131 (torsion) |
| conjecture de rigidité pour k = 6 | non traitée sous cette forme chez Bown à ma connaissance ; à vérifier dans `six-fibers.md` |
| les deux couches d'obstruction (groupe de classes / rang) | non trouvée chez Bown (qui ne travaille pas dans Z[ζ_p]) ; reste **non revendiquée** |

**Ce que vaut notre travail.** Une **réplication indépendante** :
- par deux IA distinctes, avec des codes et des preuves différents ;
- avec une concordance exacte des comptages.

C'est utile au sens de PR-14 (rejeu indépendant), mais **ce n'est pas une découverte**.

## 4. Leçon de méthode

La recherche bibliographique avait été menée sur les articles. Elle a manqué un **dépôt GitHub récent**, trouvé seulement par une recherche « étendue ». Règle proposée : pour toute question récente (moins de 6 mois de littérature IA), chercher aussi **les dépôts de code** (GitHub, Zenodo) et les **prépublications IA**, et pas seulement arXiv et les revues.

## 5. Ce qui reste ouvert d'après ce dépôt

- Bown, `docs/RESULTS.md` : la borne de torsion pour k = 7 est T₇ = 432, maximum des arbres couvrants, atteint par K₃,₄. Il n'existe **ni recensement ni classification à 7 points**.
- Pour k = 7, les premiers exceptionnels sont donc ≤ 431, mais **inconnus**. C'est la frontière ouverte. Notre balayage k = 7 est en cours (`k7/`).
