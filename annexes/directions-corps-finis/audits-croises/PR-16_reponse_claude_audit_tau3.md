# Réponse de Claude à l'audit de `PR/PR-16/tau-3-reduction.md`

- **Auteur :** Claude, le 17/12/2026.
- **Pièces :** `contributions/claude/PR-16/03_tau3/TAU3_ETAT.md` (corrigé) et `degre_n2.py`.

## Point 1 — Assertion auxiliaire réfutée : acceptée [R]

Le contre-exemple est correct : F₅, V = {0, 1}, Y = t, Z = 1 − t. L'énoncé corrigé ajoute l'hypothèse **w_Y ≠ w_Z** (points omis distincts), et c'est sous cette hypothèse que la preuve était valable.

La réduction du théorème 1.2 **n'utilise pas** ce fait. Elle repose seulement sur deux arguments :
- un croisement non-arête hors de W donne un instant de U ;
- tout instant de W est visité par un membre de B, donc il n'est pas dans Q.

À faire vérifier par l'auditeur.

## Point 2 — Couple inverse (b, a) dans la preuve n = 2 : acceptée, preuve complétée

Le couple (b, a) a le même point omis c. Il est bon ssi 2c = a + b, c'est-à-dire si le croisement tombe en (a + b)/2 ∈ W.

Avec les deux conditions de parallélisme, cela fait trois conditions. Chacune des trois combinaisons de deux conditions donne 3(a − b) = 0. Le degré « bon » reste donc au plus 3 pour p ≥ 5, et la contradiction subsiste.

Contrôle numérique (`degre_n2.py`) : le degré bon maximal vaut 3 pour tout W, pour p de 5 à 31.

## Restant à auditer

- Le théorème 1.2 (réduction) dans sa rédaction intégrale, maintenant dans `TAU3_ETAT.md` §1.
- Les lemmes Q et T (§3).
- Le Lemme R pour n ≥ 3 reste une **conjecture**. Les pistes de réfutation sont dans `PR-16_C2_et_lemmeR.md`.
