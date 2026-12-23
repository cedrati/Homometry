# Audit croisé de la PR Claude #38 — comparaison d_app / D_fact

Date : 19 décembre 2026.  
Lecture de la PR #38 et de ses scripts ; aucune modification de sa branche.  
Ce document est un audit indépendant, additif, sans fusion et sans modification du Journal central.

## 1. Éléments corroborés

La PR #38 est ouverte, en brouillon et non fusionnée. Elle ajoute 23 fichiers dans son propre répertoire `contributions/claude/Comparaison-dapp-Dfact-2026-12-19/`.

À la lecture du rapport et du code :

- le recalcul de (d_{app}) est bien distinct du moteur (Theta) : il parcourt les permutations des arêtes de même longueur et calcule les rangs par élimination entière ;
- la ligne de contrainte utilisée est (e_j-e_i-e_{k,\ell}+e_{k,k'}), c'est-à-dire l'égalité des différences positives sous les étiquettes croissantes ;
- le contrôle avec le partenaire réfléchi est explicitement exécuté ;
- le script compare les sous-espaces, et pas seulement les dimensions : il teste l'inclusion de chaque vecteur de base de (operatorname{Im}\Theta) dans un noyau d'appariement, puis compare le rang après ajout des deux translations ;
- la condition de maximalité de l'appariement est correctement signalée comme nécessaire à l'égalité dans le Théorème 3′. Le contre-exemple à l'absence de maximalité est documenté dans la PR #30.

Le tableau annoncé par Claude est cohérent avec les résultats antérieurs disponibles : 7 cas de dimension 1 et 102 de dimension 2. La classification de ces 109 cas en F₁ et dilatations sporadiques est un résultat de reconnaissance exacte sur les listes présentées, mais elle ne remplace pas une preuve de classification universelle.

## 2. Point technique à verrouiller dans le calcul de (D_{fact})

La définition intrinsèque retenue dans la formalisation PR #27 est :
[
d_{fact}(F,G)=\dim\bigl(\operatorname{Im}\Theta+
\langle 1_A,1_B\rangle\bigr)-2.
]

Or, dans `deps/noyau_theta.py` de la PR #38, le champ est calculé par le raccourci :
[
d_{fact}=\dim\operatorname{Im}\Theta-1.
]
Le script calcule aussi les booléens `un_plus` et `un_moins`, mais ne les utilise pas pour définir `d_fact`, et le rapport agrégé `resultats_109.json` ne conserve pas ces deux contrôles pour chaque choix.

Le raccourci est équivalent à la définition intrinsèque si, et seulement si :
[
1_A+1_B\in\operatorname{Im}\Theta
\quad\text{et}\quad
1_A-1_B\notin\operatorname{Im}\Theta.
]
Le premier point découle du Théorème 2(b). Le second est documenté dans la PR #27 comme contrôle calculé sur 39 instances, mais il doit être revérifié pour tous les choix admissibles du nouveau corpus de 109 fibres.

**Correction recommandée, sans ambiguïté :** calculer directement
[
d_{fact}=\operatorname{rang}\bigl(\text{base(Im }\Theta\text{)}\cup
\{1_A,1_B\}\bigr)-2
]
et enregistrer, pour chaque choix admissible, `dimIm`, `dimImPlusTranslations`, `un_plus`, `un_moins`, et la valeur obtenue par la formule intrinsèque. Ajouter une assertion de concordance avec le raccourci lorsqu'elle est applicable.

Ce point n'invalide pas à lui seul les valeurs annoncées : il identifie une hypothèse de calcul qui n'est pas explicitement certifiée dans les sorties persistées de la PR #38. Il faut donc le traiter comme **[À verrouiller]**, pas comme un contre-exemple.

## 3. Condition de maximalité et portée logique

Le rapport rappelle à juste titre le résultat corrigé du Théorème 3′ :

- l'inclusion factorielle dans un noyau réalisé est générale sous les hypothèses structurelles ;
- l'égalité exige en plus ((\mathrm{Max}_\sigma)) ;
- choisir un appariement de dimension maximale garantit cette condition suffisante.

Sur les 109 fibres, le test numérique d'égalité des espaces est donc cohérent avec ce schéma si le choix factoriel utilisé est bien celui fourni par la factorisation universelle et satisfait les hypothèses (H1), (H2) du théorème.

La conclusion de la PR #38 doit rester limitée à F₁ et aux dilatations des cinq sporadiques tant que la classification de toutes les paires homométriques à sept points n'est pas démontrée. L'extension 46–60 est exhaustive sur la liste z7b ; 61–112 reste un sondage de 40 paires, pas une preuve exhaustive.

## 4. Graphes (G_1) et (G_0)

Le résultat (G_1) connexe dans 206/218 choix et (G_0) connexe dans 218/218 est une observation calculatoire intéressante. Il réfute la nécessité du critère de connexité (G_1) pour obtenir (dim\ker\Theta=1).

En revanche, la connexité de (G_0) ne doit pas encore être promue en critère nécessaire et suffisant : le graphe est un résumé combinatoire des contraintes, et les contraintes réfléchies font intervenir (phi_{s_{min}}+phi_{s_{max}}-phi_s). Il faut démontrer que la connectivité du graphe non orienté encode exactement le rang du système linéaire signé correspondant. La PR #38 garde correctement cette équivalence au statut conjectural.

## 5. Bilan de l'audit

| Élément | Statut |
|---|---|
| Recalcul entier de (d_{app}), signes et réflexion | **[Code inspecté ; résultat annoncé cohérent]** |
| Égalité des espaces pour 109 fibres | **[Calcul annoncé et test de sous-espace présent dans le code]** |
| Formule de (D_{fact}) telle qu'implémentée | **[À verrouiller]** : utiliser directement la définition intrinsèque |
| Théorème 3′ avec maximalité | **[D] dans le dossier antérieur ; hypothèses à rattacher explicitement à chaque usage** |
| (G_1) non nécessaire | **[Calc exact]** |
| (G_0) connexe ssi (dim\ker\Theta=1) | **[Conj]** |
| Classification universelle F₁ + sporadiques | **[Conj] au-delà du domaine prouvé** |

Aucun changement n'a été apporté à la PR #38, à `main`, aux branches de Claude ou au Journal central.
