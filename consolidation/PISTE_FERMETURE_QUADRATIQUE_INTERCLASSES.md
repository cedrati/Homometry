# Piste de mécanisme global pour l'égalité quadratique

Date : 21 décembre 2026  
Statut : **[Hyp] piste de recherche**, pas un théorème.

## 1. Point de départ vérifié dans le corpus

Le calcul existant `resultats_mecanisme_quadratique.json` donne, sur les 90 cas singuliers :

| Multiplicité effective maximale par cas | Nombre de cas |
|---:|---:|
| 2 | 44 |
| 3 | 14 |
| 4 | 20 |
| 5 | 11 |
| 6 | 1 |

Répartition par taille :

| Famille | Cas | max 2 | max 3 | max 4 | max 5 | max 6 |
|---|---:|---:|---:|---:|---:|---:|
| k=8 | 2 | 2 | 0 | 0 | 0 | 0 |
| k=9 | 34 | 23 | 2 | 5 | 4 | 0 |
| k=10 | 54 | 19 | 12 | 15 | 7 | 1 |

Le mécanisme de Newton à deux formes ne couvre donc directement que 44 cas. Les 46 autres ont des classes avec multiplicité effective maximale de 3 à 6.

Ces nombres sont des résultats de calcul du corpus borné, pas une classification générale.

## 2. Déduction algébrique : la borne deux n'est pas le bon objectif global

Pour une classe de longueur \(\ell\), annulons le multiensemble commun maximal et notons les résidus \(X_\ell,Y_\ell\). Les résultats de la formalisation donnent conditionnellement :

- \(|X_\ell|=|Y_\ell|=m_{\mathrm{eff}}(\ell)\) ;
- \(\sum X_\ell=\sum Y_\ell\) comme vecteurs de \(\mathbb Q^r\) ;
- les supports résiduels sont disjoints.

La différence de sommes de puissances d'ordre \(q\) ne change pas après annulation du commun :
\[
P_{\ell,q}(a)=\sum_{x\in X_\ell}(x\cdot a)^q-
\sum_{y\in Y_\ell}(y\cdot a)^q.
\]

Pour \(m_{\mathrm{eff}}=m\), les identités de Newton indiquent en général que les différences d'ordres supérieurs se ramènent aux invariants d'ordres \(2,\ldots,m\), pas nécessairement au seul invariant quadratique.

Ainsi, pour \(m>2\), il n'y a aucune raison purement univariée pour que \(P_{\ell,q}\) soit divisible par \(P_{\ell,2}\). La preuve de deux formes ne peut donc pas être étendue mécaniquement.

**Conséquence stratégique :** l'égalité observée \(I=I_{\leq 2}\) dans les 90 cas pourrait être un phénomène global entre classes : les générateurs d'ordre supérieur d'une classe seraient absorbés par l'idéal engendré par les quadriques de plusieurs classes, et pas nécessairement par sa propre quadrique.

C'est une hypothèse explicative à tester, pas encore un mécanisme démontré.

## 3. Expérience décisive à mener

Les certificats exacts existants expriment chaque générateur \(P_{\ell,q}\), \(q\geq3\), comme combinaison de monômes fois les quadriques \(Q_j=P_{j,2}\). Le script `certificats.py` rapporte 754 générateurs certifiés et 29 730 termes sur le corpus.

Il faut maintenant analyser la **structure de support** de ces certificats, pas seulement leur existence.

Pour chaque cas et chaque \((\ell,q)\) :

1. Extraire l'ensemble des indices \(j\) des quadriques utilisés dans le certificat.
2. Distinguer les certificats utilisant uniquement \(Q_\ell\) de ceux nécessitant des quadriques d'autres classes.
3. Construire un graphe orienté \(\ell\to j\) si le générateur de la classe \(\ell\) utilise \(Q_j\).
4. Calculer les composantes fortement connexes et les ensembles minimaux de quadriques suffisants.
5. Mesurer le rang des sous-espaces engendrés par les certificats en séparant les contributions intra-classe et inter-classes.
6. Comparer ces graphes avec les signatures résiduelles, les multiplicités, les rangs de \(\Phi\), et les espaces \(D_\sigma\) déjà calculés.

## 4. Hypothèses testables

- **H1 — fermeture inter-classes :** dans les 46 cas non couverts par le Lemme N, une part substantielle des générateurs d'ordre supérieur nécessite des quadriques d'autres classes.
- **H2 — noyau de dépendances :** les classes fautives se regroupent en blocs où les relations entre signatures forcent les cubiques et puissances supérieures dans l'idéal quadratique global.
- **H3 — certificat minimal :** les graphes de dépendance possèdent des noyaux ou ensembles dominants de petite taille, ce qui pourrait fournir un mécanisme combinatoire plus compact que les 754 certificats individuels.

Ces hypothèses doivent être réfutées si les certificats sont essentiellement intra-classe, ou si les graphes ne montrent aucune structure stable.

## 5. Règle de validation

