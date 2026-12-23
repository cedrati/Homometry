# Verrouillage 2 : dernière passe ciblée avant intégration (réponse à l'audit de ChatGPT sur la PR #31)

*Date : 19/12/2026. Branche indépendante, PR brouillon séparée. La PR #31 et toutes les contributions antérieures restent inchangées. Le manifeste de référence n'est **jamais** remplacé.*

**Statuts** (conventions de `REPRISE_RECHERCHE.md`) : [D], [D-cand], [Calc], [Exp], [Conj], [À vérifier], [Réfuté], [Ouvert].

---

## 1. Murs : le Lemme M resserré [D]

**Le défaut relevé par ChatGPT, exact.** Dans la PR #31, le Lemme M (⊇) traitait une annulation ℓ_p(t₀) = 0 comme « une égalité non identique ». Or une annulation isolée **ne change pas nécessairement** le préordre des |ℓ|. Si |ℓ_p| est strictement minimal de part et d'autre de t₀ et vaut 0 en t₀, l'ordre ne change pas. L'argument était donc incorrect pour cette catégorie d'équations. **[Réfuté]** pour la formulation de la PR #31, qui reste inchangée dans sa branche ; elle est corrigée ici.

**Lemme M′ [D].** On n'utilise **que** les 420 équations |ℓ_p| = |ℓ_q| (p ≠ q, deux signes) ; les annulations sont écartées. L'ensemble des murs est exactement l'ensemble des 35 valeurs suivantes :

- **5** équations identiques, qui ne créent pas de mur ;
- **133** équations impossibles ;
- **282** équations à solution unique, qui donnent **35 valeurs distinctes**.

*Preuve.*

- **(⊇), avec un témoin.** Pour chaque mur t₀, `murs_temoins.py` exhibe une équation ℓ_p = s·ℓ_q, de solution t₀, dont la **valeur commune est non nulle**.
  1. Au voisinage de t₀, ℓ_p et ℓ_q gardent leurs signes. Donc |ℓ_p| − |ℓ_q| est ± (ℓ_p − sℓ_q), une fonction affine non constante qui s'annule en t₀.
  2. Le signe de |ℓ_p| − |ℓ_q| est donc **opposé** de part et d'autre de t₀. On l'a vérifié en arithmétique exacte en t₀ ± 1/1000, ce qui est licite puisque l'écart minimal entre murs vaut 1/2.
  3. **Conclusion : inversion stricte de l'ordre** de |ℓ_p| et |ℓ_q**, avec un témoin explicite pour chacun des 35 murs.** Aucun mur n'est sans témoin.
- **(⊆).** Soit t₀ hors des 35 valeurs.
  1. Pour deux formes non identiques en valeur absolue, |ℓ_p| − |ℓ_q| est continue et ne s'annule pas sur un voisinage de t₀, car seules les 35 valeurs sont des zéros.
  2. Elle garde donc un signe strict constant ; les égalités identiques restent vraies.
  3. Le préordre est constant au voisinage, et t₀ n'est pas un mur. ∎

**Contrôle redondant.** Les solutions des annulations ℓ_p = 0 sont {−5, −4, −2, −1, 0, 1, 2, 3, 5, 6}. Elles sont **toutes** parmi les 35 murs, et ce sont exactement les collisions : si a_i = a_j, alors |a_i − a_k| = |a_j − a_k| pour tout k, ce qui fournit des égalités par paires. La liste complète des 35 témoins est dans `sortie_murs_temoins.txt`.

## 2. Maximalité sur F₁ : Capelli explicité

**Critère de Capelli (forme utilisée).** Soient f ∈ Q[y] irréductible, θ une racine de f et K = Q(θ). Pour u ≥ 1, f(x^u) est irréductible sur Q si et seulement si x^u − θ est irréductible sur K. Par le critère de Capelli pour les binômes, cela équivaut à :

- (i) θ ∉ K^p pour tout premier p qui divise u ;
- (ii) si 4 divise u, θ ∉ −4K⁴.

**Hypothèses certifiées par PARI, sans recours à la littérature** (`capelli_certificat.py`).

| Polynôme | `bnfcertify` | Nombre de classes | Unité fondamentale ε | θ en fonction de ε |
|---|---|---|---|---|
| T = y³ − y² + 1 | 1 (certifié **sans** GRH) | 1 | y | **θ = ε** |
| T^# = y³ − y + 1 | 1 | 1 | y² − 1 | **θ = −ε⁻¹** |

**Argument général [D], valable pour tout u ≥ 1.** Le groupe des unités est ⟨−1⟩ × ⟨ε⟩ (corps cubique de signature (1, 1), rang 1).

- **(i)** Si θ = α^p avec α ∈ K, alors α est une unité, donc α = ±ε^m, et ±ε^{±1} = ±ε^{mp}. On en déduit mp = ±1, impossible pour p ≥ 2.
- **(ii)** N(θ) = ±1, alors que N(−4β⁴) = −64·N(β)⁴. Comme 64 n'est pas une puissance quatrième dans Q, c'est impossible.

