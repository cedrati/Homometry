# Correction de notation du pilote de géométrie des quotients — V1.1

Date : 21 décembre 2026  
Document corrigé : `ANALYSE_QUOTIENTS_TRIPLETS_INTERCLASSES_PILOTE_V1.0.md`  
Statut : correction mathématique de la définition du quotient mesuré ; les dix valeurs numériques du pilote sont conservées et reproduites par le script exhaustif.

## 1. Distinction indispensable entre deux quotients

Pour (T=\{a,b,c\}), on conserve la définition
\[
W_T=\sum_{j\notin T} U_j,
\]
où la classe cible appartient bien à (W_T).

Le quotient ambiant est
\[
V_d/W_T.
\]
Cependant, les dimensions numériques du pilote (3, 5, 6, 11) ne sont pas celles de tout ce quotient ambiant. Elles correspondent au sous-espace engendré par les trois images retirées :
\[
Q_T^{\mathrm{src}}
:=
\frac{W_T+U_a+U_b+U_c}{W_T}
\subseteq V_d/W_T.
\]
On doit donc réserver le nom (Q_T^{\mathrm{src}}) à cet espace source mesuré. Les trois images sont
\[
\overline U_i=(U_i+W_T)/W_T
\subseteq Q_T^{\mathrm{src}}.
\]

La dimension de (V_d/W_T) est en général plus grande que celle de (Q_T^{\mathrm{src}}). La table du pilote donne (dim Q_T^{\mathrm{src}}), et non (dim(V_d/W_T)).

## 2. Intersections et cible

La minimalité du triplet implique :
\[
\overline f\ne0,
\qquad
\overline f\in\overline U_a\cap\overline U_b\cap\overline U_c.
\]
Les intersections par paires et l'intersection triple doivent être calculées dans (Q_T^{\mathrm{src}}), ou de manière équivalente dans le sous-espace de (V_d/W_T) engendré par les trois images.

## 3. Contrôle numérique

Les dix exemples de V1.0 ont été recalculés indépendamment avec élimination rationnelle exacte par BigInt. Les dimensions de (Q_T^{\mathrm{src}}), des trois images, des intersections deux à deux et de l'intersection triple reproduisent toutes les valeurs de la table V1.0.

Le script exhaustif `analyse_quotients_triplets_interclasses.py` encode désormais explicitement cette distinction et vérifiera, pour chaque triplet positif, que la cible est non nulle dans le quotient, appartient à la somme des trois images et appartient séparément à chacune d'elles.

## 4. Portée

Cette correction ne modifie aucun résultat numérique du pilote. Elle corrige la notation et la description de l'espace dont les dimensions sont reportées. Les résultats restent des calculs exacts sur les exemples du corpus fini ; aucune généralisation n'est affirmée.
