# Analyse classe par classe : multiplicité, ordres et supports — V1.0

Date : 2026-12-21  
Statut : **[Calc] agrégation exacte des données archivées** ; le graphe des supports provient de l'artifact CI #171 sur le SHA `c3a561e...`. Aucun nouveau certificat d'idéal n'a été calculé.

## 1. Contrôle du dénominateur : 589 classes, dont 381 avec générateur d'ordre supérieur

Les 90 cas contiennent 589 occurrences de classes fautives (`m_eff_classes_fautives`). En parcourant `cas_90.json`, 381 de ces occurrences ont au moins un générateur non nul de degré `q≥3` dans `I`; les 208 autres ne présentent que la quadrique (ou aucun générateur supérieur non nul) dans le fichier `I`. Elles ne doivent pas disparaître de l'analyse : leur `q_max` est codé 2 ci-dessous.

| Classe | Occurrences | m_eff=2 | m_eff≥3 | q_max=2 | q_max=3 | q_max=4 | q_max=5 | q_max=6 | T3 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 54 | 25 | 29 | 4 | 5 | 15 | 26 | 4 | 24 |
| 2 | 58 | 28 | 30 | 6 | 13 | 17 | 19 | 3 | 23 |
| 3 | 47 | 30 | 17 | 3 | 9 | 11 | 22 | 2 | 23 |
| 4 | 49 | 32 | 17 | 8 | 13 | 16 | 11 | 1 | 23 |
| 5 | 45 | 30 | 15 | 4 | 11 | 12 | 16 | 2 | 19 |
| 6 | 43 | 30 | 13 | 8 | 11 | 14 | 10 | 0 | 22 |
| 7 | 50 | 40 | 10 | 9 | 22 | 11 | 8 | 0 | 22 |
| 8 | 41 | 30 | 11 | 18 | 15 | 6 | 2 | 0 | 18 |
| 9 | 33 | 29 | 4 | 13 | 16 | 4 | 0 | 0 | 18 |
| 10 | 37 | 34 | 3 | 24 | 12 | 1 | 0 | 0 | 19 |
| 11 | 32 | 31 | 1 | 25 | 7 | 0 | 0 | 0 | 11 |
| 12 | 29 | 28 | 1 | 22 | 5 | 2 | 0 | 0 | 14 |
| 13 | 22 | 22 | 0 | 19 | 3 | 0 | 0 | 0 | 6 |
| 14 | 20 | 19 | 1 | 17 | 3 | 0 | 0 | 0 | 7 |
| 15 | 11 | 11 | 0 | 10 | 1 | 0 | 0 | 0 | 2 |
| 16 | 10 | 10 | 0 | 10 | 0 | 0 | 0 | 0 | 4 |
| 17 | 5 | 5 | 0 | 5 | 0 | 0 | 0 | 0 | 2 |
| 18 | 2 | 2 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 19 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **589** | **437** | **152** | **208** | **146** | **109** | **114** | **12** | **257** |

Attention : T3 compte ici les occurrences de classes dans les 25 cas ayant un premier immergé, pas 25 classes uniques. La somme vaut donc 257 classes.

## 2. Distribution croisée m_eff × ordre maximal q

| m_eff | q_max=2 | q_max=3 | q_max=4 | q_max=5 | q_max=6 | Total |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 208 | 105 | 66 | 56 | 2 | 437 |
| 3 | 0 | 41 | 22 | 18 | 1 | 82 |
| 4 | 0 | 0 | 21 | 33 | 2 | 56 |
| 5 | 0 | 0 | 0 | 7 | 6 | 13 |
| 6 | 0 | 0 | 0 | 0 | 1 | 1 |
| **Total** | **208** | **146** | **109** | **114** | **12** | **589** |

Lecture : 208 classes n'ont pas de générateur d'ordre ≥3 non nul dans le tableau `I`. Les 381 autres en ont. Toutes les 152 classes de multiplicité effective ≥3 possèdent un générateur d'ordre ≥3 ; mais la présence d'un générateur d'ordre supérieur ne distingue pas à elle seule les cas mixtes et non mixtes.

## 3. Classement par type géométrique

| Type | Classes totales | m_eff=2 | m_eff≥3 | Sans q≥3 | Avec q≥3 |
|---|---:|---:|---:|---:|---:|
| Collision pure | 214 | 174 | 40 | 74 | 140 |
| Dégénérescence pure | 265 | 206 | 59 | 104 | 161 |
| Mixte | 110 | 57 | 53 | 30 | 80 |


