# PR-16 — Rang arbitraire, bornes de support et dynamique projective

**Version 1.1 — 17 décembre 2026**  
**Statut global :** résultats généraux avec preuves rapportées et partiellement auditées ; expériences finies reproduites sur les scripts joints et sur un second moteur indépendant pour le cas \(p=11,n=1,|M|=4\).  
**Dépendances :** modules 30 (collisions/gaps), 31 (dualité/directions), 32 (k-actifs/stabilisateurs).  
**Périmètre :** modèle abstrait des trajectoires affines sur \(\mathbb F_p\). Ne pas confondre avec le modèle à sept coordonnées fixes \(A^\star\).

## 0. Gouvernance des statuts

- **[D]** preuve mathématique complète dans le dossier transmis, sous les hypothèses indiquées.
- **[Cl]** résultat classique de géométrie projective.
- **[V]** calcul exact sur un domaine fini explicite ; ne remplace pas une preuve générale.
- **[Conj]** conjecture.
- **[R]** affirmation réfutée.

Les preuves et constructions du rapport Claude sont des preuves rapportées ; les scripts `epinglage.py`, `extremal.py`, `tau2.py`, `audit_A.py` ont été inspectés et exécutés dans cette passe. Le cas \(p=11,n=1,|M|=4\) a aussi été reproduit par un second moteur C++ indépendant. Le fichier `EXTREMAL_ET_BORNES.md` et le manifeste de hashes de Claude n’ont pas été joints : leurs contenus et empreintes ne sont donc pas certifiés ici.

## 1. Modèle et notations

Sur \(\mathbb F_p\), \(p\geq5\), les passives sont les horizontales \(h_v:x=v\), \(v\in V\), avec \(n=|V|\geq1\). Les actifs sont des droites distinctes \(Y:x=a+wt\), \(w\ne0\). Pour un ensemble actif \(M\), \(\mathcal A(M)=\{h_v:v\in V\}\cup M\), et \(T(M)\) est l’ensemble des instants où deux droites de pentes différentes de l’arrangement se rencontrent.

