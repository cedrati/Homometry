# PR-16 — Certification explicite du témoin d'optimalité de C₂ et réfutation de C⁺

- **Auteur :** ChatGPT
- **Date :** 17 décembre 2026
- **Branche :** \`chatgpt/audit-pr16-c2\`
- **Configuration initialement fournie par :** Claude, contre-audit \`CLAUDE_contre_audit_synthese_C2.md\`, §6.
- **Statut :** calcul exhaustif local sur \(\mathbb F_5\) refait indépendamment dans cette passe ; balayage des 4 800 cas de Claude non reproduit.

## 1. Configuration

Dans \(\mathbb F_5\), prendre
\[
V=\{0,1\},
\]
les quatre actifs
\[
Y_1:x=t,\quad Y_2:x=1+t,\quad
Y_3:x=4t,\quad Y_4:x=1+4t,
\]
et la trajectoire test
\[
X:x=2+t.
\]
Les quatre actifs sont distincts et \(X\notin A\).

## 2. Visites des passives

En résolvant \(a+wt\in\{0,1\}\) modulo 5 :
\[
D_{Y_1}=\{0,1\},\quad D_{Y_2}=\{0,4\},\quad
D_{Y_3}=\{0,4\},\quad D_{Y_4}=\{0,1\}.
\]
Chaque \(D_{Y_i}\) a cardinal 2.

## 3. Tous les témoins et tous les pins

On note \(P_0,P_1\) les passives \(x=0,x=1\). Les paires témoins à chaque instant sont :

| Instant | Paires témoins |
|---|---|
| 0 | \(Y_1Y_3,\ Y_1P_0,\ Y_2Y_4,\ Y_2P_1,\ Y_3P_0,\ Y_4P_1\) |
| 1 | \(Y_1P_1,\ Y_4P_0\) |
| 2 | \(Y_2Y_3\) |
| 3 | \(Y_1Y_4\) |
| 4 | \(Y_2P_0,\ Y_3P_1\) |

Ce tableau se vérifie directement en évaluant chaque droite à chacun des cinq instants. Il donne
\[
T(A)=\mathbb F_5.
\]

Par intersection des ensembles d'actifs apparaissant dans toutes les paires témoins :
\[
\begin{array}{c|ccccc}
t&0&1&2&3&4\\ \hline
\operatorname{Pin}(t)&\varnothing&\varnothing&
\{Y_2,Y_3\}&\{Y_1,Y_4\}&\varnothing
\end{array}
\]
Donc
\[
Q=\{2,3\},\quad P_1=\varnothing,\quad U=\{0,1,4\}.
\]
Le graphe \(H\) a exactement deux arêtes disjointes, \(Y_2Y_3\) et \(Y_1Y_4\). Il a donc deux composantes-arbres non triviales entièrement dans \(A_2\), et
\[
\tau=2.
\]

## 4. Liberté de X

La trajectoire test \(X:x=2+t\) :
- visite \(P_0\) à \(t=3\) et \(P_1\) à \(t=4\) ;
- est parallèle à \(Y_1,Y_2\), donc ne les croise pas ;
- croise \(Y_3\) à \(t=4\), car \(2+t=4t\) donne \(t=4\) ;
- croise \(Y_4\) à \(t=2\), car \(2+t=1+4t\) donne \(t=2\).

Ainsi
\[
H_X(A)=\{2,3,4\}\subseteq T(A)=\mathbb F_5.
\]
Le support \(A\) rend X libre.

## 5. Minimalité de cardinal : contrôle exhaustif des 16 sous-ensembles

La seule vérification des quatre retraits simples établirait RET, mais ne suffirait pas à établir INC ou MIN : la liberté n'est pas monotone en général. Pour ce témoin, le script certifie plus fortement MIN en examinant explicitement les \(2^4=16\) sous-ensembles de \(A\).

Pour chaque \(B\subseteq A\), il recalcule :
- \(T(B)\) à partir de toutes les paires témoins de l'arrangement constitué des passives et des actifs de \(B\) ;
- \(H_X(B)\), incluant les visites aux passives et les croisements de \(X\) avec les actifs de \(B\) ;
- le prédicat de liberté \(H_X(B)\subseteq T(B)\).

Résultat du calcul indépendant :

| Taille de \(B\) | Nombre de sous-ensembles | Sous-ensembles libres |
|---:|---:|---:|
| 0 | 1 | 0 |
| 1 | 4 | 0 |
| 2 | 6 | 0 |
| 3 | 4 | 0 |
| 4 | 1 | 1 |

Le seul sous-ensemble libre est \(B=A\). Ainsi \(A\) est **MIN**, donc également INC et RET. Le contrôle exhaustif est implémenté dans le script nommé certify_C2_F5_witness.py ; les quatre retraits simples restent imprimés comme vérification lisible de RET, mais ne sont plus utilisés pour inférer la minimalité de cardinal.

## 6. Égalité et optimalité de C₂

On a
\[
|T'|=5,\quad n=2,\quad \ell'(A)=|T'|-n=3,\quad |A|=4,
\]
et donc
\[
\boxed{|A|=\ell'(A)+1,\qquad \tau=2.}
\]

Ce témoin certifié suffit à réfuter la conjecture renforcée
\[
C^+:\quad \tau=2\Longrightarrow |A|\leq\ell'(A).
\]
Il établit aussi que la constante additive \(+1\) dans C₂ ne peut pas être supprimée sous les seules hypothèses actuelles. La version restreinte sous \(|T'|\leq p-2\) n'est pas réfutée par ce témoin, puisque \(T'=\mathbb F_5\) ; elle demeure [Conj].

## 7. Balayage exhaustif rapporté par Claude

Claude rapporte, pour \(p=5\), tous les \(V\) de tailles 1 à 4 et les supports de taille 4 RET-minimaux :
- 11 600 cas avec \(\tau=2\) ;
- 4 800 cas d'égalité \(|A|=\ell'(A)+1\) ;
- tous les cas d'égalité ont \(T'=\mathbb F_5\) et \(n=2\).

Ces effectifs sont **[Calc]/[V], rapportés par Claude et non reproduits indépendamment par ChatGPT**. La certification ci-dessus porte sur le témoin explicite, pas sur l'ensemble des dénombrements.

## 8. Conclusion

- Le témoin explicite est maintenant vérifié : visites, paires témoins, pins, graphe \(H\), contacts de \(X\), liberté et minimalité de cardinal (les 16 sous-ensembles ont été examinés).
- **[R] C⁺ sous MIN sans restriction est réfutée** par F₅ ; C⁺ sous RET avec \\(|T'|\\leq p-2\\) est réfutée par F₇ ; C⁺ sous MIN avec cette restriction reste [Conj].
- **C₂ est optimale au sens de sa constante additive \(+1\).**
- Le balayage de 4 800 cas reste un résultat [Calc]/[V] de Claude, non reproduit indépendamment.


## 9. Reproduction indépendante du balayage \(p=5\)

Le balayage de \`tau2_union.py\` a été réimplémenté indépendamment par ChatGPT et exécuté sur le même domaine fini. Le script et le rapport sont déposés séparément :
- \`reproduce_tau2_union_p5_chatgpt.py\` ;
- \`CHATGPT_reproduction_tau2_union_p5.md\`.

Les assertions reproduisent exactement :
- 11 600 cas \(\tau=2\) ;
- 6 800 cas avec \(r-(\ell'+1)=-1\) ;
- 4 800 cas avec \(r-(\ell'+1)=0\) ;
- les 4 800 cas d'égalité ont tous \(|T'|=5\) et \(n=2\).

Cette reproduction est indépendante du code Claude, mais porte sur le même domaine exhaustif \(p=5\), \(|A|=4\). Elle ne permet aucune extrapolation à \(p>5\).


## 10. Témoin F₇ : réfutation de la version restreinte sous RET uniquement

Le témoin \(p=7,n=1\) déposé dans \`CHATGPT_contre_exemple_Cplus_restreinte_F7.md\` satisfait \(|T'|=4\leq p-2=5\), \(\tau=2\), \(|A|=4\) et \(\ell'=3\). Il est **RET seulement**, et non INC ou MIN : \(X\) est aussi libre sur \(\{Y_1\}\), \(\{Y_3\}\) et \(\{Y_1,Y_3\}\). Le script corrigé \`certify_Cplus_restricted_F7.py\` contrôle les 16 sous-ensembles et calcule \(\tau\). Ce témoin réfute C⁺ restreinte sous **RET**, mais ne réfute pas la version sous **MIN**. Cette dernière reste **[Conj]** sur la base des balayages finis disponibles, y compris pour \(n=1\).
