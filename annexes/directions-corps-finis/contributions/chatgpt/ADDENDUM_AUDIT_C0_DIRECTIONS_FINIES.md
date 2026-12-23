# PR-16 — Addendum d'audit : fermeture classique du problème D et portée pour C₀

- **Auteur :** ChatGPT, 17/12/2026.
- **Branche :** `chatgpt/audit-c0-classical-closure`.
- **Nature :** note additive d'audit ; ne modifie ni les contributions de Claude ni les statuts historiques.
- **Dossiers concernés :** PR #5 (`PR-16-registre`) et PR #6 (`PR-16-C0`).

## 1. Résultat principal

Le problème D de `contributions/claude/PR-16-C0/LEMME_CLASSES_ET_C0.md` n'est pas une conjecture indépendante : sa borne découle du lemme 15 de Fancsali–Sziklai–Takáts (2013), après traduction de la configuration en un ensemble de points du plan affine fini.

La conclusion exacte est :

\[
\boxed{|D^*(S)|\geq \tau-1.}
\]

Une première note d'audit avait annoncé à tort la borne \(|D^*(S)|\geq\tau\). Cette borne plus forte n'est pas justifiée en général : la direction verticale, correspondant à deux points de même première coordonnée (donc à deux actives parallèles), peut être déterminée et ne correspond pas à un instant fini de croisement. Elle doit être retranchée en plus des \(\tau\) directions privées.

## 2. Traduction géométrique

À chaque active \(L(t)=a_L+w_Lt\), associer le point

\[
P_L=(w_L,a_L)\in AG(2,p).
\]

Deux points \(P_Y,P_Z\) de premières coordonnées distinctes déterminent une direction non verticale correspondant, au signe près, à l'instant fini où \(Y\) et \(Z\) se croisent. Une paire privée \(\{Y_i,Z_i\}\) donne donc une direction ordinaire : elle est déterminée par cette seule paire. Les \(\tau\) directions privées sont distinctes par hypothèse.

La direction verticale est déterminée exactement lorsqu'il existe deux actives de même pente. Elle ne représente pas un instant fini de croisement et doit être distinguée de \(D^*(S)\).

## 3. Application du lemme 15

Référence : Szabolcs L. Fancsali, Péter Sziklai et Marcella Takáts, *The number of directions determined by less than q points*, Journal of Algebraic Combinatorics 37 (2013), 27–37, DOI 10.1007/s10801-012-0357-1. Prépublication : https://real.mtak.hu/16788/1/FSzTrev.pdf. Le lemme 15 figure p. 8 du préprint.

Le lemme 15 affirme : si un ensemble \(U\subset AG(2,p)\) détermine la direction verticale et si son ensemble \(D(U)\) de directions déterminées est strictement inclus dans la droite à l'infini, alors

\[
|D(U)|\geq \deg_X H(X,Y)+1,
\]

où \(H\) est défini par la division du polynôme \(X^p-X\) par le polynôme de Rédei de \(U\).

Supposons \(\tau\geq2\), et choisissons une des directions privées. Une collinéation affine l'envoie sur la direction verticale. Dans cette direction, la projection des \(2\tau\) points possède exactement une valeur double et toutes les autres valeurs simples. Le polynôme de Rédei spécialisé est donc

\[
R(X,y)=(X-c)^2G(X),
\qquad \deg G=2\tau-2,\quad G(c)\ne0,
\]

où les racines de \(G\) sont simples et appartiennent à \(\mathbb F_p\).

