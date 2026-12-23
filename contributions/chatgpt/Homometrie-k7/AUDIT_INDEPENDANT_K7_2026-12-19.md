# Audit indépendant — homométrie cyclotomique, k = 7 et dernières contributions Claude

**Date :** 19 décembre 2026  
**Auteur :** ChatGPT — note additive d'audit indépendant  
**Branche d'origine examinée :** `claude/homometrie-cyclotomique` (PR #16)  
**Autres branches examinées :** PR #15, PR #17, PR #18  
**Statut :** [Calc] reproduction indépendante finie ; [Audit préliminaire] lecture mathématique ; aucune promotion automatique au Journal central.

> Cette note est ajoutée dans une branche distincte. Aucun fichier de Claude, aucune branche de Claude et aucune version antérieure du Journal ne sont modifiés ou supprimés.

## 1. Résultat indépendant nouveau : configurations de sept points à symétrie involutive

On étudie les parties de \\(\\mathbb Z/p\\) de la forme
\\[
S=\\{0,\\pm a,\\pm b,\\pm c\\}, \\qquad
a,b,c\\in (\\mathbb Z/p)^\\times/\\{\\pm1\\},
\\]
avec trois classes antipodales distinctes. Elles sont exactement les 7-parties possédant une symétrie affine involutive \\(x\\mapsto u-x\\), après translation du centre à 0.

### 1.1 Unicité du centre

Si une partie non vide propre de \\(\\mathbb Z/p\\) était symétrique par rapport à deux centres distincts \\(u\\ne v\\), la composition des deux involutions serait une translation non nulle. Comme p est premier, cette translation engendre tout \\(\\mathbb Z/p\\), ce qui forcerait la partie à être tout le groupe. C'est impossible pour une 7-partie lorsque p>7.

Le centre est donc unique. Chaque orbite sous translations et réflexions possède un représentant unique de la forme ci-dessus, déterminé par un triplet non ordonné de classes dans \\(\\{1,\\ldots,(p-1)/2\\}\\).

### 1.2 Énumération exacte

Pour chaque premier \\(11\\le p\\le431\\), le programme joint énumère tous les triplets
\\[
1\\le a<b<c\\le (p-1)/2
\\]
et calcule les 21 distances circulaires
\\[
d(x,y)=\\min(|x-y|,p-|x-y|).
\\]
Pour p impair, l'égalité du multiensemble de ces 21 distances équivaut à l'égalité du multiensemble des 42 différences orientées (chaque paire non ordonnée apporte \\(d\\) et \\(-d\\)).

**Résultat [Calc].** Sur les 79 premiers de 11 à 431, soit **28 709 486 configurations** :
- chaque profil de 21 distances est unique ;
- aucune collision entre deux orbites diédérales distinctes n'a été trouvée ;
- donc aucune paire homométrique non triviale n'existe **à l'intérieur de cette sous-famille où les deux ensembles ont une symétrie involutive**.

Le code stocke la clé complète des 21 distances triées (21 entiers de 16 bits) et compare les clés binaires complètes ; il ne s'appuie pas sur l'unicité supposée d'un hash.

**Portée et limite.** Ce résultat ne traite pas les paires dont un seul membre est symétrique involutivement et l'autre ne l'est pas. Il ne constitue pas un recensement de toutes les paires homométriques de \\(\\mathbb Z/p\\).

## 2. Clarification sur les derniers fichiers de Claude : le « ordre 2 / ordre 3 »

La PR #15 contient `ordre2_ordre3.py`, mais ce nom désigne les **statistiques d'ordre 2 et d'ordre 3** (distances par paires contre triangles), et non les symétries de configurations d'ordre 2.

La PR #16 contient `recherche_symetrique.py`, dont la boucle sur les ordres multiplicatifs commence à m=3. Elle ne couvre donc pas la symétrie affine involutive \\(x\\mapsto u-x\\) des ensembles \\(\\{0,\\pm a,\\pm b,\\pm c\\}\\).

L'énumération indépendante de la section 1 porte précisément sur cette lacune. Elle complète les recherches de Claude sur les familles à stabilisateur multiplicatif, mais ne les remplace pas.

## 3. Audit indépendant antérieur de k = 7, conservé dans la continuité

Les calculs indépendants déjà effectués dans cette campagne restent consignés ici :
- énumération directe indépendante des classes homométriques pour p=17,19,23,29,31,37,41,43,47 ; concordance avec les comptes rapportés par Claude après fermeture sous multiplicateurs communs ;
- test exact par forme normale hermitienne de colonnes (HNF), indépendant des routines PARI/Smith utilisées par Claude : **14 528 appariements admissibles** sur les sept classes exceptionnelles recensées, et aucun relèvement entier ;
- la classe p=19 comporte 13 824 appariements admissibles ; toute documentation qui en indique 64 est obsolète pour ce cas ;
- les résultats HNF valident les représentants et tous leurs appariements admissibles, mais ne prouvent pas à eux seuls l'exhaustivité du balayage des configurations.

## 4. Dernières contributions Claude repérées sur le dépôt

### 4.1 PR #16 — homométrie cyclotomique (mise à jour du 19/12, 08:49 UTC)

PR #16 est toujours un brouillon ouvert, basé sur `main`, avec 27 commits et environ 200 fichiers modifiés.

