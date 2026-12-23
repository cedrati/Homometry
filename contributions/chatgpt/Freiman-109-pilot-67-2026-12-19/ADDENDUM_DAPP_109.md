# Addendum — comparaison des réseaux d’appariement et de la déformation factorielle sur les 109 fibres

Date : 19 décembre 2026  
Branche : `chatgpt/freiman-109-pilot-67-2026-12-19`  
Complément de `ADDENDUM_COMPARAISON_FREIMAN_DFACT_109.md`. Aucun rapport antérieur n’est remplacé.

## 1. Résultat principal [Calc exact]

Les 109 fibres ambiguës de diamètres 26–45 ont été reprises dans le même ordre que la sortie de l’énumérateur de la PR #34. Pour chacune, tous les appariements compatibles avec les distances ont été énumérés, puis le rang de leur matrice a été calculé exactement sur \\(\\mathbb Q\\).

On définit
\\[
d_{\\mathrm{app}}(A,B)
=\\max_{\\sigma}\\bigl(14-\\operatorname{rank}_{\\mathbb Q}(M_\\sigma)-2\\bigr),
\\]
où \\(M_\\sigma\\) contient les 21 égalités signées de différences associées à l’appariement \\(\\sigma\\). Les deux dimensions retranchées sont les translations indépendantes de A et B. Les arêtes sont orientées par indices croissants dans les deux ensembles ordonnés ; les distances positives égales déterminent alors directement les correspondances orientées.

**Comparaison complète :**
| Valeur | Nombre de fibres |
|---|---:|
| \\(d_{\\mathrm{app}}=1\\) | 7 |
| \\(d_{\\mathrm{app}}=2\\) | 102 |
| Total | 109 |

Le résultat coïncide fibre par fibre avec le \\(D_{\\mathrm{fact}}\\) intrinsèque calculé dans l’addendum précédent :

\\[
\\boxed{d_{\\mathrm{app}}(A,B)=D_{\\mathrm{fact}}(A,B)
\\quad\\text{sur les 109 fibres testées.}}
\\]

Il n’y a **aucun désaccord** sur les 109 cas.

## 2. Étendue du calcul

- Fibres ambiguës analysées : 109.
- Appariements complets examinés, en cumulant les fibres : **15 072**.
- Plus grand nombre d’appariements pour une seule fibre : **3 456**.
- Rangs calculés par réduction exacte de matrices sur \\(\\mathbb Q\\), sans flottants.
- Le calcul des appariements est indépendant de la construction de \\(\\Theta\\) utilisée pour \\(D_{\\mathrm{fact}}\\) : il repart des deux ensembles A et B et de leurs distances, et ne lit aucune matrice d’appariement pré-calculée.

Les sept fibres où la valeur commune vaut 1 sont exactement les indices 49, 51, 58, 86, 95, 97 et 99, déjà listés dans l’addendum factoriel. Les 102 autres ont la valeur 2.

## 3. Interprétation et limites

Cette concordance est un résultat expérimental exact sur un corpus fini, et un soutien fort à l’identification de \\(D_{\\mathrm{fact}}\\) avec la dimension maximale des réseaux d’appariement pour ces fibres.

Elle **ne prouve pas** l’égalité universelle
\\[
D_{\\mathrm{fact}}=d_{\\mathrm{app}}
\\]
pour toute paire homométrique à sept points, ni au-delà du domaine de diamètres 26–45. Elle ne démontre pas non plus C1 ou C2 dans leur généralité.

La prochaine étape utile est de chercher une preuve structurelle de cette égalité, en séparant :
1. la construction de déformations factorielles qui induisent des appariements ;
2. la possibilité qu’un réseau d’appariement admette des directions qui ne proviennent d’aucune déformation factorielle admissible.

## 4. Statuts

- Énumération des 109 fibres : **[Calc exact]**, héritée de la PR #34.
- Énumération des appariements compatibles : **[Calc exact]**, 15 072 appariements.
- Calcul des rangs \\(d_{\\mathrm{app}}\\) : **[Calc exact]**, arithmétique rationnelle.
- Égalité fibre par fibre \\(d_{\\mathrm{app}}=D_{\\mathrm{fact}}\\) sur ce corpus : **[Calc exact]**.
- Égalité universelle : **[Conj / À démontrer]**.

Le pilote Freiman 67/109, les deux addenda précédents et toutes les autres contributions restent conservés.