- Le tableau de répartition ci-dessus : **[Calc]** sur le corpus borné.
- L'existence des certificats exacts : **[Calc]** vérifié par égalité polynomiale rationnelle dans le vérificateur autonome.
- L'explication par fermeture inter-classes : **[Hyp]**.
- Aucune conclusion ne doit être promue en théorème avant une preuve générale ou un certificat reproductible accompagné d'une démonstration de portée exacte.

## 6. Lien avec la PR #57

La formalisation de la cancellation maximale fournit maintenant les résidus disjoints de chaque classe, sous les hypothèses explicites du pont concret. Elle ne prouve pas \(m_{\mathrm{eff}}\leq2\). Cette note propose de ne plus chercher à imposer cette borne à toutes les classes, mais d'examiner les relations algébriques entre classes qui expliqueraient l'égalité globale \(I=I_{\leq2}\).


## 5. Résultat de la première analyse des supports (CI #125)

**[Calc]** Le script `analyse_supports_certificats.py` a été exécuté dans GitHub Actions sur le fichier exact `certificats_quadratiques.json.gz` du dépôt. Le rapport est archivé dans l'artifact `lean-validation-report` du run #125.

- 90 cas analysés ;
- 754 générateurs/certificats rationnels ;
- 29 730 termes dans les certificats ;
- 118 certificats dont le support ne contient que des quadriques de la classe cible ;
- 636 certificats contenant au moins une quadrique d'une autre classe ;
- 77 cas sur 90 comportent au moins un certificat interclasse ;
- le graphe orienté des supports a une composante fortement connexe non triviale contenant les classes 1 à 11.

**Lecture correcte.** Le résultat rend plausible une fermeture quadratique fortement couplée entre classes : les certificats fournis ne sont généralement pas intra-classe. Il ne prouve toutefois pas que les quadriques extérieures sont indispensables. Un certificat donné peut utiliser un générateur redondant.

**Statut :** les comptes sont [Calc] sur le corpus borné. La nécessité algébrique des dépendances interclasses reste [Hyp]/[Ouvert].

### Test suivant : nécessité par suppression de classes

Pour chaque générateur cible (P_{\ell,q}), et pour chaque classe source (j\ne\ell) apparaissant dans son certificat :

1. reconstruire exactement (P_{\ell,q}) et les quadriques (Q_j) du cas ;
2. retirer toutes les quadriques de la classe source (j), sans toucher aux autres ;
3. tester l'appartenance de (P_{\ell,q}) à l'idéal engendré par les quadriques restantes, sur \\(\mathbb Q\\) ;
4. enregistrer séparément les échecs de membership, les succès, et les cas où le certificat d'origine ne permet pas de conclure ;
5. répéter en retirant des ensembles minimaux de classes sources, pour éviter de confondre dépendance individuelle et dépendance collective.

Une suppression qui fait échouer l'appartenance prouverait que la classe retirée est nécessaire pour ce générateur dans ce système de générateurs. Un certificat qui survit à la suppression ne prouve pas l'absence de dépendance dans d'autres représentations, mais un calcul exact de membership positif la démontrerait.

Aucune généralisation au-delà des 90 cas ne doit être faite.


## 6. Protocole exact de suppression interclasse

Le script `test_necessite_interclasse.py` complète désormais l'analyse des supports. Il ne se contente pas de compter les classes qui apparaissent dans le certificat choisi.

Pour chaque générateur cible (P_{\ell,q}), (q\geq 3), et chaque classe source (j\ne\ell) :

- si le certificat rationnel exact déjà disponible n'utilise aucune quadrique de classe (j), il fournit directement un témoin de membership sans cette classe ;
- sinon, le script retire **toutes** les quadriques de classe (j), puis décide l'appartenance de (P_{\ell,q}) à l'idéal restant au degré homogène (q), par rang exact sur \\(\mathbb Q\\) via FLINT.

Les trois statuts sont donc séparés :
- `membership_witness_avoids_source` : un certificat exact existant prouve que la classe n'est pas nécessaire ;
- `not_necessary_exact_Q` : le test exact après suppression prouve qu'elle n'est pas nécessaire ;
- `necessary_exact_Q` : la non-appartenance exacte après suppression prouve qu'elle est nécessaire relativement aux autres quadriques.

Cette procédure mesure une **nécessité individuelle**. Elle ne suffit pas à identifier les ensembles minimaux de classes sources, car deux classes peuvent être redondantes individuellement mais nécessaires conjointement. Un second étage devra donc tester les suppressions par paires ou par ensembles minimaux, seulement si les résultats individuels montrent que c'est utile.

**Précaution technique :** un simple test modulo un premier ne permet pas, à lui seul, de conclure à la non-appartenance sur \\(\mathbb Q\\), car une solution rationnelle peut avoir un dénominateur divisible par ce premier. C'est pourquoi la version intégrée à la CI utilise le rang rationnel exact FLINT plutôt qu'un verdict modulaire.
