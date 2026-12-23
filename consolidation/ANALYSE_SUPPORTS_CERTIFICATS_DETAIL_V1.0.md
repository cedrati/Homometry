# Analyse détaillée des supports de certificats — V1.0

Date : 2026-12-21  
Statut : **[Calc] analyse exacte des supports stockés**, sur les 754 certificats rationnels archivés du corpus borné. Les supports ne prouvent pas la nécessité algébrique de leurs sources.

## 1. Périmètre et provenance

L'artifact GitHub Actions `lean-validation-report` du run #187, exécuté sur le commit `73c52987ce6511f1a149846d222eee072f3038a6020169143b3ccb920dbc791d`, contient `certificate-support-detail.json` et `certificate-support-graph.json`.

Le détail comporte 754 certificats issus de 90 cas. Le JSON exporté à ce run se terminait par les deux caractères littéraux `\\n` ; l'analyse ci-dessous a retiré ce suffixe parasite avant le décodage. Le script a depuis été corrigé pour écrire un véritable saut de ligne et enrichir les certificats avec les métadonnées des classes.

## 2. Distribution par degré

| Degré q | Certificats | Interclasses | Intra-classe | Part interclasse | Termes totaux | Termes moyens |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 381 | 322 | 59 | 84,5 % | 4 198 | 11,0 |
| 4 | 235 | 200 | 35 | 85,1 % | 8 822 | 37,5 |
| 5 | 126 | 103 | 23 | 81,7 % | 12 014 | 95,3 |
| 6 | 12 | 11 | 1 | 91,7 % | 4 696 | 391,3 |
| **Total** | **754** | **636** | **118** | **84,4 %** | **29 730** | **39,4** |

Le nombre moyen de termes croît fortement avec le degré. Le groupe q=6 est petit (12 certificats) et ses moyennes sont sensibles à quelques cas volumineux. La part interclasse reste élevée à chaque degré, mais ce constat décrit les certificats choisis, pas une nécessité algébrique.

## 3. Nombre de classes sources par certificat

| Classes sources distinctes dans le support | Certificats |
|---:|---:|
| 1 | 293 |
| 2 | 175 |
| 3 | 110 |
| 4 | 64 |
| 5 | 70 |
| 6 | 19 |
| 7 | 3 |
| 8 | 19 |
| 9 | 1 |
| **Total** | **754** |

Le support contient zéro classe extérieure dans 118 certificats. Les 636 autres sont interclasses. Sur les 636 certificats interclasses, le nombre de classes extérieures distinctes varie de 1 à 8 ; la somme des occurrences de sources extérieures est 1 471, soit 2,31 sources extérieures distinctes en moyenne par certificat interclasse.

## 4. Concentration des classes sources externes

| Classe source | Occurrences dans les supports externes | Part des 1 471 occurrences |
|---:|---:|---:|
| 1 | 436 | 29,6 % |
| 2 | 374 | 25,4 % |
| 3 | 228 | 15,5 % |
| 4 | 151 | 10,3 % |
| 5 | 102 | 6,9 % |
| 6 | 65 | 4,4 % |
| 7 | 46 | 3,1 % |
| 8 | 40 | 2,7 % |
| 10 | 21 | 1,4 % |
| 9 | 6 | 0,4 % |
| 11 | 2 | 0,1 % |
| **Total** | **1 471** | **100 %** |

Les classes 1 et 2 représentent ensemble 55,1 % des occurrences de sources extérieures ; les classes 1 à 3, 70,6 %. Cela désigne un noyau de supports très concentré. Mais les fréquences brutes ne sont pas normalisées par la fréquence d'apparition de chaque classe cible dans les 90 cas. Ce n'est donc pas une mesure de centralité intrinsèque ni de nécessité.

Le graphe comporte 106 couples orientés distincts cible → source, parmi 15 classes cibles (1 à 15). Le graphe décrit les certificats archivés, pas un graphe minimal de dépendances idéales.

## 5. Classes cibles

| Classe cible | Certificats | Interclasses | Part interclasse | Occurrences de sources externes |
|---:|---:|---:|---:|---:|
| 1 | 129 | 79 | 61,2 % | 168 |
| 2 | 116 | 93 | 80,2 % | 168 |
| 3 | 105 | 88 | 83,8 % | 182 |
| 4 | 82 | 81 | 98,8 % | 186 |
| 5 | 91 | 78 | 85,7 % | 173 |
| 6 | 69 | 63 | 91,3 % | 188 |
| 7 | 68 | 63 | 92,6 % | 159 |
| 8 | 33 | 31 | 93,9 % | 96 |
| 9 | 24 | 23 | 95,8 % | 68 |
| 10 | 14 | 14 | 100 % | 36 |
| 11 | 7 | 7 | 100 % | 11 |
| 12 | 9 | 9 | 100 % | 22 |
| 13 | 3 | 3 | 100 % | 4 |
| 14 | 3 | 3 | 100 % | 9 |
| 15 | 1 | 1 | 100 % | 1 |

La classe cible 1 se distingue : 50 de ses 129 certificats sont intra-classe. Pour les classes cibles 4 à 14, la proportion interclasse est très élevée, mais certains effectifs sont faibles. Les pourcentages à 100 % pour les classes 10 à 15 ne doivent pas être surinterprétés.

## 6. Interprétation et limites

1. Les supports interclasses sont omniprésents dans les certificats de degrés 3 à 6.
2. Les classes sources 1, 2 et 3 sont fortement représentées.
3. Le degré q=6 produit des certificats particulièrement volumineux, mais ne compte que 12 cas.
4. Le support d'un certificat donné ne démontre pas qu'une quadrique extérieure soit nécessaire : le solveur peut avoir retenu une représentation redondante.
5. Les 1 471 occurrences de sources externes ne sont pas 1 471 dépendances indépendantes : les mêmes couples cible-source se répètent dans plusieurs certificats.
6. L'analyse ne permet pas encore de joindre proprement chaque certificat à `m_eff`, `q_max`, au type géométrique et à T3. Cette jointure est maintenant ajoutée au script et attend la validation du run #191.

## 7. Suite expérimentale

Après validation de l'export enrichi :

- comparer les supports externes selon `m_eff=2` et `m_eff≥3` ;
- comparer les classes mixtes, dégénérescences pures et collisions pures ;
- isoler les certificats des cas T3 ;
- croiser le support externe avec les résultats de suppressions individuelles et par paires ;
- distinguer support observé, redondance certifiée et nécessité algébrique démontrée.

Les tests par paires ne couvrent pas les triplets ni les ensembles plus grands. Aucune conclusion de nécessité collective ne devra être tirée sans extension du protocole.

## 8. Références internes

- `certificate-support-detail.json` et `certificate-support-graph.json`, artifact run #187.
- `analyse_supports_certificats.py`, désormais enrichi pour joindre `cas_90.json`, `resultats_mecanisme_quadratique.json`, `copies_pr44/resultats_reduction.json` et `resultats_immerges_T3.json`.
- `ANALYSE_CLASSES_M_EFF_ORDRES_SUPPORTS_V1.1_CORRECTION.md` pour la correction des agrégats de classes.
