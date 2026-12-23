# Jointure classes cibles × supports × géométrie × T3 — V1.0

Date : 2026-12-21  
Statut : **[Calc] agrégats calculés à partir de l'artefact CI run #191**, sur 754 certificats stockés dans le corpus borné. Aucun résultat général n'est affirmé.

## 1. Source et contrôle de jointure

Artefact `lean-validation-report` du run #191 (commit `d19f6d334b85ee3e568bb0f2fca841120764689085e1527c4f2a8cd2ac6381cc`), fichier `certificate-support-detail.json`.

- 90 cas dans le corpus.
- 754 certificats.
- 754 clés uniques `(case, target_class, degree)`.
- 381 couples uniques `(case, target_class)` ayant au moins un certificat.
- Métadonnées de corpus : 589 occurrences de classes fautives dans les résultats `m_eff`; 25 cas T3.
- Les 381 classes cibles certifiées ne représentent donc pas les 589 occurrences de classes fautives du corpus. Les agrégats de la présente note sur les classes portent exclusivement sur les 381 cibles certifiées.

La jointure de l'artefact associe à chaque certificat `m_eff`, `q_max_target_class`, `geometry_type`, `T3_case` et `k`. La clé certificat est unique. Une classe cible est dédupliquée par `(case, target_class)`.

## 2. Classes cibles selon la géométrie et m_eff

| Géométrie | m_eff=2 | m_eff=3 | m_eff=4 | m_eff=5 | m_eff=6 | Total | m_eff≥3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Collision pure | 100 | 26 | 12 | 2 | 0 | 140 | 40 (28,6 %) |
| Dégénérescence pure | 102 | 33 | 19 | 6 | 1 | 161 | 59 (36,6 %) |
| Mixte | 27 | 23 | 25 | 5 | 0 | 80 | 53 (66,3 %) |
| **Total** | **229** | **82** | **56** | **13** | **1** | **381** | **152 (39,9 %)** |

La proportion de classes ciblées à `m_eff≥3` est plus élevée dans les cas mixtes. La différence est descriptive. Elle ne démontre ni que les multiplicités élevées causent la géométrie mixte, ni qu'elles sont nécessaires à la non-réduction.

## 3. Classes cibles T3 et non-T3

| Sous-corpus | m_eff=2 | m_eff=3 | m_eff=4 | m_eff=5 | m_eff=6 | Total | m_eff≥3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| T3 | 92 | 45 | 37 | 9 | 1 | 184 | 92 (50,0 %) |
| Sans T3 | 137 | 37 | 19 | 4 | 0 | 197 | 60 (30,5 %) |
| **Total** | **229** | **82** | **56** | **13** | **1** | **381** | **152** |

La proportion de classes ciblées avec `m_eff≥3` est supérieure dans les cas T3. Attention : une classe est ici étiquetée T3 parce que son cas contient T3 ; ce n'est pas une propriété individuelle de la classe. L'échantillon est conditionné par l'existence d'au moins un certificat de la classe cible.

## 4. Supports interclasses selon m_eff

Au niveau des certificats (754 observations, pas 754 classes distinctes) :

| m_eff de la classe cible | Certificats | Intra-classe | Interclasses | Part interclasse |
|---:|---:|---:|---:|---:|
| 2 | 413 | 112 | 301 | 72,9 % |
| 3 | 143 | 2 | 141 | 98,6 % |
| 4 | 149 | 4 | 145 | 97,3 % |
| 5 | 45 | 0 | 45 | 100 % |
| 6 | 4 | 0 | 4 | 100 % |
| **Total** | **754** | **118** | **636** | **84,4 %** |

Les certificats des classes cibles de multiplicité effective au moins 3 sont presque toujours interclasses. Cela indique une forte association entre `m_eff` et le choix de certificats interclasses dans ce corpus. Cela ne prouve pas que les classes externes soient nécessaires : les tests de suppressions restent l'outil pertinent pour tester cette nécessité.

