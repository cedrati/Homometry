# PR-16 — Théorème C₂ : cas tau ≤ 2

**Statut rapporté : [D]**, preuve résumée. La démonstration intégrale doit être importée et auditée.

## Notations
\[
T'=P_1\sqcup Q\sqcup U.
\]
- \(P_1\) : instants épinglés par une seule active.
- \(Q\) : instants épinglés par exactement deux actives.
- \(U\) : instants non épinglés.

Le graphe \(H\) a les actives pour sommets et les paires épinglant un instant de \(Q\) pour arêtes. \(\tau\) compte les composantes arbres non triviales de \(H\) entièrement incluses dans \(A_2\).

## Comptage exact
Minimalité et unicité des témoins donnent :
\[
|P_1|\geq |A_1|,\qquad |Q|=|E(H)|\geq |A_2|-\tau.
\]
Donc
\[
|T'|\geq r-\tau+|U|,
\qquad
\tag{★}r\leq\ell'+n+\tau-|U|.
\]

## Lemme U1
**[D]** \(U\) contient \(D_Y\) pour toute \(Y\in A_2\), donc pour les actives des composantes arbres comptées par \(\tau\). Les croisements entre paires non-arêtes au sein de ces composantes sont également dans \(U\).

## Lemme U2
**[D]** Si \(n<p\), les actives ayant le même ensemble \(D_Y\) sont concourantes en un point commun.

Idée rapportée : le groupe affine préservant \(V\) n'a pas de translation non triviale lorsque \(n<p\). Son morphisme multiplicatif s'injecte dans le groupe cyclique \(\mathbb F_p^*\). Les éléments non identité partagent alors un unique point fixe. Si \(D_Y=D_Z\), l'application affine \(Z\circ Y^{-1}\) préserve \(V\), d'où la concurrence.

## Théorème C₂
**[D]** Sous \(n<p\), si \(\tau\leq2\), alors
\[
\boxed{r\leq\ell'+1.}
\]
Pour \(\tau=2\), les deux composantes arbres fournissent au moins quatre sommets et deux arêtes. Si toutes les actives concernées avaient le même \(D_Y\), U2 les placerait sur un faisceau concourant, incompatible avec une arête dans ce cadre. On obtient deux ensembles \(D_Y\) distincts, chacun de cardinal \(n\), dont l'union a cardinal au moins \(n+1\). Par U1, \(|U|\geq n+1\), puis (★) conclut. Les cas \(\tau=0,1\) suivent du comptage correspondant.

## Extension rapportée pour n=1
Pour \(V=\{0\}\), chaque active visite à un instant \(d_Y\). Si \(k\) est le nombre de valeurs distinctes de \(d_Y\) parmi les sommets de \(B\), les cas \(k\geq\tau\) ou \(k=2\) donnent la borne. En particulier, pour \(n=1\), \(\tau\leq3\) implique \(r\leq\ell'+1\).

## À contrôler
Récupérer la preuve intégrale des cas \(\tau=0,1\), de l'extension \(n=1\), et vérifier précisément les hypothèses du raisonnement de groupe affine. Les applications annoncées ont \(n\leq7\), \(p\geq17\), donc satisfont \(n<p\).
