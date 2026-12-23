# Module 39 — Tenseurs cubiques arithmétiques, semifields et fibres d'isotopie

**PR-17 — Version 1.0, 17 décembre 2026.** Axe de recherche prioritaire, issu de la campagne du 17/12/2026.  
**Statut global :** convergence bibliographique forte ; théorèmes cités établis dans leurs cadres ; calcul de support reproduit sur un cas fini ; généralisations proposées encore exploratoires.

## 0. Résumé exécutif

Étudier les tenseurs de multiplication tridimensionnels sur les corps finis, notamment ceux associés aux présemifields/semifields, en articulant :
1. déterminants des matrices de multiplication et composantes géométriques ;
2. rangs aux sommets déterminantiels ;
3. espaces de matrices de multiplication, codes MRD et idéaliseurs ;
4. supports cycliques colorés des polynômes bilinéarisés ;
5. isotopie, orbites de Knuth et groupes d'autotopismes ;
6. fibres de reconstruction et collisions entre signatures ;
7. dépendance à la caractéristique première et aux extensions finies.

**Question directrice :** quelle combinaison minimale d'invariants arithmétiques, matriciels, combinatoires et de symétrie sépare les classes d'isotopie d'une famille de tenseurs cubiques ?

Le programme ne postule pas qu'un invariant unique soit complet. Il vise à caractériser les collisions et à comprendre quelles informations supplémentaires les résolvent.

## 1. Convergence bibliographique

Quatre travaux de 2026 se recoupent directement :
- Nagy–Zhou construisent des familles de présemifields en dimensions premières, réfutent une conjecture de Kaplansky et donnent des invariants déterminantiels et une classification de l'isotopie dans leur famille [BIB-AU].
- Lia–Sheekey étudient les tenseurs tridimensionnels non singuliers via un modèle cyclique projectif, leurs contractions et des invariants géométriques [BIB-AV].
- Santonastaso–Zhou classifient les semifields cycliques et leurs groupes d'autotopismes, avec une traduction vers l'équivalence de codes MRD [BIB-AW].
- Dumas–Lia–Sheekey étudient le rang tensoriel et la complexité additive des multiplications de semifields [BIB-AX].

Cette convergence est une convergence de méthodes et d'objets, pas un théorème commun universel.

## 2. Modèle de référence : famille de Nagy–Zhou

Soient
\[
q=p^e\equiv1\pmod3,\quad n\ge5,\quad \gcd(n,6)=1,
\]
\[
K=\mathbb F_q,\quad F=\mathbb F_{q^n}.
\]
Choisir \(w\in K\) tel que
\[
w^2-w+1=0,
\]
donc \(w^3=-1\), et \(s\in(\mathbb Z/n\mathbb Z)^\times\). Poser \(\sigma(x)=x^{q^s}\) et
\[
\begin{aligned}
x*_{w,s}y={}&x^\sigma y^{\sigma^2}
+x^\sigma y^{\sigma^{-1}}
+x^{\sigma^{-2}}y^{\sigma^{-1}}\\
&+w\bigl(x^{\sigma^2}y^\sigma
+x^{\sigma^{-1}}y^\sigma
+x^{\sigma^{-1}}y^{\sigma^{-2}}\bigr).
\end{aligned}
\tag{39.1}
\]
Le résultat est un **présemifield** ; par le truc de Kaplansky, il est isotope à un semifield avec unité. Ne pas confondre les deux notions.

Dans les coordonnées scindées indépendantes \(X_i,Y_i\), indices modulo \(n\), les formes de sortie sont
\[
\begin{aligned}
f_i={}&X_{i+1}Y_{i+2}+X_{i+1}Y_{i-1}+X_{i-2}Y_{i-1}\\
&+w(X_{i+2}Y_{i+1}+X_{i-1}Y_{i+1}+X_{i-1}Y_{i-2}).
\end{aligned}
\tag{39.2}
\]
La matrice de multiplication gauche \(L_w(X)\) a pour seuls coefficients potentiellement non nuls dans la ligne \(i\) :
\[
(L_w)_{i,i+2}=X_{i+1},\quad
(L_w)_{i,i+1}=w(X_{i+2}+X_{i-1}),
\]
\[
(L_w)_{i,i-1}=X_{i+1}+X_{i-2},\quad
(L_w)_{i,i-2}=wX_{i-1}.
\tag{39.3}
\]

