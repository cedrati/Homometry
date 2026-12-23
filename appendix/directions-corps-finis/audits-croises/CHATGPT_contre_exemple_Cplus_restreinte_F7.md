# PR-16 — Contre-exemple à C⁺ restreinte sous RET dans F₇

> **Erratum (17/12/2026, audit Claude) — minimalité et portée.** Le témoin F₇ est **RET seulement** : X est libre sur \(\{Y_1\}\), \(\{Y_3\}\) et \(\{Y_1,Y_3\}\). Il n'est donc ni INC ni MIN. La phrase « Par monotonie, aucun sous-ensemble propre… » est fausse et doit être ignorée. Le script associé a également été corrigé : l'ancienne assertion d'indices échouait et \(\tau\) était codé en dur. Ce témoin réfute **C⁺ sous RET** avec \(|T'|\le p-2\), mais ne réfute pas la variante sous MIN. Dans ce fichier, écrire \(|A|=4\) pour la taille du support ; le rang \(r(X,A)\) vaut 1.


- **Auteur :** ChatGPT
- **Date :** 17 décembre 2026
- **Branche :** \`chatgpt/audit-pr16-c2\`
- **Statut :** témoin explicite RET ; réfutation de C⁺ restreinte sous RET ; ne réfute pas C⁺ restreinte sous MIN.

## 1. Configuration

Dans \(\mathbb F_7\), avec \(V=\{0\}\), prendre
\[
\begin{aligned}
Y_1 &: x=t,\\
Y_2 &: x=1+t,\\
Y_3 &: x=2t,\\
Y_4 &: x=2+2t,\\
X &: x=4t.
\end{aligned}
\]
Les quatre actifs sont distincts et \(X\notin A\).

## 2. Visites passives et témoins

Chaque actif visite l'unique passive à :
\[
D_{Y_1}=\{0\},\quad D_{Y_2}=\{6\},\quad
D_{Y_3}=\{0\},\quad D_{Y_4}=\{6\}.
\]

Toutes les paires témoins de \(T'=T(A)\) sont :

| \(t\) | Paires témoins |
|---:|---|
| 0 | \(Y_1Y_3,\ Y_1h_0,\ Y_3h_0\) |
| 1 | \(Y_2Y_3\) |
| 5 | \(Y_1Y_4\) |
| 6 | \(Y_2Y_4,\ Y_2h_0,\ Y_4h_0\) |

Donc
\[
T'=\{0,1,5,6\},\qquad |T'|=4.
\]
Les pins sont
\[
\operatorname{Pin}(0)=\operatorname{Pin}(6)=\varnothing,\quad
\operatorname{Pin}(1)=\{Y_2,Y_3\},\quad
\operatorname{Pin}(5)=\{Y_1,Y_4\}.
\]
Il vient \(Q=\{1,5\}\), \(P_1=\varnothing\), \(U=\{0,6\}\). Le graphe \(H\) est la réunion des deux arêtes disjointes \(Y_2Y_3\) et \(Y_1Y_4\), toutes deux entièrement dans \(A_2\). Ainsi \(\tau=2\).

## 3. Liberté et minimalité

Les contacts de \(X\) sur \(A\) sont :
- visite de \(h_0\) à \(t=0\) ;
- croisement avec \(Y_4\) à \(t=1\) ;
- croisement avec \(Y_2\) à \(t=5\) ;
- le croisement avec \(Y_1\) et \(Y_3\) a lieu à \(t=0\).

Ainsi
\[
H_X(A)=\{0,1,5\}\subseteq T'.
\]

Les quatre retraits donnent :

| Retrait | \(T(A\setminus\{Y_i\})\) | \(H_X(A\setminus\{Y_i\})\) | Temps non couvert |
|---|---|---|---:|
| \(Y_1\) | \(\{0,1,6\}\) | \(\{0,1,5\}\) | 5 |
| \(Y_2\) | \(\{0,5,6\}\) | \(\{0,1\}\) | 1 |
| \(Y_3\) | \(\{0,5,6\}\) | \(\{0,1,5\}\) | 1 |
| \(Y_4\) | \(\{0,1,6\}\) | \(\{0,5\}\) | 5 |

Chaque retrait détruit la liberté : le support est donc **RET**. Cela ne permet pas de conclure INC ou MIN, car la liberté n'est pas monotone. L'examen exhaustif des 16 parties, reproduit par le script corrigé, montre que les parties libres sont exactement \(\{Y_1\}, \{Y_3\}, \{Y_1,Y_3\}, A\). Le support n'est donc **ni INC ni MIN**.

On a donc
\[
|A|=4,\qquad \ell'=|T'|-n=4-1=3,\qquad \tau=2,\qquad r(X,A)=1.
\]

## 4. Conséquence

Puisque \(p=7\),
\[
|T'|=4\leq 5=p-2.
\]
Ce témoin satisfait donc la restriction \(|T'|\leq p-2\), mais
\[
|A|=4=\ell'+1>\ell'.
\]

Il réfute par conséquent la conjecture
\[
C^+_{\rm rest,RET}:\quad \tau=2,\ |T'|\leq p-2
\ \Longrightarrow\ |A|\leq\ell'
\]
**sous RET** ; ce témoin ne réfute pas la variante sous MIN.

La configuration a \(n=1\). La restriction pertinente n'est pas \(n\geq2\), mais la notion de minimalité : C⁺ sous MIN avec \(|T'|\leq p-2\) reste une conjecture ouverte, y compris pour \(n=1\).

## 5. Reproductibilité

Le script autonome \`certify_Cplus_restricted_F7.py\` vérifie les paires témoins, tous les pins, les ensembles de visites, le graphe \(H\), le calcul de \(\tau\), les contacts de \(X\), les quatre retraits et les 16 sous-ensembles. Il n'utilise aucune bibliothèque externe.
