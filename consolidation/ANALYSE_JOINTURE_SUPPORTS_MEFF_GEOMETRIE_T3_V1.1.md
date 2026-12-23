# Jointure des supports avec m_eff, géométrie et T3 — V1.1

Date : 2026-12-21  
Statut : **[Calc] jointure exacte par (cas, classe cible, degré)** sur 754 certificats archivés. Les associations décrivent les certificats existants ; elles ne prouvent pas la nécessité algébrique des sources externes.

## 1. Provenance et validation de la jointure

L'artifact `certificate-support-detail.json` du run #195 a été récupéré. Le run a exécuté l'étape `Analyse exact quadratic certificate supports` avec succès sur le commit `fbe8d92aa9c5f9d6c2c95a4300694f65c2b8f7672fd1fc5697548c144aec4671`, puis a été annulé pendant les suppressions individuelles. L'artifact a néanmoins été archivé. L'étape a exécuté les contrôles d'intégrité de la jointure et a enregistré `checks: passed`.

La jointure a ajouté à chaque certificat :
- `m_eff` de la classe cible ;
- `q_max_target_class`, maximum des degrés présents dans `I` pour cette classe dans ce cas ;
- `geometry_type` ;
- `T3_case` ;
- `k`.

Contrôles :
- 754 certificats enrichis ;
- 589 occurrences de classes dans les métadonnées de multiplicité ;
- 90 cas ;
- 25 cas T3 ;
- trois catégories géométriques ;
- chaque certificat a une clé unique `(cas, classe cible, degré)).

## 2. Résultat principal : les certificats m_eff≥3 sont presque tous interclasses

| Multiplicité effective de la classe cible | Certificats | Interclasses | Intra-classe | Part interclasse | Sources externes cumulées |
|---|---:|---:|---:|---:|---:|
| m_eff = 2 | 413 | 301 | 112 | 72,9 % | 520 |
| m_eff ≥ 3 | 341 | 335 | 6 | 98,2 % | 951 |
| **Total** | **754** | **636** | **118** | **84,4 %** | **1 471** |

Les certificats ciblant une classe de multiplicité effective ≥3 utilisent donc presque systématiquement des quadriques extérieures dans leur support actuel. Le nombre moyen de classes sources extérieures par certificat interclasse est de 2,84 pour m_eff≥3, contre 1,73 pour m_eff=2.

C'est une association forte dans le corpus. Ce n'est toujours pas une preuve que les sources extérieures soient nécessaires : le certificat retenu peut être redondant.

## 3. Croisement multiplicité × géométrie

| Type géométrique | m_eff | Certificats | Interclasses | Part interclasse | Sources externes | Termes moyens |
|---|---:|---:|---:|---:|---:|---:|
| Collision pure | 2 | 192 | 128 | 66,7 % | 186 | 21,9 |
| Collision pure | ≥3 | 94 | 94 | 100 % | 155 | 33,4 |
| Dégénérescence pure | 2 | 176 | 135 | 76,7 % | 217 | 11,3 |
| Dégénérescence pure | ≥3 | 126 | 120 | 95,2 % | 307 | 27,7 |
| Mixte | 2 | 45 | 38 | 84,4 % | 117 | 24,0 |
| Mixte | ≥3 | 121 | 121 | 100 % | 489 | 130,9 |

Les 121 certificats mixtes avec m_eff≥3 sont tous interclasses. Leur nombre moyen de termes est élevé. Les cas mixtes concentrent donc à la fois une plus grande fréquence d'interclasse et des supports plus volumineux. Les deux phénomènes peuvent être liés ; l'analyse ne permet pas de trancher causalement.

## 4. Croisement avec T3

| Groupe | m_eff | Certificats | Interclasses | Part interclasse | Sources externes |
|---|---:|---:|---:|---:|---:|
| T3 | 2 | 157 | 125 | 79,6 % | 274 |
| T3 | ≥3 | 208 | 204 | 98,1 % | 701 |
| Sans T3 | 2 | 256 | 176 | 68,8 % | 246 |
| Sans T3 | ≥3 | 133 | 131 | 98,5 % | 250 |

La part interclasse est élevée dans les cas T3 (90,1 % au total contre 78,9 % sans T3). Mais une fois séparé par m_eff, l'écart est beaucoup plus faible pour les classes de multiplicité ≥3 : 98,1 % contre 98,5 %. Le contraste T3 brut est donc largement associé à la distribution des multiplicités effectives ; il ne justifie pas une explication T3 autonome.

## 5. Croisement multiplicité × degré du certificat

| m_eff | Degré q | Certificats | Interclasses | Part interclasse |
|---|---:|---:|---:|---:|
| 2 | 3 | 229 | 173 | 75,5 % |
| 2 | 4 | 124 | 91 | 73,4 % |
| 2 | 5 | 58 | 36 | 62,1 % |
| 2 | 6 | 2 | 1 | 50,0 % |
| ≥3 | 3 | 152 | 149 | 98,0 % |
| ≥3 | 4 | 111 | 109 | 98,2 % |
| ≥3 | 5 | 68 | 67 | 98,5 % |
| ≥3 | 6 | 10 | 10 | 100 % |

Pour m_eff=2, la part interclasse diminue dans les degrés élevés du certificat, mais les effectifs q=5 et q=6 sont plus faibles. Pour m_eff≥3, elle reste proche de 100 % à tous les degrés.

## 6. Classes sources externes : stabilité du noyau

Les sources externes les plus fréquentes restent les classes 1, 2 et 3, y compris dans les sous-groupes :
- m_eff=2 : classes 1 (217), 2 (143), 3 (68) ;
- m_eff≥3 : classes 2 (231), 1 (219), 3 (160) ;
- collision pure : classes 1 (119), 2 (84), 3 (39) ;
- dégénérescence pure : classes 1 (204), 2 (156), 3 (90) ;
- mixte : classes 2 (134), 1 (113), 3 (99) ;
- T3 : classes 1 (272), 2 (233), 3 (160).

Le noyau 1–3 est donc robuste à ces découpages descriptifs. Les comptes sont des occurrences dans les supports des certificats, pas des dépendances minimales ni des fréquences normalisées par exposition.

## 7. Conclusion provisoire

Le signal le plus net est l'association entre multiplicité effective élevée et supports interclasses :
- m_eff=2 : 72,9 % de certificats interclasses ;
- m_eff≥3 : 98,2 % ;
- en collision pure et dans les cas mixtes, les certificats m_eff≥3 sont tous interclasses ;
- en dégénérescence pure, la proportion est 95,2 %.

Cela rend prioritaire l'analyse des suppressions exactes ciblée sur les 341 certificats m_eff≥3. Mais une nécessité de classe source ne peut être conclue qu'après suppression et test exact d'appartenance à l'idéal. Le run #191 n'a pas terminé ces tests. Les résultats des suppressions individuelles et par paires restent donc non établis dans cette version.

## 8. Étape suivante

Le script produit maintenant la jointure enrichie. Le commit `fbe8d92...` ajoute des contrôles bloquants, qui ont été exécutés avec succès dans le run #195 :
- 754 certificats enrichis ;
- unicité de `(cas, classe cible, degré)` ;
- `q_max` supérieur ou égal au degré du certificat ;
- 589 occurrences, 25 cas T3 et 90 cas ;
- tableaux croisés agrégés dans le JSON.

Les contrôles de jointure du run #195 sont passés et l'artifact contient 82 tableaux croisés et 149 agrégats de classe cible. En revanche, le run a été annulé pendant la suppression individuelle : les étapes individuelles, par paires et Lean ne sont pas validées. Il faudra les réexécuter sur un HEAD stable, en conservant la distinction entre support observé et nécessité algébrique.

## Sources internes

- Artifact `certificate-support-detail.json`, run #191.
- `cas_90.json`.
- `resultats_mecanisme_quadratique.json`.
- `copies_pr44/resultats_reduction.json`.
- `resultats_immerges_T3.json`.
- Script `analyse_supports_certificats.py`.
