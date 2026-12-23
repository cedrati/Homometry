# Audit ciblé complémentaire — PR #62 (21 décembre 2026)

Cet audit est documentaire et statique : aucune campagne historique n'a été relancée.

## 1. Bibliographie Buhai — périmètre clarifié

BIB-0004 a été mis à jour dans le registre canonique. Le texte primaire a été examiné sur l'abstract, §§1.1–1.4 et les définitions du modèle.

- L'entrée est une liste de distances naturelles encodées en binaire ; la borne de complexité est polynomiale en la longueur de cette représentation.
- Le résultat autorise les multisets de points, donc les coïncidences et les distances nulles. Le cas classique des ensembles est le sous-cas sans zéro.
- L'article distingue explicitement cette borne de complexité du pseudo-polynomial en diamètre des méthodes exactes antérieures.
- La méthode de Buhai (système SDP, ellipsoïde, réduction de réseau, espace W et décodage) n'est pas implémentée par notre script de retour arrière.
- Le papier annonce une formalisation Lean 4 et des contrôles par plusieurs noyaux. Ces contrôles sont rapportés par la source primaire ; nous n'avons pas recompilé le dépôt externe ni audité ses preuves ligne par ligne.

Référence : BIB-0004. L'examen ciblé ne vaut pas audit complet de la preuve.

## 2. Irréductibilité — deux échecs du certificat modulaire correctement isolés

Lecture des sorties archivées, sans recalcul :

- `sortie_campagne.json` contient 34 instances et 140 entrées de facteurs.
- Deux entrées seulement ont `certif_irreductible = false` : (x^9-x^6+1=T(x^3)) et son réfléchi (x^9-x^3+1), dans l'instance ((u,c)=(3,40)).
- Le journal PARI archivé rapporte 59 facteurs distincts sur 59 irréductibles via `polisirreducible`.
- Le même journal conserve le contrôle de Capelli sur (x^3-\theta) dans (\mathbb Q(\theta)), avec un seul facteur.

Conséquence de gouvernance : ne pas décrire le certificat « degrés modulo p » comme ayant réussi pour les 140 occurrences. Le statut correct est : 138/140 drapeaux positifs par ce test ; les deux exceptions sont traitées par le contrôle PARI et l'argument de Capelli conservé. Le journal PARI est une sortie archivée, non un recalcul effectué dans cette intégration.

## 3. Invariant de déformation — convention d'orientation

Le moteur exact `noyau_theta.py` calcule `d_fact = dimIm - 1`, après avoir mesuré l'image de Θ et les deux directions de translation dans les coordonnées alignées.

Les sorties k=7 et k=6 montrent que, selon que le partenaire produit est réfléchi ou non, c'est l'une ou l'autre des directions (1_A+1_B) et (1_A-1_B) qui appartient à l'image. Il faut donc conserver la convention intrinsèque ((\tau_A,\tau_B)) de la suite 2 et ne pas affirmer que le signe « + » est toujours celui observé après réalignement.

Dans les 39 instances archivées, (dim\ker\Theta=1) et exactement une des deux directions alignées appartient à l'image. La formule calculatoire (dim\operatorname{Im}\Theta-1) donne alors la dimension intrinsèque annoncée. Cette coïncidence constatée sur le corpus n'est pas une preuve générale hors de ces hypothèses.

## 4. Scripts historiques : niveaux de preuve à ne pas confondre

- `deformation_factorisation.py` calcule l'ancien indicateur `dim E - 2). Il est conservé comme script historique/diagnostique ; le calcul intrinsèque est celui de `noyau_theta.py`.
- `verif_deformation.py` échantillonne des points entiers aléatoires de l'espace calculé. C'est une vérification expérimentale finie, pas une preuve de la proposition pour tous les points.
- `turnpike_skiena.py` est une implémentation de retour arrière pour comparer les fibres sur les instances finies. Elle ne démontre aucune borne de complexité polynomiale et ne reproduit pas l'algorithme de Buhai.
- `autocorr_fibres.py` énumère les allocations issues de la factorisation SymPy et rapporte séparément les drapeaux de certification modulaire ; ces drapeaux ne bloquent pas l'énumération. L'irréductibilité de tous les facteurs doit être lue avec le journal PARI et l'exception Capelli ci-dessus.

## 5. Décision provisoire

Aucun défaut bloquant nouveau n'a été trouvé dans les résultats ciblés de torsion de (S) ou dans les sorties de noyau examinées. La preuve candidate du Théorème 3′ et la fidélité complète des énoncés aux constructions restent à relire indépendamment. PR #62 reste donc en brouillon ; aucun statut de preuve formalisée Lean n'est attribué à ce dossier.
