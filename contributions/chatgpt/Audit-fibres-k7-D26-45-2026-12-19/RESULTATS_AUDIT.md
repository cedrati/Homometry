# Audit exact des fibres homométriques à sept points — diamètres 26 à 45

Date : 19 décembre 2026  
Branche indépendante : `chatgpt/audit-fibres-k7-diam26-45-2026-12-19`  
Base : `main` au commit `5dc12da15d2d6b3f1fe1316e6f2a83bb9c28965940edcf0b6a45e90fc0192b04`.

## Objet

Prolonger indépendamment l'audit fini des fibres homométriques de sept points, en examinant tous les ensembles normalisés
`A = {0=a_0 < a_1 < ... < a_5 < a_6=D}` pour `26 <= D <= 45`,
puis en quotientant les réflexions `A -> D-A`.

Ce travail est une vérification finie, pas une preuve de la conjecture universelle C1.

## Méthode exacte

1. Énumérer les `binom(D-1,5)` choix des cinq points intérieurs.
2. Coder chaque ensemble par un masque 64 bits.
3. Ne conserver qu'un représentant de chaque paire de réflexions, par comparaison des masques de `A` et `D-A`.
4. Calculer les 21 distances positives, les trier et les stocker dans un tableau de 21 octets.
5. Trier les enregistrements par leur signature complète (pas par un hash). Les fibres sont donc groupées par égalité exacte des 21 distances.
6. Pour chaque fibre ambiguë, vérifier les signatures des représentants, puis factoriser exactement `P_A P_A^#` sur `Z[x]` avec SymPy.

La borne `D <= 45` garantit que les masques utilisent au plus 46 bits.

## Résultats de l'énumération

| Quantité | Résultat |
|---|---:|
| Configurations normalisées brutes (avant quotient par réflexion) | 7 967 960 |
| Classes de configurations modulo réflexion | 3 984 640 |
| Signatures distinctes modulo réflexion | 3 984 531 |
| Fibres ambiguës | 109 |
| Membres dans les fibres ambiguës | 218 |
| Taille maximale d'une fibre | 2 |

Toutes les 109 fibres ambiguës contiennent exactement deux classes modulo réflexion. Aucune fibre de taille 3 ou plus n'a été trouvée sur ce domaine.

**Correction d'un chiffre précédemment communiqué dans le fil :** le total exact brut est `7 967 960`, et non `7 967 288`. Le décompte exact des classes modulo réflexion est `3 984 640`.

## Résultats de factorisation

Pour chacune des 109 fibres, en prenant l'un de ses représentants et
`h = P_A P_A^#`, la factorisation exacte donne :

- exactement deux paires de facteurs irréductibles non réciproques ;
- chaque facteur de ces deux paires a multiplicité 1 ;
- les facteurs réciproques supplémentaires, lorsqu'ils existent, ont multiplicité 2.

Répartition des facteurs réciproques supplémentaires :

| Nombre de facteurs réciproques distincts | Nombre de fibres |
|---:|---:|
| 0 | 97 |
| 1 | 10 |
| 2 | 2 |

Ainsi, les 109 fibres soutiennent le profil `m=2` de C1, mais elles ne démontrent pas que ce profil vaut pour tous les diamètres.

## Portée et limites

- Le groupement des signatures est exact : les 21 distances triées sont comparées directement, sans hash.
- Les factorisations sont exactes sur `Z[x]` via SymPy.
- Ce test ne prouve pas l'exhaustivité des matchings de PR #23.
- Il ne prouve pas C1 pour les diamètres supérieurs à 45.
- Il ne prouve pas C2, ni la correspondance entre rang des noyaux et relèvements multivariés.
- Il ne compare pas encore les fibres au solveur de Buhai.

## Reproduction

Compiler et exécuter :

```sh
g++ -O3 -std=c++17 audit_fibres_k7_diam26_45.cpp -o audit_fibres
./audit_fibres 26 45 > fibres_ambigues_k7_D26_45.json
python3 factor_audit_k7.py fibres_ambigues_k7_D26_45.json
```

Dépendance Python : `sympy`.

Le second script vérifie les signatures, les partenaires réciproques, leurs multiplicités, et s'arrête sur la première anomalie.

## Statut épistémique

- Décompte des configurations et des signatures : **[Calc exact]**.
- 109 fibres de taille 2 : **[Calc exact]**.
- Profil factoriel des 109 fibres : **[Calc exact]**.
- Conjecture C1 universelle pour tous les diamètres : **[Conj]**.
- Correspondance C2 entre rang de matching et relèvement multivarié : **[Conj / définition à consolider]**.

Aucun fichier antérieur n'est modifié ; aucune branche Claude, `main` ou Journal central n'est touché.
