# Erratum d'audit — Théorème 2(c) : preuve par préimages déjà présente dans la suite 2

Date : 21 décembre 2026  
Statut : correction d'un audit précédent.

## 1. Rétractation du diagnostic de lacune

Le fichier `AUDIT_LACUNE_THEOREME_2C_2026-12-21.md` concluait que la preuve du Théorème 2(c) nécessitait \(\dim\ker\Theta=1\), parce que les images des hyperplans de collision par \(\Theta\) n'étaient pas démontrées propres dans \(\operatorname{Im}\Theta\).

Ce diagnostic est **erroné comme diagnostic de l'état du dossier complet** : il a été établi après lecture de la preuve initiale dans `FORMALISATION_DEFORMATION_FACTORIELLE.md` et de la suite 3, mais sans intégrer l'erratum déjà présent dans `FORMALISATION_SUITE_2.md`, §1.

## 2. Preuve correcte déjà présente dans la suite 2

La suite 2 raisonne dans l'espace des paramètres \(E\) :

1. Pour tout \(e\in E\setminus\mathcal H\), le Théorème 1 donne une paire homométrique étiquetée. Elle réalise au moins un appariement signé \(\sigma\) dans un ensemble fini \(\Sigma\).
2. Donc
   \[
   E=\bigcup_{\sigma\in\Sigma}\Theta^{-1}(\ker M_\sigma)\;\cup\;\mathcal H.
   \]
3. Chaque \(\Theta^{-1}(\ker M_\sigma)\) est un sous-espace vectoriel de \(E\). La réunion \(\mathcal H\) est une réunion finie de sous-espaces propres de \(E\), car chaque hyperplan de collision ne contient pas le point initial.
4. Un espace vectoriel sur \(\mathbb Q\) ne peut être réunion finie de sous-espaces propres. Par conséquent, au moins un des sous-espaces \(\Theta^{-1}(\ker M_\sigma)\) est égal à \(E\).
5. Ainsi \(\operatorname{Im}\Theta\subseteq\ker M_{\sigma_0}\), et le point initial montre que \(\sigma_0\) est réalisé par la paire initiale.

Cette preuve n'utilise **pas** que \(\Theta(H_i)\) soit propre dans \(\operatorname{Im}\Theta\), et n'a donc pas besoin de \(\dim\ker\Theta=1\).

## 3. Statut corrigé

- La preuve par préimages du Théorème 2(c), telle qu'écrite dans `FORMALISATION_SUITE_2.md` §1, est le bon argument à auditer et à conserver.
- Le diagnostic de lacune du fichier `AUDIT_LACUNE_THEOREME_2C_2026-12-21.md` est rétracté.
- Le complément `AUDIT_CONNEXITE_GRAPHE_F1_2026-12-21.md` peut être conservé comme calcul/preuve candidate structurelle supplémentaire sur le graphe universel de F₁, mais il n'est pas une condition nécessaire à la preuve du Théorème 2(c).
- Le Théorème 3′ reste [D-cand] pour les autres étapes de sa preuve et pour sa fidélité mathématique globale ; il ne doit pas être présenté comme certifié sur la seule base de cet erratum.

## 4. Cause de l'erreur et règle de contrôle

La première version du Théorème 2(c) dans le document initial utilisait une formulation par images et laissait une lacune. La suite 2 a remplacé cet argument par une preuve par préimages. Un audit d'un dossier évolutif doit examiner les errata et suites correctives avant de conclure qu'une objection reste ouverte.

Aucun calcul historique n'a été relancé.
