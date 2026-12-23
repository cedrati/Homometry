# Audit initial — autocorrélation polynomiale et PR #27

Date : 20 décembre 2026. Statut : audit statique préliminaire ; aucune campagne ni aucun script n'a été relancé ici.

## 1. Résumé

Le socle univarié par factorisation de l'axe #27 est classique. Un résultat algorithmique récent de R.-D. Buhai traite désormais le problème exact du turnpike en temps polynomial dans la longueur binaire de l'entrée. La piste potentiellement originale n'est donc pas « reconstruire la fibre par factorisation », mais relier la géométrie discrète des allocations/résidus à la dimension des familles de déformations et au rang d'un relèvement multivarié compatible.

## 2. Antériorités

### Rosenblatt–Seymour (1982)
Ils caractérisent les ensembles homométriques par factorisation : les partenaires s'obtiennent en renversant certains facteurs du polynôme générateur ; la fonction de Patterson permet de retrouver tous les partenaires. Ainsi (P_BP_B^\#=P_AP_A^\#), les allocations de facteurs et le principe du Lemme 6 ne sont pas, isolément, une nouveauté.

Référence : J. Rosenblatt et P. D. Seymour, *The Structure of Homometric Sets*, SIAM Journal on Algebraic Discrete Methods 3(3), 1982, 343–350. https://doi.org/10.1137/0603035.

### Lemke–Skiena–Smith (2002)
Leur rapport étudie les fibres du turnpike, donne un algorithme pseudo-polynomial et un algorithme pratique exponentiel en (n), ainsi que des bornes combinatoires sur le nombre de solutions. Buhai attribue à LSS02, Th. 2.7, le fait que le nombre de solutions à translation près est une puissance de 2.

Référence : P. Lemke, S. S. Skiena et W. D. Smith, *Reconstructing Sets From Interpoint Distances*, DIMACS TR 2002-37. https://archive.dimacs.rutgers.edu/TechnicalReports/abstracts/2002/2002-37.html.

### Buhai (3 décembre 2026)
*The Exact Turnpike Problem in Polynomial Time* annonce un algorithme déterministe qui énumère toutes les réalisations d'une multiensemble de distances entières encodées en binaire, en temps polynomial dans la longueur de l'entrée. Le cadre autorise les multiplicités de points. La méthode utilise un espace rationnel (W) construit par SDP, ellipsoïde et réduction de réseaux, puis un décodage polynomial.

La provenance indique une formalisation Lean 4 et des contrôles par plusieurs noyaux. Elle précise aussi que l'auteur humain a lu les énoncés et la vue d'ensemble, mais n'a pas vérifié les détails techniques. Il faut donc distinguer preuve formelle machine annoncée et vérification technique indépendante humaine non achevée.

Conséquence : #27 ne doit pas revendiquer une nouvelle résolution algorithmique en temps polynomial du turnpike. Son code factorise un polynôme dont le degré dépend du diamètre ; ce n'est pas l'algorithme polynomial en longueur binaire de Buhai.

Référence : R.-D. Buhai, *The Exact Turnpike Problem in Polynomial Time*, Hexagon 2612.00321v1, 3 décembre 2026. https://hexagonmath.org/2612.00321v1.

## 3. Audit statique des scripts et sorties

