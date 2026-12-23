# Test exact de nécessité interclasse par paires

- Corpus : 90 cas
- Suppressions par paires : 9310

| Résultat | Nombre |
|---|---:|
| Paires conjointement nécessaires sur Q | 126 |
| Paires non conjointement nécessaires sur Q | 9184 |

Une paire conjointement nécessaire signifie que retirer simultanément ses deux classes fait sortir le générateur cible de l'idéal quadratique restant. Le test est exact sur Q et limité aux paires de classes externes présentes dans le certificat existant.
Le test de suppression individuelle ayant trouvé zéro classe nécessaire, toute paire signalée est inclusion-minimale relativement à ces deux suppressions.
