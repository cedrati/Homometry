# Résultats d'exécution (complète le §5 de RAPPORT_VERROUILLAGE_2.md)

> **Note du 23 décembre 2026.** Les versions v3 et v4 du script et les traces antérieures à v5, citées ci-dessous, ont été retirées : v5 les remplace. Elles restent dans l'historique Git.

## Point 1 — murs (`murs_temoins.py`, sortie `sortie_murs_temoins.txt`)

- Il y a 420 équations par paires : 5 identiques, 133 impossibles, 282 à solution unique. Elles donnent **35 murs**.
- **Chaque mur a un témoin d'inversion stricte** : valeur commune non nulle, et signe opposé de |ℓ_p| − |ℓ_q| en t₀ ± 1/1000. Aucun mur n'est sans témoin.
- Les annulations, c'est-à-dire les 10 collisions, sont toutes parmi les murs. Elles ne servent que de contrôle redondant.

## Point 2 — Capelli (`capelli_certificat.py`, sortie `sortie_capelli_certificat.txt`)

- **T** : `bnfcertify` = 1 ; nombre de classes 1 ; ε = y ; θ = ε (exposants [1, 0]).
- **T^#** : `bnfcertify` = 1 ; nombre de classes 1 ; ε = y² − 1 ; θ = −ε⁻¹ (exposants [−1, 1]).
- **Irréductibilité pour tout u ≥ 1** : démontrée [D] par l'argument du §2 du rapport.
- **Contrôle fini, distinct de la preuve** : irréductibilité vérifiée pour u = 1 à 200 [Calc]. Les 22 rapports n'utilisent que u ∈ {1, 2}.

## Point 3 — régularité (`rang_jacobien_exact.py`, sortie `sortie_rang_jacobien_exact.txt`)

- J·v = 0 pour les 4 directions du plan de F₁ : vrai.
- **Les 8 mineurs** : 1 identiquement nul ; 7 de degrés 65, 65, 65, 65, 83, 69 et 155. Tous ont été recalculés exactement, dans Z[t].
- **Pgcd** : c·t⁴ (t−6)² (t−5)² (t−4)⁶ (t−3)² (t−2)³ (t−1)⁴ (t+1)³ (t+2)² (t+3)⁶ (t+4)² (t+5)² (2t−1)⁵. Il n'a **aucun** facteur de degré > 1.
- **Rangs exacts aux 13 racines** :

| t | rang exact | nature |
|---|---|---|
| −3, 1/2, 4 | 5 | triviaux |
| 0, 1 | 6 | collisions |
| −1, 2 | 7 | collisions |
| −5, −4, −2, 3, 5, 6 | 8 | collisions |

- Ces valeurs coïncident avec celles de la PR #31.
- **Conclusion [D]** : rang J = 10 pour tout t ∈ C admissible, sans aucun recours numérique.

## Point 4 — environnement propre (`environnement_propre/`)

- **Clone neuf** de `claude/verrouillage-2026-12-19` (voir `COMMIT_CLONE.txt`).
- **Environnement virtuel vierge** : Python 3.13.18, sympy 1.14.0, mpmath 1.3.0, cypari2 2.2.9, PARI 2.19.1.
- **`REPRODUIRE_v2.sh`** a été exécuté en entier. Les **20 empreintes recalculées** (scripts, dépendances et sorties) sont **toutes identiques** au manifeste de référence de la PR #31 : `DIFF_EMPREINTES.txt` est vide, et `RESULTAT_COMPARAISON.txt` indique « EMPREINTES IDENTIQUES ».
- **Les deux manifestes sont conservés** : `EMPREINTES_REFERENCE.txt`, copie du manifeste de la PR #31, et `EMPREINTES_RECALCULEES.txt`.
- **Limite [Ouvert]** : les versions de l'environnement propre sont les mêmes que celles de l'environnement de travail. Un test avec d'autres versions de sympy et de PARI reste à faire. Les sorties sympy, en particulier les factorisations imprimées, pourraient différer textuellement.