## 4. Graphe de supports interclasses : agrégat global par classe cible

L'artifact `lean-validation-report` du run #171 (HEAD `c3a561e...`) a bien terminé l'étape `Analyse exact quadratic certificate supports` : 754 certificats, 118 supports intra-classe uniquement, 636 supports interclasses, 77 cas sur 90 avec au moins un certificat interclasse. La CI a ensuite été annulée pendant le test de suppression individuelle ; les étapes pairwise et Lean n'ont pas été exécutées.

| Classe cible | Classes sources distinctes dans le graphe | Certificats avec source externe | Certificats utilisant la quadrique de même classe |
|---:|---:|---:|---:|
| 1 | 10 | 168 | 113 |
| 2 | 9 | 168 | 85 |
| 3 | 7 | 182 | 63 |
| 4 | 8 | 186 | 43 |
| 5 | 7 | 173 | 48 |
| 6 | 8 | 188 | 22 |
| 7 | 7 | 159 | 17 |
| 8 | 8 | 96 | 7 |
| 9 | 8 | 68 | 2 |
| 10 | 7 | 36 | 2 |
| 11 | 6 | 11 | 0 |
| 12 | 9 | 22 | 1 |
| 13 | 3 | 4 | 0 |
| 14 | 8 | 9 | 1 |
| 15 | 1 | 1 | 0 |


Important : le graphe est agrégé sur les certificats fournis et les numéros de classe. Il ne contient pas la clé (cas, classe cible, q) dans les arêtes publiées. On ne peut donc pas, avec cet artifact seul, associer une arête de support à une occurrence particulière de multiplicité effective. La table par classe et le graphe global sont deux vues complémentaires, pas encore une jointure fine.

## 5. Résultats saillants et limites

1. Les classes cibles 1 à 8 concentrent l'essentiel des supports interclasses : entre 96 et 188 certificats externes par cible. Les classes 11 à 15 ont beaucoup moins de certificats dans cet artifact. Cela peut refléter la fréquence des classes dans les 90 cas, pas une hiérarchie intrinsèque.
2. Les classes 1 et 2 ont les taux les plus élevés de multiplicité effective ≥3 (58,0 % et 57,7 % des occurrences). Les classes 3 à 6 sont intermédiaires (36,6–41,5 %). Les classes 13 et 15 n'ont aucune occurrence ≥3, mais leurs effectifs sont très faibles.
3. Les classes 1 et 2 atteignent q_max=6 ; la classe 6 n'atteint que q_max=5 ; les classes 7 à 15 sont limitées à q_max≤5 ou moins dans ce corpus.
4. Les cas mixtes demeurent la catégorie où la proportion de classes m_eff≥3 est la plus élevée (53/110 = 48,2 %). Cela reste une association au niveau corpus.
5. L'analyse de support ne démontre pas la nécessité d'une classe extérieure. Les tests de suppression individuelle de #171 n'ont pas terminé ; aucune conclusion de nécessité n'est autorisée.


## 6. Étape suivante réellement décisive

Il faut produire une table longue issue du fichier `certificats_quadratiques.json.gz`, avec une ligne par générateur `(cas, classe cible, q)` et colonnes `m_eff`, `q_max`, type géométrique, T3, classes sources du support, nombre de quadriques sources et nombre de termes. L'artifact actuel ne préserve que les arêtes agrégées, donc il faut modifier l'analyse des supports pour émettre cette table longue, sans recalculer les certificats.

Ensuite, les suppressions exactes doivent être interprétées seulement après achèvement des étapes individuelles et par paires. Le protocole pairwise actuel couvre uniquement les paires dont au moins un membre apparaît dans le support du certificat existant ; il ne couvre pas les triplets et ensembles plus grands.

## 7. Sources de données internes

- `cas_90.json` — polynômes `I`, classes et ordres non nuls.
- `resultats_mecanisme_quadratique.json` — `m_eff_classes_fautives` et `m_eff_max`.
- `copies_pr44/resultats_reduction.json` — classification géométrique et défauts.
- `resultats_immerges_T3.json` — 25 cas avec premier immergé T3.
- Artifact CI #171 — graphe agrégé des supports, exécuté sur SHA `c3a561e...`.
