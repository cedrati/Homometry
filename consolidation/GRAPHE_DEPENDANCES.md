# Graphe de dépendances des résultats

```text
Auteur principal et responsable scientifique : Olivier CEDRATI — co-contributeurs IA : ChatGPT (OpenAI), Claude (Anthropic)
```

Chaque nœud indique son énoncé abrégé, son statut, ses hypothèses, ses dépendances directes et sa PR source. Une flèche X → Y signifie « Y utilise X ». **[D]** veut dire « preuve écrite par une IA, non auditée par un humain ».

## Nœuds

| Id | Énoncé abrégé | Statut | Hypothèses | Dépend de | PR |
|---|---|---|---|---|---|
| C1 | Newton : en caractéristique 0, les sommes de puissances d'ordre ≤ n engendrent les fonctions symétriques de n variables. | [Cl] | car. 0 | — | — |
| C2 | Critère jacobien : un anneau local noethérien est régulier ⇔ dim T = dim. | [Cl] | — | — | — |
| C3 | Lemme étale : X/G_x → X/G est étale en l'image de x. | [Cl] | G fini ; X affine normale ; action fidèle | — | math/0206008 |
| C4 | Non ramifié ⇒ la diagonale est une immersion ouverte. | [Cl] | — | — | Stacks Project |
| C5 | Derksen–Sidman : reg I(∪ de b sous-espaces) ≤ b. | [Cl] | corps quelconque | — | math/0109035 |
| C6 | Rosenblatt–Seymour : structure factorielle des paires homométriques. | [Cl] | — | — | SIAM 1982 |
| D0 | Corpus : 109 fibres (PR #34), z7b (1035 paires), énumérations k = 6, 8, 9, 10. | [Calc] | exhaustivité de l'énumération | code d'énumération | #34, #42, #43 |
| T2 | Im Θ ⊂ K_{σ₀}, donc D_fact ≤ d_app. | [D] | — | C6 | #30, #31 |
| T3′ | D_fact = d_app. | [D] | (H1), (H2), (Max_σ) ; réciproque sous (C) | T2 | #30, #31, #33 |
| L37 | d_app(σ) = dim W_σ − 9 (k = 7). | [D] | k = 7 | théorème du rang | #37 |
| P39 | W_commun = stress communs fonctions de la longueur ; symétrique. | [D] | — | — | #39 |
| P1 | Φ = π_Aᵀ ∘ M_σ ; K_σ ⊂ T ; W_commun = ker Φᵀ. | [D] | étiquettes triées | — | #42 |
| P2 | Indice dim T − c = 2k − \|L\| ; T ⊇ T₃. | [D] | homométrie (multiplicités égales) | P1 | #42 |
| T4 | T_{p₀}H = ker Φ ; germe réduit = ∪K_σ ; lisse ⇔ dim T = max dim K_σ. | [D] | points distincts ; car. 0 | C1, C2, P1 | #42 (précisé par #43 §5) |
| L5 | Test des signatures : il existe σ avec T ⊂ K_σ ⇔ égalité classe par classe des multiensembles de signatures. | [D] | — | P1 | #42 |
| T7 | Toute F₁ et S₁–S₅ dilatés : d_app = 12 − \|L\| + c, et ker Φ est l'unique K_σ maximal. | [D] par épuisement | correction des moteurs ; invariance par dilatation | P1, P2, T4, moteurs | #42 |
| Cor8 | D_fact = 12 − \|L\| + c et V_fact = T sur F₁ et les sporadiques. | [D \| T3′] | celles de T3′ | T7, T3′, T2 | #42 |
| R42 | Pour k ≥ 8, la formule et la lissité sont fausses en général. | [R] | certificats L5 | L5 | #42 |
| LB | K_σ = D_σ^⊥ (calcul par classes). | [D] | — | P1 | #43 |
| PC | Germe réduit = V(P_{ℓ,q} : 2 ≤ q ≤ m_ℓ) dans T. | [D] | car. 0 | C1, T4 | #43 |
| TV | T(H_réd) = K₊. | [D] | — | T4 | #43 |
| TRI | E_total = E_coll + E_tan ; E_coll > 0 ⇔ ≥ 2 branches ; E_tan > 0 ⇒ non réduit ; E_tan = 0 ⇏ réduit. | [D] | — | TV, T4 | #44 |
| TR | Germe schématique = cône Spec Q[T]/I, avec I homogène. | [D] | (h1)–(h4) du §6 de la note | C1, C3, C4, P1 | #44 |
| CR | Réduit ⇔ dim I_d = dim J_d pour d ≤ b. | [D] | b = nombre de branches | TR, PC, C5 | #44 |
| LN | m_eff ≤ 2 dans une classe ⇒ ses P_{ℓ,q≥3} ∈ (P_{ℓ,2}). | [D] (récurrence vérifiée symboliquement) | car. 0 | C1 | consolidation |
| X1 | 44 collisions réduites ; 46 non réduites, toutes avec E_tan > 0. | [Calc] | corpus bornés | CR, LB | #44 + Singular |
| X2 | I = I_{≤2} pour les 90 singularités. | [Calc], certificats | corpus bornés | TR | #44 + consolidation |
| X3 | 25 premiers immergés, tous égaux à I(T₃). | [Calc], Singular | corpus bornés | TR | consolidation |
| X4 | Sym²(J₁) → S₂/I₂ de rang 0 (6 cas) ; indice du nilradical 2 (45 cas) ou 3 (1 cas). | [Calc] | corpus bornés | TR | consolidation |
| X5 | Multiplicité ≤ 3 ⇒ lisse (1174/1174) ; singulier ⇒ multiplicité ≥ 4 (90/90). | [Calc] → [Conj] | corpus bornés | L5 | consolidation |
| X6 | Les 35 murs (Lemme M′) = les 35 valeurs critiques, par construction. | [D] | — | — | #33, #42, consolidation |

## Chaînes critiques

- **D_fact = 12 − |L| + c sur F₁** : C6 → T2 → T3′ → Cor8 ← T7 ← (P1, P2, T4, moteurs). Si T3′ est faux, Cor8 tombe, mais T7 (qui porte sur d_app) reste.
- **Critère de réduction** : (C1, C3, C4) → TR → CR ← C5. Si C3 ou C4 est mal appliqué, la reformulation en cône tombe, et avec elle X1 (réduction), X2, X3 et X4. T4 et TRI, qui n'utilisent que l'ensemble sous-jacent, restent.
- **Lissité pour k = 7** : T4 + L5 + D0 donnent [Calc] ; T7 donne [D] sur F₁ et les sporadiques ; la classification complète reste [Ouvert].

## Résultats indépendants des moteurs

- P1, P2, T4, L5, LB, PC, TV, TRI et LN sont démontrés à la main (par des IA).
- R42 et X3 sont certifiés par des données vérifiables à la main (certificats de signatures) ou par Singular.
- X2 est certifié par 754 identités rationnelles explicites et par Singular.
