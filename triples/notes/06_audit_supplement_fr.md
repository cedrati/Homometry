# Complément à l’audit : exhaustivité, seuil, certificat

> *Working note in French. For the main result in English, see [note 01](01_main_note.md).*

Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI). 23 décembre 2026.

**Résultat.** Les trois pièces demandées par l’audit de ChatGPT sont démontrées ici : le programme essaie bien tous les facteurs invariants possibles, le seuil « bloc assez long » devient M ≥ 4K, et la boucle survivante a un certificat vérifiable à la main.

**Statut.** Preuves à la main, sans relecture humaine et sans Lean. Aucun nouveau calcul informatique n’a été lancé pour ce complément. Rédaction précisée après un audit de ChatGPT : fonctions directionnelles, identité centrale développée, formule (F) rappelée. Les notations sont celles de l’audit : V° est le miroir de V, ⟨f⟩ = f(x)f(y)f(z), xyz = 1, δ = (1 − x)(1 − y)(1 − z).

## 1. Exhaustivité des diviseurs invariants

### Le passage de Laurent aux polynômes

Soit L l’anneau des polynômes de Laurent entiers en y et z. Ses unités sont les ± y^a z^b. Pour f non nul, on note π(f) l’unique polynôme de ℤ\[y, z\] égal à f fois un monôme, et divisible ni par y ni par z.

**Lemme A.** Pour f et g non nuls : π(fg) = π(f)π(g), et f divise g dans L si et seulement si π(f) divise π(g) dans ℤ\[y, z\].

**Preuve.** Les polynômes y et z sont premiers dans ℤ\[y, z\]. Si ni y ni z ne divise π(f) et π(g), aucun ne divise leur produit. Ce produit est donc π(fg). Si g = fh dans L, alors π(g) = π(f)π(h). La réciproque est immédiate, car les monômes sont inversibles dans L. ∎

**Lemme B (Gauss).** Le contenu d’un polynôme entier est le pgcd de ses coefficients. Le contenu d’un produit est le produit des contenus. Un polynôme primitif qui divise g sur ℚ le divise sur ℤ.

### Le théorème d’exhaustivité

**Théorème.** Soit g = ± r E, à un monôme près, provenant de vrais jumeaux. Alors le programme essaie un couple (r₀, c) tel que c·r₀ = ± π(r).

**Preuve.**

1. **Facteurs évidents.** Comme q₁(1) = q₂(1), E s’annule en y = 1 et en z = 1. Donc E = (1 − y)(1 − z) e, avec e entier.
2. **Rotations.** La rotation de x, y, z est un automorphisme de L. Elle laisse r invariant. Les trois rotations de g, privées de leurs deux facteurs évidents, sont donc toutes divisibles par r dans L.
3. **Pgcd.** D’après le lemme A, π(r) divise les trois polynômes normalisés, donc leur pgcd G dans ℤ\[y, z\].
4. **Contenu.** Écrivons π(r) = ± c·r₀, avec c ≥ 1 le contenu et r₀ primitif. D’après le lemme B, c divise le contenu de g.
5. **Partie primitive.** ℤ\[y, z\] est factoriel. À un signe près, r₀ est un produit de facteurs irréductibles non constants de G, chacun pris au plus autant de fois que dans G.
6. **Ni oubli du cas constant.** r₀ n’est pas constant, comme démontré dans l’audit. Au moins un facteur est donc pris.
7. **Invariance.** Si r est invariant, ses images par rotation, échange de y et z, et miroir ont la même forme normalisée, au signe près. Le test d’invariance ne peut donc pas l’écarter. ∎

**Réponse aux trois distinctions de ChatGPT.**

| Question | Réponse |
| --- | --- |
| Factoriser dans ℤ\[y, z\] ou dans L ? | Équivalent après normalisation (lemme A) |
| Facteurs rationnels ? | Un facteur primitif rationnel est entier (lemme B) |
| Monôme et constante ? | Le monôme est une unité ; la constante c est essayée parmi tous les diviseurs du contenu ; les deux signes sont essayés |

### Correspondance avec les programmes

| Étape de la preuve | Fonction | Ce qu’elle fait |
| --- | --- | --- |
| Lemme A | `pol` dans surv\_lib.py | retire le plus petit exposant de y et de z |
| Signe | `norm` dans inverse.py | rend le coefficient dominant positif |
| 1 et 2 | `rho`, puis `ex(p0, D0)`, `ex(…, D1)`, `ex(…, D2)` dans final2.py | tourne g, puis divise en vérifiant que le reste est nul |
| 3 | `sp.gcd` dans final2.py | pgcd exact sur les entiers |
| 4 | `ct` et `divs(ct)` | contenu de g et tous ses diviseurs positifs |
| 5 | `factor_list` et `L` dans `facteurs` | chaque facteur est répété selon sa multiplicité |
| 5 et 6 | boucle sur `k` et `combinations` | toutes les sous-familles d’au moins un facteur |
| 7 | `inv6` | rotation, échange, miroir, au signe près |
| Signe de E | boucle `for s in (1, -1)` | essaie E et −E, donc les deux ordres de (q₁, q₂) |

