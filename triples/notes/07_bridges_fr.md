# Ponts et hypothèses autour des triplets

> *Working note in French. For the main result in English, see [note 01](01_main_note.md).*

Olivier Cedrati, avec Claude (Anthropic) et ChatGPT (OpenAI). 23 décembre 2026.

Tous les ponts solides reposent sur la même situation : on ne mesure que des distances entre points, et deux objets différents peuvent donner les mêmes mesures. Les triplets lèvent alors l’ambiguïté. Aucune nouveauté n’est revendiquée ici : la bibliographie de chaque domaine reste à vérifier.

## 1. Ce que la recherche de ponts a apporté

**Le lemme de parité vaut dans tout groupe commutatif.** Il ne dépend pas de la factorisation $A = PQ$. Pour tout polynôme à coefficients entiers, avec $N(w) = A(w) A(1/w)$ et $A(w)^{2} = A(w^{2}) + 2e(w)$ :

$$A(w)^{2} A(1/w^{2}) + A(1/w)^{2} A(w^{2}) = N(w^{2}) + N(w)^{2} - 4 e(w) e(1/w).$$

Modulo 4, le comptage des triplets est donc fixé par les seules distances. Le cas des entiers est vérifié en Lean. Le cas général suit le même calcul à la main.

**« Au moins 4 » vaut en toute dimension.** On prend des points du plan ou de l’espace, avec les mêmes vecteurs de différence au signe près. Les triplets sont comptés à translation et symétrie centrale près. Une projection bien choisie sur les entiers conserve toutes les différences utiles et ramène au cas de la droite. Cette preuve est faite à la main.

**Généralisation à un nombre premier $p$.** Le même calcul, avec $A(w)^{p} = A(w^{p}) + p\cdot e(w)$, donne :

$$A(w)^{p} A(1/w^{p}) + A(1/w)^{p} A(w^{p}) = N(w^{p}) + N(w)^{p} - p^{2} e(w) e(1/w).$$

Pour $p = 2$, les termes à point répété s’annulent. Pour $p \ge 3$, ce n’est plus vrai : la contrainte modulo $p^{2}$ lie entre elles les configurations de 3 à $p + 1$ points. La section 6 traite le cas $p = 3$.

## 2. Les ponts

| Domaine | Ce qui correspond exactement | Solidité |
| --- | --- | --- |
| ADN, cartes de restriction | Les longueurs de fragments sont les distances entre sites de coupure | Forte, connue |
| Cristallographie | Les intensités de diffraction donnent les distances ; les invariants de phase à trois termes donnent les triplets | Forte, connue |
| Astronomie | La clôture de phase de trois télescopes est la phase de $A(x)A(y)A(z)$, avec $xyz = 1$ | Forte, connue |
| Cryo-microscopie électronique | Le bispectre, moment d’ordre 3, est le même objet | Forte, connue |
| Musique | Deux accords en relation $Z$ ont les mêmes intervalles ; leurs accords de trois notes diffèrent | Forte, sur le cercle |
| Lecture de polymères et de protéines | Les compositions des morceaux sont les différences entre préfixes | Forte, voir section 4 |
| Matériaux désordonnés | Des structures différentes ont la même fonction de paires | Forte, connue |
| Repliement du génome | Les contacts à trois disent plus que les contacts par paires | Moyenne : les sites y sont identifiés |
| Géométrie arithmétique des tenseurs | Objets à trois entrées, périmètres qui s’ajoutent, travail modulo 2 | Faible pour l’instant |
| Exposant $9/4$ des matrices | Aucun lien trouvé avec 9 points et 4 triplets | Coïncidence |
| Codons de l’ADN | Le 3 vient du nombre de mots possibles, pas d’une forme | Coïncidence |

## 3. La musique, un cas testé en entier

Dans la gamme de 12 notes, les accords $\lbrace0, 1, 4, 6\rbrace$ et $\lbrace0, 1, 3, 7\rbrace$ contiennent les mêmes intervalles. Le second contient un accord parfait, $\lbrace0, 3, 7\rbrace$. Le premier n’en contient pas.

