# Audit indépendant de la synthèse Claude — homométrie k=7

Date : 19 décembre 2026  
Dépôt : `cedrati/maths`  
Branche : `chatgpt/audit-homometrie-k7-2026-12-19`  
Rattachement : PR #20 de Claude ; aucun fichier Claude modifié.

## 1. État de la PR #20

Au moment de l'audit, la PR #20 est ouverte, en brouillon, non fusionnée, et contient 290 fichiers ajoutés, 55 380 additions et zéro suppression. La règle « ne rien supprimer » est explicitement consignée dans `contributions/claude/REGLES_DE_TRAVAIL_CLAUDE.md`. Le point d'entrée de synthèse est cohérent avec le contenu de la branche. Aucun changement de `main` ni du Journal central n'est proposé.

Lien : https://github.com/cedrati/maths/pull/20

## 2. Audit de la preuve candidate F₁

### Vérifications indépendantes effectuées

La famille est
[
A(u,c)=u{0,1,3,6}cup(c+u{0,1,5}),quad
B(u,c)=u{0,3,5,6}cup(c+u{0,4,5}).
]

- L'identité de factorisation `A(x)=T(x)S(x)`, `B(x)=T^*(x)S(x)` établit bien l'égalité des autocorrélations dans l'anneau de groupe ; elle se réduit modulo p lorsque les supports restent de cardinal 7.
- Les 21 différences non orientées génériques se répartissent bien en neuf différences internes et douze croisées ; les cinq classes de multiplicité 2 sont `u,3u,5u,c-u,c`.
- J'ai réénuméré exactement les 3 840 permutations signées de ces cinq classes doublées. Les seuls systèmes identiquement cohérents ont rang 4 et donnent exactement les quatre transformations annoncées. Les autres sont incompatibles sur Q.
- J'ai recalculé les facteurs de Smith des 10 080 systèmes augmentés intervenant dans la trivialité `B=±A+t` (7! bijections et deux signes). Les seuls premiers de mauvaise réduction sont `{2,3,5,7,11}`, donc aucun pour p≥13.
- J'ai recompté directement la famille F₁ par canonisation diédrique pour p=13,17,19,23,29,31. Résultats : 0, 16, 27, 55, 112, 135, exactement `(p−1)(p−13)/4`.

Les scripts de Claude pour les cas spéciaux donnent 35 rapports candidats, dont 22 admissibles et non triviaux ; chaque fibre rationnelle calculée est l'orbite de quatre paramètres. Le transport des cas spéciaux vers les corps finis utilise des sommes de puissances paires comme conditions nécessaires, puis élimine les premiers possibles jusqu'à 31. L'architecture de cet argument est correcte : l'égalité de multiensembles implique l'égalité de ces sommes, et les premiers divisant tous les numérateurs sont une liste finie. Le détail des calculs de tous les 78 144 cas reste à faire relire ou à reproduire intégralement avant de qualifier la preuve de certifiée.

### Statut proposé

La preuve F₁ est **très solide comme preuve candidate assistée par ordinateur**. Je n'ai pas trouvé de contre-exemple à la formule
[
N_{F_1}(p)=rac{(p-1)(p-13)}4,quad pge13.
]
Je recommande néanmoins de conserver l'étiquette [D-cand] jusqu'à une reproduction indépendante intégrale des scripts et une vérification des sorties, pas seulement des résultats résumés.

## 3. Nouveau recoupement exact : petits premiers p=13 et p=17

J'ai effectué une énumération indépendante de toutes les `C(p,7)` parties, en utilisant comme clé les 21 distances circulaires exactes avec multiplicités, puis en quotientant les ensembles par translations et réflexions.

Résultats :

| p | Paires non triviales de G-orbites | F₁ seulement | Sporadique seulement | Les deux familles | Aucune |
|---:|---:|---:|---:|---:|---:|
| 13 | 2 | 0 | 2 | 0 | 0 |
| 17 | 24 | 8 | 8 | 8 | 0 |

- À p=13, les deux paires sont des réductions de la troisième forme sporadique de Smith. Elles ne viennent pas de F₁.
- À p=17, les 24 paires se répartissent en huit propres à F₁, huit propres aux formes sporadiques, et huit qui appartiennent aux deux descriptions après réduction modulo 17.
- Les dix collisions mixtes (symétrie involutive d'un côté, absence de symétrie involutive de l'autre) précédemment trouvées se répartissent ainsi : les deux témoins p=13 sont sporadiques ; les huit témoins p=17 appartiennent à F₁.

