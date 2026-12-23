# Audit de portée du test par paires et indépendance aux certificats — V1.0

Date : 21 décembre 2026  
Workflow : GitHub Actions #203  
SHA testé : `cc7a5e84c3f12238dc9abb65e4647347c5138ede5ab7a187b970ab1cf403f79f`

## 1. Question auditée

Question : les 126 dépendances collectives positives pourraient-elles être un artefact du certificat rationnel particulier choisi, alors qu'un autre certificat du même générateur cible éviterait les deux classes supprimées ?

## 2. Réponse : le test par paires élimine déjà cette possibilité

Le script `test_necessite_interclasse_groupes.py` ne vérifie pas seulement si le certificat stocké utilise les classes supprimées.

Pour chaque générateur cible (P_{\ell,q}), il :
1. reconstruit l'ensemble de toutes les quadriques du cas, classées par classe source ;
2. retire toutes les quadriques des deux classes sources testées ;
3. construit l'espace homogène engendré au degré (q) par toutes les quadriques restantes et leurs monômes multiplicateurs de degré (q-2) ;
4. compare exactement les rangs rationnels de la matrice des générateurs et de la matrice augmentée par (P_{\ell,q}).

Ainsi, si une autre représentation rationnelle du même générateur existe avec les quadriques restantes, l'appartenance exacte est reconnue. Le test ne dépend donc pas du certificat particulier fourni comme témoin initial.

Le certificat initial sert uniquement à réduire la liste des paires à tester : une paire dont aucun membre n'apparaît dans ce certificat est automatiquement non nécessaire, puisque ce certificat fournit déjà un témoin qui évite les deux classes. Les paires omises sont donc éliminées sans calcul supplémentaire.

**Conclusion auditée : les 126 résultats positifs sont des dépendances collectives du générateur cible dans l'idéal quadratique du cas, au degré considéré, et non de simples dépendances du certificat stocké.**

Cette conclusion reste relative au retrait de classes entières de quadriques et au corpus borné.

## 3. Contrôles de cohérence recalculés depuis l'artefact

- 9 310 tests par paires.
- 126 résultats `jointly_necessary_exact_Q`.
- 9 184 résultats `not_jointly_necessary_exact_Q`.
- 633 triplets (cas, classe cible, degré) ont au moins une paire candidate explicitement testée.
- 754 générateurs cibles certifiés dans le détail des certificats.
- 121 générateurs n'ont aucune paire candidate à tester (moins de deux classes sources externes pertinentes, ou aucune paire satisfaisant le filtre de support).
- Les 126 positifs correspondent à 78 triplets (cas, classe cible, degré), 35 couples (cas, classe cible), et 14 cas.
- Répartition des positifs par k : k=9 : 15 ; k=10 : 111 ; k=8 : 0.

## 4. Vérification croisée avec les suppressions individuelles

Pour les deux membres de chacune des 126 paires positives, les 252 résultats individuels correspondants existent :
- 145 `not_necessary_exact_Q` ;
- 107 `membership_witness_avoids_source` ;
- 0 `necessary_exact_Q`.

Chaque paire positive est donc minimale par inclusion parmi ses deux classes : aucun membre isolé n'est nécessaire, mais leur retrait simultané fait sortir le générateur de l'idéal restant.

## 5. Limite de portée

Cette analyse n'implique pas que les 126 paires soient les seuls ensembles minimaux de sources nécessaires. Elle ne détecte pas les triplets minimaux dont aucune paire n'est nécessaire. Elle ne démontre pas non plus une propriété uniforme au-delà des 90 cas.

## 6. Suite logique

Le test suivant n'est plus « chercher un autre certificat » : l'appartenance exacte a déjà quantifié sur toutes les représentations possibles dans l'idéal restant.

Le prochain test pertinent est celui des **triplets minimaux** :
- ne tester que les triplets de classes sources dont chaque paire constitutive est non nécessaire ;
- utiliser les supports existants pour éliminer les triplets dont les trois classes sont absentes du témoin ;
- décider l'appartenance homogène exacte sur \\(\\mathbb Q\\) après suppression simultanée des trois classes ;
- commencer par les cibles m_eff=3,4,5 et les cas déjà concernés par des dépendances par paires, puis élargir selon les résultats.

Le résultat devra distinguer strictement :
- triplet minimal nécessaire ;
- triplet non nécessaire ;
- triplet non testé car éliminé par un témoin existant.

Statut : audit méthodologique et calculs de cohérence sur les artefacts du run #203. Aucune preuve générale n'est revendiquée.
