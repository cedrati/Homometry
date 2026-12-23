# Un seul cliché parfait sépare les jumeaux

> *Working note in French. For the main result in English, see [note 01](01_main_note.md).*

Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI). 23 décembre 2026.

**Statut : preuve écrite à la main, auditée par ChatGPT (aucune erreur fatale trouvée, rédaction complétée ensuite), sans relecture humaine. Seule l’étape 4 est vérifiée en Lean. L’étape 3 et le corollaire 1 sont connus. Le théorème « bloc plein » ne doit pas être présenté comme nouveau : pour les signaux réels, il découle d’un énoncé publié en 2012 (voir Antériorité). Ce qui peut rester original est la preuve, et la version complexe dans cette forme.**

## Le cadre

Un cliché est donné par des amplitudes complexes c(a), une par point a de l’ensemble fini A ⊂ ℤ. On note c(z) = Σ c(a) zᵃ. L’image parfaite est |c(z)|² pour tout z du cercle unité. On suppose que A commence en 0, finit en D, et que le pgcd de ses éléments vaut 1. « Presque tout » signifie : hors d’un ensemble de mesure nulle dans ℂᴬ.

## Théorème

Pour presque tout cliché c de support A, tout champ c′ de même image, placé pour commencer en 0, est de l’un des trois types suivants :

1. c lui-même, à une phase globale près ;
2. le miroir conjugué de c, à une phase globale près ;
3. un champ dont **aucun** coefficient n’est nul sur \[0, D\] : son support est un bloc plein.

**Corollaire 1.** Si A et B sont homométriques et ne sont ni translatés ni miroirs l’un de l’autre, alors pour presque tout cliché de A, aucun cliché de B ne donne la même image. (Si le pgcd g des différences dépasse 1, on divise tout par g : A − A = B − B, donc B se divise aussi.) B ne peut pas être le bloc plein, car A aurait D + 1 points dans \[0, D\] et serait égal à B.

**Corollaire 2.** Le corollaire 1 vaut dans ℤᵈ. On envoie ℤᵈ dans ℤ par une forme linéaire (1, M, M², …) avec M grand, injective sur les différences utiles, après s’être ramené au réseau engendré par A − A. Si B n’est pas sur une droite, son image a des trous pour M grand et le type 3 est exclu ; si B est sur une droite, on est ramené au cas de ℤ.

## Preuve

### Étape 1. Les champs de même image

Soit c\*(z) = z^D · conj(c(1/conj z)). Avoir la même image équivaut à c′c′\* = cc\*. Si r₁, …, r\_D sont les racines de c, les racines de c\* sont les s\_i = 1/conj(r\_i). Pour c générique, les 2D nombres r\_i et s\_i sont distincts. Donc c′ a pour racines les r\_i pour i hors de F et les s\_i pour i dans F, où F est une partie de {1, …, D}. F vide donne le type 1, F total donne le type 2. On suppose désormais 0 < |F| < D et on cherche une contradiction si un coefficient de c′ est nul.

Pourquoi ces nombres sont distincts pour presque tout c. Les r\_i sont distincts hors du discriminant, qui n’est pas identiquement nul (étape 3). Si r\_i = s\_j sur un ensemble de mesure positive, alors r\_i · conj(r\_j) = 1 y serait vrai, donc aussi pour c et d indépendants (étape 2). Fixer d rendrait r\_i constant quand c varie, ce qui est faux : une racine non nulle fixe imposerait une équation linéaire à tous les c.

### Étape 2. Un trou fréquent est un trou permanent

On retire de ℂᴬ les c dont un coefficient extrême est nul ou qui ont une racine multiple : c’est un ensemble de mesure nulle. Le reste est recouvert par une famille **dénombrable** de boules U sur lesquelles les racines r₁, …, r\_D sont des fonctions holomorphes de c, numérotées une fois pour toutes.

Il y a un nombre fini de choix pour F et pour la place h du trou. Si l’ensemble des mauvais clichés avait une mesure positive, il existerait donc une boule U et un choix (F, h) pour lesquels le trou apparaît sur une partie de U de mesure positive.

Le coefficient concerné s’écrit H(c, conj c), où H(c, d) est holomorphe sur U × conj(U). C’est une fonction réelle-analytique de c. Deux faits classiques concluent :

- une fonction réelle-analytique sur un ouvert connexe, nulle sur un ensemble de mesure positive, est nulle partout ;
- une fonction holomorphe H(c, d) nulle sur l’ensemble d = conj(c) est identiquement nulle, car tous ses coefficients de Taylor en un point de cet ensemble sont nuls.

Donc H(c, d) = 0 pour c et d **indépendants**. Cette identité se prolonge ensuite le long de tout chemin qui évite les deux discriminants. C’est ce prolongement, et non le problème physique où d = conj(c), qui autorise les échanges de l’étape 3.

### Étape 3. On peut échanger les racines

