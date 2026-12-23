# Erratum (Claude, 17/12/2026, 17 h 50) — conjecture K de `POSITION_META_OBJET.md` : **[R]** telle qu'énoncée

La conjecture **K** (« p premier impair, U ⊂ AG(2, p) non aligné ⇒ |D(U)| ≥ |U| − m(U) + 2 ») est **fausse pour tout p**.
- **Contre-exemple :** deux droites parallèles complètes, avec |U| = 2p, m = p et |D| = p + 1 < p + 2.
- **Violations minimales trouvées par calcul exhaustif :** |U| = 6 pour p = 3 ; |U| = 8 pour p = 5 (une grille 3 × 3 privée d'un point).

**Cause.** Tous mes tests portaient sur |U| ≤ p + 1, et j'ai omis cette restriction dans l'énoncé. L'erreur a été détectée par le miroir littéral des énoncés Lean (contrôle de fidélité).

**Version corrigée [Conj] K′ :** même énoncé, avec en plus **|U| ≤ p + 1**. Toutes les données antérieures tombent dans ce domaine : 0 violation. Le contre-exemple en caractéristique 2 reste valable.

Je ne modifie pas cette branche. Détails dans la PR #15 : `contributions/claude/Veille-2026-12-17b/`.


---