### Fibre par factorisation
`autocorr_fibres.py` construit (h=P_AP_A^\#), vérifie le produit des facteurs, apparie les facteurs réciproques/non réciproques, énumère les allocations et filtre les polynômes à coefficients 0/1. Ce filtre est essentiel : une allocation ne donne pas automatiquement un ensemble admissible. Le code le prend en compte.

Le certificat modulaire d'irréductibilité est un certificat unidirectionnel : si l'intersection des degrés possibles se réduit à ({0,deg f}), l'irréductibilité est certifiée ; l'absence de réduction ne prouve pas la réductibilité. Pour ((u,c)=(3,40)), le certificat échoue sur (T(x^3)) ; le rapport annonce un contrôle séparé par PARI et Capelli.

### Portée de la campagne
`sortie_campagne_resume.txt` rapporte 34 instances : 7 F₁ génériques, 22 spécialisations et 5 sporadiques. Dans les 34 sorties : deux paires non réciproques de multiplicité 1, quatre allocations, quatre polynômes 0/1, deux classes modulo réflexion et concordance avec le partenaire attendu. Le certificat modulaire échoue sur une instance, traitée séparément selon le rapport.

La comparaison directe à z7b annonce 33 concordances sur 33 instances comparables ; ((7,100)), de diamètre 135, est hors du corpus z7b limité au diamètre 112. Ce résultat est fini, pas une preuve de C1.

### Indépendance des moteurs
- `autocorr_fibres.py` utilise SymPy pour la factorisation candidate ; les certificats modulaires certifient certains facteurs, mais le pipeline n'est pas indépendant de SymPy de bout en bout.
- `noyau_theta.py` utilise une arithmétique polynomiale rationnelle maison et revérifie le produit des facteurs contre (H_A), mais consomme `sortie_campagne.json` : ses facteurs d'entrée viennent du pipeline précédent.
- `comparaison_methodes.py` lit z7b issu de la PR #21 et réutilise un calcul de rang copié de la PR #23. La comparaison croisée est utile, mais il faut décrire précisément cette provenance plutôt que parler d'indépendance totale.
- Aucun script ni sortie n'a été relancé dans le présent audit.

### Limite d'énumération de `noyau_theta.py`
Le script parcourt un facteur non réciproque à la fois, éventuellement multiplié par une sous-famille de facteurs réciproques. Il ne parcourt pas toutes les sous-familles de facteurs non réciproques. Pour le corpus présent, (P_A) possède deux facteurs non réciproques ; modulo réflexion globale, les choix non triviaux se ramènent alors à renverser l'un d'eux. Cette réduction dépend de (m=2) et n'est pas générale.

## 4. Ce qui reste intéressant

### Cube des résidus
Pour deux paires non réciproques de multiplicité 1, les allocations donnent les quatre sommets d'un carré ; leur espace linéaire engendré est de dimension 2. C'est un invariant discret naturel, mais il ne faut pas l'identifier au (W) effectif de Buhai : son préprint construit (W) par SDP/ellipsoïde/LLL et garantit qu'il contient les (b_P). Le rapport #27 dit ne pas avoir calculé ce (W) effectif.

### Différence F₁ / sporadiques
Les sorties rapportent rang (W_{min}=2) pour F₁ et les cinq sporadiques, mais une dimension de famille par appariements de 2 pour F₁ et 1 pour les sporadiques. Le cube des résidus seul ne distingue donc pas les deux types. C'est une observation intéressante, pas encore une explication.

### Conjecture C2
C2 relie la dimension de famille au rang d'un relèvement multivarié de la factorisation. Les sorties mesurent la dimension par appariements et le rang de (W_{min}), mais ne construisent pas systématiquement tous les relèvements admissibles et ne prouvent pas l'absence de relèvement pour les sporadiques. C2 reste conjecturale.

## 5. Programme de vérification prioritaire

1. Relancer les quatre scripts (`autocorr_fibres.py`, `campagne.py`, `comparaison_methodes.py`, `noyau_theta.py`) dans un environnement documenté, avec entrées et SHA-256 vérifiés.
2. Vérifier indépendamment l'irréductibilité, les allocations et le filtre 0/1 ; traiter explicitement les facteurs réciproques de multiplicité paire et l'exception (T(x^3)).
3. Généraliser `noyau_theta.py` à toutes les sous-familles non réciproques, ou démontrer que (m=2) dans tout domaine où il est appliqué.
4. Définir précisément l'anneau, les facteurs, les spécialisations admissibles et le rang du relèvement multivarié ; construire le relèvement F₁ puis chercher une obstruction certifiée pour chaque sporadique.
5. Comparer (W_{min}=\langle b_P\rangle) au (W) effectif de Buhai, sans les confondre.
6. Lire la formalisation Lean de Buhai et vérifier que son modèle d'encodage et ses hypothèses correspondent à nos adaptations.
7. Compléter la veille sur turnpike, phase retrieval, factorisation multivariée et identifiabilité avant toute revendication de nouveauté.

## 6. Décision
- PR #27 reste ouverte comme recherche active.
- Le Lemme 6 et la factorisation univariée sont classés comme socle classique/adaptation.
- C1, C2 et C3 restent conjecturales.
- Les sorties de 34 instances restent des calculs rapportés tant qu'elles ne sont pas relancées.
- EXP-0001 reste `A_AUDITER`.