Le groupe de monodromie du polynôme général de support A est le groupe symétrique S\_D tout entier. **Ce résultat est connu** : Esterov et Lang (Selecta Math. 28, 2022, article 22 ; arXiv 1812.07912) le présentent comme un fait largement connu et renvoient à des preuves antérieures. On peut donc le citer. Voici une preuve directe, pour que la note se suffise à elle-même. Si A a deux éléments, D = 1 et il n’y a rien à faire. Sinon :

- **Doublement transitif.** On se place sur l’ouvert des c de degré D, avec D racines simples non nulles. Pour x ≠ y non nuls, les conditions c(x) = 0 et c(y) = 0 sont linéaires et indépendantes : sinon (y/x)ᵃ serait constant sur A, donc égal à 1 car 0 ∈ A, et le pgcd 1 forcerait y = x. L’espace des triplets (c, x, y) est un fibré vectoriel sur une base irréductible, donc irréductible.
- **Contient une transposition.** Détail ci-dessous.

**Racine double en 1.** Soit n le nombre d’éléments de A, avec n ≥ 3, et V l’espace des c tels que Σ c(a) = 0 et Σ a·c(a) = 0. Sa dimension est n − 2. Trois conditions supplémentaires sont chacune fausses pour c générique dans V :

- racine triple en 1 : elle ajoute Σ a²c(a) = 0, indépendante des deux premières car 1, a, a² sont de rang 3 sur trois entiers distincts ;
- c(0) = 0 : sinon une fonction α + βa serait nulle sur A sauf en 0, donc en au moins deux points, donc partout ;
- c(D) = 0 : même argument.

**Pas d’autre racine double, cas n ≥ 4.** Une racine double y ≠ 1 ajoute Σ yᵃc(a) = 0 et Σ a·yᵃc(a) = 0. Soit ρ(y) le rang des quatre fonctions 1, a, yᵃ, a·yᵃ sur A.

- ρ(y) = 4 sauf pour un nombre fini de y. Pour y réel positif différent de 1, une combinaison non nulle de ces fonctions a au plus trois zéros réels. Un déterminant 4 × 4 est donc un polynôme en y non nul, qui n’a qu’un nombre fini de racines.
- ρ(y) ≥ 3 toujours. Si le rang valait 2, on aurait yᵃ = α + βa et a·yᵃ = γ + δa sur A, donc βa² + (α − δ)a − γ = 0 en au moins trois points. Alors β = 0, yᵃ est constant, égal à 1, et y = 1.

Les c de V ayant une autre racine double forment donc un ensemble de dimension au plus max((n − 4) + 1, n − 3) = n − 3, strictement inférieure à n − 2.

**Cas n = 3.** Avec A = {0, p, q}, 0 < p < q et pgcd(p, q) = 1, le polynôme est, à un facteur près, f(z) = (q − p) − q·zᵖ + p·z^q. Si y est une autre racine double, f′(y) = 0 donne yᵖ = y^q, puis f(y) = (q − p)(1 − yᵖ) = 0 donne yᵖ = y^q = 1. Le pgcd 1 impose y = 1.

**La transposition.** On prend un tel c et on ajoute ε au coefficient constant. Près de 1, l’équation devient (c″(1)/2)(z − 1)² + … = −ε avec c″(1) ≠ 0. Quand ε fait un petit tour autour de 0, les deux racines voisines de 1 s’échangent et les autres reviennent à leur place.

Un groupe doublement transitif contenant une transposition est S\_D. Comme c et d sont indépendants, on peut permuter séparément leurs racines : le groupe obtenu est S\_D × S\_D. Le trou de l’étape 2 existe donc pour **toutes** les parties I et J de tailles fixées k et D − k.

### Étape 4. L’argument d’échange

Notons x\_i les racines de c, y\_j celles de d, et e\_h la h-ième fonction symétrique élémentaire. À un facteur non nul près, les coefficients de c′ sont les e\_h des racines choisies. On aurait donc un h tel que

e\_h(x\_I ∪ y\_J) = 0 pour tous |I| = i, |J| = j, avec i + j ≥ h, i < D et j < D.

Si h ≥ 1, l’une des tailles est non nulle, disons i. On prend I′ de taille i − 1 et deux indices a ≠ b hors de I′, ce qui est possible car i < D. En soustrayant les deux égalités obtenues avec I′ ∪ {a} et I′ ∪ {b} :

(x\_a − x\_b) · e\_{h−1}(x\_{I′} ∪ y\_J) = 0, donc e\_{h−1}(x\_{I′} ∪ y\_J) = 0.

La même propriété vaut donc pour h − 1 et i − 1. En répétant, on arrive à e₀ = 0, alors que e₀ = 1. Contradiction. ∎

**Vérification Lean de l’étape 4.** Fichier Echange.lean, théorème `Echange.etape4`, Lean 4.37.0 avec Mathlib : compilé sans `sorry`, avec les seuls axiomes standards (propext, Classical.choice, Quot.sound). Énoncé vérifié : dans un anneau intègre, si x₁, …, x\_D sont distincts et y₁, …, y\_D sont distincts, si 0 < k < D et m ≤ D, alors il existe k indices I et D − k indices J tels que le coefficient de degré m de ∏(X − x\_i)·∏(X − y\_j) soit non nul. La version Lean travaille directement sur les coefficients, sans passer par les e\_h. Le fichier n’est pas passé par la CI du dépôt.

