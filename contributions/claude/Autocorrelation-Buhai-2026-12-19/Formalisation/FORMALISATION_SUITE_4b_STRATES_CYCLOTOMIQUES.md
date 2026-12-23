# Suite 4b : liste complète des strates cyclotomiques de F₁

*Date : 19/12/2026. Complément à la suite 4, §4, question ouverte. Ajout seul.*

## 1. Recherche directe [Calc]

Le script `strates_cyclotomiques.py` cherche, pour chaque n ≤ 120, les couples (u mod n, c mod n) tels que Φ_n divise S(x^u, x^c). Chaque solution est contrôlée exactement par une division euclidienne (sympy `rem`).

| Résultat | Détail |
|---|---|
| Valeurs de n trouvées | uniquement n = 7m, avec 6 couples pour chaque n |
| Forme des couples pour n = 7m | m·(u′, c′) avec c′ ≡ 4u′ (mod 7) |
| Conséquence | ces couples ne sont pas premiers entre eux si m > 1 |

**Pour pgcd(u, c) = 1, seul Φ₇ apparaît** (n ≤ 120).

## 2. Classification exacte des points de torsion [D]

Posons
\[
S(x,y)=(1+x)(1+x^2)+y(1+x+x^2).
\]
Son réseau d'exposants est \(\mathbb Z^2\), car les différences de support engendrent (1,0) et (0,1). S est irréductible dans \(\mathbb Q[x,y]\) : il est linéaire en y et ses deux coefficients \((1+x)(1+x^2)\) et \(1+x+x^2\) sont premiers entre eux.

**Lemme utilisé.** Beukers–Smyth, *Cyclotomic Points on Curves*, §3.4, établit que tout point de torsion d'une courbe irréductible rationnelle de réseau d'exposants plein appartient à l'une de sept courbes auxiliaires :
\[
S(x,-y),\ S(-x,y),\ S(-x,-y),\ S(x^2,y^2),\
S(x^2,-y^2),\ S(-x^2,y^2),\ S(-x^2,-y^2).
\]
Source : https://www.maths.ed.ac.uk/~chris/preprints/beukers_smyth.pdf

La version initiale de cette section ne traitait que quatre auxiliaires ; elle était incomplète. Le script `torsion_S.py` a été corrigé pour calculer exactement les sept résultants \(R_i(x)=\operatorname{Res}_y(S,S_i)\), leurs factorisations dans \(\mathbb Q[x]\), puis les PGCD exacts avec \(\operatorname{Res}_y(S,\Phi_m(y))\). Les sorties complètes sont dans `sortie_torsion_S.txt`.

Les résultants exacts sont :
\[
\begin{aligned}
R_1&=2(x+1)(x^2+1)(x^2+x+1),\\
R_2&=-2x^3(x^2+1),\\
R_3&=2(x^2+1),\\
R_4&=2(x^2+1)(x^2+x+1)\Phi_7(x),\\
R_5&=-2x^3(x^2+1)(x^2+x+1),\\
R_6&=2(x+1)(x^6+x^2+x+1),\\
R_7&=-2x^3(x+1)(x^6+x^5+x^4+1).
\end{aligned}
\]
Les deux facteurs de degré 6 non cyclotomiques sont irréductibles modulo 3, donc irréductibles sur \(\mathbb Q\), et ne sont égaux à aucun polynôme cyclotomique de degré 6. Le facteur x est exclu car nous travaillons dans le tore. Les seuls ordres cyclotomiques possibles pour x sont donc 2, 3, 4 et 7.

Comme S est linéaire en y et que \(1+x+x^2\) ne s'annule pas sur une solution de S dans le tore, y appartient à \(\mathbb Q(x)\). Si x et y sont d'ordres n et m, alors \(\varphi(m)\leq\varphi(n)\). L'inégalité \(\varphi(m)\geq\sqrt{m/2}\) donne \(m\leq2\varphi(n)^2\). Le script teste donc tous les m possibles par des PGCD exacts, sans borne arbitraire.

Le seul couple d'ordres qui subsiste est (7,7), avec PGCD \(\Phi_7(x)\). La division exacte vérifie
\[
(1+x)(1+x^2)+x^4(1+x+x^2)\equiv0\pmod{\Phi_7(x)},
\]
d'où \(y=x^4\). Les points de torsion sont exactement
\[
(\zeta_7^k,\zeta_7^{4k}),\qquad k=1,\ldots,6.
\]

**Conclusion.** Pour \(\gcd(u,c)=1\), la partie cyclotomique de \(S(x^u,x^c)\) est \(\Phi_7\) si \(c\equiv4u\pmod7\), et 1 sinon.

## 3. Ce qui reste hors de portée

Deux questions relèvent de théorèmes de type Schinzel / Bombieri–Zannier, non appliqués ici :

- d'éventuels facteurs **réciproques non cyclotomiques** ;
- un **éclatement** de la partie non cyclotomique de S(x^u, x^c).

Les calculs (u ≤ 40, |c| ≤ 400) n'en trouvent aucun [Calc]. La multiplicité générale de \(\Phi_7\) dans les spécialisations n'est pas établie.


**Référence bibliographique canonique :** Beukers–Smyth, *Cyclotomic points on curves* (2002), registre `BIB-0007`, `BIBLIOGRAPHIE/REGISTRE_NORMALISE.md`. Le §3.4 est la source de la réduction aux sept auxiliaires dans le cas rationnel irréductible à réseau d'exposants plein de rang 2 ; le §3.3 justifie la méthode des résultants. Cette référence ne remplace pas les certificats spécifiques à S présentés ci-dessus.