Pour un actif \(Y\), \(D_Y\) est l’ensemble des instants où \(Y\) visite \(V\), donc \(|D_Y|=n\). Pour une trajectoire test \(X\), \(H_X(M)\) est l’ensemble de ses visites à \(V\) et de ses croisements avec les actifs de \(M\). La liberté signifie \(H_X(M)\subseteq T(M)\). Le rang est
\[
r(X,M)=\min\{|M'|:M'\subseteq M,\ X\text{ est libre sur }M'\}.
\]
On fixe un support minimal \(A\subseteq M\), \(|A|=r\), et l’on pose \(T'=T(A)\), \(\ell'=|T'|-n\).

Un actif \(Y\) épingle \(t\in T'\) si toutes les paires témoins à \(t\) contiennent \(Y\). `Pin(t)` est l’ensemble de ces actifs. Les lemmes de base sont : chaque actif d’un support minimal épingle au moins un instant ; \(|Pin(t)|\leq2\) ; si \(|Pin(t)|=2\), il existe une unique paire témoin, formée des deux actifs, et aucune visite passive à cet instant ; un instant de \(D_Y\) n’est épinglé par aucun autre actif.

## 2. Théorème C — borne par le graphe des doubles épinglages [D rapporté]

Soit \(P_1=\{t:|Pin(t)|=1\}\), \(Q=\{t:|Pin(t)|=2\}\). Soit \(A_1\) l’ensemble des actifs épinglant au moins un instant de \(P_1\), et \(A_2=A\setminus A_1\). Le graphe \(H\) a pour sommets \(A\), avec une arête `Pin(t)` pour chaque \(t\in Q\). On note \(\tau\) le nombre de composantes de \(H\) qui sont des arbres d’au moins deux sommets, tous dans \(A_2\).

Alors
\[
\boxed{r\leq \ell'+\max(1,\tau).}
\]

**Mécanisme de preuve.** On choisit un actif \(Y_0\). Chaque sommet de \(A_1\) est envoyé vers un instant distinct de \(P_1\) qu’il épingle. Dans une composante de \(H\) contenant un sommet de \(A_1\), on choisit un arbre couvrant enraciné en un tel sommet ; dans une composante cyclique, un sous-graphe couvrant unicyclique ; les sommets de \(A_2\) reçoivent des arêtes distinctes. Dans chaque composante-arbre entièrement contenue dans \(A_2\), un sommet doit rester sans arête assignée. On choisit \(Y_0\) dans l’une de ces composantes si \(\tau\geq1\), et l’on omet aussi un sommet dans chacune des \(\tau-1\) autres. L’application injective est donc définie sur \(r-\max(1,\tau)\) actifs. Ses images sont hors de \(D_{Y_0}\), et \(D_{Y_0}\) a \(n\) éléments. Ainsi \(|T'|\geq n+r-\max(1,\tau)\).

**Correction rédactionnelle à conserver :** lorsque \(\tau\geq1\), le domaine de l’injection omet \(Y_0\) et un sommet dans chacune des \(\tau-1\) autres composantes-arbres ; il a donc \(r-\tau\) éléments. Il ne faut pas écrire que l’application est définie sur tout \(A\setminus\{Y_0\}\) dans ce cas.

Corollaires :
\[
r\leq\max(\ell'+1,2\ell'),\qquad
\tau\leq n\Rightarrow r\leq |T'|,\qquad
\tau\leq n+1\Rightarrow r\leq |T'|+1.
\]
La première inégalité utilise \(\tau\leq r/2\), puisque les composantes comptées par \(\tau\) sont disjointes et ont au moins deux sommets.

**Conjecture centrale [Conj] :**
\[
\boxed{r\leq\ell'+1.}
\]
Elle reste ouverte lorsque \(\tau\geq2\). Aucun contre-exemple n’est connu dans les domaines examinés ici.

## 3. Cas extrémal sans double épinglage

Supposons \(Q=\varnothing\), \(r\geq2\). Alors \(\tau=0\).

### 3.1 Caractérisation cœur-pétales [D rapporté]

L’égalité \(r=\ell'+1\) équivaut à l’existence d’un cœur \(K\subseteq T'\), \(|K|=n-1\), et de pétales \(\pi_Y\), deux à deux distincts, tels que
\[
D_Y=K\sqcup\{\pi_Y\},\qquad
T'=K\sqcup\{\pi_Y:Y\in A\},
\]
chaque \(\pi_Y\) étant épinglé par \(Y\). Tous les croisements actif-actif sont alors dans le cœur et sur \(V\). La preuve utilise l’injection du théorème C pour chaque choix de \(Y_0\) ; l’égalité force la bijectivité et l’unicité des pétales.

### 3.2 Cas \(n=1\) [D rapporté]

Sous \(Q=\varnothing\), l’égalité \(r=\ell'+1\) est impossible dès \(r\geq2\). En effet, le cœur serait vide ; les actifs seraient parallèles et les pétales seraient les seuls instants de \(T'\). La trajectoire \(X\) serait alors libre sur un seul actif.

### 3.3 Cas \(n=2\) : classification de Möbius [D rapporté, audit algébrique indépendant encore requis]

Pour \(n=2\), \(r\geq3\), \(Q=\varnothing\), l’égalité force tous les actifs à être concurrents en un point de \(V\). Après équivalence affine, \(V=\{0,1\}\), le centre est \(O=(0,0)\), et les actifs s’écrivent
\[
Y_\tau:x=t/\tau,\quad \tau\in\Pi.
\]
Pour \(X:x=a+wt\), \(a,w\ne0\), la propagation visite-croisement est
\[
\psi(\tau)=\frac{a\tau}{1-w\tau}.
\]
La liberté et la minimalité imposent que \(\Pi\) soit l’orbite de \(\infty\) privée de \(\infty\), complétée par le point fixe \(d_1=(1-a)/w\) si \(a\ne1\).

- **Hyperbolique :** \(a\ne1\), \(r=\operatorname{ord}(a)\), \(|T'|=r+1\).
- **Parabolique :** \(a=1\), \(\Pi=\mathbb F_p^\*\), \(r=p-1\), \(T'=\mathbb F_p\), cas dégénéré pour les bornes non dégénérées sur \(|T'|\).

La preuve doit conserver explicitement les cas \(d_1=0\) et \(\tau=1/w\) (actif parallèle à \(X\)). Les vérifications finies du script ne remplacent pas cette preuve.

### 3.4 Contre-exemples hors hypothèses [V]

- \(p=7\), \(V=\{0,1,3\}\), deux actifs \(x=t\), \(x=1+2t\), et \(X:x=3+4t\) : égalité avec double épinglage, stabilisateur affine centré hors de \(V\), pas de structure cœur-pétales sans double épinglage.
- \(p=7\), \(V=\{0,1,2\}\), actifs \(x=t\), \(x=1+t\), \(x=2t\), \(X:x=3+3t\) : égalité avec \(n=3\), mais les actifs ne sont pas tous concurrents.

La classification projective ne s’étend donc pas sans hypothèses à \(n\geq3\) ou à \(Q\ne\varnothing\).

## 4. Famille A — rang arbitraire avec une passive

La construction de `AUDIT_RANG.md` (non joint dans cette passe) donne \(V=\{0\}\), \(X:x=t\), et \(k\) actifs paramétrés par \(\rho\). Pour obtenir \(r=k\), il suffit des épinglages de \(0\) par \(Y_1,Y_k\), de \(c_j\) par \(Y_{j+1}\) pour \(1\leq j\leq k-2\), et de la liberté de \(X\).

Le script `audit_A.py` encode les facteurs d’exclusion \(\Pi_k\), les facteurs \(J_a\), et vérifie directement les événements :
- sur le domaine testé \(p\in\{11,13,17,19,23,29,31,37,41,43\}\), \(3\leq k\leq6\), les cas non dégénérés et non confondus donnent 632 cas \(\Pi_k\ne0\), tous avec les épinglages requis et \(X\) libre ;
- 246 cas \(\Pi_k=0\) échouent aux conditions requises ;
- 10 cas de droites confondues sont écartés avant ce décompte ;
- \(Y_1\) épingle \(c_k\) dans les 632 cas ;
- \(Y_k\) épingle \(c_{k-1}\) dans 596 cas, et échoue dans 36 cas exactement lorsque le facteur supplémentaire \(J_a\) s’annule ;
- \(\tau=0\) dans les 632 cas, car \(Y_1\in A_1\) grâce à \(c_k\), et \(Y_k\) est relié à \(Y_1\) par l’arête de l’instant 0. L’épinglage de \(c_{k-1}\) par \(Y_k\) n’est donc pas nécessaire à cette conclusion.

**Audit du degré de la factorisation codée.** Posons \(m=k-2\). En sommant les degrés des facteurs de `Pi_factors`, on obtient
\[
D_k=\frac{(m+1)(10m^2-7m+6)}3
=\frac{(k-1)(10k^2-47k+60)}3.
\]
Pour les facteurs imbriqués, les degrés sont \(m+\max(a-1,j)\), avec \(2\leq a\leq m+1\), \(1\leq j\leq m\), \(j\ne a-1\). Leur contribution totale est
\[
\frac{2m(m-1)(5m+2)}3.
\]
Les autres familles contribuent \(3m^2+m+2\). Les coefficients dominants des facteurs sont dans \(\{-2,-1,1,3\}\), donc aucun facteur n’a de degré abaissé par annulation de son terme dominant. Cela vérifie le degré exact de la factorisation écrite dans le script ; cela ne remplace pas la preuve que chaque facteur encode exactement une condition géométrique E0–E5.

La condition \(p>D_k\) donne alors au moins \(p-D_k\) valeurs non annulantes, sous réserve que la factorisation et les exclusions soient bien celles du théorème général.

## 5. Propagation projective et chaînes

Pour un faisceau de centre \(O\), la perspective entre l’horizontale \(h_v\) et \(X\) induit une homographie \(\psi_O\) sur les instants. Elle fixe \(d_v\), l’instant de \(X\cap h_v\), et \(\kappa_O\), l’instant de la verticale passant par \(O\) (ou \(\infty\) pour un centre à l’infini). La relation de propagation est donc projective.

**Convention terminale à expliciter dans le théorème des chaînes.** Pour une chaîne \(Y_1,\ldots,Y_L\), poser \(\tau_j=\tau_v(Y_j)\) et ajouter
\[
\tau_{L+1}:=c_X(Y_L),
\]
le temps du croisement terminal de \(Y_L\) avec \(X\) (éventuellement \(\infty\) si les droites sont parallèles). Alors chaque \(Y_j\) joint \((\tau_j,v)\) au point \(X(\tau_{j+1})\), et la condition
\[
\tau_{j+1}=\psi(\tau_j),\quad 1\leq j\leq L
\]
caractérise la concurrence de toutes les droites de la chaîne. Sans cette convention terminale, la dernière droite n’est pas contrainte par la chaîne et l’énoncé « toutes les droites sont concurrentes » est trop fort.

Les familles A et B ont le même invariant de propagation : le birapport \([\kappa,d_v;\tau_j,\tau_{j+1}]\) est constant. A est une homothétie avec centre à l’infini et deux bouchons ; B est une dynamique de Möbius avec racine et fin naturelles grâce à l’horizontale supplémentaire passant par le centre. Toutes les chaînes de visites ne sont pas projectives.

## 6. Audit des quatre scripts fournis

### `epinglage.py`
Moteur direct des événements, de la liberté, du support minimal par examen des sous-ensembles dans l’ordre cardinal, des épinglages, du graphe \(Q\) et de \(\tau\). Aucune erreur logique détectée dans les fonctions inspectées.

### `extremal.py`
Énumération exacte sur les domaines :
- \(p=5\), \(V\) normalisé de tailles 1 à 3, supports jusqu’à 4 actifs ;
- \(p=7\), \(V=\{0\}\), supports jusqu’à 4 actifs ;
- \(p=7\), \(V\) normalisé de tailles 1 à 3, supports jusqu’à 3 actifs ;
- restriction \(\varnothing\ne T'\), \(|T'|\leq p-2\).

Résultat du script : 18 595 enregistrements \((p,V,M,X)\) avec support minimal sélectionné ; \(\tau=0\) dans 18 402 et \(\tau=1\) dans 193. Il n’y a aucun \(\tau\geq2\) dans ce domaine. Les égalités \(r=\ell'+1\), \(r\geq2\), comprennent 121 cas \(Q=\varnothing\), tous conformes à la structure cœur-pétales, et 22 cas \(Q\ne\varnothing\), hors hypothèses d’E1. Les 12 cas \(n=2,r\geq3\) observés sont concurrents. Le nombre 18 595 compte des enregistrements du balayage, pas nécessairement des supports géométriques distincts après déduplication.

### `tau2.py`
Recherche dirigée pseudo-aléatoire (graine 20261217, 60 000 essais) sur \(p\in\{11,13,17\}\), \(n\in\{1,2\}\). Le script rapporte 12 134 supports minimaux acceptés, dont 2 cas \(\tau=2\). C’est une recherche ciblée, non exhaustive ; le nombre dépend du protocole de génération.

### `audit_A.py`
Vérification événementielle de la famille A sur les domaines indiqués en section 4. La fonction `pinned(t, who)` contient une condition `any(...) and all(...)` ; pour `who` non vide, `all` implique `any`, donc le test impose bien que chaque paire témoin contienne tous les actifs demandés. Il ne s’agit pas d’un bug, seulement d’une redondance.

## 7. Énumération indépendante exhaustive : \(p=11,n=1,|A|=4\)

Un second moteur C++ a énuméré le cas minimal proposé. Normalisation : pour une droite active \(x=a_0+w_0t\), \(w_0\ne0\), le changement \(t'=w_0t+a_0,\ x'=x\) l’envoie sur \(x'=t'\) et préserve \(V=\{0\}\). On fixe donc une droite distinguée \((w,a)=(1,0)\).

- supports normalisés : \(\binom{109}{3}=209\,934\) ;
- trajectoires tests distinctes par support : \(106\) ;
- couples testés : \(22\,253\,004\) ;
- couples où \(X\) est libre sur \(A\) : \(2\,343\,184\) ;
- supports réellement minimaux de rang 4, après test des 15 sous-ensembles propres : \(513\,800\).

Distribution de \(\tau\) parmi ces supports minimaux :
\[
\tau=0:512\,880,\qquad
\tau=1:840,\qquad
\tau=2:80,\qquad
\tau\geq3:0.
\]
Dans les 80 cas \(\tau=2\), on a toujours \(|T'|=5\), \(\ell'=4\), \(r=4\), donc \(r-(\ell'+1)=-1\). Aucun contre-exemple à la conjecture dans ce domaine.

Sous le groupe affine naturel préservant \(h_0\), les 80 cas normalisés se répartissent en deux orbites de 40 représentants.

**Type I**
\[
\begin{aligned}
A=\{&x=t,\ x=1+2t,\ x=3t,\ x=3+6t\},\\
X:\;&x=10+2t.
\end{aligned}
\]
On a \(T'=\{0,1,5,6,10\}\), \(D_0=D_2=\{0\}\), \(D_1=D_3=\{5\}\), et les deux arêtes de \(Q\) sont \(\{Y_1,Y_2\}\) à \(t=1\) et \(\{Y_0,Y_3\}\) à \(t=6\). Les deux composantes sont des arbres de deux sommets contenus dans \(A_2\).

**Type II**
\[
\begin{aligned}
A=\{&x=t,\ x=1+2t,\ x=7+3t,\ x=8t\},\\
X:\;&x=8+8t.
\end{aligned}
\]
On a \(T'=\{0,2,5,8,10\}\), \(D_0=D_3=\{0\}\), \(D_1=D_2=\{5\}\), et les deux arêtes de \(Q\) sont \(\{Y_0,Y_1\}\) à \(t=10\) et \(\{Y_2,Y_3\}\) à \(t=8\).

Le premier type a \(H_X=\{1,6,10\}\) ; le second \(H_X=\{2,8,10\}\). Dans les deux cas, ces contacts sont inclus dans \(T'\). Le test exhaustif des 15 sous-ensembles propres confirme que le support de quatre actifs est minimal.

**Portée :** résultat exact pour \(p=11,n=1,|A|=4\), après normalisation affine. Il ne démontre pas la conjecture générale et ne couvre ni les supports de taille supérieure ni \(n\geq2\).

## 8. Priorités ouvertes

1. Généraliser la structure des deux orbites \(\tau=2\) de \(p=11\) ; déterminer si elles sont des spécialisations de familles paramétriques sur \(\mathbb F_p\).
2. Chercher un argument de type Hall donnant \(r\leq\ell'+1\) lorsque \(\tau\geq2\), ou un contre-exemple à plus grand \(p\) ou support.
3. Vérifier intégralement E3 à partir du texte de preuve détaillé, notamment les conventions terminales et les cas limites.
4. Auditer la correspondance exacte entre les facteurs de \(\Pi_k\) et les conditions géométriques E0–E5 ; le degré de la factorisation est ici recalculé.
5. Formaliser le théorème C et E1 dans Lean/Coq après stabilisation des conventions.
