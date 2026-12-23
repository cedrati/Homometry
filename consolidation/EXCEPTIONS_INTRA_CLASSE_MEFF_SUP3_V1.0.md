# Exceptions intra-classe parmi les certificats m_eff≥3 — V1.0

Date : 2026-12-21  
Statut : **[Calc] observation exacte sur les supports archivés**, pas preuve de nécessité ni de mécanisme général.

## Résultat

Parmi les 341 certificats dont la classe cible a (m_{eff}\geq3), 335 sont interclasses et seulement 6 sont intra-classe (1,8 %).

Les six exceptions sont toutes des cas de **dégénérescence pure non réduite**. Aucune exception intra-classe m_eff≥3 n'apparaît dans les cas de collision pure ni dans les cas mixtes.

| Cas | Classe cible | q | m_eff | q_max de la classe | T3 | Termes | Indices des quadriques sources |
|---|---:|---:|---:|---:|---|---:|---|
| `k9_0_1_3_4_7_14_15_17_20` | 3 | 3 | 4 | 5 | Oui | 2 | [2] |
| `k10_0_1_2_3_7_9_12_13_17_18` | 1 | 3 | 4 | 5 | Oui | 2 | [0] |
| `k10_0_1_2_3_7_9_12_13_17_18` | 1 | 4 | 4 | 5 | Oui | 10 | [0] |
| `k10_0_1_2_3_7_9_12_13_17_18` | 1 | 5 | 4 | 5 | Oui | 16 | [0] |
| `k10_0_2_3_4_6_8_12_15_16_20` | 2 | 3 | 3 | 4 | Non | 2 | [0] |
| `k10_0_2_3_4_6_8_12_15_16_20` | 2 | 4 | 3 | 4 | Non | 6 | [0] |

Les six certificats ont un support de cardinal 1 : chacun n'utilise qu'une seule quadrique, appartenant à la classe cible. Ils se répartissent sur trois cas distincts, dont deux cas T3.

## Comparaison des 341 certificats m_eff≥3

| Géométrie | Certificats | Interclasses | Intra-classe |
|---|---:|---:|---:|
| Collision pure | 94 | 94 | 0 |
| Mixte | 121 | 121 | 0 |
| Dégénérescence pure non réduite | 126 | 120 | 6 |
| **Total** | **341** | **335** | **6** |

## Lecture prudente

Ce résultat suggère une piste ciblée : les rares certificats m_eff≥3 qui restent intra-classe sont associés à des dégénérescences pures non réduites et ont des supports extrêmement simples (une seule quadrique).

Hypothèse à tester, non résultat établi : ces exceptions pourraient correspondre à des configurations où la multiplicité effective élevée est portée par une structure de dégénérescence locale qui admet une relation interne, alors que les autres classes m_eff≥3 nécessitent des certificats faisant intervenir d'autres classes.

Mais « intra-classe dans le certificat existant » ne signifie pas « aucune source extérieure n'est nécessaire dans tout certificat possible ». Cela prouve seulement qu'un témoin intra-classe existe pour les six générateurs considérés. Pour les autres certificats, un support interclasse ne prouve pas qu'une source extérieure soit indispensable.

## Prochain test ciblé

1. Reprendre les trois cas distincts et vérifier exactement les six identités rationnelles depuis les données brutes.
2. Comparer les quadriques sources uniques aux autres générateurs de leur classe cible.
3. Étudier si les certificats intra-classe sont des multiples polynomiaux simples de la quadrique source, ou s'ils utilisent une combinaison de puissances de cette quadrique.
4. Comparer aux certificats interclasses des mêmes cas, si présents.
5. Garder séparés la preuve d'une identité intra-classe, la non-nécessité d'une source externe pour ce générateur, et toute conclusion sur l'idéal entier de la classe.

## Source

Artifact `certificate-support-detail.json`, run #191, enrichi par jointure avec les fichiers `cas_90.json`, `resultats_mecanisme_quadratique.json`, `resultats_reduction.json` et `resultats_immerges_T3.json`.