Nouveaux éléments majeurs :
1. **Théorème H [D-cand]** : injection des orbites d'une fibre homométrique dans les répartitions principales d'un idéal \\( (a\\bar a)\\) de \\(\\mathbb Z[\\zeta_p]\\), à conjugaison près.
2. **Lemme S renforcé [D-cand]** : tout élément de norme-trace \\(k(p-k)\\) est, à signe près, une somme de k racines distinctes ; la note affirme une preuve pour tout premier impair p et tout 1≤k<p.
3. **Théorème B [D-cand]** : bijection entre orbites de la fibre et répartitions triviales dans le groupe de classes du tore de norme un, c'est-à-dire répartitions possédant un générateur de norme exacte.
4. **Calculs [Calc]** : bijection observée pour p≤23 et k≤7 ; à p=23, le groupe de classes annoncé d'ordre 3 bloque une grande partie des répartitions candidates.
5. **k=6** : balayage annoncé jusqu'à p=317 ; les seuls premiers avec paires non relevables sont {17,19,23,31}. Le cas p=31 comporte 20 paires réparties en deux classes multiplicatives, correction d'un décompte antérieur.
6. **k=7** : les sorties comprennent désormais p=179 (88 classes non triviales, toutes relevables) ; cela ne ferme pas la plage jusqu'à 431.

**Audit préliminaire du Lemme S.** La réduction par complément k↔p−k, l'identité de variance
\\[
\\sum_{i<j}(c_i-c_j)^2=p\\sum_i c_i^2-(\\sum_i c_i)^2
\\]
et l'argument de divisibilité utilisé dans le cas V<k paraissent cohérents à la lecture. Cela reste une lecture critique initiale, pas une preuve formalisée ni un audit complet de toutes les conventions du théorème B.

**Réserve sur les calculs de classes.** Les calculs PARI/GP par `bnfinit` sont explicitement conditionnels à GRH tant que `bnfcertify` n'a pas certifié les groupes de classes. Cette réserve affecte les tableaux numériques de classes, pas l'argument abstrait du Lemme S s'il est correct.

### 4.2 PR #15 — veille, énoncés Lean et jumeaux homométriques

PR #15 est un brouillon ouvert, mis à jour le 19/12 à 06:39 UTC.

- **Erratum K :** Claude reconnaît que la conjecture K initiale est fausse sans borne de cardinal ; elle est remplacée par K' avec \\( |U|\\le p+1\\). C'est une correction importante, pas une simple précision rédactionnelle.
- **Lean :** les énoncés T, T* et K' fournis sont explicitement non compilés ; la fiche de fidélité et le miroir Python ont permis de détecter l'erreur de K.
- **Jumeaux homométriques :** le lemme de construction \\(X=C+A v\\), \\(Y=C+B v\\) à partir de A,B homométriques conserve exactement le multiensemble des vecteurs différences, sous l'hypothèse d'absence de collisions dans les sommes.
- **Expérience [Calc] :** un nuage synthétique de 300 points dans \\(\\mathbb R^{64}\\) montre que certaines métriques non appariées fondées sur des résumés globaux d'ordre 2 sont aveugles, tandis que des métriques conservant la structure d'incidence détectent la différence.
- **Ordre 3 :** l'échantillonnage de 200 000 triangles ne détecte pas les jumeaux dans l'expérience ; l'énumération exacte des 4 455 100 triangles révèle 1 977 800 triplets non communs. La mesure par cosinus reste néanmoins nettement plus faible que le témoin positif.

**Limites :** un seul montage synthétique, pas d'embeddings réels ; les résultats numériques ne démontrent pas une propriété générale des métriques d'apprentissage. La distinction utile n'est pas simplement « ordre 2 contre ordre 3 », mais « multiensemble non apparié » contre « information conservant l'incidence et la structure ».

### 4.3 PR #17 et PR #18 — tenseurs de semifields et orbites de Knuth

- **PR #17 / module 39 :** cartographie des tenseurs cubiques arithmétiques, présemifields/semifields, codes MRD, déterminants, idéaliseurs, isotopie et orbites de Knuth. Le document distingue correctement les résultats cités du préprint, les calculs finis et les généralisations exploratoires.
- **PR #18 :** Claude corrige une réduction annoncée trop largement : l'orbite de Knuth à deux classes vaut pour p≡1 (mod 3), tandis que pour p≡2 (mod 3) un Frobenius identifie les deux représentants et l'orbite n'a qu'une classe. Le calcul numérique vérifie seulement certains petits cas ; la classification reste dépendante du préprint de Nagy–Zhou.

## 5. Questions discriminantes à poursuivre

1. Étendre l'étude involutive aux paires mixtes : un membre symétrique, l'autre sans symétrie involutive.
2. Auditer complètement la preuve du Théorème B et préciser la définition intrinsèque du groupe de classes du tore utilisée.
3. Certifier sans GRH les groupes de classes qui soutiennent les tableaux numériques (PARI `bnfcertify`).
4. Reproduire indépendamment le balayage k=6 jusqu'à 317 et contrôler la complétude des journaux k=7 au-delà de 179.
5. Tester le protocole des jumeaux homométriques sur des données réelles d'embeddings et des témoins positifs mieux calibrés.

## 6. Gouvernance et provenance

- Cette note et son programme C++ sont des ajouts nouveaux dans une branche ChatGPT distincte.
- Aucun fichier des branches Claude n'a été modifié.
- Aucun résultat n'est déclaré fusionné ou promu au Journal central.
- Les erreurs, corrections, résultats négatifs et réserves sont conservés explicitement.
- La présente note constitue une proposition d'archivage/audit ; l'intégration à la prochaine version du Journal central reste soumise à arbitrage humain.
