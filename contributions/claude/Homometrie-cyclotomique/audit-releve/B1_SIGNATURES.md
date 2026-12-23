# B1 — Pourquoi {17, 19, 23, 31} ? Comparaison avec la paire sporadique de Rosenblatt (k = 4, mod 13)

- **Auteur :** Claude (Anthropic).
- **Date :** 18/12/2026.
- **Statuts :** [Calc], [Conj], [Réf].
- **Scripts :** `signature_ideaux.py`, `signatures_k6.py`.
- **Sortie :** `sortie_signatures.txt`.

## 1. Paire de Rosenblatt (k = 4, p = 13) : même forme que 17, 19 et 23 [Calc]

On considère {0, 1, 4, 6} et {0, 2, 3, 7} dans Z/13.

**Idéaux.**
- Le premier 3 est inerte de degré 3 dans Q(ζ_13), avec groupe de décomposition D = ⟨3⟩ = {1, 3, 9}.
- On trouve (a) = 𝔓·σ₂(𝔓) et (b) = 𝔓·σ₇(𝔓).
- Or σ₇(𝔓) = σ₋₂(𝔓) est le conjugué de σ₂(𝔓), puisque 7 ≡ −2·3 mod 13 et que 3 ∈ D.
- Donc **(a) = 𝔓𝔔 et (b) = 𝔓𝔔̄** : deux premiers au-dessus d'un même ℓ, et B échange l'un des deux contre son conjugué.

**Algèbre linéaire.**
- Il y a un seul appariement admissible.
- Profil : (rang_Q, rang_13) = (6, 5).
- **Le système est rigide sur Q** (rang 2k − 2) et le rang baisse d'exactement 1 modulo 13.
- La paire est non relevable, ce qui est cohérent avec l'absence de 4-paires homométriques dans Z.
- Lemme 6′ pour k = 4 : 13 ≤ 27.

**Cas k = 6 (rappel).** Pour p = 17, 19 et 23, les paires non relevables ont la même forme : (a) = 𝔓𝔔 au-dessus d'un seul ℓ, et (b) = 𝔓𝔔̄.

| p | ℓ | ℓ mod p | (a) | (b) |
|---|---|---|---|---|
| 17 | 137 | 8·17 + 1 | σ₈σ₉ = 𝔔𝔔̄ | σ₉² |
| 19 | 229 | 12·19 + 1 | σ₄σ₁₇ | σ₄σ₂, avec σ₂ = conj(σ₁₇) |
| 23 | 599 | 26·23 + 1 | σ₆σ₂₁ | σ₁₇σ₂₁, avec σ₁₇ = conj(σ₆) |

Le profil linéaire est (10, 9) dans tous les cas.

## 2. Mais la signature idéale NE caractérise PAS la non-relevabilité [Réf]

**Conjecture testée.** « Une paire est non relevable si et seulement si (a) = 𝔓𝔔 au-dessus d'un seul ℓ et (b) = 𝔓𝔔̄. »

**Elle est fausse dans les deux sens.**

1. **Des paires relevables ont la même structure « échange d'un premier ».** Exemples :

| p | premiers de (a) | premier échangé |
|---|---|---|
| 17 | 103 · 137 | 137 |
| 23 | 691 · 5521 | 5521 |
| 29 | 4931 · 5801 | 4931 |
| 31 | 6263 · 145391 | 6263 |

   C'est attendu : par le théorème B, **toute** paire est une répartition, c'est-à-dire un échange de premiers contre leurs conjugués.

2. **À p = 31, aucune des deux classes non relevables n'a la forme « un seul ℓ ».**
   - La classe 1 fait intervenir deux premiers ℓ distincts : 24677 et 31063.
   - La classe 2, stable par ×5, fait intervenir cinq premiers de degré 3 au-dessus de 5.
   - La même classe (a) (au-dessus de 5) donne même une paire **relevable** avec un autre B. C'est la fibre à 5 orbites.

**Conclusion.** La forme de l'idéal ne permet pas de dire si une paire se relève.

## 3. Le bon invariant semble linéaire : la rigidité [Calc] ⇒ [Conj]

**Observation [Calc].** **Toutes** les paires non relevables trouvées ont pour **chaque** appariement admissible le profil

  (rang_Q, rang_p) = (2k − 2, 2k − 3).

