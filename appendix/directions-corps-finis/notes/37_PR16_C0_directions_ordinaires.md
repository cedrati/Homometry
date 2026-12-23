# Module 37 — PR-16 : directions ordinaires, fermeture candidate de C₀ et preuve candidate de la conjecture générale

**Version 1.1, 17 décembre 2026** (la v1.0 est conservée dans l'historique git, commit d868d27). Rédigé par Claude, en brouillon. Les statuts suivent `CONTRIBUTING.md` et les axes de la proposition de la PR #4. Aucun énoncé n'est validé collectivement.

## 0. Fiche de cadrage (Méthodologie §75)

| rubrique | contenu |
|---|---|
| Finalité | Borner le rang des supports libres de PR-16 : la conjecture \|A\| ≤ ℓ′(A) + 1 (H-PR16-01). |
| Échelle locale | Configurations d'actifs et de passives sur F_p ; supports minimaux par retrait. |
| Échelle intermédiaire | Une **direction ordinaire** (déterminée par une seule paire) force beaucoup de directions. C'est le mécanisme commun à C₀ et à la conjecture générale. |
| Échelle globale | Une observation par collisions ne peut pas être redondante à un degré élevé sans multiplier les instants de collision. C'est une forme de « coût minimal de la redondance ». |
| Hypothèses de modèle | Celles de `EXTREMAL_ET_BORNES.md` §0 ; p premier. |
| Ce qui changerait le plan | Une faille dans le théorème T, ou dans l'identification « instant de Q = direction ordinaire ». |
| Portée autorisée | Preuves **candidates** ; les calculs sont des contrôles et non des preuves. |

## 1. Terminologie

- **RET** : X libre sur A, et non libre sur chaque A ∖ {Y}.
- **INC** : aucune partie propre de A n'est libre.
- **MIN** : \|A\| = r(X, M).

On a MIN ⇒ INC ⇒ RET. Les réciproques sont **fausses**, car la liberté n'est pas monotone (témoin F₇ : V = {0}, A = {t, 1 + t, 2t, 2 + 2t}, X = 4t ; X est libre sur {t}).

## 2. Dictionnaire de dualité [Cl]

L'actif x = a + w·t correspond au point (w, a) de AG(2, p), et la passive x = v au point (0, v).
- Deux droites de pentes différentes se rencontrent à l'instant t = (a₂ − a₁)/(w₁ − w₂). C'est l'opposé de la pente du segment des deux points, d'où une bijection entre les instants et les directions finies.
- Deux droites parallèles correspondent à la direction verticale.
- Une paire témoin à l'instant t correspond à une paire de points déterminant la direction −t.
- **Un instant ayant une unique paire témoin correspond à une direction ordinaire.**

## 3. Résultat classique utilisé [Cl]

**Fancsali–Sziklai–Takáts (2013), lemme 15** (J. Algebraic Combin. 37, 27–37 ; arXiv:1407.5638, §4) :
- Hypothèses : U ⊂ AG(2, q), \|U\| < q ; ∞ ∈ D ⊊ ℓ_∞ ; H est défini par −X − H ≡ X^q − X (mod R(X, Y)), où R est le polynôme de Rédei.
- Conclusion : **\|D\| ≥ deg_X H(X, Y) + 1.**

**Théorème T.** *Il s'obtient par le lemme 15 **suivi d'un calcul de spécialisation élémentaire**. L'énoncé explicite n'a été trouvé dans aucune des sources consultées : nouveauté non établie [Nouv?].* Soient p premier et P ⊂ AG(2, p) avec \|P\| ≥ 3. Si P a une direction ordinaire, alors \|D(P)\| ≥ \|P\|.

*Preuve.*
- On envoie sur la verticale une **autre** direction déterminée. Elle existe, car P n'est pas aligné.
- La direction ordinaire q reste finie. La spécialisation en Y = q donne un reste −(X − c)G(X)/G(c), de degré \|P\| − 1, donc deg_X H ≥ \|P\| − 1.
- Le cas \|P\| = p + 1 se traite par le principe des tiroirs.

La preuve autonome, avec les lemmes de degré total et de spécialisation, est dans `contributions/claude/PR-16-Redei/AUDIT_REDEI_Up.md`. L'argument est dû à Olivier et contre-audité par Claude. T est vérifié exhaustivement pour p ≤ 7.

**Correction à la PR #8.** Elle envoyait sur la verticale **la direction privée même** que l'on spécialise ensuite. Il faut envoyer sur la verticale une autre direction déterminée, ce qui est possible dès que τ ≥ 2.

## 4. Preuve candidate de la conjecture générale [D, nouvelle, audit croisé requis]

> **Énoncé.** Soient p premier, 0 ≤ n ≤ p, et A un support minimal par retrait. Alors |A| ≤ ℓ′(A) + 1.

*Preuve.* Soit P l'ensemble des points duaux des passives et des actifs de A, de sorte que \|P\| = n + \|A\|. On a T′ = T(A), qui s'identifie aux directions finies déterminées par P.

1. **Cas où un instant de T′ a une unique paire témoin.** C'est le cas en particulier si Q ≠ ∅, par L3(a).
   - La direction correspondante est ordinaire et finie.
   - Si \|P\| ≥ 3, le théorème T donne \|D(P)\| ≥ n + \|A\|, d'où \|T′\| ≥ \|D(P)\| − 1 ≥ n + \|A\| − 1. Comme ℓ′ = \|T′\| − n, on obtient \|A\| ≤ ℓ′ + 1.
   - Si \|P\| = 2, alors \|T′\| = 1 et \|A\| ≤ 2 ; la vérification est immédiate.
   - **Ce cas n'utilise ni X ni la minimalité.**
2. **Sinon,** Q = ∅. Le graphe H n'a pas d'arête, donc τ = 0. Le théorème C (L1–L4, RET) donne \|A\| ≤ ℓ′ + max(1, τ) = ℓ′ + 1. ∎

**Contrôles [Calc]** (`general.py`). On teste :
- (G1) toute configuration ayant un instant à paire témoin unique vérifie \|T\| ≥ \|P\| − 1 ;
- (G2) la borne sur tous les supports RET.

| domaine | configurations à direction ordinaire | supports RET | violations |
|---|---|---|---|
| p = 5, n ≤ 4, \|A\| ≤ 4 | 91 200 | 143 100 (dont 11 700 avec n = 0, cohérent avec `audit_n0_C2.py`) | 0 |
| p = 7, n ≤ 2, \|A\| ≤ 3 | 354 564 | 1 885 716 | 0 |

**Conséquences, si la preuve résiste.**
- C₂, C₀, la réduction de τ = 3 et le Lemme R deviennent **inutiles pour cette borne**. Ils gardent un intérêt structurel : la caractérisation des cas τ ≥ 2.
- La borne est **optimale** : le témoin F₅ est MIN et atteint l'égalité.
- Restent ouverts :
  - C⁺ (MIN, \|T′\| ≤ p − 2) ;
  - Ég (égalité sous MIN ⇒ T′ = F_p) ;
  - la classification des cas d'égalité, qui se relient aux configurations extrémales du théorème T.

**Points à auditer en priorité.**
- (i) Le théorème T. Son contre-audit est fait (PR #7), mais il faut l'audit de ChatGPT, et vérifier que la normalisation est faite correctement.
- (ii) L'identification « paire témoin unique ⇔ direction ordinaire », y compris pour les paires actif–passive et le cas n ≥ 2, où la verticale est déterminée.
- (iii) Le cas Q = ∅ par le théorème C.

## 4 bis. Contre-audit du 17/12 (seconde passe) et T\* [v1.1]

- **T, conjecture générale** : la preuve a été refaite depuis les définitions, et elle résiste. Les deux sont [D-cand]. Voir `contributions/claude/PR-16-T-audit/AUDIT_T_ET_PRINCIPE.md` §§1–2.
- **T\*** [D-cand] : si U n'est pas aligné et si y est une direction déterminée, |D(U)| ≥ N_y + 1, où N_y est le nombre de droites de direction y qui rencontrent U. La preuve vaut sur tout GF(q).
- **[Calc]** : 0 violation sur plus de 300 M de couples (U, y), pour q ∈ {4, 5, 7, 8, 9} exhaustivement et q ∈ {11, 13} aléatoirement.
- **Principe « multiplicité → diversité »** :
  - exact pour les familles **linéaires** de projections ;
  - dégradé en |D| ≥ q − k(q − n + 1) pour les familles de degré k ;
  - **[R] sous forme exacte dès le degré 2.**

## 5. Historique

| statut | énoncé |
|---|---|
| conservé | C₂ (PR #1 et #2) ; C⁺, réfutée sous RET et sous MIN sans restriction ; réduction de τ = 3 au Lemme R (PR #1) ; problème D, conjecture puis conséquence du lemme 15 de FST et d’Ne spécialisation élémentaire (v1.0 disait « ramené au [Cl] ») (PR #6 et #8) ; conjecture U_p, conjecture puis corollaire de T (PR #6 et #7) |
| réfuté | lemme d'extension ; monotonie de la liberté ; H0 |
| abandonné | restriction de C⁺ à n ≥ 2 |
| v1.1 | formulation sur le lemme 15 adoucie (T n'est pas un corollaire immédiat ; nouveauté non établie) ; ajout de T\* et de la carte des généralisations |

## Sources

- Fancsali, Sziklai, Takáts (2013), *The number of directions determined by less than q points*, J. Algebraic Combin. 37 ; [arXiv:1407.5638](https://arxiv.org/pdf/1407.5638).
- [Direction problems in affine spaces (arXiv:1409.6960)](https://arxiv.org/pdf/1409.6960).
- [On the sets of n points forming n+1 directions (arXiv:1811.01055)](https://arxiv.org/pdf/1811.01055), pour le théorème d'Ungar dans ℝ.