Ils diffèrent par 2 accords de trois notes seulement. Sur un cercle, la borne « au moins 4 » est donc fausse.

| Notes dans l’accord | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- |
| Plus petit nombre d’accords de trois notes différents | 2 | 3 | 3 | 3 | 2 |

La parité est respectée par les 23 paires de la gamme, et par les 32 944 paires des cercles de 6 à 22 notes. Sur les cercles de 18, 20 et 21 notes, certaines paires ont même exactement les mêmes triplets : là, il faut mesurer des quadruplets ou davantage. Un ADN circulaire, comme un plasmide, est aussi un cercle.

Sur un cercle, un triplet est un ensemble de trois positions distinctes, considéré à rotation et miroir près. Les intervalles des deux accords sont maintenant comparés exactement, et non par une simple empreinte. Le décompte est inchangé.

## 4. Une conséquence directe pour la lecture de chaînes

On casse une chaîne de lettres en morceaux et on ne lit que la composition de chaque morceau. On associe à chaque début de chaîne le vecteur qui compte ses lettres. La composition d’un morceau est la différence de deux de ces vecteurs. Deux chaînes de mêmes compositions donnent donc deux ensembles homométriques.

D’après la section 1, si ces deux chaînes ne sont ni égales ni renversées l’une de l’autre, elles diffèrent par au moins 4 paires de morceaux voisins. Argument à la main, à relire.

Les vecteurs des débuts de chaîne sont toujours distincts, car chaque lettre ajoutée augmente un compteur. Aucune multiplicité n’est donc perdue.

**Test sur toutes les chaînes de deux lettres, jusqu’à la longueur 14.** Les confusions n’existent qu’aux longueurs 8, 11 et 14.

| Longueur | Points | Paires confondues | Minimum de paires de morceaux voisins différentes |
| --- | --- | --- | --- |
| 8 | $9 = 3 \times 3$ | 1 | 6 |
| 11 | $12 = 3 \times 4$ | 4 | 12 |
| 14 | $15 = 3 \times 5$ | 12 | 12 |

La plus petite confusion est 01001101 et 01101001, déjà donnée par Acharya et ses coauteurs. Ils expliquent pourquoi elle a 9 points : il faut un produit de deux entiers au moins égaux à 3.

**Lien avec la conjecture du 7.** Pour des ensembles quelconques, on a aussi $n = P(1) Q(1)$. Les paires connues avec $m \le 6$ correspondent à $9 = 3 \times 3$. La famille à sept triplets utilise un facteur de somme 1, le polynôme $1 - z^{2} + z^{3}$, ce qui permet toutes les tailles. La conjecture pourrait donc se reformuler ainsi : $m \le 6$ force les deux facteurs à être des ensembles de trois points. C’est une hypothèse, pas un résultat.

## 5. Hypothèses à tester

| Hypothèse | Test qui la ferait tomber |
| --- | --- |
| Moins de 7 triplets différents force 9 points, aussi dans le plan | Une paire du plan avec 10 points ou plus et $m \le 6$ |
| Sur un cercle, deux ensembles de mêmes triplets non congruents ont au moins 6 quadruplets différents. **Réfutée le 25 décembre 2026** : une paire publiée en 2011, sur 36 positions, n’en a aucun ([note 21](21_lengths_only.md)) | Une paire de cercle avec 5 quadruplets différents ou moins |
| La parité peut servir de contrôle d’erreur sur des triplets mesurés | Les erreurs courantes respectent la parité |
| Sur un cercle dont le nombre de positions est premier, $m \ge 4$ | Une paire avec $m \le 3$ sur un cercle premier |
| Le périmètre du polygone de $D$ borne $m$ | Deux paires de même périmètre avec des $m$ très différents |

La quatrième est vraie pour les cercles de 7, 11, 13, 17 et 19 positions. Les cercles de 7 et 11 positions n’ont aucune paire.

