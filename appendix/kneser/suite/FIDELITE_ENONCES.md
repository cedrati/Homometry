# Fidélité des énoncés : `Enonces_Tstar_K.lean` (non compilé)

Ce document met en regard chaque énoncé mathématique visé et sa traduction formelle, pour une relecture humaine. **Aucune preuve n'est fournie, et rien n'est compilé.**

| objet | énoncé mathématique | traduction formelle | points à relire |
|---|---|---|---|
| direction | pente (b′ − b)/(a′ − a), ou verticale si a = a′ | `dir P Q : Option F` | symétrie en (P, Q) : vraie, puisque (b − b′)/(a − a′) = (b′ − b)/(a′ − a) |
| D(U) | directions des paires de points distincts | image de `U.offDiag` | `offDiag` contient les couples ordonnés (P, Q) avec P ≠ Q, ce qui donne la même image |
| droite de direction d par P | {Q : proj_d Q = proj_d P} | `proj` | verticale : abscisse ; pente m : b − m a |
| N_y | nombre de droites de direction y qui rencontrent U | cardinal de l'image de `proj y` | — |
| aligné | U contenu dans une droite | `∃ d c, ∀ P ∈ U, proj d P = c` | vrai pour U vide ou réduit à un point ; sans incidence, car ces U ne déterminent aucune direction |
| « une seule paire » | exactement une paire non ordonnée | `couples U y = 2`, car les couples sont ordonnés | **piège principal** : écrire `= 1` rendrait T vide de sens |
| m(U) | maximum des \|U ∩ ℓ\| sur les droites ℓ | `sup` sur (direction, valeur) | — |
| K′ (corrige K) | \|D\| ≥ \|U\| − m + 2, **pour \|U\| ≤ p + 1** | `U.card + 2 ≤ (D U).card + maxCol U`, sous `U.card ≤ p + 1` | réécrit **sans soustraction naturelle**, qui tronquerait à 0 dans ℕ. **Sans la borne de cardinal, l'énoncé est faux** (voir la note de veille, §0). |
| hypothèses de K′ | p premier impair, U ⊂ AG(2, p) | `ZMod p`, `Fact p.Prime`, `p ≠ 2` | le **contre-exemple GF(4)** doit rester hors de l'énoncé (vérifié : on travaille sur ZMod p avec p premier) |

**Contrôle de cohérence proposé, une fois compilé :** prouver par `decide` sur ZMod 3 et ZMod 5 que T, T\* et K′ sont vrais pour tous les U (et que K sans borne de cardinal est faux). Ce sont des énumérations finies. C'est un test de **fidélité** des définitions, pas une preuve générale.

**Ce contrôle a déjà servi.** Le miroir Python littéral des définitions (`miroir_lean.py`) a fait apparaître 93 violations de K sur ZMod 3. Elles concernent toutes |U| ≥ 6. C'est ce qui a révélé que la conjecture K de la PR #14 est **fausse** telle qu'énoncée. Avec la borne |U| ≤ p + 1 : 0 violation (p = 3, et p = 5 avec |U| ≤ 7).
