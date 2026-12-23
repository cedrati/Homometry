# Audit indépendant ciblé — Théorème 2(c) et dépendance du Théorème 3′

Date : 21 décembre 2026  
Périmètre : lecture statique des preuves dans `FORMALISATION_DEFORMATION_FACTORIELLE.md` et `FORMALISATION_SUITE_3_RESEAU_ET_RELECTURE.md`. Aucun calcul historique n'a été relancé.

## 1. Objection précise

Dans la preuve du Théorème 2(c), on écrit
[
\operatorname{Im}\Theta\subseteq
\bigcup_{\sigma}\ker M_\sigma\;\cup\;\Theta(\mathcal H),
]
où \(\mathcal H\) est une réunion finie d'hyperplans propres de \(E\), provenant des collisions entre groupes distincts.

La conclusion « un espace vectoriel sur un corps infini n'est pas réunion finie de sous-espaces propres » ne s'applique pas encore : il faut d'abord savoir que chaque \(\Theta(H_i)\) est un sous-espace **propre** de \(\operatorname{Im}\Theta\). L'image linéaire d'un hyperplan propre peut être tout l'espace image si le noyau de \(\Theta\) n'est pas contenu dans cet hyperplan.

Le document ne justifie pas cette propriété dans le cas général. Le Théorème 2(c), tel qu'énoncé sans hypothèse, a donc une lacune dans sa preuve.

## 2. Correction conditionnelle suffisante

Une hypothèse simple suffit :

[
\dim\ker\Theta=1.
]

En effet, chaque hyperplan \(H_i\) de \(\mathcal H\) est défini par l'égalité de deux valeurs de groupes distincts. La direction universelle
\[
(\mathbf 1_{S_F},-\mathbf 1_{S_G})\in\ker\Theta
\]
annule cette différence ; elle appartient donc à chaque \(H_i\). Si \(\dim\ker\Theta=1\), alors
\[
\dim\Theta(H_i)=\dim H_i-\dim\ker\Theta
=(\dim E-1)-1=\dim E-2,
\]
tandis que
\[
\dim\operatorname{Im}\Theta=\dim E-1.
\]
Donc \(\Theta(H_i)\) est bien un sous-espace propre de \(\operatorname{Im}\Theta\). Les \(\ker M_\sigma\cap\operatorname{Im}\Theta\) sont eux aussi des sous-espaces. La non-couverture d'un espace vectoriel sur \(\mathbb Q\) par une réunion finie de sous-espaces propres fournit alors un \(\sigma_0\) tel que
\[
\operatorname{Im}\Theta\subseteq\ker M_{\sigma_0}.
\]

Une condition suffisante déjà présente dans le Théorème 2(a) est la connexité du graphe biparti des groupes de coefficient 1 : elle entraîne \(\dim\ker\Theta=1\).

## 3. Portée sur les calculs archivés

Le rapport de calcul cité dans le dossier annonce \(\dim\ker\Theta=1\) pour les 39 instances (34 à 7 points et 5 à 6 points). La lacune ne remet donc pas en cause les sorties finies déjà archivées ; elle empêche de promouvoir la preuve abstraite sans ajouter l'hypothèse ou démontrer une propriété générale équivalente.

Pour F₁, la suite 3 affirme le Théorème 3′ sous (H), mais n'établit pas explicitement que le graphe biparti associé à \((F_v,G_v)\) est connexe pour **tout** point admissible. Les 39 calculs ne suffisent pas à établir cette affirmation universelle.

## 4. Effet sur le Théorème 3′

Le passage « on conclut avec le Théorème 2(d) » doit donc être suspendu tant que l'une des deux voies n'est pas accomplie :

1. ajouter et démontrer, sous les hypothèses du Théorème 3′, \(\dim\ker\Theta=1\) (par exemple via la connexité du graphe biparti) ; ou
2. reformuler le Théorème 3′ avec cette hypothèse explicite et limiter le corollaire F₁ aux spécialisations où elle est certifiée.

Le statut correct demeure **[D-cand]**, avec une lacune identifiée, et non une preuve complète.

## 5. Action de correction

Le Théorème 2(c) doit être réécrit avec l'hypothèse \(\dim\ker\Theta=1\), ou sa preuve doit fournir une autre justification que chaque image \(\Theta(H_i)\) est propre. Les résultats des 39 instances restent des calculs exacts archivés, mais ils ne doivent pas être utilisés comme substitut à la preuve universelle.
