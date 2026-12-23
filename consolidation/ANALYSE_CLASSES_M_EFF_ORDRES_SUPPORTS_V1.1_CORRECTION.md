# Correction de l'agrégation par classe — V1.1

Date : 2026-12-21  
Statut : **[Calc] correction de dénominateur et recalcul direct depuis les données sources**.

## Pourquoi cette correction

La V1.0 de l'analyse classe par classe a présenté 19 lignes de classes mais a décrit à tort 15 classes distinctes dans son texte de contrôle et a repris plusieurs agrégats d'une extraction intermédiaire incomplète. Les données sources contiennent **19 identifiants de classes (1 à 19)**. Cette version remplace les agrégats classe-par-classe de V1.0.

Le total de 589 occurrences de classes fautives reste confirmé. Les valeurs sont recalculées en joignant les clés exactes `cas` entre `cas_90.json`, `resultats_mecanisme_quadratique.json`, `resultats_reduction.json` et `resultats_immerges_T3.json`.

## Tableau corrigé

Pour chaque occurrence `(cas, classe)`, `q_max` est le plus grand degré non nul présent dans `I` pour cette classe ; il vaut 2 lorsqu'aucun générateur de degré supérieur à 2 n'est présent.

| Classe | Occurrences | m_eff=2 | m_eff≥3 | qmax=2 | qmax=3 | qmax=4 | qmax=5 | qmax=6 | T3 |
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

## Contrôles arithmétiques

- 19 classes distinctes, 589 occurrences.
- (437+152=589).
- (208+146+109+114+12=589).
- Classes ayant (q_{max}\geq3) : (146+109+114+12=381).
- Les 152 occurrences avec (m_{eff}\geq3) sont toutes dans les colonnes (q_{max}\geq3).
- Les 229 occurrences avec (m_{eff}=2) et (q_{max}\geq3) montrent que la présence de générateurs supérieurs n'est pas suffisante pour diagnostiquer une multiplicité effective élevée.
- Les 257 occurrences T3 sont des classes-occurrences dans les 25 cas T3, pas 257 classes uniques.

## Limites

Ces statistiques sont descriptives sur le corpus borné de 90 cas. Elles ne démontrent ni causalité, ni nécessité d'une classe extérieure dans un certificat, ni généralité au-delà du corpus. Les tests de suppression exacte restent indispensables pour toute conclusion de dépendance algébrique.

## Sources internes

- `cas_90.json`
- `resultats_mecanisme_quadratique.json`
- `copies_pr44/resultats_reduction.json`
- `resultats_immerges_T3.json`
- Les clés de jointure sont les identifiants exacts de cas `k..._...`.