### 2.1 Déterminant

Le théorème 3.1 de [BIB-AU] donne
\[
\det L_w(X)=\lambda_n(w)\prod_{i=0}^{n-1}X_i,
\quad
\lambda_n(w)=(1+w^n)^2(1-w^{2n})\ne0.
\tag{39.4}
\]
Plus explicitement,
\[
\lambda_n(w)=
\begin{cases}
3(1+w),&n\equiv1\pmod6,\\
3(2-w),&n\equiv5\pmod6.
\end{cases}
\tag{39.5}
\]
En coordonnées ordinaires, le déterminant gauche est \(\lambda_n(w)N_{F/K}\). Les déterminants droit et de trace ont la même structure scindée à un facteur non nul près.

### 2.2 Profil déterminantiel renforcé

Nagy–Zhou définissent le profil relatif par
\[
\mathcal I_{\mu,K}(\mathcal P)
=([E_{\mu,K}:K],d_{\mu,K},\rho_{\mu,K}),
\quad \mu\in\{L,R,\mathrm{tr}\}.
\tag{39.6}
\]
Pour leur nouvelle famille, le théorème 5.2 établit
\[
\boxed{\mathcal I_\mu(\mathcal P_{w,s})=(n,1,4)
\quad(\mu=L,R,\mathrm{tr}).}
\tag{39.7}
\]
Le rang 4 est le rang des matrices évaluées aux sommets déterminantiels dans les coordonnées scindées, transportés vers les coordonnées ordinaires par la matrice de Moore. Ce sommet formel n'est pas un élément non nul du corps \(F\) : les coordonnées scindées \(X_i\) sont des indéterminées indépendantes ; pour un élément réel \(x\ne0\), toutes les coordonnées de Moore sont non nulles.

Au sommet \(e_0\), le bloc non nul sur les lignes/colonnes \((-2,-1,1,2)\), dans cet ordre, est
\[
B_w=
\begin{pmatrix}
0&w&0&0\\
1&0&1&0\\
0&w&0&w\\
0&0&1&0
\end{pmatrix},
\quad \det B_w=w^2\ne0.
\tag{39.8}
\]

### 2.3 Cas témoin \(p=q=7,\ n=7\)

Prendre \(w=3\in\mathbb F_7\), puisque \(3^2-3+1=0\pmod7\). Comme \(7\equiv1\pmod6\),
\[
\lambda_7(3)=3(1+3)=12=5\pmod7.
\]
Le profil déterminantiel est
\[
\boxed{\mathcal I_\mu=(7,1,4).}
\]
Le bloc (39.8) a déterminant \(w^2=2\pmod7\). Ces valeurs sont cohérentes avec les formules de l'article ; la reproduction informatique indépendante de la matrice \(7\times7\) complète reste à effectuer.

## 3. Isotopie et classes dans la famille

Le théorème 5.4 de [BIB-AU] classe les isotopismes entre les membres \(\mathcal P_{w,s}\). Pour un isotopisme \(K\)-linéaire, les seules possibilités sont :
- \(t=s\) et \(v=w\) ;
- \(t=-s\) et \(v=w^{-1}\).

Pour les isotopismes généraux, on ajoute le Frobenius commun sur \(K\), qui transforme \(w\) en \(w^{p^h}\).

Le corollaire 5.5 donne, pour \(q=p^e\) fixé et \(n\) fixé :
\[
\#\{\text{classes }K\text{-linéaires}\}=\varphi(n),
\]
et
\[
\#\{\text{classes d'isotopie}\}=
\begin{cases}
\varphi(n),&p\equiv1\pmod3,\\
\varphi(n)/2,&p\equiv2\pmod3.
\end{cases}
\tag{39.9}
\]
Dans le second cas, \(e\) est pair.

Pour \(p=q=7,n=7\), il y a donc six classes d'isotopie, représentées en fixant \(w=3\) et en faisant varier \(s=1,2,3,4,5,6\).

