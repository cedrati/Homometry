# Troisième contre-vérification de l'isolement de F₁

*19 décembre 2026 — contribution indépendante, ajout seul.*

## Résultat

Un troisième moteur a été écrit et exécuté sur les données de F₁, sans PARI, SymPy, Sage ni calcul flottant.

- Les 35 rapports exceptionnels sont reconstruits à partir des 16 formes linéaires de différences, plus la forme nulle.
- Les 22 rapports admissibles et non triviaux sont retrouvés exactement.
- Le représentant générique \(t=20\) donne 32 appariements.
- Pour chacun des 22 rapports spéciaux, les 32 appariements génériques et tous les appariements propres au rapport ont été parcourus.
- Total des appariements spéciaux vérifiés : **13 440**.
- Aucun appariement n'échappe au réseau de \(F_1\) ou à la droite de dilatation spéciale.

## Méthode indépendante

Pour chaque matrice entière \(M_\sigma\), le certificat combine trois contrôles :

1. **Inclusion exacte :** multiplication entière vérifiant \(M_\sigma E=0\).
2. **Indépendance et saturation :** un mineur maximal explicite de la matrice des vecteurs de base \(E\) vaut \(+1\) ou \(-1\). Cela prouve directement que le réseau engendré par \(E\) est primitif dans \(\mathbb Z^{14}\).
3. **Rang inférieur certifié modulo un premier :** élimination de Gauss dans \(\mathbb F_{1\,000\,003}\). Le rang modulo \(p\) est une borne inférieure du rang rationnel.

Si \(E\) contient \(s\) vecteurs indépendants, \(M_\sigma E=0\), et \(\operatorname{rang}(M_\sigma\bmod p)=14-s\), alors le rang rationnel de \(M_\sigma\) est exactement \(14-s\). Le noyau entier a donc le même rang que \(E\). Comme \(E\) est primitif, on obtient l'égalité du réseau entier :
\[
\ker(M_\sigma)\cap\mathbb Z^{14}=\mathbb Z E.
\]

Cette stratégie diffère du calcul de rang exact par élimination rationnelle et du pgcd de tous les mineurs maximaux employés dans le moteur précédent. Elle produit en outre un témoin court de saturation : un seul mineur unité par réseau.

## Certificats de saturation

- Base générique \(E_{F_1}=(1_A,1_B,U,C)\) : colonnes (1, 2, 5, 8), déterminant \(+1\).
- Pour les 22 rapports spéciaux, les bases \((1_A,1_B,X_t)\) possèdent chacune un mineur \(3\times3\) égal à \(+1\) ou \(-1\). Les colonnes témoins sont imprimées dans la sortie du script.

## Rang des matrices

- Appariements génériques : rang modulaire 10, base \(F_1\) de rang 4 dans le noyau.
- Appariements propres aux rapports spéciaux : rang modulaire 11, base spéciale de rang 3 dans le noyau.

Dans chaque cas, la borne inférieure modulaire et la borne supérieure fournie par le noyau exact coïncident. Ce n'est pas une simple heuristique probabiliste : une seule réduction modulo un premier suffit ici parce que l'inclusion exacte et l'indépendance du noyau donnent l'autre inégalité.

## Portée et limites

Ce calcul confirme indépendamment les certificats des 22 spécialisations de \(F_1\). Il ne prouve pas l'exhaustivité des appariements pour des paires qui ne sont pas déjà dans \(F_1\), et ne répond donc pas à la question globale B.

Le résultat est relatif à la convention de l'étude : égalité du multiensemble des différences vectorielles, avec translations, permutations et retournement global traités selon les conventions fixées dans la PR #23.

## Fichiers

- \`THIRD_ENGINE_CERTIFICATS_F1.py\` : moteur autonome.
- \`THIRD_ENGINE_SORTIE_F1.txt\` : sortie complète des 22 rapports.
