# Analyse des supports des certificats quadratiques

**Périmètre :** 90 cas du corpus borné ; certificats rationnels exacts existants.

## Résultat global

- Générateurs certifiés : 754
- Termes de certificats : 29730
- Certificats utilisant uniquement leur quadrique de classe : 118
- Certificats utilisant au moins une quadrique d'une autre classe : 636
- Cas comportant au moins un certificat interclasse : 77

## Distribution du nombre de classes sources

| Classes sources distinctes | Nombre de certificats |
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

## Dépendances orientées

Une arête cible → source signifie qu'un certificat du générateur de la classe cible utilise la quadrique de la classe source.

| Classe cible | Classe source | Nombre de certificats |
|---:|---:|---:|
| 1 | 1 | 113 |
| 1 | 10 | 3 |
| 1 | 11 | 2 |
| 1 | 2 | 56 |
| 1 | 3 | 39 |
| 1 | 4 | 24 |
| 1 | 5 | 16 |
| 1 | 6 | 11 |
| 1 | 7 | 8 |
| 1 | 8 | 6 |
| 1 | 9 | 3 |
| 10 | 1 | 9 |
| 10 | 10 | 2 |
| 10 | 2 | 10 |
| 10 | 3 | 4 |
| 10 | 4 | 5 |
| 10 | 5 | 3 |
| 10 | 6 | 2 |
| 10 | 8 | 3 |
| 11 | 1 | 4 |
| 11 | 2 | 3 |
| 11 | 3 | 1 |
| 11 | 5 | 1 |
| 11 | 6 | 1 |
| 11 | 9 | 1 |
| 12 | 1 | 4 |
| 12 | 10 | 2 |
| 12 | 12 | 1 |
| 12 | 2 | 6 |
| 12 | 3 | 1 |
| 12 | 4 | 3 |
| 12 | 5 | 1 |
| 12 | 6 | 2 |
| 12 | 7 | 2 |
| 12 | 8 | 1 |
| 13 | 1 | 2 |
| 13 | 3 | 1 |
| 13 | 8 | 1 |
| 14 | 1 | 1 |
| 14 | 10 | 1 |
| 14 | 14 | 1 |
| 14 | 2 | 2 |
| 14 | 3 | 1 |
| 14 | 4 | 1 |
| 14 | 6 | 1 |
| 14 | 8 | 1 |
| 14 | 9 | 1 |
| 15 | 10 | 1 |
| 2 | 1 | 75 |
| 2 | 10 | 5 |
| 2 | 2 | 85 |
| 2 | 3 | 25 |
| 2 | 4 | 20 |
| 2 | 5 | 16 |
| 2 | 6 | 11 |
| 2 | 7 | 6 |
| 2 | 8 | 9 |
| 2 | 9 | 1 |
| 3 | 1 | 78 |
| 3 | 2 | 65 |
| 3 | 3 | 63 |
| 3 | 4 | 13 |
| 3 | 5 | 9 |
| 3 | 6 | 7 |
| 3 | 7 | 7 |
| 3 | 8 | 3 |
| 4 | 1 | 65 |
| 4 | 10 | 3 |
| 4 | 2 | 56 |
| 4 | 3 | 37 |
| 4 | 4 | 43 |
| 4 | 5 | 6 |
| 4 | 6 | 7 |
| 4 | 7 | 7 |
| 4 | 8 | 5 |
| 5 | 1 | 58 |
| 5 | 2 | 55 |
| 5 | 3 | 33 |
| 5 | 4 | 21 |
| 5 | 5 | 48 |
| 5 | 6 | 2 |
| 5 | 7 | 2 |
| 5 | 8 | 2 |
| 6 | 1 | 53 |
| 6 | 10 | 3 |
| 6 | 2 | 46 |
| 6 | 3 | 34 |
| 6 | 4 | 26 |
| 6 | 5 | 18 |
| 6 | 6 | 22 |
| 6 | 7 | 2 |
| 6 | 8 | 6 |
| 7 | 1 | 46 |
| 7 | 2 | 41 |
| 7 | 3 | 22 |
| 7 | 4 | 21 |
| 7 | 5 | 18 |
| 7 | 6 | 9 |
| 7 | 7 | 17 |
| 7 | 8 | 2 |
| 8 | 1 | 21 |
| 8 | 10 | 3 |
| 8 | 2 | 22 |
| 8 | 3 | 16 |
| 8 | 4 | 11 |
| 8 | 5 | 9 |
| 8 | 6 | 8 |
| 8 | 7 | 6 |
| 8 | 8 | 7 |
| 9 | 1 | 20 |
| 9 | 2 | 12 |
| 9 | 3 | 14 |
| 9 | 4 | 6 |
| 9 | 5 | 5 |
| 9 | 6 | 4 |
| 9 | 7 | 6 |
| 9 | 8 | 1 |
| 9 | 9 | 2 |

## Composantes fortement connexes non triviales

- 1, 10, 11, 2, 3, 4, 5, 6, 7, 8, 9

## Interprétation et limites

- Un certificat est « interclasse » dès qu'au moins une quadrique d'une classe différente apparaît avec un coefficient non nul.
- La présence d'une arête ne prouve pas que cette quadrique est indispensable : le certificat choisi par le solveur peut ne pas être minimal.
- Les cycles du graphe décrivent les supports des certificats fournis, pas une dépendance algébrique minimale.
- Ces résultats portent uniquement sur les certificats du corpus borné ; aucune généralisation n'est établie.
