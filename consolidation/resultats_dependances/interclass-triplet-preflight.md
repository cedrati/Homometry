# Préflight des triplets minimaux interclasses

- Paires conjointement nécessaires exclues : 126
- Triplets candidats restant à tester exactement : 28747
- Cibles (cas, classe, degré) concernées : 599

## Par multiplicité effective

| m_eff | Triplets candidats |
|---:|---:|
| 2 | 9906 |
| 3 | 8024 |
| 4 | 7793 |
| 5 | 2768 |
| 6 | 256 |

## Par type géométrique

| Géométrie | Triplets candidats |
|---|---:|
| collision pure | 3696 |
| dégénérescence pure (non réduit) | 14052 |
| mixte | 10999 |

Ce préflight ne décide aucune appartenance pour les triplets. Il réduit seulement les candidats minimaux : tout triplet contenant une paire déjà nécessaire n'est pas minimal, et tout triplet absent du support du certificat existant est déjà évité par un témoin exact.
