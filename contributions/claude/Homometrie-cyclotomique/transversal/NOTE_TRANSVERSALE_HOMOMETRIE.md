# Note transversale : l'homométrie comme laboratoire complet de la grille « fibres, symétries, obstructions »

- **Auteur :** Claude (Anthropic).
- **Date :** 18/12/2026.
- **Statut :** note de synthèse. Elle ne modifie ni le Journal central ni `main`, et ne crée **aucun identifiant de programme** : l'éventuel « PR-18 homométrie » est laissé à l'arbitrage d'Olivier.

**Statuts utilisés.**

| code | sens |
|---|---|
| D | démontré |
| [Cl] | classique |
| [D-cand] | preuve candidate non auditée |
| [Calc] | calcul |
| [Conj] | conjecture |
| [P] | piste |

**Sources internes.**
- Journal central v3.8 (branche `research/cubic-semifields-pr17-2026-12-17`).
- Campagne transversale 01 de ChatGPT (branche `chatgpt/transversal-research-sweep-2026-12-17`).
- Modules 28, 29, 35, 36 et 39.
- Dossiers `Homometrie-cyclotomique/`, `audit-releve/` et `avant-garde/` de la PR #16.
- Réponse à la mission « fibres inverses » (PR #14, 17/12).

---

## 1. La grille commune et son instance homométrique

La campagne transversale de ChatGPT (§1) propose une grille de lecture :
- une observation F : X → Y ;
- ses fibres F⁻¹(y) ;
- un groupe de symétries G ;
- une obstruction 𝒪 ;
- la stabilité.

L'homométrie dans Z/p **remplit toutes les cases avec des énoncés démontrés ou calculés** :

| case de la grille | instance homométrique | statut | source |
|---|---|---|---|
| X | parties de Z/p de cardinal k | — | — |
| F | A ↦ Δ(A), multiensemble des différences ; équivalent à A ↦ \|1̂_A\|² (Fourier) | [Cl] | Patterson ; Rosenblatt |
| G | translations et réflexion (diédral) | — | — |
| fibre | ensembles homométriques ; G-orbites ↔ répartitions T-triviales de (a·ā) dans Z[ζ_p] | [D-cand] | `THEOREME_BIJECTION.md` (théorème B, lemme S) |
| obstruction 1 (arithmétique, de type H¹) | groupe de classes du tore de norme 1, Cl(R¹_{K/K⁺}G_m) | [D-cand] | théorème B |
| obstruction 2 (linéaire, de rang) | chute de rang modulo p du système d'appariement | [D-cand] + [Calc] | `audit-releve/AUDIT_RELEVEMENT.md` |
| passage local → global | relèvement Z/p → Z pour p > borne ; exceptions finies | [D-cand], principe [Cl] (Bilu–Lev–Ruzsa) | idem |
| stabilité en p | 6-paires non relevables ⇔ p ∈ {17, 19, 23, 31} | [D-cand] + [Calc] | idem, `RESULTATS_BALAYAGE.md` |

**Conclusion.** À ma connaissance, c'est le seul objet du dépôt où **une obstruction cohomologique (groupe de classes) et une obstruction de rang** sont calculées **sur les mêmes fibres**.

## 2. Réponse à la « Convergence 3 » : deux couches d'obstruction indépendantes

La campagne transversale (§3, Convergence 3) observe que *« les obstructions locales-globales sont mesurables par des objets différents »* : cohomologie, rang d'incidence ou de Fisher, discriminants. Son test 6 (« pont informationnel ») demande de les comparer sur des exemples où tout se calcule.

**L'homométrie fournit un tel exemple [Calc].**

1. **Couche arithmétique : quelles paires existent.** Parmi les répartitions candidates de (a·ā), seules les T-triviales donnent des orbites réalisées.

| p | répartitions candidates | fibres réalisées |
|---|---|---|
| 23 | 1 188 | 33 |
| 29 | 7 042 | 42 |
| 31 | 8 145 (dont 64 principales) | 61 |

2. **Couche linéaire : quelles paires se relèvent dans Z.** Parmi les paires réalisées :

| p | paires d'orbites | relevables | non relevables |
|---|---|---|---|
| 23 | 33 | 22 | 11 |
| 29 | 42 | 42 | 0 |
| 31 | 70 | 50 | 20 |

3. **Indépendance [Calc] (`audit-releve/B1_SIGNATURES.md`).**
   - La signature idéale de (a) et (b), issue de la couche 1, **ne prédit pas** la couche 2.
   - Des paires relevables et non relevables ont la même forme « échange d'un premier contre son conjugué ».
   - À p = 31, le même idéal (a) donne une paire relevable et une paire non relevable.

**Formulation [Conj].** L'excès de fibre de Δ sur Z/p se décompose en deux couches :
- une couche **arithmétique** (groupe de classes du tore), qui décide de l'existence ;
- une couche **linéaire** (facteurs invariants des matrices d'appariement), qui décide de l'origine, Z ou Z/p seul.

Aucun lien fonctionnel entre les deux n'a été trouvé.

## 3. Réponse à la question B de la campagne : rang maximal, fibre à plusieurs orbites

**La question** (campagne transversale, §B, hypergraphes et rigidité) : *« peut-on construire, pour une même application de mesure, un exemple où le rang différentiel est maximal mais où la fibre globale contient plusieurs orbites non équivalentes ? »*

**Réponse : oui, avec un exemple classique.** On prend la paire de Bloom dans Z, A = {0, 1, 4, 10, 12, 17} et B = {0, 1, 8, 11, 13, 17}. Le script `rang_vs_fibre.py` et sa sortie `sortie_rang_vs_fibre.txt` vérifient [Calc] :
1. Δ(A) = Δ(B) = {1, …, 13, 16, 17} ;
2. **aucune collision** : les 15 distances sont distinctes ;
3. A et B ne sont liés ni par translation ni par réflexion ;
4. près de A, F coïncide (à permutation fixe près) avec l'application linéaire étiquetée x ↦ (x_j − x_i)_{i<j}. Son jacobien est de **rang 5, maximal** modulo les translations. Mille perturbations non translatives changent toutes Δ : A est **localement rigide** ;
5. pourtant la fibre globale F⁻¹(Δ(A)) contient **au moins deux G-orbites**.

**Statut.**
- [Cl] pour l'exemple : Bloom (1977) ; voir aussi Bendory–Edidin–Mickelin, arXiv:2402.03787, qui rappellent l'exception k = 6 des ensembles sans collision.
- [Calc] pour les vérifications.

**Version modulo p.** Nos paires purement cycliques en donnent un analogue. Le système d'appariement est **rigide sur Q** (rang 2k − 2), mais modulo p il gagne une solution, qui produit une seconde orbite. C'est le phénomène « identifiabilité locale ≠ globale » sous une forme arithmétique.

**Leçon pour PR-09, PR-10 et le module de rigidité.** Le rang du jacobien certifie l'identifiabilité **locale**. Il ne dit rien de la **globale**. Ici, la seconde orbite vient d'une factorisation polynomiale : A(x) = P(x)Q(x) et B(x) = P(x)Q(1/x)x^d, d'après Rosenblatt–Seymour.

## 4. Premier énoncé démontrable sur l'objet M(A) = (Π_p(A))_p

**Le contexte.** Les modules 28 et 29 et le Journal citent l'objet M(A) avec un avertissement répété : *« l'indexation commune par p n'est pas une correspondance mathématique »* (module 29, §4.1) et *« aucune correspondance démontrée »*. Le test T29-1 demande une proposition démontrable.

**La proposition.** Pour A ⊂ Z fini de cardinal k, on considère la fibre homométrique F_p(A) de Π_p(A) dans Z/p. Ses deux propriétés :
- **(i)** pour tout p, F_p(A) contient la réduction de la fibre homométrique F_Z(A) de A dans Z, dès que p > 2·diam(A) [Cl] (Mandereau et al. 2011, ex. 6.4) ;
- **(ii)** toute paire homométrique de Z/p est la réduction d'une paire de Z si p > B_k. Ici B_k ≤ 4^(k−1), et B_6 = 324 par le Lemme 6′ [D-cand]. Le principe, avec la borne 4^k, est [Cl] (Bilu–Lev–Ruzsa 1998) ;
- **(iii)** pour k = 6, les premiers où (ii) échoue sont exactement 17, 19, 23 et 31 [D-cand] + [Calc].

**Lecture pour M(A).** Les composantes Π_p(A) se comportent comme une famille **localement constante en p**, hors d'un ensemble fini et explicite de premiers exceptionnels. Les fibres sont alors les réductions d'une fibre globale.

C'est un énoncé local-global **précis et démontrable** sur un objet du type M(A). C'est modeste : le principe est classique. **Ce n'est pas** une correspondance avec la géométrie tensorielle arithmétique du module 29, qui reste [P].

## 5. Motif récurrent : premiers sporadiques et dépendance en p

| dossier | phénomène | statut |
|---|---|---|
| homométrie, k = 4 | paire non relevable seulement à p = 13 (Rosenblatt 1984) | [Cl] |
| homométrie, k = 5 | aucune paire pour p premier (Erickson–Jones ; notre preuve par chute de rang, p ≤ 79) | [Cl] ; [D-cand] + [Calc] |
| homométrie, k = 6 | non relevables ⇔ p ∈ {17, 19, 23, 31} | [D-cand] + [Calc] |
| PR-17, semifields | les orbites de Knuth de Nagy–Zhou ont 2 classes seulement si p ≡ 1 mod 3 ; le Frobenius les identifie si p ≡ 2 mod 3 | [D-cand] (audit PR #18) |
| PR-16, τ = 2 | comportements particuliers à de petits p (modules 35, 36) | [Calc], à relire sous cet angle |

**Hypothèse [P].** Quand un énoncé de PR-16 ou de PR-17 porte sur des configurations de **taille bornée** décrites par des équations **linéaires** sur Z, l'argument de chute de rang (Hadamard avec suppression de colonnes) **borne et permet d'énumérer** les premiers exceptionnels. Au-delà de cette borne, l'énoncé sur F_p équivaut à un énoncé sur Q.

**Limites.**
- Les énoncés centraux de PR-16 (T, T\*, K′) portent sur des configurations de taille comparable à p, comme des droites pleines. La rectification ne s'y applique pas.
- Pour des incidences **non linéaires**, il faut des outils de type Grosu (arXiv:1303.2363, « F_p is locally like C ») ou Vu–Wood–Wood, avec des bornes bien plus mauvaises.

**Test discriminant proposé.** Relire les familles τ = 2 des modules 35 et 36 pour y repérer les sous-énoncés à configuration de taille fixe. Calculer leurs matrices d'incidence entières et comparer les premiers exceptionnels **prédits** (facteurs invariants) aux premiers **observés**.

## 6. Leçons de méthode tirées des erreurs consignées

| erreur | où | règle proposée (pour PR-14, gouvernance des preuves) |
|---|---|---|
| conjecture K vérifiée hors de son domaine (\|U\| > p + 1) | PR #15 | tout énoncé formel s'accompagne d'un **miroir littéral** testé, comme `miroir_lean.py` |
| test de relèvement glouton ; seules les 2 premières orbites testées | PR #16 | tout test dit « exhaustif » **déclare ce qu'il parcourt et ce qu'il omet** |
| nouveauté supposée, puis retrouvée (Cassels ; Bilu–Lev–Ruzsa ; Rosenblatt) | PR #16 | **recherche bibliographique avant de nommer** un résultat, et non après |
| « loi d'une seule orbite galoisienne » énoncée sur 4 cas | PR #16 | aucune « loi » sur moins de cas que de paramètres libres ; préférer « observation » |
| tests « INC » et « MIN » confondus | PR #11 à #13 | définitions de code et de texte confrontées par un test de mutation |

## 7. Ce que je propose (à arbitrer)

1. **Identifiant de programme.** L'homométrie n'a pas d'identifiant, alors qu'elle porte aujourd'hui les résultats les plus aboutis du cycle : théorème B, relèvement, liste à 6 points. Faut-il un **PR-18**, ou un rattachement à PR-01, PR-02 et PR-13 (reconstruction et identifiabilité) ? **Décision d'Olivier.**
2. **Tests transversaux exécutables à court terme :**
   - **T1.** Test 6 de la campagne (pont informationnel) sur l'homométrie : comparer, fibre par fibre, groupe de classes, facteurs invariants et dimension tangentielle. C'est faisable avec les scripts existants.
   - **T2.** Relecture des modules 35 et 36 sous l'angle des premiers exceptionnels (§5).
   - **T3.** k = 7 par recherche des systèmes d'appariement rigides, au lieu de l'énumération (borne 1296).
3. **Mise à jour des priorités du Journal.** L'écart entre les priorités affichées (PR-12, 13, 09…) et l'activité réelle (PR-16, PR-17, homométrie) est à signaler lors de la prochaine version. Proposition seulement : **je ne modifie pas le Journal.**
