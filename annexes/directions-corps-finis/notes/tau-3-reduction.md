# PR-16 — Réduction proposée pour tau = 3

**Statuts :** réduction présentée comme [D] dans les notes ; conjecture centrale [Conj] ; vérifications numériques [Calc]. Réserves d'audit conservées.

## Objectif
Pour \(\tau=3\), il suffirait d'établir \(|U|\geq n+2\). Posons \(B\) l'union des composantes arbres de \(H\) entièrement contenues dans \(A_2\), et
\[
W=\bigcup_{Y\in B}D_Y.
\]
U1 et U2 impliquent dans le cadre indiqué \(|W|\geq n+1\).

## Réduction conditionnelle
L'échec de la borne serait ramené à une configuration exceptionnelle où :
1. \(|W|=n+1\) ;
2. les paires non-arêtes de \(B\) sont parallèles ou se croisent à un instant de \(W\) ;
3. choisir une arête par composante fournit six droites formant un couplage induit de taille 3 dans le graphe des croisements hors de \(W\), à des instants distincts.

La preuve intégrale de cette réduction doit être importée avant certification définitive.

## Lemme R — conjecture centrale
**[Conj]** Dans le graphe associé à \(L_W=\{Y:D_Y\subseteq W\}\), il n'existe pas de couplage induit de taille 3 dont les trois arêtes correspondent à des temps distincts. Une preuve, combinée à la réduction, donnerait le cas \(\tau=3\).

## Audit : assertion auxiliaire réfutée
L'affirmation que deux droites de \(L_W\) partageant le même point omis se croisent nécessairement sur une passive est fausse.

Contre-exemple dans \(\mathbb F_5\) :
\[
V=\{0,1\},\quad Y(t)=t,\quad Z(t)=1-t.
\]
On a \(D_Y=D_Z=\{0,1\}\), mais elles se rencontrent à \(t=3\), avec \(x=3\notin V\). Cela réfute l'assertion auxiliaire précise, pas à lui seul la réduction.

## Géométrie affine
Pour \(Y,Z\in L_W\), \(\sigma=Y^{-1}\circ Z\) est une application affine du temps qui envoie \(W\setminus\{w_Z\}\) sur \(W\setminus\{w_Y\}\). Son point fixe correspond au temps de croisement ; une paire est dite bonne si \(\sigma\) est une translation (droites parallèles) ou si son point fixe appartient à \(W\). Une arête correspond à un point fixe extérieur à \(W\).

### Lemme Q rapporté
Si \(\sigma(t)=f+\lambda(t-f)\), \(\lambda\ne1\), est d'ordre \(d\) et envoie \(W\setminus\{w'\}\) sur \(W\setminus\{w\}\), alors \(W\) est un chemin \(\{w,\sigma w,\ldots,\sigma^k w=w'\}\) plus une union d'orbites complètes ; \(k+1\leq d\). Si \(f\notin W\), alors \(|W|\equiv k+1\pmod d\).

### Lemme T rapporté
Deux droites parallèles distinctes de \(L_W\) imposent que \(W\) soit une progression arithmétique, avec les deux points omis comme extrémités. Preuves à importer.

## Hypothèses testées
- H0 : « W a au plus deux centres de quasi-symétrie externes » — **[R] réfutée** ; contre-exemples rapportés : \(p=7,W=\{0,1,2\}\) et \(p=13,W=\{0,1,3,4\}\).
- H1 : lemme R vrai dans les domaines testés — **[Calc]**, aucun obstacle détecté pour \(p\leq31\), \(2\leq n\leq6\), \(W=V\cup\{w\}\), environ 1,4 million de paires.
- H1' : pour \(n\geq3\) impair, couplage induit maximal au plus 1 — **[Calc]** dans les domaines listés.
- H2 : pour \(n\geq3\), un couplage induit de taille 2 n'utilise que des réflexions \(\lambda=-1\) et force \(W\) à être une progression arithmétique — **[Calc]**, pas démontré.
- Pour \(n=2\), des rapports \(\lambda\) et \(\lambda^{-1}\) peuvent apparaître ; le cas ne se réduit pas aux seules réflexions.

## Cas n=2
Une preuve par degré maximal 3 a été esquissée pour \(p\geq5\). L'audit a signalé qu'il faut inclure explicitement la paire inverse \((b,a)\), absente d'une première version. L'argument reste à rédiger intégralement.

## Prochaine cible
Prouver ou réfuter le lemme R. Trois arêtes exceptionnelles donneraient trois centres extérieurs distincts ; les produits de réflexions sont des translations. Il faut en tirer une contradiction rigoureuse sans supposer H0, déjà réfutée.