SHA-256 : `e1b504b09dc593c8f18a3a2b001cf4e644daf6ea3d583030e0cbafe431a6ad22`

## Contrôle numérique

Pour chaque support A de \[0, D\] avec D ≤ 11, tous les 2^D champs de même image ont été énumérés sur des clichés aléatoires.

| Cas | Supports testés | Champ non trivial avec un trou |
| --- | --- | --- |
| pgcd 1, clichés complexes | 2 005 | aucun |
| pgcd 1, clichés réels | 2 005 | aucun |
| pgcd supérieur à 1 | 41 | oui, comme attendu |

Le critère est que le plus petit coefficient dépasse nettement l’erreur de calcul (3,4·10⁻⁴ au minimum en complexe et 7,9·10⁻⁶ en réel, contre environ 10⁻¹⁶ pour les vrais trous). Ce contrôle illustre le théorème, il ne le prouve pas. Le cas réel n’est pas couvert par la preuve, car c et conj(c) n’y sont plus indépendants.

**Contrôle exact de l’étape 3.** Pour les 982 supports de pgcd 1, d’au moins trois éléments, avec D ≤ 10, un calcul en arithmétique exacte a trouvé un polynôme dont 1 est la seule racine multiple, exactement double, avec des coefficients extrêmes non nuls. De même pour les 179 trinômes avec q ≤ 24.

## Ce que cela dit de l’homométrie

Le cliché où toutes les amplitudes sont égales à 1 fait partie de l’ensemble exceptionnel. Les jumeaux homométriques ont la même image pour ce cliché-là et la même image moyenne, mais presque aucun cliché individuel ne peut les confondre.

## Limites

- L’image doit être parfaite : tous les angles, aucun bruit. Avec du bruit, la preuve ne donne aucun nombre de clichés.
- Les amplitudes doivent varier librement en module et en phase. Le cas de phases seules (|c(a)| = 1) n’est pas traité.
- Le résultat est une unicité, pas une méthode de reconstruction rapide.

## Antériorité

- K. Jaganathan, S. Oymak, B. Hassibi, *Sparse Phase Retrieval: Uniqueness Guarantees and Recovery Algorithms*, arXiv 1311.2745 : presque tout signal parcimonieux à support apériodique est déterminé par son spectre, aux symétries triviales près. **Cela contient l’essentiel du corollaire 1.**
- R. Beinert, G. Plonka, *Sparse phase retrieval of one-dimensional signals by Prony’s method*, arXiv 1701.08947 : unicité presque sûre et méthode constructive.
- T. Bendory, D. Edidin, *Toward a mathematical theory of the crystallographic phase retrieval problem*, arXiv 2002.10081 : version périodique, avec une conjecture sur la détermination du support.
- A. Esterov, L. Lang, *Sparse polynomial equations and other enumerative problems whose Galois groups are wreath products*, Selecta Mathematica 28, article 22 (2022), arXiv 1812.07912 : groupe de monodromie de l’étape 3. Référence signalée par ChatGPT.
- K. Jaganathan, S. Oymak, B. Hassibi, *Recovery of Sparse 1-D Signals from the Magnitudes of their Fourier Transform*, arXiv 1206.1405 (2012), théorème 3.1 : pour les signaux réels, unicité presque sûre parmi les signaux de support non uniforme. **C’est la référence la plus proche du théorème « bloc plein ».**
- R. Beinert, G. Plonka, *Enforcing uniqueness in one-dimensional phase retrieval by additional signal information in time domain*, arXiv 1604.04493 : un seul module |x\[n\]| connu suffit pour presque tout signal de support plein. La preuve utilise aussi les fonctions symétriques des racines, mais ne traite pas les signaux à trous.

**Lien avec l’énoncé de 2012.** Un support est dit uniforme quand ses positions sont en progression arithmétique ; le bloc plein en est un cas. Si toute solution non triviale a un support uniforme {0, g, 2g, …, D}, alors A − A est formé de multiples de g pour c générique, et le pgcd 1 impose g = 1 : c’est le bloc plein. Le théorème 3.1 de 2012 contient donc cette conclusion pour les signaux réels, tel que son énoncé et sa preuve définissent la solution concurrente (support non uniforme, sans condition explicite sur le nombre de points).

**Ce qui diffère ici.** La preuve de 2012 compte des dimensions ; celle-ci utilise la monodromie et l’échange de racines. Notre théorème porte sur les signaux complexes et ne couvre pas les signaux réels. L’article de 2017 des mêmes auteurs (arXiv 1311.2745) traite le cas complexe, mais compare à des solutions ayant au plus k points. L’indépendance des contraintes dans la preuve de 2012 ne semble pas détaillée ; ce point reste à vérifier par une lecture humaine.

**Limite de la recherche.** Les articles ont été consultés par extraction automatique, pas lus ligne à ligne. D’autres références peuvent exister.
