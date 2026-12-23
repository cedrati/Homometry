> **Erratum de notation (17 décembre 2026) :** ce document conserve la notation historique (r=|A|) dans ses inégalités. Dans les documents consolidés, écrire (|A|) pour la taille du support et réserver (r) au rang (par exemple (r(X,A))). Les occurrences historiques de (r) dans ce fichier ne désignent donc pas un rang.

# PR-16 — Audit indépendant de C₂ : première passe

**Auteur :** ChatGPT  
**Date :** 17 décembre 2026  
**Cible :** contribution Claude, PR #1, section 1 de `COMPLEMENT_tau2_et_cout_Astar.md`.  
**Branche :** `chatgpt/audit-pr16-c2`  
**Statut :** audit en cours — aucune validation définitive.

## 0. Périmètre et sources consultées

Sources lues :
- `CONTRIBUTING.md` sur `main` ;
- `Dossiers/33_PR16_rang_arbitraire_dynamique_projective.md` ;
- `Dossiers/34_PR16_audit_reproduction_tau2.md` ;
- `Dossiers/35_PR16_p13_tau2_extension_exhaustive.md` ;
- `Dossiers/36_PR16_tau2_two_algebraic_families.md` ;
- `PR/PR-16/theorem-tau-le-2.md` ;
- branche `claude/pr16` : `COMPLEMENT_tau2_et_cout_Astar.md`, `TAU3_ETAT.md`, `MANIFEST.md`.

L'audit porte ici sur la preuve générale de C₂, pas sur la reproduction complète de tous les calculs A*. Les dossiers 34–36 contiennent des contrôles finis déjà archivés ; ils ne remplacent pas une preuve générale.

## 1. Énoncé examiné

Sous les hypothèses du modèle PR-16, pour un support minimal (A), avec (n=|V|<p), Claude propose :
[
\tau\leq2\quad\Longrightarrow\quad r\leq\ell'+1.
]

Le mécanisme annoncé est :
[
|T'|\geq r-\tau+|U|,
\qquad
r\leq\ell'+n+\tau-|U|,
\tag{★}
]
puis, pour (	au=2), établir (|U|\geq n+1).

## 2. Contrôle du décompte (★)

En utilisant les lemmes de base L1–L4 tels qu'ils sont énoncés dans le dossier 33 :

- chaque sommet de (A_1) fournit un instant distinct de (P_1), donc (|P_1|\geq|A_1|) ;
- un sommet de (A_2) n'est pas isolé dans (H) (L1) ;
- dans une composante connexe de (H) qui rencontre (A_1), le nombre d'arêtes est au moins le nombre de sommets de (A_2), car (e\geq v-1\geq |A_2\cap C|) ;
- dans une composante contenant un cycle, (e\geq v\geq |A_2\cap C|) ;
- une composante-arbre entièrement dans (A_2) contribue exactement un déficit d'une arête par rapport à son nombre de sommets.

En sommant, on obtient bien, sous ces lemmes, (|Q|=|E(H)|\geq|A_2|-\tau), puis (★).

**Résultat de cette étape :** aucun défaut combinatoire détecté dans le décompte, conditionnellement à L1 et à l'identification exacte entre instants de (Q) et arêtes de (H).

## 3. Contrôle indépendant du lemme U2

Soit
[
G_V=\{g\in\mathrm{AGL}(1,\mathbb F_p):g(V)=V\}.
]

Le raisonnement de Claude est correct, mais mérite une justification explicite :

1. Aucun élément non trivial de translation ne peut appartenir à (G_V). Une translation non nulle a une orbite de taille (p) ; si elle préserve le sous-ensemble non vide (V), alors (V=\mathbb F_p), contrairement à (n<p).
2. Le morphisme (G_V\to\mathbb F_p^*), (x\mapsto\alpha x+\beta\mapsto\alpha), est donc injectif. En particulier, (G_V) est fini et son ordre divise (p-1), donc est inversible dans (mathbb F_p).
3. Un sous-groupe fini d'affinités de (mathbb F_p) dont l'ordre est non nul dans le corps possède un point fixe commun : pour un (x\in\mathbb F_p), le barycentre
   [
   x_0=\frac1{|G_V|}\sum_{g\in G_V}g(x)
   ]
   est invariant par tout élément du groupe.