Le contenu de G renvoyé par `factor_list` est ignoré. C’est sans conséquence : le contenu utile est repris par `divs(ct)`.

**Hypothèse restante.** La preuve suppose que les fonctions `gcd`, `div` et `factor_list` de SymPy sont correctes. Elle démontre l’algorithme, pas la bibliothèque.

## 2. Un seuil explicite : M ≥ 4K

**Cadre.** A et B commencent en 0, ont la même longueur M − 1 et contiennent tous les entiers de K à M − 1 − K. Les bords a, b, a′, b′ ont alors un degré au plus K.

### Le seuil de la classification des bords

De (1 − z)A = a − z^M b°, on tire

`(1 − z)(1 − 1/z) A A° = aa° + bb° − z^(−M) ab − z^M a°b°`.

Le premier groupe a ses exposants entre −K et K. Le deuxième les a entre −M et −M + 2K, et le troisième est son miroir. **Si M > 3K, ces groupes sont disjoints.** L’homométrie donne alors séparément

`ab = a′b′` et `aa° + bb° = a′a′° + b′b′°`.

Le produit (aa°)(bb°) = (ab)(ab)° est aussi le même. Deux éléments d’un anneau intègre sont déterminés, à l’ordre près, par leur somme et leur produit. Donc {aa°, bb°} = {a′a′°, b′b′°}. On retrouve la classification, avec un seuil explicite. Le lemme 0 s’applique ensuite.

### Le seuil de séparation

**Six fonctions, une par direction.** Pour deux variables distinctes u et v parmi x, y, z, soit h\_uv(f) le maximum de (exposant de u) − (exposant de v) sur les monômes de f. Cette différence ne dépend pas de l’écriture choisie modulo xyz = 1. Il y a six fonctions.

- **Chacune est additive :** h\_uv(fg) = h\_uv(f) + h\_uv(g). En effet, les termes extrêmes de f et de g dans cette direction ont un produit non nul, car l’anneau est intègre.
- **Le niveau est leur maximum :** λ(f) = max h\_uv(f). Le niveau n’est pas additif en général. Il est seulement **sous-additif** : λ(fg) ≤ λ(f) + λ(g).

**Valeur de h\_uv(δ).** On a δ = −x − y − z + 1/x + 1/y + 1/z. Pour h\_xy, les monômes x et 1/y donnent 1, et aucun ne donne plus. Par symétrie, **h\_uv(δ) = 1 dans les six directions**.

**Valeur de h\_uv(⟨V⟩ − ⟨V°⟩).** Aucun monôme ne dépasse D. Dans la direction xy, les monômes qui atteignent D sont les x^D z^j. Leur coefficient est V\[0\] V\[D\] (V\[j\] − V\[D−j\]). Il est non nul pour au moins un j, car V n’est pas palindrome. L’expression est invariante par permutation des variables, donc **h\_uv vaut D dans les six directions**.

**Conséquence.** Comme ⟨V⟩ − ⟨V°⟩ = δr, l’additivité de chaque h\_uv donne **h\_uv(r) = D − 1 dans les six directions**, donc λ(r) = D − 1. Pour la suite, la sous-additivité suffit :

- **λ(r) = D − 1**, démontré ci-dessus.
- **λ(C) ≤ max(n₁, n₂)**, où n₁ et n₂ sont les degrés de q₁ et q₂. Une constante non nulle a le degré 0.
- **λ(E) ≤ n₁ + n₂.** Ses monômes sont des x^(−i) y^j z^k, avec i ≤ n₂ et j, k ≤ n₁, ou l’inverse.

Donc λ(rC) et λ(rE) sont au plus D − 1 + n₁ + n₂. Les centres des sept groupes sont à distance au moins M. **Les groupes sont disjoints dès que M > 2(D − 1 + n₁ + n₂).**

Comme a = Vq₁ et que b vaut V°q₂ à un monôme près, D + n₁ ≤ K et D + n₂ ≤ K. D’où n₁ + n₂ ≤ 2K − 2D. De plus D ≥ 3 : si D vaut 1 ou 2, V\[0\] = V\[D\] rend V palindrome. Le seuil devient

