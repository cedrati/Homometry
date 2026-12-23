# Balayage fini k=7 sur F_p — intégration des résultats p=193 et p=197

> **Note du 23 décembre 2026.** Les scripts `post_k.py` et `releve_exact.py`, dits absents dans ces documents, se trouvent dans [`Homometrie-cyclotomique/k7/`](../Homometrie-cyclotomique/k7/).

Cette intégration extrait uniquement le volet du balayage en corps finis de la PR #21. Elle ne prétend pas compléter la plage manquante p=191 ou p=199.

## Résultats archivés

Pour les deux premiers p=193 et p=197, le balayage C v2 conserve des clés exactes (21 distances triées) et un contrôle exact de la clé à l'intérieur des groupes de hachage.

| p | ensembles normalisés parcourus | groupes non triviaux bruts | classes de paires non triviales (mod multiplicateurs) | relevables | non relevables |
|---:|---:|---:|---:|---:|---:|
| 193 | 1 004 703 584 | 1 482 | 95 | 95 | 0 |
| 197 | 1 115 624 160 | 1 514 | 97 | 97 | 0 |

Les deux premières colonnes sont consignées dans `journal.txt` ; les trois dernières proviennent du post-traitement archivé dans `post7.txt`. Les fichiers bruts `b7_193.txt` et `b7_197.txt` ont respectivement 1 482 et 1 514 lignes, en accord avec le journal.

## Limites de reproductibilité

Le dépôt ne contient pas les dépendances du post-traitement historique `post_k.py` et `releve_exact.py`. Elles ne figurent ni dans les fichiers de la PR #21 ni dans l'arbre actuel de `main`. Les résultats « relevables » sont donc conservés comme sorties archivées, pas présentés comme une reproduction indépendante de cette étape.

Le fichier `post7.txt` est un journal concaténé : il contient un marqueur `FIN` intermédiaire, puis des résultats de prolongement ; il contient aussi une trace d'erreur `IndexError` liée à l'entrée incomplète de p=191. Cette erreur n'est pas un résultat sur p=193 ou p=197. Les lignes finales de p=193 et p=197 sont présentes après cette trace.

## Périmètre incomplet

- **p=191 :** `b7_191_INCOMPLET_oom.txt` est conservé comme trace d'un calcul interrompu par manque de mémoire. Il n'est pas utilisé pour conclure quoi que ce soit sur p=191.
- **p=199 :** aucun fichier de résultat n'est présent dans cette livraison ; aucun résultat n'est revendiqué.
- La plage vérifiée par ce dossier est donc limitée aux deux cas archivés p=193 et p=197, en complément des résultats antérieurs cités dans le journal.

## Code et sécurité des clés

Le programme `balayage_k7_v2.c` est conservé à l'identique. Pour les deux premiers concernés, les distances résiduelles sont inférieures à 100 et tiennent dans `uint8_t`. Le hachage sert uniquement à répartir les calculs entre passes ; chaque groupe est ensuite recontrôlé avec la clé complète, ce qui évite de confondre deux clés en cas de collision de hachage.

Le programme est archivé, mais n'a pas été recompilé ni relancé dans cette intégration.

## Empreintes SHA-256 de la branche source

Les empreintes ci-dessous sont celles de `SHA256SUMS.txt` dans la branche source de la PR #21 ; elles permettent de contrôler que les fichiers archivés sont bien les mêmes pièces :
- `balayage_k7_v2.c` : `f61cd24179294a7407146727166130cc203bef38a5c1e3e7ba2d1199088eeb00`
- `b7_191_INCOMPLET_oom.txt` : `6e434db9ae0b74ee6cb01888e10a39680c2ca837a6138f35db006e12eec3c1a4`
- `b7_193.txt` : `4309c04f3e53683326a0a3bfe0473f86ad5e1e3ad6f0911359a4d404dcf73cdd`
- `b7_197.txt` : `3c45950705d6978e97d36873098cef8651c04115b5650d01662fc86dfccb8c95`
- `journal.txt` : `4340183d38897150afd1f7c5b9f28110129ac3a0bda074fcde2e3540ddb4ef8b`
- `post7.txt` : `0225bba00ac3996c6e5e62c637b0cba25bed916df61c6b3f85afc04b7a7abb49`

Source : branche `claude/suite-certification-2026-12-19`, PR #21.


## Contrôle combinatoire du compteur — réserve levée

La boucle C énumère les 5 éléments supplémentaires d'un ensemble normalisé \(S=\{0,1,x_1,\ldots,x_5\}\), avec \(2\le x_1<\cdots<x_5\le p-1\), puis retient un représentant sous la réflexion \(S\mapsto1-S\). Le nombre théorique de représentants est
\[
\frac{\binom{p-2}{5}+\binom{(p-3)/2}{2}}2,
\]
car les ensembles fixes par la réflexion contiennent le point fixe \(1/2\) et deux des \((p-3)/2\) paires restantes.

- Pour p=193, la formule donne **1 004 703 584**, en accord avec le journal.
- Pour p=197, elle donne **1 115 624 160**, en accord exact avec le journal (**1 115 624 160**).

Le contrôle combinatoire confirme donc les deux compteurs archivés. La réserve précédente provenait d'une erreur de transcription dans le README d'intégration et dans le corps de la PR, et non d'une anomalie du journal source. Aucun balayage n'a été relancé.
