# Analyse croisée des dépendances collectives interclasses — V1.0

Date : 21 décembre 2026  
Corpus : 90 configurations archivées  
Source : artefacts du workflow GitHub Actions #203, SHA `cc7a5e84c3f12238dc9abb65e4647347c5138ede5ab7a187b970ab1cf403f79f`.

## 1. Périmètre et statut

Cette analyse croise les résultats de `interclass-pair-necessity.json`, `interclass-necessity.json` et les métadonnées de `certificate-support-detail.json`.

Le test par paires retire simultanément deux classes sources extérieures et décide exactement, sur \\(\\mathbb Q\\), l'appartenance du générateur cible à l'idéal homogène restant au degré considéré.

Le protocole ne teste que les paires de classes externes dont au moins un membre apparaît dans le support du certificat existant. Il ne couvre donc pas toutes les paires possibles de classes du système, ni les triplets ou ensembles de taille supérieure.

Statut : **expérimentation reproductible / calcul exact sur le corpus borné**, et non preuve générale.

## 2. Résultats globaux

- Configurations : 90.
- Suppressions par paires : 9 310.
- Paires conjointement nécessaires : 126.
- Paires non conjointement nécessaires : 9 184.
- Suppressions individuelles : 5 496.
- Classes individuellement nécessaires : 0.

Une paire conjointement nécessaire est une paire dont le retrait simultané fait sortir le générateur cible de l'idéal restant. Puisque les suppressions individuelles correspondantes ne sont jamais nécessaires, chaque paire positive est minimale par inclusion parmi ses deux membres, pour le triplet (cas, classe cible, degré) testé.

Les 126 résultats positifs correspondent à :
- 14 configurations distinctes ;
- 35 couples (configuration, classe cible) ;
- 78 triplets (configuration, classe cible, degré) ;
- 17 paires de classes sources distinctes.

## 3. Répartition par degré

| Degré | Résultats positifs |
|---:|---:|
| 3 | 55 |
| 4 | 40 |
| 5 | 26 |
| 6 | 5 |
| **Total** | **126** |

## 4. Croisement avec la géométrie

Sur les 126 résultats positifs :

| Type géométrique | Nombre |
|---|---:|
| Collision pure | 56 |
| Mixte | 63 |
| Dégénérescence pure (non réduit) | 7 |
| **Total** | **126** |

La piste ne se réduit donc pas aux configurations mixtes : les collisions pures représentent 56 résultats positifs. Les 63 résultats mixtes sont toutefois concentrés dans une seule configuration dominante.

## 5. Croisement avec la multiplicité effective

| m_eff de la classe cible | Résultats positifs |
|---:|---:|
| 2 | 0 |
| 3 | 46 |
| 4 | 60 |
| 5 | 20 |
| 6 | 0 |
| **Total** | **126** |

Les 78 triplets positifs (cas, classe cible, degré) ont tous m_eff égal à 3, 4 ou 5 :
- m_eff=3 : 36 ;
- m_eff=4 : 34 ;
- m_eff=5 : 8.

Les 35 couples (cas, classe cible) distincts ont :
- m_eff=3 : 20 ;
- m_eff=4 : 13 ;
- m_eff=5 : 2.

Dans le tableau antérieur des 381 couples (cas, classe cible) représentés par au moins un certificat, 152 ont m_eff≥3. Les 35 couples cibles concernés par une dépendance collective représentent donc 35/152 ≈ 23,0 % de ces couples m_eff≥3. Ce rapport est descriptif : le protocole de test n'établit pas que les autres couples soient dépourvus de dépendances collectives de taille supérieure ou de paires non couvertes.

## 6. Paires de sources récurrentes

Nombre de résultats positifs par paire de classes sources :

| Paire | Nombre |
|---|---:|
| (4, 11) | 19 |
| (3, 4) | 16 |
| (5, 7) | 15 |
| (3, 11) | 14 |
| (1, 9) | 14 |
| (5, 11) | 6 |
| (6, 12) | 5 |
| (1, 5) | 4 |
| (7, 11) | 4 |
| (7, 13) | 4 |
| (3, 9) | 4 |
| (8, 14) | 4 |
| (1, 11) | 4 |
| (9, 15) | 4 |
| (10, 16) | 4 |
| (1, 7) | 3 |
| (11, 13) | 2 |

Dans les résultats de géométrie mixte, quatre paires apparaissent :
- (4, 11) : 19 ;
- (3, 4) : 16 ;
- (3, 11) : 14 ;
- (1, 9) : 14.

Les trois paires impliquant les classes 3, 4 et 11 forment une structure récurrente dans la configuration mixte dominante. Cela motive une analyse de réseau, mais ne démontre ni une dépendance transitive ni un mécanisme algébrique commun.

## 7. Concentration par configuration

Les 126 résultats sont répartis sur 14 configurations :
- 12 configurations k=10 ;
- 2 configurations k=9 ;
- aucune configuration k=8.

La configuration `k10_0_1_2_3_5_7_8_9_11_14` concentre 63 résultats positifs sur 126. Elle est de géométrie mixte et marquée T3 dans les métadonnées. Elle mobilise quatre paires de sources : (1,9), (3,4), (3,11), (4,11).

Les autres configurations ont entre 2 et 13 résultats positifs chacune. Les collisions pures restent représentées, notamment dans la configuration k=9 qui concentre 13 résultats.

## 8. Vérification du caractère individuel non nécessaire

Pour les deux membres de chacune des 126 paires positives, les 252 tests individuels correspondants sont retrouvés :
- 145 sont classés `not_necessary_exact_Q` ;
- 107 sont classés `membership_witness_avoids_source` ;
- aucun n'est classé nécessaire.

Les deux statuts indiquent que le retrait individuel ne détruit pas l'appartenance : soit une appartenance exacte est recalculée, soit un témoin existant évitant déjà la classe est disponible.

## 9. Interprétation et limites

Résultat établi sur le corpus : certaines paires de classes sources sont conjointement nécessaires pour certains générateurs cibles, alors que chaque membre de la paire est individuellement non nécessaire. Il existe donc des dépendances collectives de taille deux, au sens précis du test d'appartenance homogène sur \\(\\mathbb Q\\).

Les données suggèrent une association entre ces dépendances et les classes de multiplicité effective supérieure à deux. Elles ne prouvent pas que m_eff≥3 soit une condition nécessaire ou suffisante dans l'ensemble du problème.

Ne sont pas établis :
1. l'exhaustivité indépendante des 90 configurations ;
2. l'existence ou l'absence de paires nécessaires non couvertes par le support des certificats ;
3. l'absence de dépendances minimales de taille trois ou plus ;
4. un mécanisme théorique expliquant les 17 paires de sources ;
5. une généralisation à toutes les configurations admissibles.

## 10. Suite expérimentale recommandée

1. Étudier séparément la configuration mixte dominante et son sous-graphe sur les classes 1, 3, 4, 9 et 11.
2. Pour chaque paire positive, reconstruire le graphe biparti (classe cible, paire source) et comparer les motifs entre configurations.
3. Vérifier si les paires positives persistent quand on change de certificat pour un même générateur cible, et distinguer les dépendances intrinsèques au générateur des dépendances propres au certificat/support sélectionné.
4. Tester les triplets uniquement sur les cibles présentant des motifs récurrents ou des interactions de paires, en conservant une stratégie de réduction pour maîtriser le coût.
5. Conserver les statuts épistémiques : les résultats restent des calculs exacts sur un corpus fini, pas un théorème général.

