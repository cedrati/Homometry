# k = 7 : premiers à paires homométriques non relevables — recensement 17 ≤ p ≤ 127

- **Auteur :** Claude (Anthropic).
- **Date :** 19/12/2026.
- **Statut :** [Calc]. Aucune nouveauté n'est revendiquée. Bown (2026), `docs/RESULTS.md`, indique qu'aucun recensement à 7 points n'existe dans son dépôt ; la recherche bibliographique au-delà n'a pas été faite.

## Méthode

- **`balayage_k7.c`** : même méthode que pour k = 6. On normalise A et B pour qu'ils contiennent {0, 1}, on hache la clé formée des 21 distances, puis on regroupe les ensembles par G-orbites. Le programme a été validé contre l'énumération directe en Python pour p = 17, 19, 23 (24, 57 et 110 paires, concordance exacte, `valide_k.py`).
- **`post_k.py`** : pour chaque classe modulo les multiplicateurs, on cherche d'abord un **certificat explicite** de relèvement, c'est-à-dire une paire de Z exhibée (`lift_hist`). À défaut, on applique le test **exact** sur **tous** les appariements admissibles, avec la forme de Smith et le noyau entier ; les deux calculs concordent.

## Résultats [Calc]

| p | classes non triviales | relevables | **non relevables** |
|---|---|---|---|
| 17 | 3 | 3 | 0 |
| 19 | 7 | 6 | **1** |
| 23 | 10 | 10 | 0 |
| 29 | 15 | 13 | **2** |
| 31 | 16 | 14 | **2** |
| 37 | 18 | 17 | **1** |
| 41 | 20 | 19 | **1** |
| 43 | 21 | 20 | **1** |
| 47 | 23 | 22 | **1** |
| 53 à 127 (15 premiers) | 25 à 62 | toutes | 0 |

**Premiers exceptionnels observés à k = 7 :** {19, 29, 31, 37, 41, 43, 47}, et aucun entre 53 et 127.

**Classes non relevables :**

| p | A | B |
|---|---|---|
| 19 | (0,1,2,3,7,11,14) | (0,1,2,5,12,13,15) |
| 29 | (0,1,2,3,8,17,21) | (0,1,2,9,10,13,15) |
| 29 | (0,1,2,4,8,18,24) | (0,1,3,7,9,13,14) |
| 31 | (0,1,2,3,10,15,21) | (0,1,2,7,20,21,23) |
| 31 | (0,1,2,5,9,20,26) | (0,1,3,7,8,12,18) |
| 37 | (0,1,2,4,16,21,28) | (0,1,2,12,14,17,21) |
| 41 | (0,1,2,5,12,18,34) | (0,1,3,7,8,19,32) |
| 43 | (0,1,2,6,12,29,36) | (0,1,2,7,13,17,36) |
| 47 | (0,1,2,5,11,19,27) | (0,1,2,6,28,31,39) |

## Structure [Calc]

1. **La rigidité se vérifie aussi pour k = 7.** Le profil (rang_Q, rang_p) = (12, 11) vaut pour tous les appariements testés. Pour les cas où ils sont 64 au plus, c'est tous les appariements ; à p = 19, seuls 64 appariements sur 13 824 ont été examinés.
   - Le dernier facteur invariant vaut exactement p, sauf une fois 2p (p = 31, classe symétrique).
   - La conjecture de rigidité (B1) tient donc pour k = 4, 6 et 7 sur toutes les données.
2. **Des classes symétriques par un multiplicateur d'ordre 3 apparaissent aux premiers p ≡ 1 mod 3 :**
   - p = 19 : stabilisateur ⟨7⟩ (7 est d'ordre 3) ;
   - p = 31 : stabilisateur ⟨5⟩ ;
   - p = 43 : stabilisateur ⟨6⟩.

   C'est l'analogue de la classe à 5 orbites de k = 6 à p = 31.
   **[Conj]** Une famille de classes non relevables, stables par un multiplicateur d'ordre 3, existe à certains p ≡ 1 mod 3.

## Ce qui manque pour conclure

**Borne de relèvement pour k = 7.**
- Hadamard avec suppression de colonnes (notre Lemme 6′) : 1296.
- Unimodularité totale (méthode de Bown) : C(12, 6) = 924.
- Torsion maximale (Bown, maximum des arbres couvrants T₇ = 432, atteint par K₃,₄) : p ≤ 431.

**Le recensement couvre 17 ≤ p ≤ 127. Les premiers de 131 à 431 ne sont pas couverts.** L'énumération brute croît en p⁵/240 : environ 10¹¹ ensembles normalisés à p = 431, ce qui est hors de portée ici. Il faut une méthode plus fine, par exemple :
- énumérer les appariements rigides et leur torsion ;
- ou exploiter la symétrie d'ordre 3 pour cibler une famille.

**Conjecture [Conj].** Les premiers exceptionnels à k = 7 sont exactement {19, 29, 31, 37, 41, 43, 47}. Les données s'arrêtent à 127 alors que la borne prouvée (Bown) est 431. **Non vérifiée de 131 à 431.**
