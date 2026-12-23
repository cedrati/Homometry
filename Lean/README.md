# Autres formalisations

Modules liés au « Lemme N » de la [consolidation](../consolidation/README.md). La preuve du résultat principal est dans [`triplets/lean/`](../triplets/lean/README.md).

| Module | Portée |
| --- | --- |
| `Newton` | Cœur algébrique : deux paires de même somme |
| `MultisetCancellation` | Retrait d'une partie commune entre deux multiensembles |
| `SignatureBridge` | Lien avec les signatures des classes de longueurs |
| `LaurentFoundation` | Opérations sur les exposants ; première étape seulement |

`claims.json` donne l'énoncé exact et la portée de huit résultats des trois premiers modules. La bibliothèque entière a été compilée le 21 décembre 2026 dans l'ancien dépôt de travail, et le type et les axiomes de ces huit résultats y ont été contrôlés. Le [rapport et le journal](validation-2026-12-21/) sont joints. **Le Lemme N complet n'est pas formalisé.**

Compilation : `lake exe cache get`, puis `lake build`, à la racine (Lean 4.37.0). Ces modules n'ont pas été recompilés depuis leur copie ici.
