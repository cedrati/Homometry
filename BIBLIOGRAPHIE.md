# Bibliographie

Chaque source a un identifiant stable, repris dans les notes. « À vérifier » signifie que le texte intégral n'a pas encore été étudié.

| ID | Référence | Lien | Statut |
|---|---|---|---|
| BIB-0001 | Rosenblatt–Seymour, *The Structure of Homometric Sets* (1982) | [DOI 10.1137/0603035](https://doi.org/10.1137/0603035) | À vérifier dans la source primaire |
| BIB-0002 | Skiena–Smith–Lemke, *Reconstructing Sets From Interpoint Distances* (1990; version longue 2003; rapport DIMACS 2002-37) | [DOI 10.1145/98524.98598](https://doi.org/10.1145/98524.98598) · [DIMACS](https://archive.dimacs.rutgers.edu/TechnicalReports/abstracts/2002/2002-37.html) · [Springer](https://doi.org/10.1007/978-3-642-55566-4_27) | Métadonnées vérifiées ; portée algorithmique à examiner |
| BIB-0003 | Elder–Marçais–Kingsford, *Turnpike with Uncertain Measurements* (WABI 2026) | [DOI 10.4230/LIPIcs.WABI.2026.20](https://doi.org/10.4230/LIPIcs.WABI.2026.20) · [arXiv:2603.18283](https://arxiv.org/abs/2603.18283) | À vérifier dans la source primaire |
| BIB-0004 | Buhai, *The Exact Turnpike Problem in Polynomial Time* (Hexagon 2612.00321v1, 3 déc. 2026) | [Texte intégral](https://hexagonmath.org/2612.00321v1) · [PDF](https://hexagonmath.org/pdf/2612.00321v1) · [Dépôt Lean](https://github.com/raresbuhai/ai-papers-lean-turnpike) · [Palomar PALOMAR-2026-12-03-000064 v1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000064&version=1) | Source primaire examinée, §§1–1.4 ; statut de preuve rapporté par l'auteur, audit indépendant à poursuivre |
| BIB-0005 | Grimm–Baake, *Homometric Point Sets and Inverse Problems* | [PDF](https://oro.open.ac.uk/14992/1/hps.pdf) | À vérifier dans le texte intégral |
| BIB-0006 | Methawisal, *Unit Actions on Homometric Five-Point Subsets of Cyclic Groups* (2026) | [arXiv:2608.11414](https://arxiv.org/abs/2608.11414) | À vérifier dans la source primaire |
| BIB-0009 | LMFDB, *Number field 3.1.23.1* (corps cubique de discriminant −23) | [Fiche du corps](https://www.lmfdb.org/NumberField/3.1.23.1) | Fiche consultée ; générateur du groupe des unités relevé |

## BIB-0007 — Points cyclotomiques sur les courbes

- **Auteurs :** Frits Beukers et Christopher J. Smyth.
- **Référence :** “Cyclotomic points on curves”, *Number Theory for the Millennium I*, A. K. Peters, 2002, pp. 67–85 (actes du Millennial Conference on Number Theory, Urbana, 2000).
- **Texte intégral :** https://webhomes.maths.ed.ac.uk/~chris/preprints/beukers_smyth.pdf
- **Statut :** `RESULTAT_EXAMINE` — texte intégral consulté, notamment §§3.1–3.4 ; métadonnées éditoriales recoupées avec la bibliographie de Frits Beukers.
- **Résultat pertinent :** dans le cas où (f\in\mathbb Q[x,y]) est irréductible et son réseau d'exposants est plein de rang 2, §3.4 montre que tout point cyclotomique de (f) appartient à au moins une des sept courbes auxiliaires
  (f(x,-y), f(-x,y), f(-x,-y), f(x^2,y^2), f(x^2,-y^2), f(-x^2,y^2), f(-x^2,-y^2)).
  Le §3.3 décrit ensuite l'élimination par résultants et l'extraction de la partie cyclotomique univariée.
- **Portée et limites :** les sept auxiliaires sont le cas rationnel de §3.4 ; les cas de coefficients dans (\mathbb Q^{ab}) et (\mathbb C) sont traités séparément aux §§3.5–3.6. Cette source donne la méthode, pas les résultants particuliers ni la classification de torsion de (S(x,y)=(1+x)(1+x^2)+y(1+x+x^2)). Ces calculs doivent être certifiés séparément.
- **Lien dossier :** `contributions/claude/Autocorrelation-Buhai-2026-12-19/Formalisation/FORMALISATION_SUITE_4b_STRATES_CYCLOTOMIQUES.md`.
- **Action :** citer cette référence dans la suite 4b ; garder le calcul exact des sept résultants comme certificat spécifique à (S).

## BIB-0008 — Corps cyclotomiques réels de conducteur premier

- **Auteur :** John C. Miller.
- **Référence :** “Real cyclotomic fields of prime conductor and their class numbers”, *Mathematics of Computation* 84(295) (2015), 2459–2469.
- **DOI :** https://doi.org/10.1090/S0025-5718-2015-02924-X
- **Prépublication :** https://arxiv.org/abs/1407.2373
- **Statut :** `RESULTAT_EXAMINE` — métadonnées et énoncé du résultat contrôlés sur la notice de l'éditeur et le résumé de la prépublication ; examen détaillé de la preuve à programmer si elle devient nécessaire.
- **Résultat pertinent :** le nombre de classes du sous-corps réel maximal de (\mathbb Q(\zeta_p)) est 1 pour tout premier (p\leq151), sans hypothèse de GRH (théorème 1.1).
- **Portée et limites :** établit la partie « plus » (h_p^+=1) pour ces conducteurs. Cela ne détermine pas à lui seul la structure du groupe de classes du corps cyclotomique complet ; les ordres et structures doivent être reliés aux autres identités et certificats utilisés dans le dossier.
- **Lien dossier :** `contributions/claude/Suite-2026-12-19/certification/certif.py` (branche d'origine de la PR #21).
- **Action :** citer pour la seule affirmation (h_p^+=1), (p\leq151), sans GRH ; ne pas utiliser cette référence seule pour justifier une structure de groupe.

## Complément de versions et de portée — BIB-0002

- **Version conférence (1990) :** S. S. Skiena, W. D. Smith et P. Lemke, “Reconstructing sets from interpoint distances (extended abstract)”, *Proceedings of the Sixth Annual Symposium on Computational Geometry*, pp. 332–339. DOI : https://doi.org/10.1145/98524.98598.
- **Version longue (2003) :** P. Lemke, S. S. Skiena et W. D. Smith, “Reconstructing Sets From Interpoint Distances”, dans *Discrete and Computational Geometry: The Goodman–Pollack Festschrift*, pp. 597–631. DOI : https://doi.org/10.1007/978-3-642-55566-4_27.
- **Rapport technique (2002) :** DIMACS Technical Report 2002-37, https://archive.dimacs.rutgers.edu/TechnicalReports/abstracts/2002/2002-37.html.
- **Règle d'identité :** ces versions sont regroupées sous BIB-0002 comme versions d'un même travail, plutôt que comptées comme trois contributions indépendantes.
- **Résultat pertinent :** le rapport DIMACS décrit notamment un algorithme pseudo-polynomial et un algorithme pratique exponentiel en n pour le turnpike, ainsi que des résultats de complexité pour d'autres variantes. Ne pas attribuer à ce travail une preuve générale d'un algorithme polynomial fortement efficace pour toutes les instances.
- **Statut :** métadonnées des versions vérifiées sur les notices ACM/SUNY, Springer et DIMACS ; examen mathématique détaillé des bornes et algorithmes encore à faire.
- **Lien dossier :** `contributions/claude/Autocorrelation-Buhai-2026-12-19/SUITE_AUDIT_GPT_INVARIANT_MULTIVARIE.md` (comparaison avec le retour arrière de Skiena).

## Examen ciblé et périmètre — BIB-0004

- **Identifiant de version :** `hexagon:2612.00321v1`, 36 pages, version 1 du 3 décembre 2026, licence CC BY 4.0 ; aucun DOI attribué dans la notice consultée.
- **Énoncés annoncés :** Théorème 1.1 (énumération de toutes les réalisations normalisées, exactement une fois) et Corollaire 1.2 (décision en P), pour une liste de distances naturelles écrites en binaire. Les points peuvent coïncider ; les distances nulles sont alors conservées avec multiplicité. Le cas classique des ensembles distincts correspond aux entrées sans zéro.
- **Complexité :** polynomial en la longueur de l'encodage binaire complet de l'entrée, pas simplement en la valeur numérique du diamètre. Le papier précise que l'algorithme n'est pas destiné à être pratique et que la question d'un algorithme fortement polynomial n'est pas résolue.
- **Méthode :** polynôme de sites (P), autocorrélation (h=PP^\#), système semi-défini fournissant des certificats de résidus réels, méthode de l'ellipsoïde et réduction de réseau pour construire un espace rationnel (W) de dimension (O(\log n)), puis décodage par résidus entiers et valeurs propres.
- **Formalisation déclarée :** Lean 4 avec Mathlib et CSLib ; le texte annonce une vérification par le noyau Lean, le comparateur Lean et trois noyaux (Lean, NanoDa, con-ron), ainsi qu'un enregistrement Palomar. Ce sont des informations rapportées par la source primaire, pas une reproduction indépendante effectuée dans notre dépôt.
- **Provenance déclarée :** résultat développé avec assistance de GPT-6.2 Astra et Claude Opus 5.5 ; le contributeur indique avoir compris les énoncés et la stratégie générale sans avoir vérifié les détails techniques de la preuve. À conserver comme réserve de compréhension humaine.
- **Examen effectué pour notre dossier :** lecture ciblée de l'abstract, §§1.1–1.4 et des définitions du modèle ; la preuve complète et le dépôt Lean externe n'ont pas encore fait l'objet d'un audit indépendant ligne par ligne.
- **Pertinence pour notre recherche :** le papier donne le contexte algorithmique de l'autocorrélation et du problème du turnpike. Notre méthode de factorisation finie sur des ensembles 0/1 à 7 points est un objet distinct et beaucoup plus spécialisé ; notre retour arrière de Skiena n'est pas une implémentation de l'algorithme polynomial de Buhai.
- **Limite :** ne pas utiliser BIB-0004 comme preuve directe de nos conjectures sur les familles (F_1), les déformations (Theta), (D_{fact}), ou les spécialisations cyclotomiques.
- **Sources vérifiées :** notice et texte intégral Hexagon ; dépôt Lean et entrée Palomar référencés par la notice. Voir aussi les références BIB-0001 et BIB-0002 citées dans le papier.

## Portée — BIB-0009

- **Objet :** corps cubique (K=\mathbb Q(\theta)), défini par (T(\theta)=0), (T(x)=x^3-x^2+1).
- **Données consultées :** degré 3, signature ((1,1)), discriminant (-23), groupe de classes trivial, rang du groupe des unités égal à 1.
- **Unité fondamentale affichée :** (\varepsilon=\theta^2-\theta). Pour (\eta=-\theta), la relation (\eta^3+\eta^2=1) donne (\eta^2+\eta=1/\eta), donc (\varepsilon=1/\eta) et (\theta=-\varepsilon^{-1}).
- **Conséquence de rédaction :** la racine réelle (\eta) de (x^3+x^2-1) est l'inverse de l'unité fondamentale affichée par la LMFDB. Elle engendre donc le groupe des unités modulo torsion, mais il est plus précis de ne pas l'appeler « l'unité fondamentale » au sens de générateur choisi de valeur absolue supérieure à 1.
- **Limite :** la fiche LMFDB est une source de données de corps de nombres ; elle ne remplace pas une preuve de l'application du critère de Capelli. Le passage relatif à (\theta\notin -4K^4) doit conserver son argument de norme explicite.
