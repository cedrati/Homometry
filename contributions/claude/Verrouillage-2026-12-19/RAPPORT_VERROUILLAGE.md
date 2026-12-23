# Verrouillage avant intégration : maximalité, exhaustivité des murs, régularité, reproductibilité

*Date : 19/12/2026. Branche indépendante, PR brouillon séparée. La PR #30 n'est pas modifiée. Ses scripts fautifs sont conservés tels quels dans sa branche ; leurs versions corrigées (`*_v2.py`) sont ici.*

**Statuts** : [D] démontré ici ; [D-cand] preuve écrite, à relire ; [Calc] calcul exact (pas une preuve) ; [Conj] conjecture ; [Contre-exemple] ; [Erratum].

---

## 1. Maximalité : trois énoncés distincts

On reprend les notations du Théorème 3′ (PR #30, §1.5). Σ(v) est l'ensemble des appariements signés réalisés par v = (A, B). L'hypothèse (Max_σ) dit : pour tout σ′ ∈ Σ(v), V ⊂ ker M_{σ′} entraîne V = ker M_{σ′}.

| Énoncé | Contenu | Statut |
|---|---|---|
| **(S) Suffisance** | (H) + (Max_σ) ⇒ Im Θ + ⟨τ_A, τ_B⟩ = V | **[D]** (PR #30, étape 17) |
| **(N-gén) Non-suppressibilité** | Le théorème **sans** (Max_σ) est faux en général | **[Contre-exemple]** : F₁, t = 7, σ′ de rang 3 (`contre_exemple_maximalite_v2.py`) |
| **(N-inst) Nécessité dans une instance** | « l'égalité pour σ implique (Max_σ) » | **pas vraie en général sans hypothèse supplémentaire** ; démontrée sous la condition (C) ci-dessous |

**Je retire la formulation « (Max_σ) est nécessaire » de la PR #30, §1.5.** Elle sur-affirmait. Seul (N-gén) était établi.

### Proposition N (réciproque conditionnelle) [D]

**Énoncé.** Soient σ, σ′ ∈ Σ(v) avec V = ker M_σ ⊊ V′ = ker M_{σ′}. On suppose :

- (H) pour σ et pour σ′ ;
- **(C) compatibilité des spécialisations** : les facteurs retournés spécialisés coïncident, F_v(σ) = F_v(σ′) à unité près, et donc aussi G_v(σ) = G_v(σ′).

Alors **l'égalité pour σ est impossible.**

*Preuve.*

1. Par le Théorème 3′ (inclusion) appliqué à σ′, V′ ⊂ Im Θ_{F_v(σ′), G_v(σ′)} + ⟨τ⟩.
2. Par (C), ce second membre est Im Θ_{F_v(σ), G_v(σ)} + ⟨τ⟩.
3. Si l'égalité valait pour σ, ce serait V. On aurait donc V′ ⊂ V, ce qui contredit V ⊊ V′. ∎

**Statut de (C).** Je n'ai pas démontré que (C) est automatique en général. Si (C) échoue, un σ non maximal pourrait vérifier l'égalité ; aucun exemple de ce type n'est connu. L'implication inverse générale reste donc **ouverte**.

### Corollaire : nécessité instance par instance sur toute la famille F₁ [D, conditionnel au seul Théorème 3′]

**Énoncé.** En tout point admissible de F₁, et pour tout σ′ ∈ Σ(v) non maximal, l'égalité est fausse. Autrement dit, (Max_σ′) est nécessaire en chaque point.

*Preuve.*

1. **Où sont les σ non maximaux.** Aux points génériques, Σ(v) ne contient que les 32 appariements formels, tous maximaux (Lemme 4, PR #27). Les σ non maximaux n'apparaissent qu'aux 22 rapports spéciaux, et leurs noyaux valent tous V′ = ⟨1_A, 1_B, X⟩, de rang 3 (certificats de la PR #23 ; recontrôle dans `necessite_instances.py`).
2. **Pour V′, la factorisation universelle est univariée.** On a P_U = X_A·P_A(X), P_V = X_B·P_B(X), et G_U = pgcd(P_A, P_B) = S_v. En effet, pgcd(T S, T^# S) = S·pgcd(T, T^#), et T(x^u), T^#(x^u) sont irréductibles (Capelli) et non associés.
3. **(C) est vraie, et (H) aussi.** On en tire F′ = T(x^u) = F_v(σ_max), ce qui donne (C). (H) est triviale pour σ′, car π_v est l'identité sur les exposants.
4. **Conclusion.** Par la Proposition N, avec σ_max qui vérifie (H) d'après l'axe 2 de la PR #29, l'égalité échoue pour σ′.

**Contrôle [Calc].** Aux 22 rapports spéciaux, tous les σ non maximaux ont pour noyau V′ et F′ = T(x^u), et dim(Im Θ + τ) = 4 > 3. Résultat : 22 sur 22 (`sortie_necessite_instances.txt`).

### Énoncé reformulé du Théorème 3′ (remplace la ligne « Nécessité » de la PR #30, §1.5)

- **(Inclusion) [D].**
- **(Égalité sous (Max_σ)) [D].**
- **(Non-suppressibilité de (Max_σ)) [Contre-exemple].**
- **(Réciproque) [D] sous (C)** ; ouverte sans (C).
- **Sur F₁, (C) est toujours vraie**, d'où la nécessité instance par instance [D | Théorème 3′].

---

## 2. Exhaustivité des 35 murs : énumération symbolique exacte [D]

**Définition.** On note ℓ_p(t), pour p = 1, …, 21, les différences étiquetées de A(t), avec u = 1. Le type d'ordre en t est le préordre des |ℓ_p(t)|. Un **mur** est un t où ce préordre diffère de celui d'un voisinage épointé.

**Équations.** On considère toutes les équations du type |ℓ_p| = |ℓ_q| (p ≠ q), soit ℓ_p = ±ℓ_q, ainsi que les annulations ℓ_p = 0. Il y en a **441** = 2·C(21, 2) + 21. Chacune est affine en t (`murs_symbolique.py`), et se range dans une seule de ces catégories :

| Catégorie | Nombre | Rôle |
|---|---|---|
| identiquement vraies | **5** | les 5 paires de formes formellement égales ; elles ne créent aucun mur |
| sans solution | **142** | coefficient de t nul et terme constant non nul |
| solution unique | **294** | elles donnent **35 valeurs distinctes** |

**Lemme M [D].** L'ensemble des murs est **exactement** l'ensemble de ces 35 valeurs.

*Preuve.*

- **(⊇)** En une solution unique t₀, une égalité non identique est vraie en t₀ et fausse sur un voisinage épointé, puisqu'une équation affine non triviale a un zéro isolé. Le préordre change donc en t₀.
- **(⊆)** Soit t₀ hors des 35 valeurs. Les seules égalités vraies en t₀ sont les égalités identiques, qui restent vraies au voisinage. Pour deux formes non identiques en valeur absolue, |ℓ_p| − |ℓ_q| est continue et ne s'annule pas sur un voisinage de t₀ (aucune solution n'y est). Elle garde donc un signe constant, par le théorème des valeurs intermédiaires. Le préordre est constant au voisinage, et t₀ n'est pas un mur. ∎

**Liste complète (`sortie_murs_symbolique.txt`).**

- **22 murs admissibles** : t ∈ {−11, −10, −9, −8, −7, −6, −9/2, −7/2, −5/2, −3/2, −1/2, 3/2, 5/2, 7/2, 9/2, 11/2, 7, 8, 9, 10, 11, 12}.
- **10 collisions** : t ∈ {−5, −4, −2, −1, 0, 1, 2, 3, 5, 6}.
- **3 triviaux** : t ∈ {−3, 1/2, 4}.
- Le nombre d'équations satisfaites en chaque mur est donné dans la sortie.

**Contrôles.**

- Les formes de **B** donnent le **même ensemble** de 35 murs. C'est attendu : les coïncidences de valeurs sont une propriété du multiensemble, qui est commun à A et B.
- Le balayage indépendant sur grille (`murs_stabilisateur_v2.py`, pas de 1/840) retrouve les mêmes 35 valeurs. Il est conservé comme **contrôle**, mais n'est **pas** la preuve.

**Chambres.** 35 points distincts de la droite réelle découpent **36 intervalles ouverts**, et le préordre est constant sur chacun (Lemme M).

---

## 3. Régularité : rang jacobien sur toute la famille [D]

**Cadre.** J(t) est la jacobienne 21 × 14 des équations p_k(A) − p_k(B), k = 1, …, 21, avec les positions étiquetées A_i(t) = α_i + β_i t. Ses coefficients sont des polynômes en t (`rang_jacobien.py`, `rang_jacobien_complement.py`).

**(a) Majoration [D].** Les 21 équations s'annulent identiquement sur le plan de F₁. Leurs différentielles tuent donc ses 4 directions tangentes : 1_A, 1_B, les formes α et les formes β. On a vérifié symboliquement que J·v = 0 pour ces 4 vecteurs. Donc **rang J(t) ≤ 10 pour tout t**.

**(b) Le lieu de chute est exactement l'ensemble des rapports non admissibles [D, certificat algébrique exact].**

- On calcule **8 mineurs 10 × 10** de J(t), comme polynômes en t (élimination de Bareiss exacte), pour divers choix de lignes et de colonnes. L'un est identiquement nul ; les autres sont de degré 65 à 155.
- Après les 4 premiers mineurs non nuls, leur pgcd contient encore un facteur irréductible de degré 22. **Il disparaît** avec les mineurs suivants.
- Le pgcd final est **c · t⁴ (t−6)² (t−5)² (t−4)⁶ (t−3)² (t−2)³ (t−1)⁴ (t+1)³ (t+2)² (t+3)⁶ (t+4)² (t+5)² (2t−1)⁵**.
- **Ses racines sont exactement les 13 rapports non admissibles** : les 10 collisions et les 3 rapports triviaux.

Hors de ces 13 valeurs, au moins un mineur calculé est non nul, donc rang J(t) ≥ 10. Avec (a), **rang J(t) = 10 pour tout t admissible, réel ou complexe**.

**(c) Homogénéité [D].** Si (u, c) = λ(1, t), la ligne k est multipliée par λ^{2k−1}. Donc rang J(u, c) = rang J(1, c/u) pour u ≠ 0.

**(d) Conclusion [D].** En **tout** point admissible de F₁ :

- dimension tangentielle = 14 − 10 = 4 ;
- dimension locale = 4 (Proposition G, PR #30).

Le schéma défini par les 21 équations y est donc **régulier**. Ce n'est plus seulement le résultat aux 33 points calculés de la PR #30, lequel est conservé : c'est une **démonstration pour toute la famille**.

**Observation : les rapports triviaux sont des points singuliers.** Aux trois rapports triviaux, le rang chute à **5**. Le schéma y est singulier : la famille F₁ y rencontre des paires triviales. Aux collisions, le rang vaut 6 à 8. Les **22 murs admissibles ne sont pas des chutes de rang** : cela confirme que les rapports spéciaux sont combinatoires et non géométriques.

**Sporadiques [D].** Les 5 calculs de la PR #29 donnent dimension tangentielle 3 = dimension locale. Par homogénéité, cela vaut pour toutes leurs dilatations : régularité.

---

## 4. Reproductibilité

| Problème signalé | Correction |
|---|---|
| `assert … or True` dans `contre_exemple_maximalite.py` (PR #30), assertion toujours vraie | `contre_exemple_maximalite_v2.py` : contrôle **effectif** que T^#·G redonne P_B à translation et réflexion près, avec un message d'échec. L'exécution affiche « OK ». La v1 est conservée dans la branche de la PR #30. |
| Chemins absolus de l'environnement de travail (`/home/claude/...`) | Toutes les entrées sont regroupées dans `deps/` : `noyau_theta.py` de la PR #27 et `z7b_6_112.txt`, la concaténation des deux listes de la PR #21. Les scripts `*_v2.py` et les nouveaux scripts utilisent des chemins **relatifs** (`Path(__file__).parent / "deps"`). Contrôle : `grep /home/claude *.py` ne renvoie rien. |
| Absence de procédure unique | `REPRODUIRE.sh` lance tous les certificats dans l'ordre, avec la durée indicative de chacun, et recalcule `EMPREINTES_SHA256.txt`. |

**Dépendances logicielles.** Python ≥ 3.10, sympy, cypari2, mpmath.

---

## 5. Table finale

| Énoncé | Statut |
|---|---|
| Suffisance de (Max_σ) | [D] |
| Non-suppressibilité de (Max_σ) | [Contre-exemple] |
| Réciproque sous (C) ; (C) vraie sur F₁ ; nécessité instance par instance sur F₁ | [D] (sur F₁ : conditionnel au Théorème 3′) |
| Réciproque générale sans (C) | **ouverte** |
| Exhaustivité des 35 murs (441 équations, 5 identiques, 142 impossibles, 294 → 35 valeurs) | **[D]** |
| Rang J = 10 sur tout le lieu admissible ; chute exactement aux 13 rapports non admissibles | **[D]** (certificat par pgcd de mineurs) |
| Régularité du schéma en tout point admissible de F₁ et de toute dilatation des sporadiques | **[D]** |
| Singularité aux 3 rapports triviaux (rang 5) | [Calc exact] |
| Reproductibilité | `REPRODUIRE.sh`, chemins relatifs, assertion corrigée |