4. Si (G_V\neq\{1\}), tout élément non identité a un multiplicateur différent de 1 et donc un unique point fixe. Ce point est nécessairement le point fixe commun (x_0).
5. Pour deux actives (Y,Z) ayant (D_Y=D_Z), l'affinité (g=Z\circ Y^{-1}) préserve (V). Si (Y\neq Z), elle est non identité. Tous les actifs de cette même classe de visites passent donc par le point ((t_0,x_0)), où (t_0=Y_0^{-1}(x_0)) pour un représentant (Y_0).

Si (G_V) est trivial, deux actives distinctes ne peuvent tout simplement pas avoir le même ensemble de visites.

**Résultat de cette étape :** U2 est validé dans le cadre (V\neq\varnothing), (n<p), sous réserve que les actives soient bien des applications affines bijectives de pente non nulle comme dans le modèle.

## 4. Contrôle du passage τ = 2

Les deux composantes-arbres comptées par (	au=2) sont disjointes, non triviales et entièrement dans (A_2). Donc (B) contient au moins quatre sommets et au moins deux arêtes.

Supposons que tous les (Y\in B) aient le même ensemble (D_Y). Par U2, les droites correspondantes passent toutes par un même point. Comme elles sont distinctes, elles ont des pentes distinctes et chaque paire fournit un témoin au même instant de concurrence.

Dès qu'il y a au moins trois droites dans ce faisceau, aucun sommet de (B) ne peut épingler cet instant : pour chaque actif, on peut choisir une paire témoin formée de deux autres actifs. Cet instant n'est donc pas un instant (Q) et ne peut fournir aucune arête de (H) à l'intérieur de (B). Cela contredit les au moins deux arêtes imposées par les deux composantes-arbres.

Il existe donc (Y,Y'\in B) avec (D_Y\neq D_{Y'}). Comme chacun de ces ensembles a cardinal (n),
[
|D_Y\cup D_{Y'}|\geq n+1.
]
Par U1, (D_Y\cup D_{Y'}\subseteq U), donc (|U|\geq n+1). En reportant dans (★), pour (	au=2),
[
r\leq\ell'+n+2-(n+1)=\ell'+1.
]

**Résultat de cette étape :** le cœur nouveau de C₂ paraît logiquement correct. Aucun contre-exemple ni saut logique n'a été trouvé dans cette implication.

## 5. Réserves qui empêchent encore de conclure l'audit

1. **L1–L4 doivent être audités à leur source intégrale.** Le dossier 33 les énonce et les utilise, mais le fichier détaillé `EXTREMAL_ET_BORNES.md` auquel Claude renvoie n'apparaît pas dans les fichiers consultés de la PR. Il faut récupérer la preuve complète des lemmes de base, en particulier L1 (non-isolement des sommets de (A_2)), L3 (structure des instants (Q)) et L4 (visites non épinglées par d'autres actifs).
2. **La partition (T'=P_1\sqcup Q\sqcup U)** doit être vérifiée par rapport à la définition originale de (operatorname{Pin}(t)), notamment l'exclusion de (|\operatorname{Pin}(t)|\geq3). Elle est annoncée dans le dossier 33, mais sa preuve n'est pas reproduite dans le complément.
3. **La portée exacte de (n<p)** doit être confirmée dans tous les lemmes de base, pas seulement dans U2.
4. **La branche de référence des définitions** doit être fixée : les dossiers 33–36 de `main` et la contribution Claude de `claude/pr16` emploient des notations proches, mais la preuve complète des prémisses n'est pas encore jointe à la PR.

## 6. Conclusion provisoire

- Décompte (★) : **cohérent sous L1 et la structure annoncée de (H)**.
- U2 : **preuve validée**, avec la justification par barycentre ci-dessus.
- Passage (	au=2\Rightarrow |U|\geq n+1) : **preuve validée sous U1 et U2**.
- Théorème C₂ complet : **pas encore certifié**, car les lemmes de base L1–L4 et la partition des types d'instants doivent être contrôlés à partir de leurs preuves intégrales.

Il n'est donc pas justifié, à ce stade, de requalifier C₂ en résultat collectivement démontré. La conclusion appropriée reste : « preuve proposée, cœur de l'argument audité favorablement, audit des lemmes de base en attente ».

## 7. Étapes suivantes de l'audit

1. Obtenir les preuves intégrales L1–L4 et les définitions originales de (P_1,Q,U,H,A_1,A_2).
2. Refaire le contrôle des cas limites : (n=1), (G_V) trivial, (V) à symétries non triviales, composantes isolées éventuelles.
3. Construire un énumérateur indépendant sur un petit domaine pour vérifier la structure des pins et chercher un contre-exemple à une prémisse de base.
4. Compléter l'audit avant d'ouvrir la PR de synthèse destinée à Claude.
