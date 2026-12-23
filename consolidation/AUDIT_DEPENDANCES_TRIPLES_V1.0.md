# Audit CI et dépendances minimales par triplets — PR #57 — V1.0

Date : 21 décembre 2026  
PR : https://github.com/cedrati/maths/pull/57  
Branche : `formalization/signature-bridge-2026-12-21`  
HEAD de la PR : `615bd4a3c17e38d100a50ac19a0c444ed8c1f3f1cf68dc6c929a2748fa11ca31`

## 1. État de la CI vérifié

Le workflow `Lean validation gate`, run **#216 / 50746566535**, est terminé avec succès. Il a été déclenché pour la PR et a validé la référence d'intégration GitHub `refs/pull/57/merge`, commit synthétique :

`ea97e89725f431e292c2b453632ce62cfff43a99bcd2aad51ab02837c6923c71`.

Il faut distinguer ce SHA d'intégration du HEAD de branche de la PR indiqué ci-dessus. La CI valide l'état combiné de la PR et de sa branche de base au moment du run ; elle ne doit pas être décrite comme un run `push` sur le seul HEAD de branche.

Le job unique a réussi toutes ses étapes : analyse des supports, suppressions individuelles, suppressions par paires, préflight des triplets, suppressions par triplets, tests négatifs du registre, génération du registre, compilation Lean, audit transitif des axiomes et archivage des rapports.

Artifact : `lean-validation-report` (ID `17418625912`).

### Statut Lean

Le rapport `lean-validation.json` confirme :
- compilation et vérification des types des 9 claims enregistrés ;
- passage de l'audit d'axiomes pour les 9 claims ;
- axiomes transitifs observés : `propext`, `Classical.choice`, `Quot.sound` ;
- aucun claim de recherche promu en `LEAN_CERTIFIE`.

Les huit claims de recherche restent `LEAN_FORMALISE_NON_CERTIFIE`, avec le statut technique `LEAN_TYPE_AND_AXIOMS_PASSED__MATHEMATICAL_CERTIFICATION_PENDING`. Le smoke test d'infrastructure reste séparé. La CI ne certifie ni l'équivalence entre les énoncés en prose et leur formalisation, ni l'exhaustivité du corpus, ni la validité des interprétations mathématiques externes au code Lean.

## 2. Audit du protocole de suppressions

Les scripts ont été relus sur le HEAD de la PR.

### Suppressions individuelles

Le test retire toutes les quadriques d'une classe source et décide l'appartenance homogène au degré du générateur cible par rang exact sur `ℚ` avec FLINT.

Résultat artifact :
- 5 496 suppressions ;
- 4 025 témoins existants évitant déjà la classe ;
- 1 471 appartenances exactes après suppression ;
- 0 classe individuellement nécessaire.

### Suppressions par paires

Le test examine les paires de classes sources extérieures dont au moins un membre apparaît dans le support du certificat existant. Une paire dont les deux membres sont absents est déjà évitée par ce certificat ; elle n'a donc pas besoin d'un nouveau calcul de rang pour conclure à sa non-nécessité.

Résultat artifact :
- 9 310 suppressions ;
- 126 paires conjointement nécessaires ;
- 9 184 paires non conjointement nécessaires.

### Préflight et suppressions par triplets

Le préflight retient les triplets ayant au moins un membre dans le support du certificat et ne contenant aucune paire déjà conjointement nécessaire. Un triplet dont les trois classes sont absentes du support est déjà évité par le certificat existant. Tout triplet contenant une paire nécessaire ne peut pas être minimal par inclusion.

Le test exact reconstruit ensuite le même ensemble de candidats, vérifie l'égalité du nombre de candidats avec le préflight, puis teste l'appartenance du générateur cible après suppression simultanée des trois classes.

Résultat artifact :
- 28 747 candidats reconstruits et testés ;
- 599 cibles `(cas, classe cible, degré)` avec candidats ;
- 27 351 triplets non nécessaires ;
- **1 396 triplets conjointement nécessaires et minimaux par inclusion**.

La minimalité par inclusion repose sur les trois niveaux :
1. aucune suppression individuelle n'est nécessaire dans le corpus ;
2. les triplets contenant une paire nécessaire sont exclus ;
3. pour les triplets positifs, le retrait des trois classes fait sortir la cible de l'idéal restant.

Cette conclusion est exacte sur le corpus borné et pour le protocole de certificats/supports décrit. Elle ne constitue pas un théorème général sur toutes les configurations ou tous les idéaux.

### Répartition des 1 396 positifs

| Degré | Nombre |
|---:|---:|
| 3 | 593 |
| 4 | 464 |
| 5 | 271 |
| 6 | 68 |
| **Total** | **1 396** |

Les positifs concernent 65 cibles distinctes `(cas, classe cible, degré)` et 110 triplets distincts de classes sources (les mêmes triplets pouvant intervenir pour plusieurs cibles).

Répartition par cas :
- `k10_0_1_2_3_5_7_8_9_11_14` : 1 290 ;
- `k9_0_1_2_3_4_6_7_8_11` : 46 ;
- `k9_0_2_4_6_8_12_14_16_22` : 46 ;
- `k10_0_1_3_4_5_6_9_10_11_15` : 14.

La concentration de 1 290/1 396 dans un seul cas k10 (environ 92,4 %) doit être signalée dans toute interprétation. Elle interdit de présenter ces résultats comme une distribution uniforme sur les 90 cas.

## 3. Contrôles de cohérence effectués sur l'artifact

- Le nombre de résultats du rapport triplets est exactement égal au nombre annoncé par le préflight : 28 747.
- Les 1 396 positifs sont des enregistrements distincts `(cas, cible, degré, triplet)`.
- Aucun triplet positif ne contient une paire enregistrée comme conjointement nécessaire.
- Les comptes par degré et par cas se somment exactement à 1 396.

Ces contrôles sont des vérifications de cohérence de l'artifact ; ils ne remplacent pas une reproduction indépendante complète de tous les calculs FLINT.

## 4. Points de vigilance et suite

1. Les suppressions sont faites au degré homogène du générateur cible, avec toutes les multiples monomiales de degré `q-2` des quadriques restantes. C'est le bon test d'appartenance à la composante homogène de degré `q` de l'idéal quadratique engendré.
2. Les conclusions sont relatives au système de quadriques et aux certificats présents dans le corpus. Elles ne démontrent pas que les 90 configurations épuisent une classe générale de configurations.
3. Le support d'un certificat dépend du certificat choisi. Les résultats de nécessité, eux, sont testés contre l'ensemble des quadriques des classes conservées ; il faudra néanmoins comparer les résultats entre certificats alternatifs lorsqu'ils existent.
4. Le prochain objet utile est le quotient des espaces de multiples après conservation des classes hors du triplet. Il permettra de comparer les obstructions de suppression avec les circuits linéaires des générateurs, sans confondre dépendance entre polynômes générateurs et dépendance entre leurs espaces de multiples.
5. Les revendications Lean restent non certifiées au sens du registre tant que l'audit mathématique séparé n'a pas examiné la portée des énoncés et leur raccordement aux objets concrets.

## 5. Classement épistémique

- CI Lean et axiomes : **validation technique réussie** sur la référence d'intégration de la PR.
- Tests individuels, par paires et par triplets : **calcul exact reproductible sur le corpus fini**.
- 1 396 triplets minimaux : **résultat computationnel exact borné**, pas théorème général.
- Explication structurelle par circuits / sous-espaces : **piste de recherche**, à démontrer.
- Lemme N complet et borne générale `m_eff ≤ 2` : **non établis** par cette PR.
