# Théorème du bloc plein

> *Working note in French. For the main result in English, see [note 01](01_main_note.md).*

Dec 22, 2026 · @Olivier Cedrati

Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).

**Résultat.** Si deux ensembles d’entiers ont les mêmes distances et contiennent un long bloc sans trou, leurs triplets coïncident hors d’une zone de bord. Le nombre de triplets différents est borné par la taille des bords, quelle que soit la longueur du bloc.

**Statut.** Le théorème principal est démontré à la main et vérifié en Lean, hors de la CI du dépôt. Les corollaires sont démontrés à la main. Aucune relecture humaine. Une recherche du 22 décembre 2026, limitée à des extraits, n’a trouvé aucun énoncé équivalent. La preuve est élémentaire, donc le résultat peut exister sous une autre forme.

## Énoncé

Soit $S$ un ensemble d’entiers contenu dans $[0, N]$ et contenant tous les entiers de $K$ à $N-K$. On note :

- $D(d)$ le nombre de paires de $S$ à distance $d$ ;
- $T(p, q)$ le nombre de triplets $x$, $x+p$, $x+p+q$ dans $S$.

**Théorème.**

1. Si $p \ge K$ et $q \ge K$, alors $T(p, q) = D(p+q)$.
2. Si $0 \le p \le K$ et $K \le q \le N-2K$, alors la formule suivante est exacte.

```math
T(p,q)+T(q,p)=2\,D(p+q)+D(p)-|S|+p
```

Le second membre ne dépend que des distances. Deux ensembles homométriques de ce type ont donc autant de triplets d’écarts $\lbrace p, q\rbrace$. Les seules exceptions possibles ont un petit écart $p \lt K$ et un autre écart $q \lt K$ ou $q \gt N-2K$.

## Preuve

**Point 1.** Si $x$ et $x+p+q$ sont dans $S$, le point $x+p$ est entre $K$ et $N-K$. Il est donc toujours dans $S$.

**Point 2.** On pose $s = p+q$.

- Parmi les paires $(x, x+s)$, celles dont le point $x+p$ manque sont en nombre $a$. Ce point manquant est au bord gauche, et $a$ = nombre de $x$ de $S$ avec $x+p \lt K$ et $x+p$ hors de $S$.
- De même, celles dont le point $x+q$ manque sont en nombre $b$, le point manquant étant au bord droit. Donc $T(p, q) + T(q, p) = 2D(s) - a - b$.
- Parmi les points $x$ de $S$, ceux pour lesquels $x+p$ n’est pas dans $S$ sont au nombre de $\lvert S\rvert - D(p)$. On les compte par bord : a à gauche, $b + p$ à droite. Donc $a + b = \lvert S\rvert - D(p) - p$.

En reportant, on obtient la formule.

## Extension aux motifs à k points

On garde les mêmes hypothèses sur $S$, avec $K \ge 0$. Un motif est un ensemble $\lbrace0, \ldots, s\rbrace$, et on compte ses copies translatées dans $S$.

**Points intérieurs libres.** Ajouter au motif des points situés à distance au moins $K$ de ses deux bouts ne change pas le nombre de copies. En effet, si $x$ et $x+s$ sont dans $S$, ces points tombent toujours dans le bloc plein.

**Théorème à $k$ points.** On considère un motif $\lbrace0, p, \ldots, s-p', s\rbrace$ avec $0 \le p$, $p' \le K$ et $2K \le s \le N-2K$, dont tous les autres points sont entre $K$ et $s-K$. Le nombre de ses copies, ajouté à celui du motif retourné, vaut :

```math
2D(s)+D(p)+D(p')-2|S|+p+p'
```

Les distances seules déterminent donc ces comptes, quel que soit le nombre de points du motif. L’information nouvelle ne peut venir que de motifs ayant au moins trois points groupés près d’un bout, ou d’étendue presque maximale.

**Preuve.** Les points intérieurs sont libres. Il reste à ôter des $D(s)$ paires celles où le point voisin d’un bout manque. Les deux défauts ne se produisent jamais ensemble, car $s \le N-2K$. Le bilan des bords du théorème précédent conclut.

## Le milieu périodique : le théorème ne s’étend pas

On remplace le bloc plein par un motif répété, par exemple 1110 1110 1110… L’écart entre triplets peut alors grandir avec la longueur.

**Contre-exemple.** Motif 1110, bords de largeur 10, $N = 45 + 12j$. Les deux ensembles ont les mêmes distances :

- $A$ : bord gauche 1010111011, bord droit 0100101001 ;
- $B$ : bord gauche 1010010010, bord droit 1110111001.

| $N$ | Points | Triplets différents |
| --- | --- | --- |
| 45 | 30 | 22 |
| 57 | 39 | 28 |
| 93 | 66 | 46 |
| 189 | 138 | 94 |