Donc **T(x^u) et T^#(x^u) sont irréductibles pour tout u ≥ 1**. Ils sont non associés, puisque T^# ≠ ±T. D'où pgcd(T(x^u)·S_v, T^#(x^u)·S_v) = S_v, ce qui est l'étape utilisée dans le corollaire de nécessité.

**Séparation du raisonnement général et du contrôle des 22 rapports.**

- **Raisonnement général [D].** Il vaut pour tout u. Le corollaire de nécessité instance par instance (PR #31, §1) repose **uniquement** sur cet argument, sur le Théorème 3′ et sur l'axe 2 de la PR #29 ((H) vérifiée sur tout le lieu admissible).
- **Contrôle fini [Calc], distinct.**
  - PARI `polisirreducible` confirme l'irréductibilité de T(x^u) et de T^#(x^u) pour u = 1 à 200.
  - Les 22 rapports spéciaux n'utilisent que u ∈ {1, 2}.
  - Le recontrôle des 22 rapports (`sortie_necessite_instances.txt`, PR #31) est une **vérification**, pas une étape de la preuve.

## 3. Régularité : certificat entièrement exact et dépendances explicites

**Certificat (`rang_jacobien_exact.py`, un seul script).** Il n'utilise ni flottant ni mpmath : dans la PR #31, mpmath n'intervenait que dans une branche du complément qui ne s'est pas exécutée, faute de facteur résiduel. Le script :

1. contrôle symboliquement J·v = 0 pour les 4 directions du plan de F₁, d'où rang J(t) ≤ 10 partout ;
2. calcule les **huit** mineurs 10 × 10 du certificat, comme polynômes de Z[t], par élimination de Bareiss exacte. L'un est identiquement nul ; les sept autres sont de degré 65 à 155 ;
3. calcule leur **pgcd** et sa factorisation exacte ;
4. calcule le **rang exact** (sympy, rationnels) en chaque racine du pgcd.

Résultats : voir `sortie_rang_jacobien_exact.txt` et le §5 (contrôle de concordance avec la PR #31).

**Dépendances logiques, explicitées [D].** La régularité du schéma Z(p₁ − q₁, …, p₂₁ − q₂₁) en un point v admissible de F₁ se déduit ainsi :

1. dim T_v (Zariski) = 14 − rang J(v) = 4, par le certificat ci-dessus. C'est **exact**.
2. dim_v Z ≥ 4, car le plan de F₁, irréductible de dimension 4, est contenu dans Z et passe par v. **Cette minoration n'utilise pas la Proposition G.**
3. dim_v Z ≤ dim T_v = 4, inégalité générale.
4. Donc dim_v Z = dim T_v = 4, et l'anneau local est **régulier**.

La Proposition G (PR #30) n'est **plus nécessaire** pour la régularité. Elle reste utile pour **identifier** la structure locale : réunion des ker M_σ réalisés, égale au seul plan de F₁. C'est un énoncé plus fort.

## 4. Reproductibilité dans un environnement propre

**Procédure.**

1. On clone **à neuf** la branche `claude/verrouillage-2026-12-19` depuis GitHub, au commit `adedf48`.
2. On crée un environnement virtuel **vierge** (`python3 -m venv`), dans lequel on installe sympy, cypari2 et mpmath depuis PyPI.
3. On exécute `REPRODUIRE_v2.sh`, version nouvelle et non destructive.

**Ce que fait `REPRODUIRE_v2.sh`.**

- Il **conserve** le manifeste de référence `EMPREINTES_SHA256.txt` et en fait une copie, `EMPREINTES_REFERENCE.txt`.
- Il écrit les empreintes recalculées dans **`EMPREINTES_RECALCULEES.txt`** et les compare (`DIFF_EMPREINTES.txt`, `RESULTAT_COMPARAISON.txt`).
- Il consigne les versions dans `VERSIONS_ENVIRONNEMENT.txt`.

Le `REPRODUIRE.sh` de la PR #31, qui réécrit le manifeste, n'est pas modifié. Il est simplement remplacé dans l'usage par la v2.

**Versions documentées.**

| Environnement | Python | sympy | mpmath | cypari2 | PARI |
|---|---|---|---|---|---|
| propre (venv vierge, PyPI) | 3.13.18 | 1.14.0 | 1.3.0 | 2.2.9 | 2.19.1 |
| travail (Claude) | 3.13.18 | 1.14.0 | 1.3.0 | 2.2.9 | 2.19.1 |

Les versions sont identiques. Le test de l'environnement propre porte donc sur l'**isolement** (clone neuf, aucun fichier local, aucun chemin absolu), et non sur une variation de versions. C'est une limite : un test multi-versions reste à faire [Ouvert].

**Résultat de la comparaison.** Voir le §5, rempli après l'exécution, et les fichiers `environnement_propre/`.

## 5. Résultats d'exécution

*(Section remplie après les calculs ; voir `RESULTATS_EXECUTION.md`.)*
