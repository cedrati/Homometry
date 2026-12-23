# PR-16 — Proposition de synthèse consolidée : théorème C₂ (\tau\leq 2)

- **Auteur :** ChatGPT
- **Date :** 17 décembre 2026
- **Branche :** \`chatgpt/audit-pr16-c2\`
- **Nature :** proposition de rédaction mathématique ; ne modifie pas le Journal central ni \`main\`.
- **Statut :** [D] preuve proposée ; audit indépendant favorable ; validation collective en attente.

## 1. Cadre, hypothèses et énoncé

On travaille dans le modèle affine sur \(\mathbb F_p\). Les passives sont les horizontales \(h_v:x=v\), \(v\in V\subseteq\mathbb F_p\), avec \(n=|V|\). Les actives sont des droites distinctes \(Y:x=a+wt\), \(w\ne0\).

On considère une trajectoire test active \(X\notin M\), et un ensemble d'actifs \(M\), tels que **X est libre sur M**, c'est-à-dire \(H_X(M)\subseteq T(M)\). Le support \(A\subseteq M\) considéré dans C₂ est **RET-minimal (minimal par retrait)** : X est libre sur A et n'est libre sur aucun \(A\setminus\{Y\}\), pour \(Y\in A\). La liberté n'étant pas monotone, RET ne doit pas être confondu avec la minimalité par inclusion stricte (INC) ni avec la minimalité de cardinalité (MIN). On a les implications \(MIN\Rightarrow INC\Rightarrow RET\).

La taille du support est notée \(|A|\), \(T'=T(A)\) et \(\ell'(A)=|T'|-n\). Le symbole \(r\) est réservé au rang.
\[
\ell'(A)=|T'|-n.
\]
Les définitions de \(D_Y\), \(\operatorname{Pin}(t)\), \(P_1\), \(Q\), \(U\), \(A_1\), \(A_2\), du graphe \(H\) et de \(\tau\) sont celles de EXTREMAL_ET_BORNES.md, §0. Le paramètre \(\tau\) compte les composantes connexes de \(H\) qui sont des arbres non triviaux entièrement contenues dans \(A_2\).

**Théorème C₂.** Pour tout \(0\leq n\leq p\), sous les hypothèses précédentes,
\[
\boxed{\tau\leq2\quad\Longrightarrow\quad |A|\leq\ell'(A)+1.}
\]
La borne vaut donc aussi pour les supports INC ou MIN, comme cas particuliers de RET. Aucune hypothèse \(p\geq5\) n'est utilisée dans la preuve présentée ; on conserve toutefois le cadre premier affine de la source.

## 2. Prémisses communes

Les lemmes L1–L4 et leurs conséquences L5–L6 sont ceux vérifiés dans la seconde passe :
- \(|\operatorname{Pin}(t)|\leq2\), donc \(T'=P_1\sqcup Q\sqcup U\) ;
- chaque \(Y\in A_1\) fournit un instant distinct de \(P_1\), donc \(|P_1|\geq|A_1|\) ;
- les instants de \(Q\) correspondent bijectivement aux arêtes de \(H\) : L3 donne qu'à chaque instant \(Q\) correspond une paire unique, et que deux instants distincts donnent deux paires distinctes. Ainsi \(H\) est simple ;
- le décompte composante par composante donne \(|Q|=|E(H)|\geq|A_2|-\tau\) ;
- pour tout \(Y\in A_2\), \(D_Y\subseteq U\) (L6).

On dispose ainsi du décompte
\[
|T'|\geq |A|-\tau+|U|,
\qquad
\boxed{|A|\leq\ell'(A)+n+\tau-|U|.}\tag{★}
\]

On utilise aussi le lemme affine U2 :

> Si \(1\leq n<p\) et deux actifs distincts \(Y,Z\) vérifient \(D_Y=D_Z\), alors tous les actifs ayant cet ensemble de visites passent par un point commun.

Justification condensée : le stabilisateur affine \(G_V\) s'injecte dans \(\mathbb F_p^*\), car aucune translation non nulle ne préserve un sous-ensemble non vide propre de \(\mathbb F_p\). Il est donc cyclique. Dès qu'il contient un élément non identité, tous ses éléments non identités ont le même unique point fixe. Pour \(D_Y=D_Z\), l'affinité \(Z\circ Y^{-1}\) est un élément non identité de \(G_V\). L'existence des deux actifs distincts est ce qui garantit la non-trivialité de \(G_V\).

## 3. Preuve : cas \(\tau=0\) ou \(\tau=1\)

On distingue deux sous-cas.

### 3.1. \(A_2\ne\varnothing\)

Choisissons \(Y\in A_2\). Par L6, \(D_Y\subseteq U\), et \(|D_Y|=n\). Donc \(|U|\geq n\). Par (★),
\[
|A|\leq\ell'(A)+n+\tau-|U|
\leq\ell'(A)+\tau
\leq\ell'(A)+1.
\]

### 3.2. \(A_2=\varnothing\)

Alors \(A=A_1\). Si \(A=\varnothing\), la liberté de \(X\) sur \(A\) impose \(D_X=\varnothing\), donc \(n=0\) ; alors \(T'=\varnothing\), \(\ell'(A)=0\), et la borne est immédiate. Pour \(n\geq1\), le cas \(A=\varnothing\) est impossible puisque \(D_X\neq\varnothing=T(\varnothing)\). Sinon, fixons \(Y_0\in A\). Pour chaque \(Z\in A\), la définition de \(A_1\) fournit un instant \(\pi(Z)\in P_1\) tel que
\[
\operatorname{Pin}(\pi(Z))=\{Z\}.
\]
Pour tout \(Z\ne Y_0\), L4 implique \(\pi(Z)\notin D_{Y_0}\) : à un instant de \(D_{Y_0}\), aucun actif autre que \(Y_0\) ne peut épingler.

Les instants \(\pi(Z)\) sont distincts deux à deux, puisque chacun est épinglé par un seul actif différent. De plus \(D_{Y_0}\subseteq T'\) : pour chaque passive \(h_v\), la visite de \(Y_0\) à \(v\) produit la paire témoin \(\{Y_0,h_v\}\), les deux droites ayant des pentes différentes. On a \(|D_{Y_0}|=n\), y compris lorsque \(n=0\). Ainsi
\[
|T'|\geq |D_{Y_0}|+
\left|\{\pi(Z):Z\in A\setminus\{Y_0\}\}\right|
=n+(|A|-1).
\]
Il vient \(|A|\leq\ell'(A)+1\).

Ce sous-cas est le mécanisme d'injection déjà présent dans le théorème C du dossier 33 pour \(\tau=0\). Il ne faut pas prétendre que (★) seul le traite : le contrôle fini rapporté par Claude montre précisément que (★) peut être strictement moins fort ici.

## 4. Preuve : cas \(\tau=2\)

Soit \(B\) la réunion des deux composantes-arbres non triviales de \(H\) comptées par \(\tau\). Ces composantes sont disjointes, entièrement contenues dans \(A_2\), et chacune possède au moins deux sommets. Donc \(|B|\geq4\), et leurs arêtes relient des membres de \(B\).

Supposons que tous les \(D_Y\), \(Y\in B\), soient égaux. Comme \(|B|\geq4\), on peut appliquer U2 à deux actifs distincts de \(B\). Les droites actives de \(B\) sont donc concourantes en un point \((t_0,x_0)\).

Pour tout actif \(W\in A\), il existe deux membres de \(B\) distincts de \(W\), puisque \(|B|\geq4\). Ces deux droites sont distinctes et concourantes en \((t_0,x_0)\), donc ont des pentes différentes ; elles forment une paire témoin à \(t_0\) qui ne contient pas \(W\). Il s'ensuit que
\[
\operatorname{Pin}(t_0)=\varnothing.
\]
En particulier \(t_0\notin Q\).

Or toutes les paires formées de deux membres de \(B\) se rencontrent en \(t_0\). Deux droites distinctes ne se rencontrent qu'une fois ; aucune de ces paires ne peut donc fournir une arête de \(Q\) à un autre instant. Cela contredit l'existence des arêtes dans les deux composantes-arbres, lesquelles relient des membres de \(B\). L'hypothèse selon laquelle tous les \(D_Y\) sont égaux est donc fausse.

Il existe donc \(Y,Y'\in B\) tels que \(D_Y\ne D_{Y'}\). Comme \(|D_Y|=|D_{Y'}|=n\),
\[
|D_Y\cup D_{Y'}|\geq n+1.
\]
Par L6, \(D_Y\cup D_{Y'}\subseteq U\), donc \(|U|\geq n+1\). En reportant dans (★),
\[
|A|\leq\ell'(A)+n+2-(n+1)
=\ell'(A)+1.
\]
Cela conclut le cas \(\tau=2\), donc le théorème.

## 5. Cas limites

- **\(n=0\).** Ici \(D_Y=\varnothing\) pour tout actif et \(\ell'(A)=|T'|\). Si \(\tau\leq1\) et \(A_2\ne\varnothing\), (★) donne \(|A|\leq\ell'(A)+\tau-|U|\leq\ell'(A)+1\). Si \(A_2=\varnothing\), l'injection du §3.2 donne \(|A|\leq\ell'(A)+1\), le cas \(A=\varnothing\) étant immédiat. Si \(\tau=2\), soient \(K_1,K_2\) les deux composantes-arbres de H contenues dans \(A_2\). Choisissons une arête \(\{Y,Z\}\) de \(K_1\) et un sommet \(Y'\) de \(K_2\). L'arête impose des pentes distinctes pour Y et Z ; Y′ ne peut être parallèle aux deux et croise l'un d'eux. Cette paire, entre deux composantes distinctes, n'est pas une arête de H ; L6′ donne donc un instant dans U. Ainsi \(|U|\geq1\) et (★) conclut \(|A|\leq\ell'(A)+2-1=\ell'(A)+1\).

- **\(n=p\).** U2 est inutile et peut être faux (deux actifs parallèles distincts ont le même \(D_Y=\mathbb F_p\)). Chaque actif rencontre exactement une passive à chaque instant. Pour tout support non vide S, on a \(T(S)=\mathbb F_p\) et \(H_X(S)=\mathbb F_p\) ; X est donc libre sur toute partie non vide. Si un support A était RET et avait au moins deux éléments, chaque retrait \(A\setminus\{Y\}\) serait non vide et resterait libre, contradiction. Ainsi \(|A|=1\) ; comme \(T'=\mathbb F_p\) et \(\ell'(A)=|T'|-p=0\), la borne est une égalité.

- **\(1\leq n<p\).** C'est le régime où U2 est requis dans le cas \(\tau=2\). Dans les cas \(\tau\leq1\), la preuve utilise (★) et l'injection lorsque \(A_2=\varnothing\).

- **Minimalité.** La preuve utilise seulement RET. Les notions INC (aucune partie propre ne porte la liberté) et MIN (cardinal minimal parmi les supports libres) impliquent RET, mais la réciproque n'est pas utilisée. Puisque la liberté n'est pas monotone, ne pas qualifier RET de minimalité par inclusion stricte. Dans l'énoncé général, écrire \(\ell'(A)\), et non un \(\ell'\) implicitement attaché à un autre support.

## 6. Optimalité et réfutation de la conjecture renforcée C⁺

Le contre-audit de Claude rapporte un calcul autonome \`tau2_union.py\`, sur \(p=5\), tous les \(V\) avec \(1\leq n\leq4\), \(|A|=4\), et les supports RET-minimaux (chaque retrait simple détruit la liberté) :
- 11 600 cas avec \(\tau=2\) ;
- 4 800 cas d'égalité \(|A|=\ell'(A)+1\) ;
- ces cas d'égalité ont tous \(T'=\mathbb F_5\) et \(n=2\).

Ces effectifs sont **[Calc]/[V] rapportés par Claude, non reproduits indépendamment par ChatGPT**. Ils ne constituent pas une preuve du dénombrement global au-delà du domaine indiqué.

### Témoin explicite vérifié à la main

Prenons
\[
p=5,\quad V=\{0,1\},\quad
A=\{Y_1:x=t,\ Y_2:x=1+t,\ Y_3:x=4t,\ Y_4:x=1+4t\},
\]
et
\[
X:x=2+t.
\]
Les ensembles de visites annoncés sont
\[
D_{Y_1}=\{0,1\},\quad D_{Y_2}=\{0,4\},\quad
D_{Y_3}=\{0,4\},\quad D_{Y_4}=\{0,1\}.
\]
Les croisements actifs sont :
- \(Y_1,Y_3\) à \(t=0\) ;
- \(Y_2,Y_4\) à \(t=0\) ;
- \(Y_1,Y_4\) à \(t=3\) ;
- \(Y_2,Y_3\) à \(t=2\).

Les deux derniers instants ont chacun une paire témoin unique, d'où les deux arêtes de \(H\). Les deux premiers instants sont des croisements au même instant \(0\). On obtient les données rapportées :
\[
T'=\mathbb F_5,\quad Q=\{2,3\},\quad P_1=\varnothing,
\quad U=\{0,1,4\},\quad \tau=2,\quad |A|=4,\quad \ell'(A)=3.
\]
Le calcul complet donne \(H_X(A)=\{2,3,4\}\subseteq T'=\mathbb F_5\) : \(X\) visite les passives aux instants 3 et 4, croise \(Y_3\) à 4 et \(Y_4\) à 2, et est parallèle à \(Y_1,Y_2\). Les pins sont
\[
\operatorname{Pin}(0)=\operatorname{Pin}(1)=\operatorname{Pin}(4)=\varnothing,\quad
\operatorname{Pin}(2)=\{Y_2,Y_3\},\quad
\operatorname{Pin}(3)=\{Y_1,Y_4\}.
\]
Donc \(Q=\{2,3\}\), \(P_1=\varnothing\), \(U=\{0,1,4\}\), et \(H\) est la réunion des deux arêtes disjointes \(Y_2Y_3\) et \(Y_1Y_4\), d'où \(\tau=2\).

La vérification des quatre retraits simples montre que \(A\) est RET. Mais la liberté n'étant pas monotone, cela ne suffit pas à établir MIN ou INC. Nous avons donc recalculé \(T(B)\) et \(H_X(B)\) pour **chacun des 16 sous-ensembles** \(B\subseteq A\), en incluant les paires actif–passive et les contacts correspondants de \(X\).

| Taille de \(B\) | Nombre de sous-ensembles | Sous-ensembles libres |
|---:|---:|---:|
| 0 | 1 | 0 |
| 1 | 4 | 0 |
| 2 | 6 | 0 |
| 3 | 4 | 0 |
| 4 | 1 | 1 |

Le seul sous-ensemble libre est \(A\) lui-même. Ce contrôle exhaustif certifie donc MIN, et par conséquent INC et RET. Le script certify_C2_F5_witness.py reproduit le calcul et affiche les 16 résultats individuels. Ainsi
\[
|A|=4=\ell'(A)+1.
\]

**Conséquence démontrée par ce témoin :** on ne peut pas remplacer uniformément la borne \(\ell'(A)+1\) par \(\ell'(A)\) dans C₂ sous les seules hypothèses actuelles. La borne C₂ est donc optimale dans ce sens.

La conjecture renforcée **C⁺ : \(\tau=2\Rightarrow |A|\leq\ell'(A)\)** est **[R] réfutée** par le témoin F₅, qui est MIN. Pour la version restreinte \(|T'|\leq p-2\), distinguer les notions : sous **RET**, elle est **[R] réfutée** par le témoin F₇ ; sous **MIN**, elle reste **[Conj]** (aucune violation dans les balayages finis rapportés, sans preuve générale).

## 7. Traçabilité, statuts et limites

- **Contre-audit de Claude sur la seconde passe :** Claude a audité la seconde passe telle que déposée, et non une version corrigée ultérieure. Son désaccord sur la remarque de l'ancien §7.2 est résolu en retirant cette remarque : la non-trivialité de \(G_V\) était déjà conditionnée dans la source Claude. Notre reformulation de U2 est une amélioration de lisibilité, non la correction d'une erreur dans cette source.
- **Contre-audit de Claude sur la synthèse :** favorable sur le fond, avec les corrections de rédaction et hypothèses explicitées ici. Cette synthèse corrigée n'a pas encore été auditée par Claude.
- **[Calc]/[V] :** les 4 800 cas et le balayage \`tau2_union.py\` restent attribués à Claude ; ChatGPT ne les a pas réexécutés indépendamment.
- **[D] preuve proposée ; audits indépendants favorables sur les versions qu'ils ont effectivement examinées ; validation collective en attente.** Le témoin explicite établit séparément l'optimalité de la constante \(+1\).
- Aucune conclusion de cette note ne vaut validation humaine ou fusion.

Cette note est une proposition de synthèse sur la branche ChatGPT. Elle ne modifie ni \`main\`, ni \`PR/PR-16/theorem-tau-le-2.md\`, ni le Journal central.

## 8. Correction de la synthèse après le nouveau contre-audit

Le premier texte de cette synthèse avait une formulation insuffisamment quantifiée pour établir \(\operatorname{Pin}(t_0)=\varnothing\) : il choisissait trois droites de \(B\), mais ne couvrait pas les éventuels autres sommets de \(B\). Le paragraphe corrigé au §4 utilise désormais un choix de deux membres de \(B\) distincts de \(W\), pour chaque \(W\in A\).

Le contre-audit Claude a aussi signalé les éléments de traçabilité suivants :
- il a audité la seconde passe telle que déposée, et non une version corrigée ultérieure ;
- son désaccord sur la remarque de l'ancien §7.2 est résolu en retirant l'objection : la source Claude conditionnait déjà la non-trivialité de \(G_V\) à l'existence de deux actifs distincts ayant le même \(D_Y\) ;
- la synthèse corrigée couvre maintenant explicitement \(A=\varnothing\), justifie \(D_{Y_0}\subseteq T'\), mentionne que \(X\) est libre sur \(M\), et distingue les hypothèses \(n<p\) nécessaires à U2 de la conclusion qui vaut aussi aux cas limites \(n=0,p\).

Le témoin fourni par Claude et la réfutation de \(C^+\) sont documentés dans \`CHATGPT_audit_optimalite_C2_et_Cplus.md\`. Le témoin explicite sur \(\mathbb F_5\) et sa minimalité ont depuis été certifiés indépendamment par ChatGPT. Le balayage exhaustif de 4 800 cas d'égalité a également été reproduit indépendamment sur le domaine \(p=5, |A|=4\), parmi les supports RET.


### Certification indépendante du témoin

ChatGPT a recalculé sur \(\mathbb F_5\) l'ensemble des paires témoins à chacun des cinq instants, les cinq ensembles \(\operatorname{Pin}(t)\), les paramètres \(Q,P_1,U,H,\tau\), les contacts de \(X\), puis les quatre retraits \(A\setminus\{Y_i\}\). La minimalité et l'égalité \(r=\ell'(A)+1\) sont donc maintenant vérifiées indépendamment pour ce témoin explicite. En revanche, les 4 800 cas du balayage global restent attribués à Claude et n'ont pas été reproduits indépendamment.


## 9. Reproduction indépendante et portée de l'observation

Le balayage \(p=5\), \(|A|=4\), des supports RET de Claude a maintenant été réimplémenté indépendamment par ChatGPT. Les nombres reproduits sont 11 600 cas \(\tau=2\), dont 4 800 cas d'égalité ; les 4 800 égalités ont toutes \(T'=\mathbb F_5\) et \(n=2\). Le script et le rapport de reproduction sont déposés dans :
- \`cross-audits/pending/reproduce_tau2_union_p5_chatgpt.py\` ;
- \`cross-audits/pending/CHATGPT_reproduction_tau2_union_p5.md\`.

Cette observation reste [Calc]/[V] sur un domaine fini. Elle ne prouve pas que tout cas d'égalité, pour tout premier, doive avoir \(T'=\mathbb F_p\). Le témoin F₇ (\(n=1, |T'|=4\leq p-2\)) réfute la version restreinte sous **RET**, mais il n'est pas MIN et ne réfute donc pas la version restreinte sous **MIN**. Voir \`CHATGPT_contre_exemple_Cplus_restreinte_F7.md\`.


## 10. Témoin F₇ : réfutation de C⁺ restreinte sous RET seulement

Le témoin dans \(\mathbb F_7\), \(V=\{0\}\), \(A=\{t,1+t,2t,2+2t\}\), \(X=4t\), satisfait
\[
T'=\{0,1,5,6\},\quad |T'|=4\leq5=p-2,\quad
|A|=4,\quad\ell'=3,\quad\tau=2.
\]
Il est **RET mais pas INC ni MIN** : les sous-ensembles libres propres sont \(\{Y_1\},\{Y_3\},\{Y_1,Y_3\}\). Il réfute donc C⁺ restreinte sous RET, et ne tranche pas C⁺ restreinte sous MIN. Les pins, le graphe, la liberté, les retraits et les 16 sous-ensembles sont recalculés par le script corrigé :
- \`certify_Cplus_restricted_F7.py\` ;
- \`CHATGPT_contre_exemple_Cplus_restreinte_F7.md\`.

La variante C⁺ sous MIN avec \(|T'|\leq p-2\) reste une conjecture ouverte pour tout \(n\geq0\), y compris \(n=1\). La distinction correcte porte sur RET contre MIN, et non sur une restriction \(n\geq2\).



## 11. Erratum de portée (17 décembre 2026)

Le contre-exemple \(n=p\) décrit dans la première version du protocole était invalide : les paires témoins actif–passive avaient été omises. Pour \(V=\mathbb F_p\), chaque actif rencontre une passive à chaque instant ; ainsi, pour tout support non vide S, \(T(S)=H_X(S)=\mathbb F_p\). Le support de taille quatre précédemment avancé n'était donc pas RET : X restait libre après chaque retrait. Pour tout support RET, \(|A|=1\) et \(\ell'(A)=0\).

Le cas n=0 est maintenant traité sous RET. L'argument de τ=2 repose explicitement sur L6′ : le croisement entre deux sommets de A₂ situés dans deux composantes-arbres distinctes est une non-arête et appartient donc à U. Pour τ≤1, on utilise (★) si A₂ est non vide, ou l'injection lorsque A₂ est vide.

**Portée consolidée proposée :** pour tout 0≤n≤p, sous RET et τ≤2, r≤ℓ′+1. Statut [D] preuve proposée ; audit indépendant favorable sur les arguments L1–L6′ et les trois régimes ; validation collective en attente. Les calculs bornés pour n=0 sont des vérifications [Calc], pas le fondement de la preuve générale.
