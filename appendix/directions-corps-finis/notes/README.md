# PR-16 — Géométrie des collisions ponctuelles et signatures de gaps

**État :** synthèse initiale à partir des résultats rapportés dans le contexte de recherche. Scripts et données brutes à récupérer.

## Modèle
- Passives : \(h_v:x=v\), pour \(v\in V\), avec \(n=|V|\).
- Actives : \(Y(t):x=a+wt\), \(w\ne0\).
- \(T(M)\) : instants où au moins deux droites de pentes différentes de l'arrangement se rencontrent.
- \(D_Y\) : instants où l'active \(Y\) visite \(V\), avec \(|D_Y|=n\).
- \(H_X(M)\) : visites de \(X\) à \(V\) et croisements de \(X\) avec les actives de \(M\).
- \(X\) est libre sur \(M\) si \(H_X(M)\subseteq T(M)\).
- \(r(X,M)=\min\{|M'|:M'\subseteq M,\ X\text{ libre sur }M'\}\).

Pour un support minimal \(A\), poser \(r=|A|\), \(T'=T(A)\), \(\ell'=|T'|-n\).

## Théorème C et C₂
Le théorème C général rapporté donne \(r\leq\ell'+\max(1,\tau)\), où \(\tau\) compte certaines composantes arbres du graphe des paires d'actives épinglant les instants de type Q, entièrement contenues dans \(A_2\).

Le complément C₂ établit le cas \(\tau\leq2\) :
\[
\boxed{r\leq\ell'+1.}
\]
Voir [preuve résumée](theorem-tau-le-2.md).

## Frontière ouverte
Le cas \(\tau\geq3\), notamment \(n\geq2\), reste ouvert. Une réduction proposée pour \(\tau=3\) conduit à une conjecture de couplage induit, détaillée dans [tau-3](tau-3-reduction.md).

## Calculs A*
Pour \(p\in\{17,19,23,29\}\) et supports de tailles 3 à 5, 1 249 692 suppressions de droites actives libres auraient été testées sans différence de coût ni de spectre. Résultats [Calc], pas preuves. Voir [mesures](cost-a-star.md).

## Audits
- Une assertion auxiliaire sur les croisements de paires partageant le même point omis est fausse ; contre-exemple dans la fiche tau=3.
- Lemme R et hypothèses H1/H2 ne sont pas démontrés.
- Les données brutes n'ont pas été rejouées lors de la création de l'archive.
