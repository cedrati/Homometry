# PR-16 — Audit reproductible, cas extrémal et classification du régime τ=2

**Version 1.0 — 17 décembre 2026**  
**Rôle :** annexe d'audit au module 33, sans modification du journal central.  
**Domaine central :** droites affines sur \(\mathbb F_p\), passives horizontales \(h_v:x=v\), actifs \(Y:x=a+wt\) avec \(w
e0\).  
**Provenance :** quatre scripts Python transmis dans cette conversation, plus un moteur C++ indépendant et un script de classification des orbites.

## 0. Résumé des conclusions

1. Les quatre scripts reçus ont été inspectés et exécutés. Aucun défaut de calcul n'a été détecté dans `epinglage.py`, `extremal.py` ou `tau2.py` sur leur domaine d'exécution. Dans `audit_A.py`, le test `pinned(t, who)` est correct : la clause `all(...)` impose que chaque paire témoin contienne tous les actifs de `who`; le `any(...)` qui la précède est redondant, pas erroné.
2. Le balayage `extremal.py` rapporte 18 595 enregistrements sur ses domaines normalisés, avec \(\tau\le1\). Parmi les égalités \(r=\ell'+1\), les 121 cas sans double épinglage satisfont la structure cœur-pétales ; les 22 autres ont \(Q
e\varnothing\), donc sont hors des hypothèses d'E1.
3. Le moteur `tau2.py` est une recherche pseudo-aléatoire dirigée (60 000 essais), pas une preuve exhaustive : il retient 12 134 supports minimaux et en trouve 2 avec \(\tau=2\), tous deux satisfaisant la conjecture dans l'échantillon.
4. Un moteur C++ séparé a été compilé et exécuté pour \(p=11,n=1,|A|=4\). Il examine 22 253 004 couples support/trajectoire test et trouve exactement 513 800 supports minimaux de rang 4. La distribution est \(\tau=0:512\,880\), \(\tau=1:840\), \(\tau=2:80\), sans cas \(\tau\ge3\). Les 80 cas \(\tau=2\) ont tous \(|T'|=5\), \(\ell'=4\), donc \(r-(\ell'+1)=-1\).
5. Les 80 cas \(\tau=2\) forment exactement deux orbites de 40 éléments sous le groupe affine \((t,x)\mapsto(\alpha t+\beta,\gamma x)\), \(\alpha\gamma
e0\), qui préserve la passive \(h_0\) et la classe des droites du modèle.

**Portée :** calculs exacts sur des domaines finis explicitement énoncés. Ils ne démontrent pas la conjecture générale \(r\le\ell'+1\).

## 1. Définitions opérationnelles

Pour \(V\subseteq\mathbb F_p\), les passives sont \(h_v:x=v\). Pour un ensemble actif \(M\), \(T(M)\) contient les instants de rencontre de deux droites de l'arrangement de pentes différentes. Une trajectoire test \(X\) est libre sur \(M\) si tous ses contacts avec les passives et les actifs ont lieu à des instants de \(T(M)\). Le rang \(r\) est la cardinalité minimale d'un sous-ensemble de \(M\) sur lequel \(X\) est libre.

Pour un support minimal \(A\), \(T'=T(A)\), \(\ell'=|T'|-|V|\). Un actif épingle \(t\) si chaque paire témoin à \(t\) contient cet actif. \(P_1\) désigne les instants épinglés par exactement un actif, \(Q\) ceux épinglés par exactement deux. \(A_1\) contient les actifs épinglant au moins un instant de \(P_1\), \(A_2=A\setminus A_1\). Le graphe \(H\) a les actifs pour sommets et une arête pour chaque instant de \(Q\). \(\tau\) est le nombre de composantes de \(H\) qui sont des arbres non triviaux entièrement contenues dans \(A_2\).

## 2. Reproduction des scripts Python

### 2.1 `epinglage.py`

Le moteur calcule directement les événements, les visites, la liberté, le support minimal par examen des sous-ensembles dans l'ordre cardinal, les épinglages, le graphe \(Q\), et \(\tau\). Les 80 cas \(p=11,\tau=2\) issus du moteur C++ ont été revérifiés un à un avec ce moteur Python : liberté, minimalité du support de taille 4, \(\tau=2\) et écart \(r-(\ell'+1)=-1\) sont confirmés pour les 80.

### 2.2 `extremal.py`

Domaines énumérés, avec normalisation affine des ensembles passifs :
- \(p=5\), ensembles passifs normalisés de tailles 1 à 3, supports jusqu'à 4 actifs ;
- \(p=7,V=\{0\}\), supports jusqu'à 4 actifs ;
- \(p=7\), ensembles passifs normalisés de tailles 1 à 3, supports jusqu'à 3 actifs ;
- restriction \(\varnothing
e T'\) et \(|T'|\le p-2\).

Sortie reproduite : 18 595 enregistrements, dont 18 402 avec \(\tau=0\) et 193 avec \(\tau=1\), aucun avec \(\tau\ge2\). Il y a 121 égalités \(r=\ell'+1\) avec \(Q=\varnothing\), toutes satisfaisant le test cœur-pétales ; 22 égalités avec \(Q
e\varnothing\), hors hypothèses d'E1. Les 12 cas observés avec \(n=2,r\ge3\) sont concurrents sur un point de \(V\). Le compte 18 595 est celui des enregistrements du balayage, pas une déduplication des supports géométriques.

### 2.3 `tau2.py`

Graine fixe 20261217, 60 000 essais dirigés, \(p\in\{11,13,17\}\), \(n\in\{1,2\}\). Sortie reproduite : 12 134 supports minimaux acceptés, dont 2 cas \(\tau=2\). Le pire écart observé est \(r-(\ell'+1)=-3\), pour \(p=13,V=\{10\}\), support
\[
\{(5,12),(7,4),(2,6),(9,0),(8,8)\},\qquad X=(6,1),
\]
avec \(T'=\{2,3,4,8,9,10,11,12\}\), \(r=5\), \(\ell'=7\). Cette recherche est ciblée et pseudo-aléatoire, donc non exhaustive.

### 2.4 `audit_A.py`

Sur \(p\in\{11,13,17,19,23,29,31,37,41,43\}\), \(3\le k\le6\), et les valeurs non dégénérées de \(\rho\) testées :
- 632 cas avec \(\Pi_k(\rho)
e0\) ; dans les 632, les épinglages requis et la liberté de \(X\) sont validés ;
- 246 cas avec \(\Pi_k(\rho)=0\), tous en échec des conditions requises ;
- 10 cas de droites confondues écartés avant ce décompte ;
- \(Y_1\) épingle \(c_k\) dans les 632 cas ;
- \(Y_k\) épingle \(c_{k-1}\) dans 596 cas et échoue dans 36 cas, exactement lorsque l'un des facteurs supplémentaires \(J_a\) s'annule ;
- \(\tau=0\) dans les 632 cas, car \(Y_1\in A_1\) grâce à \(c_k\), et \(Y_k\) est relié à \(Y_1\) par l'arête de l'instant 0.

La fonction `pinned(t, who)` est
`all(any(...) and all(...) for pr in ev[t])`. Pour `who` non vide, le `all` intérieur implique déjà le `any`; la fonction exige bien que chaque témoin contienne chacun des actifs demandés. Le `any` est seulement redondant.

Le degré de la factorisation de \(\Pi_k\) écrite dans le script se recalcule comme
\[
D_k=\frac{(k-1)(10k^2-47k+60)}3.
\]
Cela vérifie le degré de l'expression codée, pas encore la correspondance exhaustive entre chaque facteur et les conditions géométriques E0–E5 du texte `AUDIT_RANG.md`, qui n'a pas été fourni.

## 3. Énumération exhaustive indépendante : \(p=11,n=1,|A|=4\)

### 3.1 Normalisation et taille du domaine

Ici \(V=\{0\}\). Pour une droite active distinguée \(x=a_0+w_0t\), le changement
\[
t'=w_0t+a_0,\qquad x'=x
\]
la transforme en \(x'=t'\) et préserve la passive \(h_0\). On fixe donc \(Y_0=(w,a)=(1,0)\). Les 109 autres droites actives possibles sont choisies trois à trois :
\[
\binom{109}{3}=209\,934.
\]
Pour chaque support, il reste 106 trajectoires tests distinctes, soit 22 253 004 couples support/test.

### 3.2 Test de liberté et minimalité

Le moteur calcule les masques d'événements pour les 15 sous-ensembles non vides du support. Pour chaque \(X\), il teste d'abord \(H_X(A)\subseteq T(A)\), puis teste les 15 sous-ensembles propres pour exclure tout support plus petit. Il trouve :
- 2 343 184 couples support/test où \(X\) est libre sur les quatre actifs ;
- 513 800 supports minimaux de rang 4, après test de tous les 15 sous-ensembles propres.

Le moteur C++ a été recompilé et réexécuté ; la sortie est identique à celle conservée dans l'archive.

### 3.3 Distribution de \(\tau\) et marge de la conjecture

Parmi les 513 800 supports minimaux :
\[
\tau=0:512\,880,\qquad
\tau=1:840,\qquad
\tau=2:80,\qquad
\tau\ge3:0.
\]
Pour chaque cas \(\tau=2\), \(|T'|=5\), \(\ell'=|T'|-1=4\), et \(r=4\). Donc
\[
r-(\ell'+1)=4-5=-1.
\]
Aucun cas ne viole \(r\le\ell'+1\). Les 80 cas sont tous confirmés individuellement par le moteur Python `epinglage.py`.

### 3.4 Deux représentants et leurs graphes de témoins

On note \(Y_i\) les quatre actifs dans l'ordre des ensembles ci-dessous. Dans les deux cas \(A_1=\varnothing\), donc \(A_2=A\), et le graphe \(H\) est l'union disjointe de deux arêtes. Les deux composantes sont des arbres non triviaux entièrement dans \(A_2\), d'où \(\tau=2\).

**Orbite I — représentant :**
\[
\begin{aligned}
A=\{&Y_0:x=t,\quad Y_1:x=1+2t,\\
&Y_2:x=3t,\quad Y_3:x=3+6t\},\\
&X:x=10+2t.
\end{aligned}
\]
On obtient
\[
T'=\{0,1,5,6,10\},\quad
D_{Y_0}=D_{Y_2}=\{0\},\quad
D_{Y_1}=D_{Y_3}=\{5\}.
\]
Les arêtes de \(Q\) sont \(\{Y_1,Y_2\}\) à \(t=1\) et \(\{Y_0,Y_3\}\) à \(t=6\). Les contacts de \(X\) sont \(H_X=\{1,6,10\}\subset T'\).

**Orbite II — représentant :**
\[
\begin{aligned}
A=\{&Y_0:x=t,\quad Y_1:x=1+2t,\\
&Y_2:x=7+3t,\quad Y_3:x=8t\},\\
&X:x=8+8t.
\end{aligned}
\]
On obtient
\[
T'=\{0,2,5,8,10\},\quad
D_{Y_0}=D_{Y_3}=\{0\},\quad
D_{Y_1}=D_{Y_2}=\{5\}.
\]
Les arêtes de \(Q\) sont \(\{Y_0,Y_1\}\) à \(t=10\) et \(\{Y_2,Y_3\}\) à \(t=8\). Les contacts de \(X\) sont \(H_X=\{2,8,10\}\subset T'\).

### 3.5 Classification affine des 80 cas

On agit par les transformations
\[
(t,x)\longmapsto(t',x')=(\alpha t+\beta,\gamma x),
\qquad \alpha,\gamma\in\mathbb F_{11}^{\*},\quad \beta\in\mathbb F_{11}.
\]
Elles préservent la passive \(h_0\) et les droites du modèle. Pour normaliser une droite de base \(Y_b:x=a_b+w_bt\) sur \(x'=t'\), on choisit \(\alpha=\gamma w_b\), \(\beta=\gamma a_b\). Une autre droite \(x=a+wt\) devient alors
\[
(w,a)\longmapsto
\left(\frac{w}{w_b},\;\gamma\left(a-\frac{w}{w_b}a_b\right)\right).
\]
Le script de classification examine chaque choix de droite de base et chaque \(\gamma\in\mathbb F_{11}^{\*}\), puis ferme les orbites parmi les 80 configurations observées. Résultat : exactement deux orbites, de tailles 40 et 40, avec les représentants ci-dessus. Un contrôle additionnel avec le groupe affine plus large
\[ (t',x')=(A t+B x+C,Dx),\qquad A,D\in\mathbb F_{11}^{*},\;B,C\in\mathbb F_{11}, \]
qui préserve la foliation horizontale et \(h_0\), retrouve également deux classes de 40. Le calcul exclut les transformations qui envoient l'une des cinq droites de la configuration hors du chart \(x=a+wt\). La classification de base reste formulée sous le sous-groupe explicite \((t,x)\mapsto(\alpha t+\beta,\gamma x)\).

## 4. Registre des statuts et limites

- **[V-exact]** dénombrements C++ pour \(p=11,n=1,|A|=4\), après normalisation ; vérification Python individuelle des 80 cas \(\tau=2\).
- **[V-exact]** sorties des scripts `extremal.py` et `audit_A.py` sur les domaines finis décrits.
- **[V-échantillonné]** recherche dirigée `tau2.py`, 60 000 essais ; elle ne permet aucune conclusion exhaustive.
- **[D-rapporté]** théorème C, E1, E2 et E3 tels que consignés dans le module 33 ; les preuves complètes n'ont pas toutes été auditées ici. E3, en particulier, demande encore un audit algébrique des cas limites et de la réciproque parabolique.
- **[Conj]** \(r\le\ell'+1\) reste ouvert lorsque \(\tau\ge2\). L'absence de contre-exemple à \(p=11,n=1,|A|=4\) n'est pas une preuve générale.

Les fichiers `EXTREMAL_ET_BORNES.md` et `AUDIT_RANG.md` n'étaient pas joints. Les facteurs de \(\Pi_k\) ont été contrôlés tels qu'ils sont codés, mais la preuve textuelle de leur équivalence exacte aux conditions E0–E5 reste à fournir.

## 5. Prochain programme mathématique

1. Déduire une forme paramétrique des deux orbites \(\tau=2\) et déterminer si les 40 éléments de chaque orbite se décrivent par des paramètres explicites.
2. Étendre l'énumération exhaustive à \(p=13\) avec support de quatre actifs, puis comparer les orbites et les invariants. Ne pas annoncer une exhaustivité si le domaine n'est pas complètement parcouru.
3. Chercher une preuve structurelle de la rigidité observée : deux composantes-arbres \(A_2\) imposent-elles nécessairement cinq événements et une marge \(r-(\ell'+1)\le-1\) dans ce cas ?
4. Étudier une injection de type Hall qui exploite non seulement le graphe \(H\), mais les visites \(D_Y\) et leurs recouvrements.
5. Auditer E3 et la factorisation \(\Pi_k\) à partir des textes sources manquants avant de promouvoir leurs statuts.

## 6. Artefacts de reproduction

Les scripts sources, le moteur C++, la sortie exhaustive, le script de classification et les sorties de classification sont conservés dans le dossier d'archive associé. `SHA256SUMS_PR16_audit.txt` fournit leurs empreintes SHA-256. Les empreintes identifient les fichiers présents ; elles ne certifient pas les résultats mathématiques par elles-mêmes.