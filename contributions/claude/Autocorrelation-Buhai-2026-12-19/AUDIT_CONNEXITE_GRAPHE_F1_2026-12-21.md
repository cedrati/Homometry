# Complément d'audit — connexité du graphe de Θ pour la factorisation universelle de F₁

Date : 21 décembre 2026  
Statut : preuve algébrique écrite, à relire indépendamment. Aucun calcul de campagne n'a été relancé.

## 1. Objet

La réserve de l'audit du Théorème 2(c) était la suivante : il suffit de démontrer \(\dim\ker\Theta=1\) pour que les images des hyperplans de collision soient propres dans \(\operatorname{Im}\Theta\). Le Théorème 2(a) donne une condition suffisante : la connexité du graphe biparti dont les sommets sont les supports de \(F\) et \(G\), et dont les arêtes sont les couples appartenant à un groupe de coefficient total 1 dans l'un des deux produits.

Pour \(F_1\), cette connexité se démontre directement au niveau de la factorisation bivariée universelle.

## 2. Données universelles

On utilise les facteurs
\[
T(y)=1-y^2+y^3,\qquad
S(y,z)=(1+y)(1+y^2)+z(1+y+y^2).
\]
Le support de \(T\) est \(S_T=\{0,2,3\}\). Celui de \(S\), avec les coordonnées bivariées explicites, est
\[
S_S=\{0,1,2,3,z_0,z_1,z_2\},
\]
où \(z_j\) désigne le monôme \(y^jz\). La réflexion étiquetée de \(T\), autour de ses exposants extrêmes 0 et 3, est
\[
T^\#(y)=1-y+y^3.
\]

Le graphe possède donc dix sommets : les trois sommets \(s_0,s_2,s_3\) du côté de \(T\), et les sept sommets \(t_0,t_1,t_2,t_3,z_0,z_1,z_2\) du côté de \(S\).

Une paire \((s,t)\) est une arête si elle apparaît dans un groupe d'exposants dont le coefficient total est 1 dans \(T S\) ou \(T^\# S\). Pour le second produit, les indices du côté de \(T^\#\) sont réétiquetés par \(r=3-s\), afin de revenir aux trois variables de \(T\).

## 3. Neuf arêtes qui forment un arbre couvrant

Les groupes suivants ont coefficient total 1 :

| Produit | Exposant du groupe | Paires (indices de T, indices de S) | Coefficient |
|---|---|---|---:|
| \(TS\) | \(y^0\) | \((0,0)\) | 1 |
| \(TS\) | \(y^1\) | \((0,1)\) | 1 |
| \(TS\) | \(y^3\) | \((0,3),(2,1),(3,0)\) | \(1-1+1=1\) |
| \(TS\) | \(z\) | \((0,z_0)\) | 1 |
| \(TS\) | \(yz\) | \((0,z_1)\) | 1 |
| \(TS\) | \(y^5z\) | \((3,z_2)\) | 1 |
| \(T^\#S\) | \(y^3\) | \((3,3),(2,2),(0,0)\) après réétiquetage | \(1-1+1=1\) |
| \(T^\#S\) | \(y^4z\) | \((0,z_1)\) après réétiquetage | 1 |
| \(T^\#S\) | \(y^5z\) | \((0,z_2)\) après réétiquetage | 1 |

Pour éviter toute ambiguïté, un arbre couvrant est donné par les neuf arêtes suivantes :
\[
\begin{aligned}
&(s_0,t_0),\ (s_0,t_1),\ (s_0,t_3),\ (s_2,t_1),\ (s_3,t_0),\\
&(s_0,z_0),\ (s_0,z_1),\ (s_3,z_2),\ (s_2,t_2).
\end{aligned}
\]
Elles relient les dix sommets : \(s_0\) est relié à \(t_0,t_1,t_3,z_0,z_1\), \(s_2\) est relié à \(t_1,t_2\), \(s_3\) est relié à \(t_0,z_2\). Le graphe est donc connexe.

**Correction de lecture des indices.** Dans le groupe \(y^3\) de \(T^\#S\), les indices du facteur réfléchi sont \(r=0,1,3\), et les indices correspondants du facteur original sont \(s=3,2,0\). Le couple \((r,t)=(1,2)\) fournit ainsi bien l'arête \((s_2,t_2)\).

## 4. Passage aux spécialisations admissibles

La spécialisation est \(y\mapsto x^u\), \(z\mapsto x^c\). Sous les hypothèses (H1)–(H2) du dossier, les supports pertinents restent distincts et deux groupes d'exposants distincts d'un même produit ne fusionnent pas. Chaque groupe de coefficient 1 listé ci-dessus demeure donc un groupe de coefficient 1 après spécialisation, avec les mêmes paires d'indices. L'arbre couvrant est conservé.

Il en résulte, pour toute spécialisation admissible satisfaisant (H), que le graphe biparti de la Théorème 2(a) est connexe. Par ce théorème,
\[
\ker\Theta=\langle(\mathbf 1_{S_T},-\mathbf 1_{S_S})\rangle,
\qquad \dim\ker\Theta=1.
\]

## 5. Conséquence pour le Théorème 2(c) et le Théorème 3′

L'hypothèse manquante de l'audit précédent est ainsi démontrée pour la factorisation universelle de \(F_1\), sous (H). Chaque hyperplan de collision contient le noyau unidimensionnel universel ; son image par \(\Theta\) est donc un sous-espace propre de \(\operatorname{Im}\Theta\). L'argument de réunion finie du Théorème 2(c) peut alors être appliqué.

Le Théorème 3′ peut donc invoquer le Théorème 2(d) dans le cas \(F_1\), sous ses hypothèses de généricité (H) et sous réserve de la relecture des autres étapes déjà classées [D-cand].

Cette preuve ne démontre **pas** la connexité pour toute factorisation \((F,G)\) arbitraire. Le Théorème 2(c) dans sa portée générale doit conserver la condition \(\dim\ker\Theta=1\), ou une hypothèse suffisante équivalente. La correction est spécifique à la factorisation universelle \((T,S)\) de \(F_1\).

## 6. Contrôles de cohérence

- Les dix sommets sont exactement les supports bivariés de \(T\) et \(S\).
- Chaque arête de l'arbre est contenue dans un groupe de coefficient total 1 de \(TS\) ou \(T^\#S\).
- Les groupes à coefficient nul ne sont pas utilisés pour établir la connexité.
- Aucune sortie des 39 instances n'est utilisée comme preuve de la connexité universelle.
- Aucun script de campagne, calcul PARI ou calcul de noyau n'a été relancé.

**Statut proposé :** [D-cand] pour la connexité universelle de la factorisation \((T,S)\) sous (H), en attente d'une relecture indépendante de l'énumération des groupes et de la correspondance des indices.
