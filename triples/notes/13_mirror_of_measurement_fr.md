# L’objet commun : le miroir de la mesure

> *Working note in French. For the main result in English, see [note 01](01_main_note.md).*

Dec 22, 2026 · @Olivier Cedrati

Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).

**Idée.** Vue par ses racines, l’homométrie est un problème de miroirs sans boue. La boue apparaît quand on exige que le jumeau soit encore un ensemble de points.

**Statut.** Cadre de lecture appuyé par des calculs, pas un théorème général. Chaque affirmation porte son statut.

## Le cadre

Pour une mesure $\mu$, on considère les paires $(x, y)$ telles que $\mu(x) = \mu(y)$. C’est le produit fibré de $\mu$ avec elle-même, un objet classique. Ses branches sont les façons d’être confondu, ses nilpotents sont la boue.

Pour un ensemble $A$, on pose $f(s)$ = somme des $e^{as}$. Mesurer les distances revient à connaître $f(s)\cdot f(-s)$. Chaque racine $s$ peut donc être échangée avec $-s$. Pour les polynômes, Edidin a étudié ces ambiguïtés sur [l’espace des racines](https://arxiv.org/html/1811.06963v2).

- **\[Démontré, cas polynomial\]** Permuter et inverser les racines engendre un groupe de réflexions. Le produit fibré est réduit au niveau des racines.
- **\[Calcul\]** Au degré 2, il est aussi réduit au niveau des polynômes.

## La plus petite paire, à 6 points

La paire $\lbrace0, 1, 2, 6, 8, 11\rbrace$ et $\lbrace0, 1, 6, 7, 9, 11\rbrace$ appartient à une famille à deux paramètres $\alpha$ et $\beta$ :

```math
\{0,\ \alpha,\ \beta,\ 2\alpha+2\beta,\ 4\alpha+2\beta,\ 5\alpha+3\beta\},\qquad (\alpha,\beta)=(1,2)
```

En posant $x = e^{\alpha s}$ et $y = e^{\beta s}$, la première somme se factorise :

```math
(1+x+x^2y)\,(1+y-xy+x^3y^2)
```

Le jumeau s’obtient en gardant le premier facteur et en retournant le second.

- **\[Calcul exact\]** Les distances coïncident pour tous $\alpha$ et $\beta$. Il n’y a qu’une route, de dimension 2, et le cône est réduit : aucune boue.
- **\[Calcul numérique\]** On a suivi 44 racines, soit 11 racines sur 4 étages, en déplaçant les points. 16 sont conservées et 28 sont retournées, sans changement de statut.

## Une hypothèse réfutée

On pouvait penser que deux routes ne se croisent qu’en présence d’une racine égale à son propre reflet, c’est-à-dire quand $A$ et son miroir ont un facteur commun. C’est faux : 206 paires sur les 638 cas archivés ont plusieurs routes sans aucune racine de ce type.

## D’où vient la boue

Parmi les 638 cas, 249 ont une boue établie par un critère exact : soit la somme des routes ne remplit pas l’espace tangent $T$, soit une relation de degré 2 manque.

| Origine | Avec racines auto-reflétées | Sans |
| --- | --- | --- |
| $A = B$, relation manquante | 60 | 0 |
| $A = B$, somme des routes plus petite que $T$ | 1 | 0 |
| $A \ne B$, relation manquante | 5 | 2 |
| $A \ne B$, somme des routes plus petite que $T$ | 117 | 64 |

Les 389 autres cas n’ont pas de boue détectée au degré 2. Ce n’est pas un certificat complet.

**Lecture.** Dans les 66 cas de la dernière colonne, aucune racine n’est ambiguë. Près de la paire, le choix des racines à retourner est unique. Pourtant il y a de la boue. Elle ne vient donc pas des miroirs.

**Mécanisme proposé \[heuristique\].** On déplace un peu les points de $A$. En retournant les mêmes racines, on obtient toujours une fonction jumelle. Mais cette fonction n’est pas toujours une somme de $n$ exponentielles de coefficient 1, donc pas toujours un ensemble de points. Quand elle l’est au premier ordre seulement, il y a de la boue.

## Le jumeau formel

On déplace les points de $A$ selon $a + \varepsilon\delta$. On pose $z = e^{s}$ et on développe en puissances de $\varepsilon$ :

```math
f_\varepsilon=\sum_{a\in A} z^{a}\Bigl(1+\varepsilon s\,\delta_a+\tfrac{1}{2}\varepsilon^2s^2\delta_a^2+\cdots\Bigr)
```

La réflexion, notée par une étoile, change $z$ en $1/z$ et $s$ en $-s$.

**Théorème \[démontré à la main, non relu\].** Supposons $A = PQ$ et $B = PQ^{\ast}$, à une translation près, avec $P$ et $Q$ premiers entre eux.

1. Pour tout déplacement de $A$, la factorisation se relève de façon à avoir $f = P(\varepsilon)Q(\varepsilon)$. La série $g = P(\varepsilon)Q(\varepsilon)^{\ast}$ vérifie $gg^{\ast} = ff^{\ast}$ à tous les ordres. C’est le jumeau formel.
2. Si de plus $A$ et $A^{\ast}$ sont premiers entre eux, toute autre solution partant de $B$ est $gW$, avec $W = 1$ modulo $\varepsilon$ et $WW^{\ast} = 1$.
3. Pour un déplacement linéaire $t$ de $A$ et de $B$, l’homométrie est vraie jusqu’à l’ordre $q$ en $\varepsilon$ exactement quand toutes les équations $P(\ell, j)$ du cône, pour $j \le q$, s’annulent en $t$.

**Preuve.** Le point 1 est le lemme de Hensel. Pour le point 2, les facteurs $P$, $Q$, $P^{\ast}$, $Q^{\ast}$ sont premiers entre eux deux à deux, et l’unicité dans le lemme de Hensel s’applique à $ff^{\ast}$. Pour le point 3, le coefficient de $\varepsilon^{j}$ dans $ff^{\ast} - gg^{\ast}$ est le suivant, où $g$ est ici la somme associée à $B$ déplacé :

```math
\frac{s^j}{j!}\sum_{\ell}P_{\ell,j}(t)\,\bigl(z^{\ell}+(-1)^j z^{-\ell}\bigr)
```

**Conséquence.** Le jumeau existe toujours comme série. Les équations du cône disent jusqu’à quel ordre il reste un ensemble de points.

## Un cas entièrement calculé, à 9 points

$A = \lbrace0, 1, 4, 5, 6, 7, 8, 10, 13\rbrace$ et $B = \lbrace0, 1, 3, 4, 6, 7, 8, 9, 13\rbrace$. $A$ est la somme de $\lbrace0, 1, 6\rbrace$ et $\lbrace0, 4, 7\rbrace$, et $B$ s’obtient en retournant le second. $A$ et son miroir n’ont aucun facteur commun.

- **Route unique**, de dimension 4 dans un espace tangent $T$ de dimension 5. Il y a donc une direction fantôme, donnée par une forme linéaire $w$.
- **Boue \[calcul exact\].** L’idéal des branches est engendré par $w$. L’idéal du cône est $w$ multiplié par les quatre formes linéaires qui s’annulent sur la dilatation de l’ensemble. Une fois la dilatation retirée, il ne manque qu’une relation : $w$ elle-même.
- **Déplacement fantôme.** Les points 6, 8, 10 et 13 de $A$ bougent de $-1$, $-1$, 1, 1. Les points 4 et 13 de $B$ bougent de $-1$ et 1. Les distances coïncident au premier ordre, pas au second.
- **Jumeau exact.** À l’ordre 2, la série jumelle porte des coefficients non nuls aux positions 2, 5, 10, 11 et 12, où $B$ n’a aucun point. Aucune autre solution ne les évite. Le résultat a été obtenu par deux calculs indépendants.

Le reflet d’un ensemble de points laisse donc ici une trace à des endroits vides. C’est ce qui interdit au jumeau d’être un ensemble de points.

**Généralité.** Parmi les 100 cas archivés à une seule route, 60 ont la même forme au degré 2 : toutes les relations quadratiques y sont, sauf celles qu’impose la dilatation. Dans les 40 autres, il manque davantage de relations.

## Lecture en diffraction

Pour $s$ imaginaire pur, $f(s)$ est l’amplitude diffractée au loin par les points de $A$, et $f(s)\cdot f(-s)$ est l’intensité. Deux ensembles homométriques donnent la même figure.

On a déformé la paire à 9 points d’une petite quantité $\varepsilon$, puis comparé les deux figures par simulation. L’intensité maximale vaut 81.

| Direction | Écart à $\varepsilon = 0$,01 | Écart à $\varepsilon = 0$,1 | Croissance mesurée |
| --- | --- | --- | --- |
| Route | nul | nul | aucune |
| Fantôme | 0,071 | 6,5 | comme $\varepsilon^{2}$ |
| Un seul point déplacé | 0,32 | 4,8 | comme $\varepsilon$ |

Sur 200 directions tirées au hasard, l’écart croît toujours à peu près comme $\varepsilon$. La direction fantôme se distingue donc par un écart du second ordre, ce qui découle directement des équations du cône.

**Effet sur une mesure \[simulation idéale, bruit de comptage seul\].** À $\varepsilon = 0$,01, distinguer les deux objets à 5 écarts-types demande environ 1,9 million de photons dans la direction fantôme, contre 100 000 pour un point déplacé. À $\varepsilon = 0$,1, l’avantage disparaît presque : 2 000 contre 1 200.

**Portée.** Ce modèle est la diffraction lointaine de points identiques sur une droite. Il ne dit rien de la propagation, des équations de Maxwell ni d’effets quantiques.

## La clé : des moments aux distributions

On déplace les points. Pour chaque distance $\ell$, on regarde à quelle vitesse changent les paires de points qui sont à cette distance, dans $A$ puis dans $B$. Cela donne deux listes de $m$ nombres, où $m$ est la multiplicité de $\ell$.

| Condition, pour toute distance $\ell$ | Objet correspondant |
| --- | --- |
| mêmes moyennes | espace tangent $T$, ordre 1 |
| mêmes moyennes et variances | ordre 2 |
| mêmes moments jusqu’au rang $q$ | ordre $q$ |
| mêmes listes | route |

**Loi d’exposition \[démontré\].** Une direction de $T$ qui n’est sur aucune route est trahie au plus tard à l’ordre $m$, la plus grande multiplicité d’une distance.

**Preuve.** Le coefficient d’ordre $j$ de l’écart fait intervenir, pour chaque $\ell$, la différence des sommes de puissances $j$-ièmes des deux listes. Si elles coïncident pour $j = 1$, …, $m$, les identités de Newton montrent que les deux listes sont égales. La direction est alors sur une route. ∎

Pour $m = 2$, c’est le noyau du lemme N, déjà formalisé dans le dépôt : deux paires de même somme sont séparées par leurs carrés, ou bien sont égales.

**Portée.** Cette loi unifie les routes et les fantômes. Elle ne donne pas la taille de la boue. Celle-ci dépend de l’idéal engendré par ces moments, pas seulement de ses solutions.

### Vérification sur les 638 cas

On demande à quel ordre toutes les directions fantômes sont éliminées, y compris à coordonnées complexes.

| Ordre suffisant | Cas |
| --- | --- |
| 2 | 624 |
| 3 | 3 |
| calcul interrompu | 11 |

Les trois cas d’ordre 3 sont des ensembles symétriques comparés à eux-mêmes : $\lbrace0,1,3,4,5,6,9\rbrace$, $\lbrace0,1,2,4,6,7,8,10\rbrace$ et $\lbrace0,1,3,4,5,6,7,10\rbrace$.

**Exemple exact d’ordre 3.** Pour $A = B = \lbrace0,1,2,4,6,7,8,10\rbrace$, on déplace $A$ de $(0, 0, -1, -1, -2, 1, -1, 0)$ et $B$ de l’opposé. Les moyennes et les variances coïncident, pas les troisièmes moments. En simulation, l’écart entre les figures de diffraction croît comme $\varepsilon^{3}$ (pente mesurée 2,99).

### Deux produits qui ne s’entendent pas

Mesurer les distances utilise le produit de convolution, celui des polynômes. Être un ensemble de points se lit sur l’autre produit, coefficient par coefficient : un ensemble vérifie $A \cdot A = A$. Déplacer les points, c’est multiplier chaque coefficient par une fonction $\delta$. Cette opération respecte la convolution quand $\delta$ est additive. Les routes sont les déplacements additifs sur les facteurs $P$ et $Q$. Les fantômes sont ceux qui ne le sont pas, mais dont les défauts se compensent au premier ordre.

## Et avec une mesure quantique ?

On compare trois façons de distinguer les deux jumeaux déformés, photon par photon. Le tableau donne le nombre approximatif de photons pour 1 % d’erreur. Le plus grand déplacement d’un point est 0,02.

| Mesure | 9 points, ordre 2 | 8 points, ordre 3 |
| --- | --- | --- |
| Intensité seule | 45 millions | 11 milliards |
| Avec une référence connue (holographie) | 87 | 21 000 |
| Limite quantique | 9 | 2 100 |

Pour les 8 points, les deux objets sont identiques à $\varepsilon = 0$. Le nombre de photons croît alors comme $1/\varepsilon^{5}$ avec l’intensité seule, et comme $1/\varepsilon^{2}$ avec la référence ou à la limite quantique. Pour les 9 points, les deux objets diffèrent dès $\varepsilon = 0$ : avec la phase, le nombre de photons ne dépend presque plus de $\varepsilon$.

**Lecture.** C’est l’accès à la phase qui supprime le fantôme. Une référence classique suffit à obtenir la bonne loi. La limite quantique n’apporte ici qu’un facteur constant, d’environ 10, par rapport à la référence choisie, qui n’a pas été optimisée.

**Précision de vocabulaire.** Un fantôme ne cache pas le mouvement des points : la figure de chaque objet change en général dès l’ordre 1. Il cache la différence entre les deux jumeaux.

**Pourquoi $1/\varepsilon^{5}$ et non $1/\varepsilon^{6}$ ?** L’écart entre intensités est bien d’ordre 3. Mais la figure a six zones exactement noires, où un photon reçu renseigne davantage. Avec un fond lumineux de 5 %, la pente mesurée passe de 5,0 à 5,9.

## En dimension 2 et 3

Un ensemble de points entiers de dimension $d$ donne un polynôme à $d$ variables. Les équations sont les mêmes, avec des vecteurs de différence à la place des distances orientées.

**Théorème de rigidité \[démontré à la main, non relu\].** Soit $A$ un ensemble fini de $Z^{d}$, dont le polynôme est irréductible et qui n’est pas symétrique par rapport à un point. Alors, à translation et miroir près :

1. $A$ n’a pas de jumeau (fait classique) ;
2. $A$ n’a pas de fantôme : si deux déplacements de $A$ gardent les mêmes vecteurs de différence au premier ordre, ils sont égaux ;
3. le cône au point $(A, A)$ n’a pas de boue.

**Preuve du point 2.** Soit $D$ la différence des deux déplacements, placée sur les points de $A$. La condition d’ordre 1 s’écrit $D A^{\ast} = A D^{\ast}$. Comme $A$ est irréductible et n’est pas associé à $A^{\ast}$, $A$ divise $D$. Les points de $D$ sont parmi ceux de $A$, donc $D$ est un multiple constant de $A$ : c’est une translation. Le point 3 suit, car l’espace tangent est alors la route elle-même. ∎

**Mesures sur des ensembles tirés au hasard** (10 points dans environ 120 cases, 3 000 tirages par dimension) :

| Dimension | Irréductibles | Sans fantôme |
| --- | --- | --- |
| 1 | 1 934 | 3 000 |
| 2 | 2 999 | 3 000 |
| 3 | 3 000 | 3 000 |

**Où les fantômes survivent.**

- **Objets symétriques par rapport à un point.** Le croisement entre copie et miroir existe en toute dimension. Exemple calculé en $3D$ : 6 points, écart en $\varepsilon^{2}$ entre les deux figures.
- **Objets décomposables, $A = U + V$.** Avec $U$ et $V$ de 3 points, des fantômes supplémentaires apparaissent dans 252 jumeaux sur 2 856 en $1D$, 29 sur 3 628 en $2D$, et 0 sur 3 864 en $3D$. Ces tirages se font dans de petites boîtes ; ils ne prouvent pas l’absence en $3D$.

## Boue muette et boue coûteuse

**Hypothèse testée.** La présence de boue suffirait à prédire le coût d’une mesure. **Elle est réfutée.**

Test : deux sources identiques et floues qui se rapprochent, à $\pm x$ du centre. Les invariants sont les produits des coordonnées de $x$. Il n’y a pas de boue en dimension 1, il y en a en dimensions 2 et 3. Pourtant, le nombre de photons nécessaires croît comme $1/\varepsilon^{4}$ dans les trois cas (simulation).

**Pourquoi.** Les équations manquantes sont les $x_{i}y_{j} - x_{j}y_{i}$. Elles sont déjà contrôlées par la mesure, grâce à une identité exacte :

```math
\|xx^{T}-yy^{T}\|^2=\|xy^{T}-yx^{T}\|^2+(|x|^2-|y|^2)^2
```

**Le bon critère.** Soit $I$ l’idéal des équations, $J$ celui des branches, et $\bar{I}$ la clôture intégrale de $I$ : les fonctions contrôlées en taille par celles de $I$.

- **Boue muette :** $J$ est contenu dans $\bar{I}$. Les relations manquent dans l’algèbre, mais ne coûtent rien à la mesure.
- **Boue coûteuse :** $J$ n’est pas contenu dans $\bar{I}$. Une petite erreur de mesure laisse passer une erreur bien plus grande.

Le lien entre clôture intégrale et inégalités de ce type est classique (Lejeune-Jalabert et Teissier). Le rapport entre les deux tailles est un exposant de Łojasiewicz.

**Proposition \[démontrée à la main, non relue\].** La boue des ensembles symétriques, dans le cas $I = I_{0}$, est muette, en toute dimension $m$.

**Preuve.** $I$ est engendré par les $u_{i}v_{j} + u_{j}v_{i}$ et $J$ par les $u_{i}v_{j}$. Le long d’un arc, soient a et $b$ les ordres de $u$ et $v$, et $u_{0}$, $v_{0}$ leurs termes dominants, non nuls. Le produit symétrique de deux vecteurs non nuls n’est pas nul. L’un des $u_{i}v_{j} + u_{j}v_{i}$ est donc exactement d’ordre $a + b$, comme $J$. Le critère valuatif donne $J$ contenu dans $\bar{I}$. ∎

**À l’opposé, la boue des fantômes est coûteuse.** Quand la somme des routes ne remplit pas $T$, une direction fantôme donne un arc où $J$ est d’ordre 1 et $I$ d’ordre $q \ge 2$. Dans le cas à 9 points, le rapport entre l’erreur sur $w$ et l’erreur de mesure est multiplié par 10 chaque fois que la taille est divisée par 10 (valeurs médianes 0,9, 8,7 et 86,6).

## Le tri des 638 cas

| Nature | Symétriques comparés à eux-mêmes $(A = B)$ | Vrais jumeaux $(A \ne B)$ | Total |
| --- | --- | --- | --- |
| Sans boue | 25 | 363 | 388 |
| Boue muette | 60 | 3 | 63 |
| Boue coûteuse | 1 | 182 | 183 |
| Non tranché | 0 | 4 | 4 |

Ce corpus a été choisi, pas tiré au hasard. Ces proportions ne s’extrapolent pas.

**Certificats utilisés \[calcul exact\].**

- **Sans boue :** égalité des idéaux $I$ et $J$. Avec deux routes dont la somme remplit $T$, $J$ est engendré en degré 2 et il suffit de comparer les relations quadratiques.
- **Boue muette, deux routes :** les équations quadratiques ont les mêmes solutions, même complexes, que les routes. L’argument des arcs donne alors $J$ contenu dans la clôture intégrale de $I$.
- **Boue muette, trois routes ou plus :** égalité $I\cdot J = J^{2}$, qui entraîne la même conclusion.
- **Boue coûteuse, 182 cas :** la somme des routes ne remplit pas $T$. Il existe une direction fantôme.
- **Boue coûteuse, 1 cas :** la paire à 16 points $\lbrace0,2,3,7,9,10,11,12,14,15,17,18,19,20,23,28\rbrace$ et $\lbrace0,2,3,5,7,8,10,11,12,13,16,17,19,20,21,28\rbrace$. La somme des routes remplit $T$. Mais il existe un sous-espace de dimension 3 de la première route, où aucune autre route ne passe au point général, et où les équations n’ont que le rang 1 au lieu de 2.

**Une équivalence tentante, réfutée.** On aurait pu croire que la boue est coûteuse exactement quand la somme des routes ne remplit pas $T$. Le cas à 16 points montre que non : un fantôme peut n’apparaître qu’après un premier déplacement le long d’une route.

**Cas non tranchés.** Quatre paires ayant de 7 à 16 routes, où le calcul dépasse le temps alloué. Une recherche locale n’a rien trouvé, mais elle avait aussi manqué le cas à 16 points ci-dessus : elle ne prouve donc rien.

## Le nombre de points et les nombres premiers

Si $A = PQ$, le nombre de points est $n = P(1)\cdot Q(1)$, car $A(1)$ compte les points. Pour passer au jumeau, on retourne $Q$.

**Conséquence \[démontré\].** Si $n$ est premier, l’un des deux facteurs vaut $\pm1$ en $z = 1$. Comme il a plus d’un terme, il a forcément un coefficient négatif : $A$ n’est pas une somme $U + V$ de deux ensembles d’au moins 2 points. Si $n$ est composé, cette construction simple redevient possible.

**Vérification exhaustive, diamètre au plus 20.** On compte les paires de jumeaux par nombre de points.

| Points | Jumeaux |
| --- | --- |
| 6 | 7 |
| 7 (premier) | 21 |
| 8 | 37 |
| 9 | 287 |
| 10 | 145 |
| 11 (premier) | 112 |
| 12 | 327 |
| 13 (premier) | 62 |
| 14 | 35 |
| 15 | 71 |
| 16 | 2 |

Pour $n = 7$, 11 et 13, les 195 paires ont bien un facteur de valeur $\pm1$. Les effectifs dépendent aussi du diamètre limité, surtout pour les grands $n$.

**À propos des 16 points.** Les jumeaux du corpus de 638 cas ont seulement 9, 12, 15 ou 16 points. Le nombre 16 y est donc la taille maximale, pas une valeur singulière démontrée.

## Le cube des reflets

Si $A$ a $r$ facteurs que l’on peut retourner indépendamment, tous distincts, les choix forment les sommets d’un hypercube de dimension $r$. Le miroir relie deux sommets opposés. Il y a donc au plus $2^{r-1}$ ensembles différents à isométrie près. La plupart des sommets ne sont pas des ensembles de points en général.

**Exemple complet, $r = 3$ \[calcul exact\].** Pour 14 points et un diamètre d’au plus 26, un seul groupe compte plus de deux ensembles :

- $\lbrace0, 1, 3, 4, 5, 8, 10, 11, 13, 14, 15, 20, 22, 26\rbrace$
- $\lbrace0, 1, 3, 4, 7, 9, 10, 11, 12, 14, 16, 21, 22, 26\rbrace$
- $\lbrace0, 1, 5, 10, 11, 12, 13, 15, 17, 19, 20, 22, 23, 26\rbrace$
- $\lbrace0, 1, 7, 9, 11, 12, 13, 16, 18, 19, 21, 22, 23, 26\rbrace$

Le premier se factorise en un palindrome, $x^{2} + 1$, et trois facteurs retournables :

```math
(x^2+1)\,(x^3-x^2+1)\,(x^9-x^6+1)\,(x^{12}+x^{11}+x^8+x^5+x^4+x+1)
```

Les huit sommets du cube donnent tous des ensembles de points. Ils se regroupent par diagonales en quatre ensembles différents, qui sont exactement ceux de la liste.

## Ce qu’il faudrait démontrer

1. Faire relire le théorème du jumeau formel et le formaliser en Lean.
2. Relier la taille de la boue (le module $J/I$ entier) à cette perte d’ordre, au-delà des déplacements linéaires.
3. Expliquer les 2 paires sans racine ambiguë où les routes remplissent $T$ mais où une relation manque.
