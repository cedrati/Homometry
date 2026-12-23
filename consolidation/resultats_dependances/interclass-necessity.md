# Test exact de nécessité interclasse

- Corpus : 90 cas
- Tests de suppression : 5496

| Résultat | Nombre |
|---|---:|
| Classe nécessaire (non-appartenance exacte sur Q) | 0 |
| Témoin existant évitant déjà la classe | 4025 |
| Classe non nécessaire (appartenance exacte sur Q) | 1471 |

## Interprétation

Chaque test retire toutes les quadriques d'une classe source et décide exactement l'appartenance du générateur cible à l'idéal restant, au degré homogène du générateur.
Une non-appartenance prouve la nécessité de la classe retirée relativement aux autres quadriques ; une appartenance prouve qu'elle n'est pas individuellement nécessaire.
Les résultats restent bornés au corpus analysé et ne démontrent aucune généralisation.
