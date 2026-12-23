# Addendum — comparaison exacte de Freiman et de la déformation factorielle sur les 109 fibres

Date : 19 décembre 2026  
Branche : `chatgpt/freiman-109-pilot-67-2026-12-19`  
Complète le pilote de 67 cas sans le remplacer : le rapport initial reste conservé.

## 1. Résultat

La campagne a été étendue aux **109 fibres ambiguës** de diamètres 26–45. Les factorisations de (P_A), les rangs de Freiman et les dimensions factorielles intrinsèques ont été recalculés exactement sur (mathbb Q).

Le calcul couvre les 109 fibres, et non plus seulement les 67 premières du pilote.

| Dimension de Freiman minimale \(\rho_F\) | Dimension factorielle \(D_{\mathrm{fact}}=1\) | \(D_{\mathrm{fact}}=2\) | Total |
|---:|---:|---:|---:|
| 1 | 7 | 16 | 23 |
| 2 | 0 | 86 | 86 |
| **Total** | **7** | **102** | **109** |

Donc :
- \(\rho_F=2\) dans 86/109 fibres ;
- \(\rho_F=1\) dans 23/109 ;
- \(D_{\mathrm{fact}}=2\) dans 102/109 ;
- \(D_{\mathrm{fact}}=1\) dans 7/109.

## 2. Définition utilisée pour (D_{\mathrm{fact}})

Pour chaque facteur non réciproque irréductible (f\mid P_A), on examine les choix admissibles
\[
F=fR,
\]
où (R) est un produit de facteurs réciproques de (P_A), avec les multiplicités autorisées, et où
\[
P_B=F^\#G,\qquad P_A=FG
\]
est bien un polynôme 0/1 à sept termes.

Pour chaque choix, on construit :
- l'espace (E(F,G)) imposant la conservation de tous les groupes d'exposants égaux dans (FG) et (F^\#G), y compris les groupes de coefficient total nul ;
- l'application (Theta:E\to\mathbb Q^A\times\mathbb Q^B), avec une coordonnée pour chaque groupe de coefficient 1 ;
- les deux vecteurs de translation séparés (1_A) et (1_B).

On calcule alors exactement
\[
d_{\mathrm{fact}}(F,G)
=\dim\bigl(\operatorname{Im}\Theta+
\langle 1_A,1_B\rangle\bigr)-2,
\]
puis le maximum sur les choix admissibles. Cette définition intrinsèque évite de confondre (dim E-2) avec (d_{\mathrm{fact}}) lorsque le noyau de (Theta) a une dimension supérieure à 1.

Les rangs sont calculés sur (mathbb Q) via réduction exacte de matrices, sans calcul flottant et sans matrice d'appariement.

## 3. Ce que le résultat dit de la sonde Freiman

La borne candidate précédemment proposée,
\[
\text{rang d'un relèvement commun}\leq\rho_F,
\]
est **réfutée par ce corpus fini**, si le rang admissible est identifié à (D_{\mathrm{fact}}) dans le sens ci-dessus.

En effet, **16 fibres ont \(\rho_F=1\) mais \(D_{\mathrm{fact}}=2\)**. Quelques exemples :
- indice 5 : (A=\{0,1,3,6,25,26,30\}) ;
- indice 22 : (A=\{0,1,16,20,25,26,31\}) ;
- indice 45 : (A=\{0,2,14,16,20,22,26\}) ;
- indice 68 : (A=\{0,2,10,27,29,33,39\}) ;
- indice 84 : (A=\{0,4,6,10,22,30,40\}).

La dimension de Freiman minimale des supports irréductibles n'est donc **pas** une borne supérieure du (D_{\mathrm{fact}}) observé. Elle détecte une propriété locale de chaque support, tandis que (D_{\mathrm{fact}}) porte sur les contraintes couplées du produit factoriel. Le passage de l'un à l'autre n'est pas valide en général.

Une observation plus précise demeure :
- sur ces 109 fibres, \(\rho_F=2\Rightarrow D_{\mathrm{fact}}=2\) ;
- la réciproque est fausse : parmi les 23 cas avec \(\rho_F=1\), 16 ont tout de même (D_{\mathrm{fact}}=2).

Cette implication unilatérale est un constat fini, pas un théorème général.

## 4. Les sept fibres où (D_{\mathrm{fact}}=1)

| Indice | Diamètre | Représentant (A) |
|---:|---:|---|
| 49 | 30 | {0,2,14,18,22,24,30} |
| 51 | 30 | {0,4,6,14,18,20,30} |
| 58 | 32 | {0,2,10,20,24,26,32} |
| 86 | 34 | {0,4,8,14,22,24,34} |
| 95 | 36 | {0,3,15,21,24,30,36} |
| 97 | 45 | {0,3,21,27,33,36,45} |
| 99 | 45 | {0,6,21,24,27,36,45} |

Les sept ont aussi \(\rho_F=1\). Mais le sous-ensemble des fibres de Freiman-dimension 1 est nettement plus large : 23 cas.

## 5. Contrôle du profil factoriel

La factorisation de (P_A) donne :
- 97 fibres sans facteur irréductible réciproque distinct ;
- 10 fibres avec un facteur réciproque distinct ;
- 2 fibres avec deux facteurs réciproques distincts.

Les choix admissibles (F=fR) examinés sont :
- 2 choix dans chacune des 97 premières fibres ;
- 4 choix dans chacune des 10 suivantes ;
- 8 choix dans chacune des 2 dernières.

Soit **250 choix admissibles** analysés. La dimension du noyau des contraintes (E(F,G)) vaut 3 ou 4 suivant le choix ; c'est précisément pourquoi le calcul intrinsèque via (Theta) est nécessaire.

## 6. Conséquence pour C2 et suite de travail

Cette expérience retire à (ho_F) son statut de borne candidate du rang de relèvement. Elle ne réfute pas C2 ni l'égalité éventuelle entre (D_{\mathrm{fact}}) et la dimension des réseaux d'appariement : les rangs (d_{\mathrm{app}}) des 109 fibres n'ont pas été recalculés ici.

La suite utile est donc :
1. conserver (d_F) comme invariant local de supports, sans lui attribuer une borne qu'il ne satisfait pas ;
2. calculer indépendamment (d_{\mathrm{app}}) pour les 109 fibres ;
3. comparer (D_{\mathrm{fact}}) à (d_{\mathrm{app}}), en ciblant d'abord les sept cas où (D_{\mathrm{fact}}=1), puis les seize cas où ((\rho_F,D_{\mathrm{fact}})=(1,2)).

## 7. Statuts

- 109 fibres ambiguës, chacune de taille 2 : **[Calc exact]** (énumération C++ de PR #34).
- Factorisations de (P_A) sur les 109 représentants : **[Calc exact]**.
- (\rho_F) sur les 109 : **[Calc exact]**.
- (D_{\mathrm{fact}}) intrinsèque sur 250 choix admissibles : **[Calc exact]**.
- Réfutation de (D_{\mathrm{fact}}\leq\rho_F) sur ce corpus : **[Calc exact]**.
- Implication finie (\rho_F=2\Rightarrow D_{\mathrm{fact}}=2) : **[Calc exact]**, généralité ouverte.
- Égalité (D_{\mathrm{fact}}=d_{\mathrm{app}}) sur ces 109 cas : **[À calculer]**.
- C2 universelle : **[Ouverte]**.

Le rapport initial du pilote 67/109 est conservé tel quel. Cet addendum le complète ; aucun fichier existant n'est remplacé.
