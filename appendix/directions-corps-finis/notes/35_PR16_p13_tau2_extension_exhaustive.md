# PR-16 — Extension exhaustive à p=13 : régime τ=2

**Date :** 17 décembre 2026  
**Domaine :** `V={0}`, quatre actifs distincts `x=a+wt` avec `w≠0`, trajectoire test `X` distincte des actifs.  
**Statut :** calcul exact fini, reproduit avec un moteur C++ corrigé puis contrôlé par AddressSanitizer et UndefinedBehaviorSanitizer. Il ne prouve aucune borne générale.

## 1. Normalisation et domaine

Comme pour `p=11`, une droite active distinguée peut être normalisée en `Y0:x=t` par `t'=w0*t+a0`, `x'=x`, ce qui préserve `h0`. Il reste `p(p−1)−1=155` droites candidates pour les trois autres actifs :

`C(155,3)=608 685` supports normalisés.

Pour chaque support, il y a `p(p−1)−4=152` trajectoires tests distinctes, soit `92 520 120` couples support/test. Le moteur calcule `T(S)` pour les 16 sous-ensembles d'actifs et teste tous les 15 sous-ensembles propres pour établir la minimalité du rang 4.

## 2. Résultats exhaustifs

- supports normalisés : `608 685` ;
- couples support/test : `92 520 120` ;
- trajectoires libres sur les quatre actifs : `5 803 800` ;
- supports minimaux de rang 4 : `1 350 912` ;
- distribution de `τ` parmi les supports minimaux : `τ=0: 1 347 888`, `τ=1: 2 928`, `τ=2: 96`, `τ≥3: 0`.

Pour les 96 cas `τ=2`, on a toujours `|T'|=5`, `ell'=|T'|-1=4`, `r=4`, donc `r−(ell'+1)=−1`. Aucun contre-exemple à `r≤ell'+1` n'apparaît dans ce domaine.

Le contrôle sanitaire du même moteur donne exactement la même sortie que la compilation optimisée : aucun comportement indéfini ou accès mémoire hors limites détecté.

## 3. Structure des 96 cas τ=2

Tous les cas ont le même profil de directions : les quatre actifs ont des multiplicités de pentes `(2,1,1)`, et `X` est parallèle à l'une des deux directions répétées. Tous ont `A1=∅`, deux arêtes disjointes dans `Q`, donc deux composantes-arbres non triviales entièrement dans `A2`.

Les 96 cas se répartissent en deux orbites de 48 sous le sous-groupe naturel `(t,x)→(αt+β,γx)`, et aussi en deux classes de 48 sous le groupe affine complet préservant la foliation horizontale et `h0` :

`(t',x')=(A t+B x+C,D x)`, avec `A,D≠0`.

Représentants sous le sous-groupe naturel, écrits comme `(w,a)` pour `x=a+wt` :

- Orbite I : `M={(1,0),(1,1),(6,1),(9,8)}`, `X=(1,8)` ;
- Orbite II : `M={(1,0),(1,1),(6,1),(9,8)}`, `X=(1,9)`.

Les deux représentants ont le même support actif ; seule la trajectoire test diffère.

Pour les deux représentants, les temps de visite des actifs sont `{0,12,2,2}`. Le temps de visite de `X` vaut respectivement `5` et `4`. Les doubles épinglages sont aux temps `5` et `4`, avec arêtes respectives `{Y0,Y2}` et `{Y1,Y3}`. On a `T'={0,2,4,5,12}`.

## 4. Invariant qui sépare les deux orbites

Pour `V={0}`, le temps de visite d'une droite `Y:x=a+wt` est `d(Y)=−a/w`. Sous `(t',x')=(A t+B x+C,D x)`, sur `h0` on a `t'=A t+C`; tous les temps de visite sont donc transformés par la même application affine.

Dans le profil présent, les temps de visite des quatre actifs ont un temps double `d`, et deux temps simples `u,v`. Le temps de visite de `X` est `z`. L'invariant marqué, indépendant de l'ordre de `u,v`, est

`I = { (r,s), (1/r,s/r) }`, où `r=(v−d)/(u−d)` et `s=(z−d)/(u−d)` dans `F13`.

Il vaut :

- Orbite I (`z=5`) : `{(8,5),(5,12)}` ;
- Orbite II (`z=4`) : `{(8,12),(5,8)}`.

Ces invariants sont distincts. Ils prouvent directement que les deux familles ne sont pas équivalentes sous le groupe affine annoncé. La classification exhaustive des transformations donne une seule orbite de 48 éléments pour chacune de ces valeurs.

## 5. Comparaison avec p=11

À `p=11`, les 80 cas `τ=2` ont quatre pentes actives distinctes et `X` parallèle à une seule active ; le birapport des quatre pentes sépare les deux orbites (`{2,6,10}` contre `{3,4,5,7,8,9}`).

À `p=13`, les directions ont le profil `(2,1,1)` et `X` est parallèle à une direction double ; le séparateur le plus simple trouvé est l'invariant marqué des temps de visite ci-dessus.

Les deux premiers observés ne montrent donc pas une seule géométrie rigide : ils présentent deux mécanismes de direction différents, tout en conservant `|T'|=n+r+1` dans ce régime (`n=1,r=4`).

## 6. Prochain test

Étendre à `p=17` avec un moteur optimisé ou une décomposition par classes de directions. Le premier essai naïf n'a pas terminé dans le budget d'exécution disponible ; aucun résultat exhaustif à `p=17` n'est revendiqué. Chercher ensuite une classification des profils de pentes et des invariants marqués qui couvre les deux régimes `p=11` et `p=13`.