## 4. Orbites de Knuth

Le tenseur de trace scindé est invariant par les permutations cycliques des trois variables :
\[
T_w(X,Y,Z)=T_w(Y,Z,X)=T_w(Z,X,Y).
\tag{39.10}
\]
Une transposition donne la multiplication opposée. Le corollaire 3.4 de [BIB-AU] établit que toute l'orbite de Knuth de \(\mathcal P_{w,s}\) est représentée par deux classes :
\[
\boxed{
\mathcal K(\mathcal P_{w,s})
=\{[\mathcal P_{w,s}],[\mathcal P_{w^{-1},s}]\}
=\{[\mathcal P_{w,s}],[\mathcal P_{w,-s}]\}.
}
\tag{39.11}
\]
Pour \(p=7\), le Frobenius de base fixe \(w=3\). Les six classes se regroupent donc en trois orbites de Knuth :
\[
\{1,6\},\quad\{2,5\},\quad\{3,4\}.
\tag{39.12}
\]
Garder distincts stabilisateur tensoriel littéral, stabilisateur de classe et orbite de Knuth.

## 5. Supports cycliques colorés : calcul exploratoire

Le support de la multiplication (39.1), en notation des exposants de Frobenius modulo \(n\), est
\[
S_s^{(1)}=\{(s,2s),(s,-s),(-2s,-s)\},
\]
\[
S_s^{(w)}=\{(2s,s),(-s,s),(-s,-2s)\}.
\tag{39.13}
\]
Les deux couleurs correspondent aux coefficients \(1\) et \(w\). Pour \(n=7\), \(S_s=sS_1\pmod7\).

Un test exhaustif a été effectué sur le cas \(n=7\) : pour chaque \(s,t\in\{1,\ldots,6\}\), et chacun des 49 décalages \((u,v)\in\mathbb F_7^2\), comparer les deux supports colorés après translation. Résultat :
\[
S_s+(u,v)=S_t
\Longleftrightarrow
s=t\text{ et }(u,v)=(0,0).
\tag{39.14}
\]
Le script de reproduction est dans contributions/PR-17/support_translation_test.py.

**Limite essentielle :** l'équivalence par translation arbitraire des supports colorés n'est pas une caractérisation de l'isotopie. Le test (39.14) est un calcul combinatoire restreint. Dans la preuve de Nagy–Zhou, l'égalité des supports intervient après avoir déduit des contraintes de monomialité sur les matrices d'isotopie ; il ne faut pas remplacer cette preuve par un simple test de translation.

Hypothèse à tester : construire un invariant du support sous le groupe exact des transformations admissibles dérivées des isotopismes, plutôt que sous un groupe de transformations choisi ad hoc.

## 6. Espace de matrices et codes MRD

Pour un présemifield \(\mathcal P\), l'ensemble des multiplications à droite
\[
\mathscr C(\mathcal P)=\{R_y:y\in\mathcal P\}
\subseteq\operatorname{End}_{\mathbb F_p}(V)
\tag{39.15}
\]
est un espace de dimension \(N=\dim_{\mathbb F_p}V\), dont toutes les matrices non nulles sont inversibles. Si la multiplication est \(K\)-bilinéaire de dimension \(n\) sur \(K\), c'est un code linéaire de matrices de dimension \(n\), de distance minimale de rang \(n\), atteignant la borne de Singleton : un code MRD.

La proposition 2.4 de [BIB-AU] caractérise l'isotopie par
\[
\boxed{
\mathscr C(\mathcal Q)=C\,\mathscr C(\mathcal P)\,A^{-1}
}
\tag{39.16}
\]
pour des bijections additives inversibles \(A,C\). Respecter la convention droite/gauche : le papier définit d'abord la spread set avec les \(R_y\). La famille duale intervient pour les noyaux gauches.