L’écart augmente de 6 tous les 12 pas, sur les 13 longueurs calculées.

**Où l’argument casse.** Un triplet formé de deux points au bord et d’un point lointain exige que ce dernier appartienne au motif. Cela dépend de sa position dans la période. Avec un bloc plein, seul compte le nombre de paires au bord, que les distances fixent. Avec une période, leur répartition selon les restes compte aussi, et séparément pour chaque bord.

**Ce que donne la recherche.** Pour les motifs testés de période 2 à 5 et des bords de largeur 10, 144 cas ont été trouvés, sans éliminer les doublons par miroir ou par retournement. Dans 142 d’entre eux, l’écart grandit régulièrement. Les 2 autres sont miroirs l’un de l’autre : motif 110, écart constant de 18, vérifié jusqu’à 97 points.

**Conjecture.** Pour des bords et un motif fixés, et $N$ dans une classe fixée modulo la période, l’écart est finalement constant ou affine en $N$.

## Corollaires

### Une borne indépendante de la taille

Soient $A$ et $B$ homométriques, vérifiant l’hypothèse avec le même $K$, et $N \ge 3K$. Le nombre de triplets de $A$ absents de $B$, comptés avec multiplicité, est au plus $5K^{3}$.

- Il y a au plus $K^{2}/2 + 2K^{2}$ types $\lbrace p, q\rbrace$ exceptionnels.
- Pour chacun, seuls comptent les triplets touchant un bord. Il y en a au plus $2K$ par orientation, donc l’écart est au plus $4K$.
- $A$ et $B$ ont le même nombre total de triplets. L’excès de $A$ vaut donc la moitié de la somme des écarts.

La borne est grossière : les écarts observés sont bien plus petits.

### Un plancher

Si deux ensembles homométriques ne sont pas isométriques, au moins trois triplets diffèrent de chaque côté. Que les triplets ne puissent pas tous coïncider est un théorème de Rautenbach et Triesch (Discrete Mathematics 259, 2002, 331–336).

Chaque distance d’un ensemble à $n$ points appartient à $n-2$ triplets. Les triplets propres à $A$ et ceux propres à $B$ utilisent donc exactement les mêmes distances, avec multiplicité.

- **Un seul triplet** est déterminé par ses trois distances : impossible.
- **Deux triplets.** Un nouveau triplet prend deux distances $x$, $y$ à un ancien $\lbrace x, y, w\rbrace$ et une distance $z$ à l’autre $\lbrace z, u, v\rbrace$. Alors $w$ et $z$ sont $x+y$ et $\lvert x-y\rvert$, dans un certain ordre. Le second nouveau triplet est $\lbrace w, u, v\rbrace$, donc $w$ et $z$ sont aussi $u+v$ et $\lvert u-v\rvert$. Donc $\lbrace u, v\rbrace = \lbrace x, y\rbrace$, et le second nouveau triplet est un ancien : contradiction.

## Ce que montrent les calculs

- La formule a été testée sur 400 ensembles aléatoires, soit 49 772 valeurs, sans échec.
- Sur toutes les paires de bords de largeur $K \le 13$, avec 0 et $N$ dans l’ensemble et $N = 4K$, le plus petit écart est 7. Il est atteint par une seule famille, celle du document « Paires homométriques séparées par sept triplets ».
- Sur quatre familles testées, l’écart ne change pas quand le bloc s’allonge.
- Hors du cadre du bloc plein, l’écart peut descendre à 4, avec 9 points.

| Plus petits écarts trouvés, $K \le 13$ | Nombre de familles |
| --- | --- |
| 7 | 1 |
| 10 | 1 |
| 12 | 12 |
| 15 | 2 |
| 18 | 13 |

## Questions ouvertes

1. Sept est-il le minimum pour toutes les largeurs de bord ? *Mise à jour, 25 décembre 2026 : oui dès 10 points, selon la recherche par ordinateur de la [note 19](19_six_triples.md). La [note 24](24_long_middle_tiles.md) ajoute que seule la famille atteint 7 si le bloc est assez long ; cela repose aussi sur une recherche par ordinateur.*
2. L’écart 3 est-il atteint ? *Mise à jour : non. Le plancher démontré est maintenant 4, en Lean ([note 02](02_at_least_four.md)).*
3. Pour un milieu périodique, quelles conditions sur les bords rendent l’écart constant ?

## Vérification en Lean

Le fichier BlocPlein.lean compile avec Lean 4.37.0 et Mathlib b19a33db, sans `sorry`, avec les seuls axiomes propext, Classical.choice et Quot.sound. Il contient `T_grand` (point 1), `T_petit` (point 2) et `bloc_plein` (égalité pour deux ensembles homométriques), ainsi que interieur\_libre, motif\_grand et motif\_k pour les motifs à $k$ points. La partie sur le milieu périodique est un calcul, pas une preuve. Les corollaires ne sont pas formalisés.