Cela vaut pour k = 4 (p = 13) et pour k = 6 (p = 17, 19, 23, 31, toutes les classes). Autrement dit :
- **le système d'appariement est rigide sur Q** : sa seule solution rationnelle est triviale, faite des deux translations ;
- **modulo p, une solution supplémentaire unique apparaît**, à multiplicateur près.

**Conjecture [Conj].** Une paire non relevable de Z/p a toujours un système d'appariement rigide sur Q, dont le rang baisse d'exactement 1 modulo p.

**Conséquence, si la conjecture est vraie [D-cand].**
- La paire est alors, à multiplicateur près, la réduction modulo p d'un **vecteur entier explicite** : une colonne de la comatrice d'un mineur 10 × 10. Ses coordonnées sont des mineurs 9 × 9, donc bornées.
- Les premiers exceptionnels sont ceux qui divisent le dernier facteur invariant d'une matrice d'appariement **rigide** dont le vecteur noyau modulo p donne des points distincts.
- C'est une piste algorithmique pour k = 7, sans énumérer les ensembles : énumérer les appariements rigides et factoriser leurs facteurs invariants. Le nombre d'appariements reste énorme ; il faudrait une réduction par symétrie et par élagage.

## 4. Ce que B1 établit

| énoncé | statut |
|---|---|
| la paire de Rosenblatt mod 13 a la même forme idéale et le même profil linéaire (rigide, chute de rang de 1) que les paires de 17, 19, 23 | [Calc] |
| « non relevable ⇔ deux premiers au-dessus d'un même ℓ, échange d'un seul » | **[Réf]** (p = 31, et paires relevables de même forme) |
| « non relevable ⇒ système rigide sur Q, chute de rang de 1 modulo p » | **k = 6 : vérifiée pour tous les p premiers** ([D-cand] + [Calc], voir §5) ; k = 4 : vérifiée à p = 13 ; **[Conj] pour k ≥ 7** |

**Réponse à « pourquoi ces quatre premiers » : pas de loi arithmétique simple trouvée.** L'explication la plus fidèle reste linéaire. Les premiers exceptionnels sont ceux qui divisent un « déterminant d'appariement » rigide réalisé par des points distincts. C'est une explication, pas encore une prédiction.

## 5. Correction (18/12, 15 h 40) : la rigidité est entièrement vérifiée pour k = 6

Le texte ci-dessus présentait la rigidité comme une conjecture « à vérifier jusqu'à p ≤ 317 ». **Cette vérification est en fait déjà faite.** L'argument :

1. Pour p > 317, il n'existe aucune paire non relevable (Lemme 6′ : p ≤ 324 et 324 n'est pas premier, donc p ≤ 317) [D-cand].
2. Pour p ≤ 317, le balayage exhaustif ne trouve de paires non relevables que pour p ∈ {17, 19, 23, 31} [Calc].
3. Pour **toutes** ces classes et **tous** leurs appariements admissibles, le profil est (rang_Q, rang_p) = (10, 9) [Calc] (`sortie_exact_13_31.txt`, `releve_exact.py`).

**Conclusion.** Pour k = 6 et tout p premier, une paire non relevable a un système d'appariement rigide sur Q, dont le rang baisse d'exactement 1 modulo p. Statut : **[D-cand] + [Calc], non audité**.

**La conjecture reste ouverte pour k ≥ 7.** Pour k = 7, la même méthode de suppression donne B_7(12) avec d = ⌈24/7⌉ = 4, soit √(3⁸·4⁴) = 81·16 = 1296. Il faudrait balayer jusqu'à p ≤ 1291, ce qui est hors de portée de l'énumération directe.

**Origine de la borne 317 (rappel).**
- Une chute de rang impose que p divise un mineur 10 × 10 non nul.
- On supprime une colonne côté A et une colonne côté B, celles des sommets de degré ≥ ⌈20/6⌉ = 4 ; c'est toujours possible grâce aux translations.
- Au pire, il reste 8 lignes de norme √3 et 2 lignes de norme 2. Hadamard donne alors |mineur| ≤ √(3⁸·4²) = 324.
- Le plus grand premier ≤ 324 est 317.