## 6. Les quadruplets modulo 9

**Définitions.** Un quadruplet est un ensemble de quatre points distincts de $A$. Son type orienté est la suite $(p, q, r)$ de ses écarts. Son type non orienté identifie $(p, q, r)$ et $(r, q, p)$. On compte avec multiplicité.

**Décomposition exacte.** On développe $A(w)^{3} A(1/w^{3})$. Chaque choix de points $a$, $b$, $c$, $d$, répétitions permises, donne $w^{a + b + c - 3d}$.

| Points distincts | Exposant | Coefficient |
| --- | --- | --- |
| 4 | $a + b + c - 3d$ | 6 |
| 3 | $2a + b - 3c$ | 3 |
| 3 | $b + c - 2a$ | 6 |
| 2 | $3a - 3b$ | 1 |
| 2 | $b - a$ | 3 |
| 2 | $2a - 2b$ | 3 |
| 1 | 0 | 1 |

Les lignes à 1 et 2 points ne dépendent que de la taille et des distances : elles s’annulent entre $A$ et $B$. Les lignes à 3 points restent.

**Résultat 1 (à la main).** On note $Q$ la somme des termes à 4 points, $T_{1}$ et $T_{2}$ celles des deux lignes à 3 points, sans leurs coefficients, miroir compris, pour $A$ moins $B$. Alors $2Q + T_{1} + 2T_{2} \equiv 0 \ \mathrm{modulo}\ 3$, coefficient par coefficient. Si $A$ et $B$ ont les mêmes triplets, alors $Q \equiv 0$ modulo 3.

**Résultat 2 (à la main).** Chaque triplet est contenu dans $n - 3$ quadruplets. Chaque quadruplet contient 4 triplets. Donc, si $m$ triplets diffèrent, au moins $m(n - 3)/4$ quadruplets diffèrent. Avec $m \ge 4$ :

**Deux jumeaux de $n$ points, sur la droite, diffèrent par au moins $n - 3$ quadruplets.**

Le nombre de triplets différents peut rester égal à 7 quand $n$ grandit. Celui des quadruplets différents, lui, grandit toujours.

**Contrôles.** L’identité modulo 9 est vérifiée sur 2 000 polynômes au hasard, sur 554 paires de la droite et sur 80 paires de cercles ayant les mêmes triplets. Sur ces 80 paires, au moins 6 quadruplets diffèrent.

**Résultat négatif.** On espérait que ces relations forcent $n = 9$ quand $m \le 6$. Ce n’est pas le cas. Pour trois configurations avec $m = 4$, aux échelles 1 et 2, les relations modulo 3 sont compatibles avec toutes les tailles de 5 à 30 points. Cette voie ne suffit donc pas pour démontrer le 7.

## Sources

- [Reconstructing sets from interpoint distances](https://archive.dimacs.rutgers.edu/archive/TechnicalReports/abstracts/2002/2002-37.html), Lemke, Skiena et Smith
- [Noisy data make the partial digest problem NP-hard](https://link.springer.com/chapter/10.1007/978-3-540-24698-5_42), Cieliebak, Eidenbenz et Penna
- [Z-relation and homometry in musical distributions](https://hal.archives-ouvertes.fr/hal-00664776), Mandereau et al.
- [String reconstruction from substring compositions](https://arxiv.org/abs/1403.2439), Acharya et al.
- [Geometrical ambiguity of pair statistics](https://arxiv.org/pdf/0908.1366), Jiao, Stillinger et Torquato
- [Invariants in interferometry](https://arxiv.org/abs/2012.05254v3), Thyagarajan et Carilli
- [Projected multi-reference alignment](https://arxiv.org/pdf/2605.25533), Balanov, Katz, Bendory et Edidin
- [Pore-C et les contacts multiples](https://pmc.ncbi.nlm.nih.gov/articles/PMC9489732)
- [Arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/README.md), OpenAI

Ces sources ont été consultées par leurs résumés, pas en entier.