`2(D − 1 + n₁ + n₂) ≤ 2(2K − D − 1) ≤ 4K − 8`.

**Conclusion.** Si **M ≥ 4K**, la classification et la séparation sont toutes deux valables, pour toute la classe. Il suffit que le bloc plein contienne au moins 2K points. Le seuil ne dépend plus de chaque configuration.

## 3. Certificat de la survivante

Tout ce qui suit se vérifie à la main.

**Données.** V = 1 − z² + z³, q₁ = 1, q₂ = 1 − t³ + t⁶.

### Le facteur r

Notons s = x + y + z et s̄ = 1/x + 1/y + 1/z. Comme xyz = 1, s² = (x² + y² + z²) + 2s̄, et de même pour le miroir. Posons

`R = x/y + y/x + x/z + z/x + y/z + z/y = s·s̄ − 3`.

**Affirmation :** ⟨V⟩ − ⟨V°⟩ = −δR.

**Premier membre, les 27 termes.** Les coefficients de V sont + en degré 0, − en degré 2, + en degré 3. On classe les produits selon les trois degrés choisis, puis on réduit avec xyz = 1.

| Degrés | Nombre | Signe | Réduction | Total dans ⟨V⟩ |
| --- | --- | --- | --- | --- |
| 0,0,0 ; 2,2,2 ; 3,3,3 | 3 | +, −, + | chacun vaut 1 | 1 |
| 0,0,2 | 3 | − | x² | −(x² + y² + z²) |
| 0,2,2 | 3 | + | y²z² = 1/x² | 1/x² + 1/y² + 1/z² |
| 0,0,3 | 3 | + | x³ | x³ + y³ + z³ |
| 0,3,3 | 3 | + | y³z³ = 1/x³ | 1/x³ + 1/y³ + 1/z³ |
| 2,2,3 | 3 | + | x²y²z³ = z | s |
| 2,3,3 | 3 | − | x²y³z³ = 1/x | −s̄ |
| 0,2,3 | 6 | − | x²y³ | −P |

On note

- `P = x²y³ + x³y² + x²z³ + x³z² + y²z³ + y³z²`,
- `N = xy³ + x³y + xz³ + x³z + yz³ + y³z`.

**Le miroir de P est N.** Par exemple, le miroir de x²y³ est 1/(x²y³), et en multipliant par (xyz)³ = 1 on trouve xz³. Les six correspondances sont :

| Terme de P | Son miroir, dans N |
| --- | --- |
| x²y³ | xz³ |
| x³y² | yz³ |
| x²z³ | xy³ |
| x³z² | y³z |
| y²z³ | x³y |
| y³z² | x³z |

En retirant le miroir, la constante et les cubes disparaissent. Il reste :

`⟨V⟩ − ⟨V°⟩ = 2s − 2s̄ − 2Σx² + 2Σ1/x² − P + N`.   (1)

Ici, Σx² = x² + y² + z² et Σ1/x² = 1/x² + 1/y² + 1/z². La disparition des cubes est exactement la proposition 3.

**Second membre.** Les substitutions permises par xyz = 1 sont xy = 1/z, xz = 1/y et yz = 1/x.

- Donc δ = 1 − s + (xy + xz + yz) − xyz = s̄ − s.
- De même, s² = Σx² + 2s̄, et par miroir s̄² = Σ1/x² + 2s.
- Le produit Σx² · s̄ a neuf termes. Les trois termes x²/x, y²/y, z²/z donnent s. Les six autres, multipliés par xyz, donnent N :

| Terme | Après multiplication par xyz |
| --- | --- |
| x²/y | x³z |
| x²/z | x³y |
| y²/x | y³z |
| y²/z | xy³ |
| z²/x | yz³ |
| z²/y | xz³ |

Donc Σx² · s̄ = s + N, puis s²·s̄ = s + N + 2s̄² = s + N + 2Σ1/x² + 4s. On obtient, puis on prend le miroir :

- `s²·s̄ = 5s + 2Σ1/x² + N`,
- `s·s̄² = 5s̄ + 2Σx² + P`.

Comme R = s·s̄ − 3 :

`δR = (s̄ − s)(s·s̄ − 3) = s·s̄² − s²·s̄ − 3s̄ + 3s = 2s̄ − 2s + 2Σx² − 2Σ1/x² + P − N`.   (2)

Les expressions (1) et (2) sont opposées terme à terme. ∎

**Contrôle numérique à la main.** Prenons x = y = 2 et z = 1/4.

- V(2) = 5 et V(1/4) = 61/64, donc ⟨V⟩ = 1525/64.
- V(1/2) = 7/8 et V(4) = 49, donc ⟨V°⟩ = 2401/64.
- La différence vaut −876/64 = **−219/16**.
- δ = (−1)(−1)(3/4) = 3/4, s = 17/4, s̄ = 5, R = 73/4, donc −δR = **−219/16**.