Cela explique les dégénérescences de petit premier et justifie de ne pas extrapoler la formule globale au cas p=13. Cela ne contredit pas la formule globale revendiquée à partir de p=23.

Le programme compagnon `audit_petits_p_k7.py` reproduit cette énumération sans dépendance externe.

## 4. Classification entière de Smith : portée exacte

Le programme `z7.c` est une énumération exacte des 7-parties d'entiers de diamètre ≤64 : il fixe les extrémités à 0 et D, prend un représentant par réflexion, calcule et trie les 21 différences positives, puis groupe par clé complète. Ici, contrairement au balayage modulaire, il n'utilise pas de hash probabiliste.

Le fichier `paires_Z7_64.txt` contient 315 lignes, chacune composée exactement de deux ensembles. Le vérificateur `classif_Z7_64.py` les répartit en 295 paires F₁ et 20 paires qui sont des dilatées des cinq formes sporadiques ; aucune autre paire n'est signalée.

C'est une **vérification exhaustive dans le domaine diamètre ≤64**, pas une preuve de la classification de Smith pour tous les entiers. La complétude de Smith 2011 reste donc le verrou logique de la formule globale générale.

Petite incohérence documentaire : le docstring de `classif_Z7_64.py` dit encore « diamètre ≤40 », alors que le code et les données utilisent bien 64. Cela ne semble pas affecter le calcul, mais le commentaire devrait être corrigé par erratum additif, sans réécrire l'original.

## 5. État du balayage modulaire à p=181

La PR #20 contient `sorties7/b7_181.txt` avec 265 lignes, chacune donnant une paire candidate. En revanche, `sorties7/post7.txt` et `sorties7/journal.txt` s'arrêtent à p=179. Le fichier p=181 n'est donc pas encore intégré au traitement de relèvement / classification des exceptions dans les journaux fournis.

Il faut distinguer :
- balayage des paires homométriques à p=181 ;
- réduction par multiplicateurs ;
- test de relèvement de toutes les paires et certification de l'absence de nouvelle exception.

La présence du fichier brut permet de dire que le balayage a avancé, mais ne suffit pas à affirmer que le traitement des exceptions est terminé à p=181. Le résumé de statut devrait préciser ce point.

## 6. Réserve technique sur le balayage C modulaire

Dans `balayage_k7.c`, le commentaire d'en-tête parle encore de 15 distances, alors que `NP=21` et que `key_of` calcule bien 21 distances : commentaire périmé, non erreur de calcul.

Le traitement des collisions de hash est toutefois incomplet : dans un groupe de même hash, le code compare chaque clé à la première clé du groupe. Si une collision de hash entre deux clés distinctes survient, les clés différentes sont signalées puis ignorées ; le code ne repartitionne pas le groupe par clé exacte. Cela peut produire un faux négatif (pas de faux positif), même si une collision 64 bits est extrêmement improbable. Pour un recensement revendiqué exhaustif, il faut grouper par la clé complète de 21 octets, ou utiliser le hash uniquement pour créer des buckets puis trier chaque bucket par clé complète.

Ce point est indépendant de l'énumération entière `z7.c`, qui utilise directement la clé complète.

## 7. Recommandations d'arbitrage

1. Conserver F₁ en [D-cand assistée], avec les scripts et sorties.
2. Garder la formule globale P₇ conditionnelle à la complétude de Smith ; ne pas la promouvoir en théorème inconditionnel.
3. Ajouter un erratum de statut pour p=181 : fichier de balayage brut présent, post-traitement de relèvement non encore intégré.
4. Ne pas créer de nouvel identifiant PR-xx / H-PR pour l'instant. Garder « Homométrie cyclique k=7 » comme intitulé de dossier provisoire, et arbitrer l'identifiant après l'audit de la classification entière et la fermeture du domaine p≤431.
5. Conserver les branches #19 et #20 en brouillon jusqu'à arbitrage humain. Aucun fichier de Claude, aucune branche Claude, aucun Journal central et aucune branche `main` n'ont été modifiés par cet audit.