Les idéaliseurs sont
\[
I_l(\mathscr C)=\{T:T\mathscr C\subseteq\mathscr C\},
\quad
I_r(\mathscr C)=\{T:\mathscr C T\subseteq\mathscr C\}.
\tag{39.17}
\]
Le théorème 5.1 de [BIB-AU] calcule, pour la nouvelle famille,
\[
I_l(\mathscr C^d)=I_l(\mathscr C)=I_r(\mathscr C)
=\{m_a:a\in K\}.
\tag{39.18}
\]
Les idéaliseurs/noyaux sont un invariant structurel important, mais ne séparent pas à eux seuls les paramètres \(s\) de cette famille.

## 7. Groupes d'autotopismes

Le corollaire 5.6 de [BIB-AU] donne
\[
|\operatorname{Aut}(\mathcal P_{w,s})|
=(q-1)^2en/\delta,
\quad
\delta=[\mathbb F_p(w):\mathbb F_p],
\tag{39.19}
\]
et une structure de produit semi-direct explicitée dans l'article. Pour \(q=p=7,e=1,n=7,w=3\), \(\delta=1\), donc l'ordre vaut
\[
|\operatorname{Aut}(\mathcal P_{3,s})|=6^2\cdot7=252.
\]
Le groupe doit être comparé à l'automorphisme du code MRD et au stabilisateur du tenseur ; ces objets ne sont pas automatiquement identiques sans fixer les conventions et les actions.

## 8. Convergences de la littérature

### 8.1 Tenseurs tridimensionnels et géométrie projective
Lia–Sheekey, *The cyclic model for threefold tensors over a finite field: semifields and quasi-Hermitian surfaces* (JCTA 224, novembre 2026), associent les tenseurs tridimensionnels non singuliers à des objets projectifs ; les contractions correspondent à des sous-espaces naturels d'une sous-géométrie. Le travail obtient de nouveaux invariants et résultats de classification, et une construction de variétés quasi-hermitiennes dans le cas \(2\times2\times2\).

### 8.2 Autotopismes et codes MRD cycliques
Santonastaso–Zhou, arXiv:2607.19172 (juillet 2026), donnent une classification annoncée complète des semifields cycliques étudiés et de leurs groupes d'autotopismes, et relient ces résultats aux codes MRD issus des polynômes tordus. Cette famille cyclique est distincte de celle de Nagy–Zhou ; ne pas fusionner les deux constructions.

### 8.3 Complexité du tenseur de multiplication
Dumas–Lia–Sheekey, ISSAC 2026, étudient le rang tensoriel et la complexité additive de petites multiplications de semifields et de corps finis. Cela fournit un axe algorithmique : une classification par invariants peut être complétée par le coût de calcul de la multiplication.

## 9. Programme PR-17 — tests discriminants

### Test A — Reproduction exacte
- Construire \(F=\mathbb F_{q^n}\), \(w\), \(\sigma\), et la multiplication (39.1).
- Construire les trois familles de matrices gauche, droite et trace.
- Reproduire les déterminants, champs de décomposition et rangs aux sommets.
- Vérifier le profil \((n,1,4)\).
- Comparer une implémentation symbolique et une implémentation indépendante en arithmétique finie.

### Test B — Classification par support
- Construire les supports colorés (39.13).
- Déduire précisément le groupe de transformations de support imposé par une isotopie, au lieu de choisir un groupe arbitraire.
- Comparer la classification obtenue au théorème 5.4.
- Chercher les premières collisions hors de la famille modèle.

### Test C — Knuth et autotopismes
- Générer les six permutations du tenseur.
- Déterminer les classes d'isotopie et les stabilisateurs.
- Comparer l'ordre du groupe d'autotopismes avec celui des automorphismes du code MRD.
- Vérifier les cas où l'orbite de Knuth a moins de six classes.

### Test D — Extensions de corps
- Comparer les factorisations et les nombres de points des trois déterminants sur \(\mathbb F_{q^r}\).
- Distinguer strictement les coordonnées scindées indépendantes et les coordonnées de Moore d'éléments effectifs.
- Déterminer si les extensions révèlent des symétries ou des composantes non visibles sur le corps de base.