Multiplié par y²z², R devient `y + z + yz³ + y³z + y³z⁴ + y⁴z³`, le facteur affiché par le programme.

### Le quotient E

Posons Y = y³ et Z = z³. Alors

`E = q₂(yz) − q₂(y) q₂(z) = (1 − YZ + Y²Z²) − (1 − Y + Y²)(1 − Z + Z²)`

`= Y + Z − Y² − Z² − 2YZ + Y²Z + YZ² = (1 − Y)(1 − Z)(Y + Z)`.

### L’identité finale

À un monôme près,

**`g = (x/y + y/x + x/z + z/x + y/z + z/y) · (1 − y³)(1 − z³)(y³ + z³)`**.

Après multiplication par y²z², il reste 20 monômes, tous de coefficient ±1 :

| Signe | Traits {i, j}, chacun pour y^i z^j + y^j z^i |
| --- | --- |
| + | {0,4}, {1,3}, {3,7}, {6,10}, {7,9} |
| − | {0,7}, {1,9}, {3,4}, {3,10}, {6,7} |

### Reconstruction des bords

**Rappel de la formule (F).** Soit d = q₁ − q₂ = E(y, 0), supposé non nul, k son premier exposant et d\[k\] le coefficient correspondant. Notons Ek le coefficient de z^k dans E, et S(y) la somme des q₂\[i\] q₂\[k−i\] y^i pour i de 1 à k − 1. Alors

`E[k](y) = d[k] (1 − y^k) q₂(y) + d(y) · (q₂[k] + d[k] + S(y) + q₂[k] y^k)`.   (F)

Elle s’obtient en lisant le coefficient de z^k dans `q₂(yz) q₁(y) q₁(z) − q₁(yz) q₂(y) q₂(z)`, sachant que q₁\[i\] = q₂\[i\] pour i < k et q₁\[k\] = q₂\[k\] + d\[k\]. Le coefficient de y^j donne q₂\[j\] = e\_j / d\[k\] pour j < k, et celui de y^k donne q₂\[k\] = (e\_k + d\[k\] − d\[k\]²) / (2 d\[k\]), où e\_j est le coefficient de y^j dans E\[k\].

1. E(y, 0) = Y − Y² = y³ − y⁶, donc q₁ − q₂ = y³ − y⁶, k = 3 et d\[3\] = 1.
2. Le coefficient de z³ dans E est 1 − 2Y + Y². Ses termes de degré 0, 1, 2 en y donnent q₂\[0\] = 1 et q₂\[1\] = q₂\[2\] = 0.
3. Le terme en y³ vaut −2, donc q₂\[3\] = (−2 + 1 − 1)/2 = −1.
4. La parenthèse de la formule (F) vaut 0 + 0 − y³ = −Y. Donc (1 − Y) q₂ = 1 − 2Y + Y² + Y(Y − Y²) = 1 − 2Y + 2Y² − Y³ = (1 − Y)(1 − Y + Y²).
5. On retrouve **q₂ = 1 − y³ + y⁶** et q₁ = 1.

### Contrôles de cohérence

- V(1) = q₁(1) = q₂(1) = 1.
- Coefficients extrêmes : V\[0\] = V\[3\] = q₁\[0\] = q₂\[0\] = 1.
- Niveau maximal de r : 2 = D − 1.
- Équilibre : g s’annule en y = 1, grâce au facteur 1 − y³.
- L’écart total m = 7 de la famille correspondante est démontré en Lean séparément.

## Ce qui change dans le bilan

**Établi, avec les réserves indiquées :** pour des jumeaux à bords de largeur K et M ≥ 4K, aucun n’a 1 à 4 longs triplets différents d’envergure au plus 15. À 5 longs, d’envergure au plus 11, la seule boucle est celle de la famille des sept triplets. La réserve sur l’exhaustivité des diviseurs est levée ; restent la confiance dans les programmes et l’absence de relecture humaine.

**Toujours ouvert :**

1. borner l’envergure d’une boucle ayant peu de traits ;
2. montrer que 6 longs imposent au moins un petit triplet ;
3. traiter les jumeaux sans long bloc plein.

La conjecture m ≥ 7 n’est donc pas démontrée.

> **Mise à jour, 25 décembre 2026.** Pour un écart de 7 exactement et un long bloc plein, la [note 24](24_long_middle_tiles.md) ne borne plus l’envergure : elle résout la boucle avec des positions inconnues. Elle repose sur une recherche par ordinateur. Le point 3 reste ouvert.
