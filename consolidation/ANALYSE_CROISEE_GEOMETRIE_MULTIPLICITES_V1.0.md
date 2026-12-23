# Analyse croisée géométrie × multiplicités effectives — V1.0

Date : 2026-12-21  
Statut : **[Calc] audit descriptif exact des deux tableaux archivés**, sans nouvelle preuve d'idéal.  
Sources : branche `claude/consolidation-homometrie-2026-12-19`, fichiers `copies_pr44/resultats_reduction.json`, `resultats_mecanisme_quadratique.json`, `resultats_immerges_T3.json`.

## 1. Méthode

Les 90 cas de réduction ont été rapprochés des 90 cas du tableau des multiplicités effectives par l'identifiant exact construit à partir de `k` et de l'ensemble `A`. Les 90 clés correspondent, sans doublon ni absence.

Pour chaque cas, on lit le dictionnaire `m_eff_classes_fautives`. Chaque entrée représente une classe fautive et sa multiplicité effective. On distingue :
- classe de multiplicité 2 ;
- classe de multiplicité au moins 3.

Cette analyse ne recalcule pas les noyaux ni les certificats rationnels. Elle agrège les valeurs archivées et les croise avec la classification géométrique et les 25 identifiants T3.

## 2. Vue agrégée par type géométrique

| Type géométrique | Cas | Classes fautives | Classes m_eff=2 | Classes m_eff≥3 | Part des classes ≥3 | Moyenne de classes ≥3 par cas |
|---|---:|---:|---:|---:|---:|---:|
| Collision pure | 44 | 214 | 174 | 40 | 18,7 % | 0,91 |
| Dégénérescence pure | 35 | 265 | 206 | 59 | 22,3 % | 1,69 |
| Mixte | 11 | 110 | 57 | 53 | 48,2 % | 4,82 |
| **Total** | **90** | **589** | **437** | **152** | **25,8 %** | **1,69** |

Le phénomène le plus net est la concentration des classes de multiplicité effective supérieure à 2 dans les cas mixtes : 53 classes sur 110, soit 48,2 %. La part est nettement plus faible dans les collisions pures (18,7 %) et les dégénérescences pures (22,3 %).

Ce contraste est descriptif. Il ne prouve pas que le mélange de branches cause l'augmentation de multiplicité, ni que les classes à m_eff≥3 sont responsables du défaut tangent.

## 3. Nombre de classes m_eff≥3 par cas

| Type | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Collision pure | 27 | 2 | 12 | 1 | 1 | 0 | 0 | 1 | 0 | 0 |
| Dégénérescence pure | 17 | 8 | 1 | 3 | 0 | 0 | 3 | 2 | 1 | 0 |
| Mixte | 0 | 1 | 1 | 1 | 0 | 4 | 3 | 0 | 0 | 1 |

La séparation est instructive :
- 27/44 collisions pures n'ont aucune classe de multiplicité effective supérieure à 2 ;
- 17/35 dégénérescences pures n'en ont aucune non plus ;
- les 11 cas mixtes ont tous au moins une classe de multiplicité effective supérieure à 2, et 8/11 en ont au moins 5.

Cela affine la simple partition des cas par maximum global. Le mécanisme de Newton peut agir sur les classes m_eff=2 d'un cas qui contient aussi d'autres classes de multiplicité supérieure ; il ne faut donc pas résumer un cas entier à sa seule multiplicité maximale.

## 4. Croisement avec les premiers immergés T3

Les 25 cas T3 couvrent 257 classes fautives :
- 165 classes à m_eff=2 ;
- 92 classes à m_eff≥3 ;
- soit 35,8 % de classes à multiplicité effective supérieure à 2 ;
- moyenne : 3,68 classes m_eff≥3 par cas T3.

Dans les 65 cas sans premier immergé T3, on compte 332 classes :
- 272 à m_eff=2 ;
- 60 à m_eff≥3 ;
- soit 18,1 % de classes à multiplicité effective supérieure à 2 ;
- moyenne : 0,92 classe m_eff≥3 par cas.

| Sous-corpus | Cas | Classes | Classes m_eff≥3 | Part m_eff≥3 | Moyenne m_eff≥3 / cas |
|---|---:|---:|---:|---:|---:|
| Premier immergé T3 | 25 | 257 | 92 | 35,8 % | 3,68 |
| Sans premier immergé T3 | 65 | 332 | 60 | 18,1 % | 0,92 |

L'association est marquée dans ce corpus : les cas possédant le premier immergé T3 ont environ deux fois la proportion de classes m_eff≥3. C'est une corrélation exploratoire, non une implication logique ni une explication de la nilpotence.

## 5. Hypothèses désormais mieux ciblées

- **H-G1 [Hyp]** : les cas mixtes sont associés à une multiplicité effective élevée distribuée sur plusieurs classes fautives.
- **H-G2 [Hyp]** : les premiers immergés T3 sont associés à une densité plus élevée de classes m_eff≥3.
- **H-G3 [Hyp]** : dans les cas non mixtes, le défaut de réduction peut exister même lorsque toutes les classes ont m_eff≤2 ; la présence de T3 ne se réduit donc pas à la seule obstruction Newton de multiplicité élevée.

H-G3 est déjà motivée par les 3 cas T3 avec m_eff maximal 2 : ils sont des dégénérescences pures. Ce constat est calculé dans le corpus ; son interprétation structurelle reste ouverte.

## 6. Prochain test utile

Ne pas recalculer les certificats. Construire, à partir des données existantes, une table par cas et par classe contenant simultanément :
1. classe fautive et m_eff ;
2. degré minimal q où le générateur est non nul ;
3. support intra/interclasse du certificat ;
4. présence ou absence dans les 25 cas T3 ;
5. dimensions E_tangent et E_collision du cas.

Puis comparer les classes m_eff≥3 des cas mixtes aux classes m_eff≥3 des dégénérescences pures. Le but est de voir si les générateurs d'ordre supérieur s'alignent sur les classes qui contribuent au défaut tangent, ou si cette corrélation disparaît au niveau classe.

**Critère de réfutation :** si les classes m_eff≥3 ne se distinguent pas par leur degré minimal, leurs supports ou leur relation aux espaces tangents, abandonner l'hypothèse d'un mécanisme commun fondé sur la multiplicité et revenir à une analyse des relations exactes entre classes.

## 7. Limites

- Les données sont celles des 90 configurations singulières bornées, pas une classification exhaustive de toutes les configurations admissibles.
- Les agrégats par classe ne sont pas indépendants : plusieurs classes appartiennent au même cas.
- Une corrélation au niveau cas ne prouve pas un mécanisme algébrique.
- Le nombre de cas mixtes est faible (11) ; toute interprétation doit rester exploratoire.
- Aucun statut de preuve n'est modifié : calculs descriptifs seulement.

