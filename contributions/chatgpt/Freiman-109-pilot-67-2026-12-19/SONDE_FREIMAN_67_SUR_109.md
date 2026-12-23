# Sonde Freiman sur les fibres ambiguës k=7, diamètres 26–45 — pilote partiel

Date : 19 décembre 2026  
Branche indépendante : `chatgpt/freiman-109-pilot-67-2026-12-19`  
Base : `main`.  
Périmètre : prolongement de la sonde Freiman de la PR #35 sur les 109 fibres de la PR #34.

## 1. Énumération de référence [Calc exact]

Le programme C++ de la PR #34 a été recompilé et relancé indépendamment. Résultats reproduits :

| Quantité | Valeur |
|---|---:|
| Configurations normalisées brutes | 7 967 960 |
| Classes modulo réflexion | 3 984 640 |
| Signatures distinctes | 3 984 531 |
| Fibres ambiguës | 109 |
| Membres de fibres ambiguës | 218 |
| Taille maximale d'une fibre | 2 |

Chaque fibre ambiguë contient donc deux classes modulo réflexion sur ce domaine fini.

## 2. Sonde factorielle et dimension de Freiman [Calc exact partiel]

Pour chaque fibre traitée, on prend un représentant (A), on factorise exactement
(P_A(x)=\sum_{a\in A}x^a\) sur \(\mathbb Z[x]\), puis on calcule pour chaque facteur irréductible le rang rationnel des relations de sommes de deux termes de son support. La dimension est
\[
d_F(E)=|E|-1-\operatorname{rank}_{\mathbb Q}(R_E),
\qquad
a+b=c+d\Rightarrow e_a+e_b-e_c-e_d=0.
\]
On relève le minimum \(\rho_F(P_A)\) sur les facteurs distincts de (P_A). La réflexion d'un support ne change pas cette dimension ; les facteurs réciproques de (P_A P_A^\#\) n'ajoutent donc pas de nouvelle valeur.

**67 fibres sur 109 ont été factorisées et analysées exactement** dans cette passe. Les 42 restantes ne sont pas déclarées négatives : la factorisation exacte a dépassé le budget d'exécution sur le cas suivant (le premier non traité, indice 68 dans l'ordre de sortie C++). Il s'agit d'une limite de calcul, pas d'un résultat mathématique.

Sur les 67 cas terminés :

| Profil | Nombre |
|---|---:|
| Deux paires non réciproques dans la factorisation de (P_A) | 67/67 |
| Facteurs réciproques distincts présents dans (P_A) : aucun | 59 |
| Facteurs réciproques distincts présents dans (P_A) : un | 7 |
| Facteurs réciproques distincts présents dans (P_A) : deux | 1 |
| \(\rho_F=2\) | 54 |
| \(\rho_F=1\) | 13 |

Les 13 cas avec \(\rho_F=1\), dans l'ordre de sortie de l'énumérateur, sont :

| Indice | Diamètre | Représentant (A) | Facteurs réciproques distincts dans (P_A) | Dimensions des supports factoriels |
|---:|---:|---|---:|---|
| 5 | 30 | {0,1,3,6,25,26,30} | 1 | [2,1,2] |
| 12 | 37 | {0,1,3,6,32,33,37} | 1 | [2,1,2] |
| 19 | 44 | {0,1,5,38,39,41,44} | 1 | [2,1,2] |
| 22 | 31 | {0,1,16,20,25,26,31} | 1 | [1,3,2] |
| 31 | 34 | {0,3,15,16,19,25,34} | 1 | [1,2,1] |
| 32 | 29 | {0,4,5,9,17,20,29} | 1 | [1,1,2] |
| 35 | 43 | {0,4,12,23,24,27,43} | 1 | [1,2,1] |
| 45 | 26 | {0,2,14,16,20,22,26} | 0 | [2,1] |
| 49 | 30 | {0,2,14,18,22,24,30} | 0 | [2,1] |
| 50 | 30 | {0,4,6,10,18,20,30} | 0 | [2,1] |
| 51 | 30 | {0,4,6,14,18,20,30} | 0 | [1,1] |
| 58 | 32 | {0,2,10,20,24,26,32} | 0 | [1,2] |
| 61 | 32 | {0,2,6,12,22,24,32} | 2 | [1,2,1,2] |

## 3. Lecture mathématique prudente

1. Le profil de deux paires non réciproques se maintient dans les 67 factorisations terminées. C'est un soutien expérimental supplémentaire à C1, mais pas une conclusion sur les 42 cas non traités ni sur tous les diamètres.
2. Le candidat \(\rho_F\) n'est **pas** un séparateur simple entre les sporadiques et les autres fibres : il vaut 1 dans 13/67 cas, dont cinq cas sans facteur réciproque distinct dans (P_A) (indices 45, 49, 50, 51, 58).
3. La présence de facteurs réciproques ne suffit donc pas à expliquer les chutes de dimension de Freiman. Le support d'au moins un facteur non réciproque peut lui-même être de dimension 1.
4. Cette sonde ne calcule pas encore l'invariant intrinsèque (d_{\mathrm{fact}}) défini dans la formalisation récente de Claude. La comparaison \(\rho_F\) / (d_{\mathrm{fact}}) reste à faire.
5. Elle ne réfute pas la borne candidate sur les relèvements communs : elle montre seulement que \(\rho_F=1\) apparaît aussi hors du sous-corpus sporadique étudié initialement.

## 4. Statuts

- Énumération 26–45 et 109 fibres : **[Calc exact]**.
- Factorisations et dimensions de Freiman pour les 67 fibres terminées : **[Calc exact]**.
- Deux paires non réciproques sur ces 67 cas : **[Calc exact]**.
- Profil des 42 cas restants : **[À calculer]**.
- Interprétation de \(\rho_F\) comme borne du rang d'un relèvement multivarié commun : **[Conj]**.
- C2 universelle : **[Ouverte]**.

Aucun fichier existant n'est modifié. Les PR #27, #34 et #35, les branches Claude, `main) et le Journal central restent intacts.
