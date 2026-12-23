# PR-16 — Exploration de C₀ pour n=0

- **Branche :** \`chatgpt/audit-pr16-c2\`
- **Statut :** [Calc]/[V], exploration exhaustive sur les domaines finis précisés ; aucune preuve générale.
- **Objet :** tester la conjecture C₀ et le mécanisme de borne sur les instants non épinglés.

## 1. Conjectures à distinguer

Pour \(n=0\), on a \(D_Y=\varnothing\) pour tout actif et \(\ell'(A)=|T'|\). La conjecture C₀ proposée est
\[
\boxed{|A|\leq |T'|+1\quad\text{pour tout }\tau.}
\]

Le décompte déjà établi donne
\[
|A|\leq |T'|+\tau-|U|.
\]
Une condition suffisante, plus structurelle, est donc la conjecture
\[
\boxed{|U|\geq\tau-1.}\tag{C₀\(_U\)}
\]
C₀\(_U\) implique C₀ par substitution dans le décompte. L'implication inverse n'est pas affirmée.

## 2. Énumération indépendante

Le programme \`explore_C0_n0.cpp\` énumère les droites actives \(x=a+wt\), \(w\ne0\), toutes les trajectoires tests \(X\notin A\), calcule \(T(A)\), \(H_X(A)\), teste la liberté et RET, puis reconstruit les pins, \(A_1,A_2\), le graphe \(H\), \(\tau\) et \(|U|\).

La vérification RET est littérale : \(X\) est libre sur \(A\), puis chaque retrait simple \(A\setminus\{Y\}\) est testé et doit rendre \(X\) non libre. Les singletons ne peuvent pas être RET pour \(n=0\), car le support vide reste libre.

## 3. Résultats

| Corps | Domaine des supports | Supports RET | \(\tau_{\max}\) | Violations C₀ | Violations \(|U|\geq\tau-1\) |
|---|---:|---:|---:|---:|---:|
| \(\mathbb F_3\) | toutes tailles admissibles \(2\leq|A|\leq5\) | 30 | 2 | 0 | 0 |
| \(\mathbb F_5\) | toutes tailles admissibles \(2\leq|A|\leq19\) | 27 740 | 3 | 0 | 0 |
| \(\mathbb F_7\) | \(2\leq|A|\leq6\) | 5 949 090 | 3 | 0 | 0 |

Distributions de \(\tau\) parmi les supports RET :
- \(\mathbb F_3\) : \(\tau=1\) : 12 ; \(\tau=2\) : 18.
- \(\mathbb F_5\) : \(\tau=0\) : 9 200 ; \(\tau=1\) : 10 340 ; \(\tau=2\) : 2 600 ; \(\tau=3\) : 5 600.
- \(\mathbb F_7\), \(|A|\leq6\) : \(\tau=0\) : 1 962 450 ; \(\tau=1\) : 1 983 324 ; \(\tau=2\) : 1 341 522 ; \(\tau=3\) : 661 794.

Le programme retourne un code d'échec si une violation de C₀ ou de C₀\(_U\) est détectée.

## 4. Ce qui reste à prouver

Les calculs soutiennent C₀\(_U\), mais ne constituent pas une preuve. Le point délicat est qu'un même instant \(t\in U\) peut contenir plusieurs paires témoins disjointes ou plusieurs classes de concurrence. La simple connexité du graphe des composantes \(K_i\) ne suffit donc pas à établir \(|U|\geq\tau-1\) : il faut contrôler combien de composantes distinctes un même instant non épinglé peut relier, en tenant compte de la géométrie affine des droites.

Piste de preuve à examiner : construire un graphe ou hypergraphe des \(\tau\) composantes-arbres, avec une hyperarête par instant \(t\in U\), puis établir que son rang de connexion est au plus un par instant. Cette propriété ne doit pas être présupposée ; elle est précisément le lemme à démontrer ou à réfuter.

**Conclusion provisoire :** aucun contre-exemple à C₀ ni à C₀\(_U\) dans les domaines testés. Les deux restent des conjectures ouvertes.