### Test E — Collision de signatures
Construire le profil
\[
\mathfrak S(T)=
(\text{profils déterminantiels},
\text{idéaliseurs},
\text{support coloré},
\text{orbite de Knuth},
\text{groupe d'autotopismes},
\text{profil MRD}).
\]
Chercher deux tenseurs non isotopes ayant des composantes de signature identiques, puis déterminer l'invariant supplémentaire qui les sépare.

### Test F — Complexité tensorielle
Comparer rang tensoriel, complexité additive et coût des algorithmes de multiplication sur des exemples de petites dimensions ; relier ces coûts aux classes d'isotopie et aux invariants structurels.

## 10. Registre épistémique et corrections

| Élément | Statut | Audit |
|---|---|---|
| Construction (39.1) et propriété de présemifield | [D] Nagy–Zhou, Th. 3.1 | Source primaire consultée |
| Déterminant scindé (39.4) | [D] | Source primaire consultée |
| Profil déterminantiel (39.7) | [D] Nagy–Zhou, Th. 5.2 | Source primaire consultée |
| Classification d'isotopie et compte (39.9) | [D] Nagy–Zhou, Th. 5.4–Cor. 5.5 | Source primaire consultée |
| Orbite de Knuth à deux représentants (39.11) | [D] Cor. 3.4 | Source primaire consultée |
| Idéaliseurs (39.18), autotopismes (39.19) | [D] Th. 5.1, Cor. 5.6 | Source primaire consultée |
| MRD et critère de spread set (39.15–39.16) | [D] Prop. 2.4 et §2.2 | Source primaire consultée |
| Traduction des supports en graphe coloré | [P] | À formaliser sous le groupe exact admissible |
| Test des 49 translations pour \(n=7\) | [Calc] | Script inclus ; calcul fini reproductible |
| Profil combiné complet \(\mathfrak S\) | [P] | Conjecture de travail, non démontrée |
| Spectre de factorisation sur extensions comme invariant séparant | [P] | À tester ; aucune complétude postulée |

### Corrections à ne pas perdre
1. La multiplication de la construction est initialement celle d'un présemifield ; l'existence d'une unité est obtenue par isotopie.
2. Les coordonnées scindées sont des variables indépendantes après extension des scalaires. Les sommets déterminantiels ne sont pas des éléments non nuls de \(F\).
3. Le profil \((n,1,4)\) utilise le rang aux sommets déterminantiels, et pas seulement le rang tensoriel usuel.
4. Le bloc correct au sommet \(e_0\) est celui de (39.8). Ne pas réutiliser une matrice de bloc écrite dans une réponse antérieure sans vérifier l'ordre des lignes et colonnes.
5. Les six paramètres \(s\) donnent six classes d'isotopie pour \(p=7,n=7\). Les paires \(\{s,-s\}\) sont des orbites de Knuth, pas des classes d'isotopie identiques.
6. L'égalité de supports après translation n'est pas le critère complet d'isotopie ; seule la preuve avec les contraintes de monomialité du papier établit la classification de la famille.

## 11. Sources principales

Voir BIB-AU à BIB-AX dans Dossiers/19_Bibliographie_vivante.md. Les sources primaires centrales sont :
- https://arxiv.org/abs/2609.32651
- https://doi.org/10.1016/j.jcta.2026.106235
- https://arxiv.org/abs/2607.19172
- https://doi.org/10.1145/3815436.3815471

## 12. Priorité et liens transversaux

**Priorité de recherche mathématique élevée.** PR-17 est le nouvel axe de recherche le plus mûr du cycle courant, car il s'appuie sur plusieurs sources primaires convergentes et une famille disposant de théorèmes explicites. Cela ne signifie pas que les conjectures propres au programme soient démontrées.

Liens typés :
- GMAR-A : fibres de reconstruction et ambiguïtés d'isotopie (correspondance de cadre).
- GMAR-F : symétries, stabilisateurs et compatibilité (correspondance structurelle).
- LRT : représentation relationnelle des tenseurs et contractions (outil/langage exploratoire).
- PR-01/02/04 : identifiabilité, ordre d'observation et collisions (question commune).
- PR-14 : gouvernance des preuves et audit des calculs.
- PR-15 : changement de représentation entre tenseur, spread set, code MRD et objet combinatoire (programme de traduction).