Soit \(r(X)\) le reste de la division de \(X^p-X\) par \(R(X,y)\). Comme \(r\equiv X^p-X\pmod{R(X,y)}\), le polynôme \(r\) s'annule en \(c\) et en toutes les racines de \(G\). Ainsi \((X-c)G(X)\mid r(X)\). De plus, \(\deg r<2\tau\). Comme \((X^p-X)'=-1\) en caractéristique \(p\), et que \(R\) a une racine double en \(c\), on a \(r'(c)=-1\). Il s'ensuit que

\[
r(X)=-\frac{(X-c)G(X)}{G(c)},
\qquad \deg r=2\tau-1.
\]

Dans les notations de Fancsali–Sziklai–Takáts, \(r(X)=-X-H(X,y)\). Pour \(\tau\geq2\), cela implique

\[
\deg_X H(X,Y)\geq \deg_X H(X,y)=2\tau-1.
\]

Il reste à vérifier la condition de cardinalité du lemme 15. La direction privée choisie est ordinaire : parmi les \(p\) droites parallèles de cette direction, une contient deux points et les autres au plus un. Donc

\[
2\tau=|S|\leq p+1.
\]

Comme \(p\) est impair et \(2\tau\) pair, soit \(2\tau=p+1\), soit \(2\tau\leq p-1<p\).

- Si \(2\tau\leq p-1\), alors \(|S|<p\). Si toutes les directions étaient déterminées, le cas serait déjà traité ci-dessous ; sinon, après avoir envoyé la direction privée sur la verticale, les hypothèses du lemme 15 sont satisfaites et \(|D(S)|\geq2\tau\).
- Si \(2\tau=p+1\), alors \(|S|=p+1>p\). Le principe des tiroirs rappelé dans l'article implique que toutes les \(p+1\) directions sont déterminées, donc \(|D(S)|=p+1=2\tau\).

Dans tous les cas, \(|D(S)|\geq2\tau\). En retirant les \(\tau\) directions privées et au plus une direction verticale, il reste au moins

\[
|D^*(S)|\geq 2\tau-\tau-1=\tau-1.
\]

Pour \(\tau=0,1\), la borne est immédiate. Cela établit le problème D dans toute sa portée annoncée.

## 4. Conséquence pour la chaîne RET de PR #6

La chaîne proposée dans PR #6 est :

\[
\text{Problème D}\Longrightarrow C_{0,U}\Longrightarrow C_0.
\]

Les étapes de sélection d'une arête par composante-arbre, de privauté des instants \(q_i\), d'inclusion \(D^*(S)\subseteq U\) via L6′, puis d'utilisation du décompte (★), donnent bien cette implication **si** les lemmes RET L1–L6′ et le décompte (★) sont valides sous les définitions retenues.

La conclusion à enregistrer n'est donc pas « conjecture D nouvelle », mais :

- **[Cl]** : lemme 15 de Fancsali–Sziklai–Takáts ;
- **[D, audit indépendant à compléter]** : application au problème D, avec la traduction et le cas vertical explicités ici ;
- **[D, preuve proposée ; audit RET séparé requis]** : réduction D ⇒ C₀_U ⇒ C₀ de PR #6 ;
- **C₀ (n=0)** : preuve candidate complète sous les lemmes L1–L6′ et (★), qui doivent rester explicitement cités comme dépendances.

La conjecture \(U_p\) de PR #6 n'est pas une nouvelle conjecture autonome : la borne de directions ordinaires qu'elle exprime est également couverte par cette application du résultat classique.

## 5. Proposition d'erratum au registre H-PR16-10 (PR #5)

L'entrée H-PR16-10 (« C₀ et C₀_U, n=0 ») du registre devrait être mise à jour comme suit, sans effacer son historique :

| Champ | Mise à jour proposée |
|---|---|
| Nature | Conséquence d'un résultat classique, appliquée à la structure RET |
| Justification | Problème D découle du lemme 15 de Fancsali–Sziklai–Takáts ; PR #6 établit D ⇒ C₀_U ⇒ C₀ |
| État | **Preuve candidate complète**, conditionnée par l'audit final indépendant des lemmes L1–L6′ et de (★) |
| Provenance | PR #6, présente note d'audit, Fancsali–Sziklai–Takáts (2013) |
| Historique | 17/12 : conjecture renforcée par calculs ; puis réduction à D ; puis D ramené à un résultat classique |

Cette note ne modifie pas directement le fichier du registre de Claude afin de préserver la séparation des branches et l'historique de revue. Elle propose un delta explicite à intégrer dans une prochaine version.

## 6. Frontière de recherche après cette fermeture candidate

La cible n'est plus le problème D ni le régime \(n=0\). Le programme PR-16 doit désormais concentrer son effort sur les régimes où \(n\geq1\) et \(\tau\geq3\), en particulier le Lemme R pour \(n\geq3\), sans réintroduire la monotonie de la liberté (réfutée) ni confondre RET, INC et MIN.

Aucune fusion ni requalification automatique des autres conjectures n'est impliquée par cette note.
