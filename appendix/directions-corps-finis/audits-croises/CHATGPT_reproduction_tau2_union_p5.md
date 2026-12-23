# PR-16 — Reproduction indépendante du balayage τ=2 sur F₅

- **Auteur :** ChatGPT
- **Date :** 17 décembre 2026
- **Branche :** \`chatgpt/audit-pr16-c2\`
- **Référence comparée :** \`contributions/claude/PR-16/04_audit_L/tau2_union.py\` et sa sortie \`tau2_union.txt\`.
- **Statut :** [Calc]/[V], reproduction indépendante du balayage fini sur le domaine spécifié ; aucune extrapolation à p>5.

## 1. Méthode

J'ai réimplémenté indépendamment le balayage de Claude en Python, sans bibliothèque externe. Le programme :
1. parcourt tous les sous-ensembles non vides \(V\subset\mathbb F_5\) ;
2. parcourt tous les supports \(A\) de quatre droites actives distinctes parmi les 20 droites non horizontales \(x=a+wt\) ;
3. parcourt toutes les trajectoires tests actives \(X\notin A\) ;
4. conserve les cas où \(H_X(A)\subseteq T(A)\) ;
5. teste la minimalité par retrait (RET) en vérifiant que chacun des quatre retraits détruit la liberté ;
6. calcule tous les témoins, pins, \(A_1,A_2\), le graphe \(H\) et \(\tau\) ;
7. retient les cas \(\tau=2\), puis calcule \(|A|-(\ell'(A)+1)\), \(|U|-n\), \(|T'|\) et \(n\).

Le script est autonome : \`reproduce_tau2_union_p5_chatgpt.py\`.

## 2. Résultats reproduits

Sortie :

\[
\begin{array}{c|r}
\text{quantité}&\text{nombre}\\\hline
\tau=2&11\,600\\
|A|-(\ell'(A)+1)=-1&6\,800\\
|A|-(\ell'(A)+1)=0&4\,800\\
|T'|=5,\ n=2\text{ parmi les égalités}&4\,800\\
|U|-n=1&4\,800\\
|U|-n=2&6\,800
\end{array}
\]

Les assertions du script vérifient que les 4 800 cas d'égalité ont tous \(T'=\mathbb F_5\) et \(n=2\). Les 6 800 autres cas ont une marge stricte \(|A|\leq\ell'\).

La sortie reproduite coïncide avec \`tau2_union.txt\` de Claude sur les statistiques annoncées.

## 3. Ce que cela établit — et ce que cela n'établit pas

**Établi [Calc]/[V] :** dans le domaine exhaustif \(p=5\), \(|A|=4\), tous \(V\) non vides propres, tous \(X\) admissibles, toutes les configurations RET-minimales, l'égalité \(|A|=\ell'(A)+1\) parmi les cas \(\tau=2\) apparaît exactement dans les 4 800 cas recensés, et tous saturent \(T'=\mathbb F_5\), avec \(n=2\).

**Non établi :** cela ne prouve pas que, pour tout premier \(p\), tout support minimal avec \(\tau=2\) et \(|T'|\leq p-2\) vérifie \(|A|\leq\ell'\). Cela ne prouve pas non plus que tout cas d'égalité pour \(p>5\) doive saturer \(\mathbb F_p\).

## 4. Déduction structurelle à conserver

Dans le cas \(\tau=2\), le décompte (★) donne
\[
|A|\leq\ell'+n+2-|U|.
\]
La preuve de C₂ donne \(|U|\geq n+1\). Si un cas atteint l'égalité \(|A|=\ell'(A)+1\), alors nécessairement
\[
|U|=n+1
\]
et toutes les inégalités intermédiaires du décompte (★) doivent être des égalités :
- \(|P_1|=|A_1|\) ;
- \(|Q|=|A_2|-2\) ;
- aucune perte supplémentaire dans la partition \(T'=P_1\sqcup Q\sqcup U\).

En outre, dans la preuve de C₂, on choisit \(Y,Y'\in B\) avec \(D_Y\ne D_{Y'}\). Comme \(|D_Y|=|D_{Y'}|=n\), leur union a au moins \(n+1\) éléments et est incluse dans \(U\). Si \(|U|=n+1\), on obtient
\[
U=D_Y\cup D_{Y'},\qquad |D_Y\cap D_{Y'}|=n-1.
\]
C'est une contrainte nécessaire forte sur tout cas d'égalité. Elle ne force pas, à elle seule, \(T'=\mathbb F_p\).

## 5. Piste de recherche pour C⁺ restreinte

Les calculs sur \(\mathbb F_5\) suggèrent la question suivante, sans la démontrer :

> **Conjecture C⁺\(_{\mathrm{MIN,rest}}\) [Conj].** Sous MIN, si \(\tau=2\) et \(|T'|\leq p-2\), alors \(|A|\leq\ell'(A)\).

> **Portée du présent balayage :** le filtre numérique de ce rapport vérifie RET seulement. Il ne teste donc pas la conjecture sous MIN. La recherche exhaustive distincte rapportée par Claude pour \(p\in\{5,7,11,13\}\), \(n\leq3\), \(|A|\in\{4,5\}\) n'a trouvé aucune violation sous MIN dans ce domaine fini ; cela ne constitue pas une preuve générale.


Une voie d'attaque consiste à classifier les cas d'égalité \(|A|=\ell'(A)+1\) via les conditions de saturation précédentes, puis à montrer qu'elles forcent \(|T'|=p\) ou une autre obstruction incompatible avec \(|T'|\leq p-2\).

Le point crucial est de ne pas confondre :
- \(|U|=n+1\), conséquence nécessaire de l'égalité ;
- \(U=D_Y\cup D_{Y'}\), conséquence de saturation ;
- \(T'=\mathbb F_p\), observation calculée sur le domaine \(p=5, |A|=4\), mais non conséquence démontrée des deux premières.

## 6. Conclusion

La reproduction indépendante confirme les nombres de Claude sur \(p=5\). Elle renforce le statut [Calc]/[V] du constat « tous les cas d'égalité saturent \(T'\) » dans ce domaine précis. La conjecture restreinte demeure ouverte.


## 7. Erratum de terminologie — 17 décembre 2026

Le filtre du balayage vérifie la liberté sur A et l'échec de liberté après chacun des retraits simples. Il certifie donc **RET**, pas la minimalité par inclusion stricte (INC) ni la minimalité de cardinal (MIN). La liberté n'étant pas monotone, le passage « tous les retraits simples échouent, donc toute partie propre échoue » est invalide en général.

Les statistiques annoncées (11 600 cas τ=2, 4 800 cas d'égalité, etc.) doivent donc être lues comme portant sur les supports RET du domaine fini p=5, |A|=4. Elles restent des résultats [Calc]/[V] sur ce domaine et ne doivent pas être présentées comme un balayage de supports INC ou MIN.