## 5. Géométrie × m_eff × support

| Géométrie | m_eff | Certificats | Interclasses |
|---|---:|---:|---:|
| Collision pure | 2 | 192 | 128 |
| Collision pure | 3 | 52 | 52 |
| Collision pure | 4 | 35 | 35 |
| Collision pure | 5 | 7 | 7 |
| Dégénérescence pure | 2 | 176 | 135 |
| Dégénérescence pure | 3 | 56 | 54 |
| Dégénérescence pure | 4 | 47 | 43 |
| Dégénérescence pure | 5 | 19 | 19 |
| Dégénérescence pure | 6 | 4 | 4 |
| Mixte | 2 | 45 | 38 |
| Mixte | 3 | 35 | 35 |
| Mixte | 4 | 67 | 67 |
| Mixte | 5 | 19 | 19 |

Dans les cas mixtes, tous les certificats de classes cibles avec `m_eff≥3` sont interclasses. Pour les collisions pures, même les certificats à `m_eff=2` sont majoritairement interclasses (128/192). Il n'y a donc pas une séparation simple « collision = intra-classe / dégénérescence = interclasse ».

## 6. q_max par m_eff — classes cibles certifiées

| m_eff | q_max=3 | q_max=4 | q_max=5 | q_max=6 | Total |
|---:|---:|---:|---:|---:|---:|
| 2 | 105 | 66 | 56 | 2 | 229 |
| 3 | 41 | 22 | 18 | 1 | 82 |
| 4 | 0 | 21 | 33 | 2 | 56 |
| 5 | 0 | 0 | 7 | 6 | 13 |
| 6 | 0 | 0 | 0 | 1 | 1 |

Toutes les classes cibles certifiées ont `q_max≥3`. La distribution suggère un alignement partiel entre `m_eff` et le degré maximal des générateurs, mais il n'est pas bijectif : des classes à `m_eff=2` ont `q_max=3,4,5,6`, et celles à `m_eff=3` couvrent aussi quatre degrés. Il ne faut donc pas identifier `m_eff` à `q_max`.

## 7. Ce que ces données permettent — et ne permettent pas — de dire

**Établi sur l'export borné :**
- les jointures et décomptes ci-dessus ;
- les classes mixtes certifiées ont une proportion plus élevée de `m_eff≥3` ;
- les certificats de classes cibles `m_eff≥3` sont presque tous interclasses ;
- `q_max` et `m_eff` sont associés, mais distincts.

**Non établi :**
- une causalité entre T3, type géométrique et `m_eff` ;
- la nécessité algébrique des sources externes présentes dans un support ;
- l'exhaustivité du corpus de configurations ;
- un mécanisme théorique expliquant les 46 cas où le mécanisme de Newton à deux formes ne suffit pas.

Les observations au niveau certificat sont pondérées par le nombre de certificats produits par chaque classe. Elles ne doivent pas être interprétées comme des proportions de classes.

## 8. Prochaine expérience

Croiser les résultats de suppressions individuelles et par paires avec les 381 classes cibles, en conservant séparément :
1. le support choisi par le certificat ;
2. la possibilité de trouver un certificat alternatif après suppression ;
3. la nécessité individuelle exacte ;
4. la nécessité conjointe par paires.

Le protocole pairwise actuel ne couvre pas les triplets ni les ensembles de trois classes ou plus. Tant qu'il n'a pas terminé sur le dernier SHA, aucune conclusion sur les suppressions par paires ne doit être publiée comme résultat final.

## 9. Références internes

- Artefact `certificate-support-detail.json`, run #191.
- `ANALYSE_SUPPORTS_CERTIFICATS_DETAIL_V1.0.md`.
- `ANALYSE_CROISEE_GEOMETRIE_MULTIPLICITES_V1.0.md`.
- `AUDIT_EXHAUSTIF_REPO_HOMOMETRIE_LEMME_N_V1.2.md`.
