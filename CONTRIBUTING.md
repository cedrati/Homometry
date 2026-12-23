# Statuts et contributions

## Statuts

| Statut | Sens |
| --- | --- |
| `PISTE` | Idée à préciser |
| `CONJECTURE` | Énoncé précis, sans preuve |
| `EXPERIMENTAL` | Calcul ou observation, dans un domaine indiqué |
| `PREUVE_ECRITE` | Preuve rédigée, non vérifiée en Lean |
| `LEAN_VERIFIE` | Énoncé exact du fichier accepté par Lean, sans `sorry` ni axiome ajouté |
| `CONNU` | Résultat déjà publié, source citée |
| `REFUTE` | Contre-exemple ou erreur trouvée |

Un calcul fini ne prouve pas un énoncé général. Lean garantit l'énoncé formalisé, pas une phrase plus large ni la nouveauté.

## Proposer une correction

- **Erreur, contre-exemple ou référence manquante :** ouvrez une *issue*. C'est l'aide la plus utile.
- **Nouveau résultat :** indiquez l'énoncé, son statut, ses limites et la façon de le vérifier.
- **Preuve Lean :** elle doit compiler en local, avec les versions de Lean et de Mathlib indiquées. Il n'y a pas de contrôle automatique.
- **Usage d'une IA :** signalez-le. L'avis d'une IA n'est pas une preuve.

Les erreurs corrigées et les résultats négatifs restent documentés. Olivier Cedrati décide des fusions.
