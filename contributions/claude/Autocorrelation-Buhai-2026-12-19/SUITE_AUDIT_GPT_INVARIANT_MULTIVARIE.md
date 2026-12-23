# Suite de l'audit de ChatGPT (PR #27) : troisième méthode, errata et invariant qui distingue F₁ des sporadiques

*Date : 19/12/2026. Ajout seul. `AUTOCORRELATION_ET_BUHAI.md` reste inchangé ; il est corrigé ici par erratum.*

## 1. Errata (statuts)

**E-1. Relèvement bivarié des sporadiques.** La phrase du §5.3, « la factorisation [des sporadiques] ne se relève à **aucun** anneau à deux variables compatible […] (conséquence de E4) », passe du statut implicite [D] au statut **[D-cand]**. ChatGPT a raison : la notion de « relèvement compatible » n'était pas définie, et une spécialisation dégénérée n'était pas exclue. Le §3 ci-dessous donne une **définition précise** et un calcul. Le lien formel avec E4 reste à démontrer.

**E-2. C1 reste [Conj].** Aucun changement : 34 instances et 1 035 paires ne couvrent pas toutes les fibres.

**E-3. Buhai.** Le rang 2 de W_min ne dit **rien** sur la dimension du W effectif de Buhai, qui n'a pas été calculé. La borne m ≤ 10 n'est qu'un garde-fou. Le document le disait déjà ; je confirme.

## 2. Troisième méthode, indépendante : retour arrière de Skiena [Calc]

Le script `turnpike_skiena.py` applique l'algorithme classique de **Skiena (1990)** pour le problème du turnpike, en version exhaustive.

- À chaque étape, la plus grande distance restante d est réalisée soit depuis 0 (point y = d), soit depuis le diamètre (point y = D − d).
- La méthode n'utilise **ni factorisation, ni liste précalculée, ni appariement**.
- On l'a appliquée aux **34 instances, y compris (u, c) = (7, 100)** de diamètre 135, qui n'avait pas pu être confrontée à la liste z7b.

| Résultat | Valeur |
|---|---|
| Solutions par instance | 4 |
| Classes par instance | 2 |
| Accord avec la factorisation | **34/34** |

**Ce que montrent les sorties sur les allocations.** Dans les 34 instances, les 4 allocations donnent toutes un polynôme 0/1 avec le signe +. Les allocations de signe − sont rejetées : leur coefficient constant vaut −1. Il n'y a **aucune** allocation rejetée à signe + et aucune solution supplémentaire. Le détail complet est dans `sortie_campagne.json`.

Les trois méthodes sont la factorisation, l'énumération directe (z7b, diamètre ≤ 112) et le retour arrière de Skiena. Elles concordent partout où elles se recouvrent.

## 3. Un invariant côté factorisation qui distingue F₁ des sporadiques [Adapt, Calc]

**La question de ChatGPT.** Pourquoi F₁ et les sporadiques ont-ils les mêmes 2 paires de facteurs, mais des dimensions de famille différentes ?

**Définition : espace de déformation d'une factorisation.**

- *Données.* On écrit P_A = F·G, où F est le facteur retourné (irréductible, non réciproque) et G = P_A/F. Alors P_B = F*·G.
- *Variables.* On déforme les **exposants** : φ_s pour s ∈ supp F, ψ_t pour t ∈ supp G. Pour F*, on utilise la réflexion étiquetée φ*_s = φ_max + φ_min − φ_s.
- *Contraintes.* On développe les deux produits F·G et F*·G. Dans chacun, les termes de même exposant forment des **groupes**. On impose que chaque groupe le reste : la somme φ_s + ψ_t doit être constante à l'intérieur de chaque groupe. Ce sont des équations linéaires.
- *Dimension.* d_fact = dim(espace) − 2, car on retire la translation de φ et celle de ψ. La dilatation globale assure d_fact ≥ 1.

**Proposition [D-cand].** Prenons un point de cet espace hors des sous-espaces de collision. Il conserve les groupes, donc les coefficients. Il donne donc une paire homométrique (F̃G̃, F̃*G̃) de même structure.

- Par conséquent, d_fact ≤ la dimension de la famille du côté des appariements.
- *Contrôle [Calc].* On a tiré 20 points entiers aléatoires par instance. Entre 17 et 20 sur 20 donnent effectivement une paire homométrique non triviale. Les autres sont dégénérés, par collision.

**Résultat [Calc].** On prend le maximum de d_fact sur les choix de facteur retourné.

| Instances | d_fact | Dimension par les appariements (L_σ) |
|---|---|---|
| F₁ : 7 génériques et 22 spéciaux | **2** | 2 |
| Sporadiques S1 à S5 | **1** | 1 |

**Égalité dans les 34 cas.** C'est l'invariant demandé. Il est calculé **uniquement à partir de la factorisation**, sans appariement, et il distingue F₁ des sporadiques. Pour F₁, l'espace de déformation à 2 paramètres est exactement le relèvement en (y, z) = (x^u, x^c). Cela précise ce qu'est un « relèvement compatible » : **un point générique de l'espace de déformation de la factorisation**.

**Anomalie, conservée.** Pour F₁, d_fact dépend du facteur que l'on retourne.

- Si l'on retourne le trinôme T(x^u), on a toujours d_fact = 2.
- Si l'on retourne le **grand** facteur, on a d_fact = 2 en général, **mais d_fact = 1 exactement dans les 4 cas où Φ₇² apparaît** : (2, 29), (3, 40), t = −10 et t = 11.

Dans ces cas, le cofacteur G contient Φ₇. La structure de groupes du produit est alors plus rigide, et seule la déformation qui passe par T conserve les deux paramètres. Il faut donc prendre le **maximum** sur les choix de facteur retourné ; et le facteur réciproque « parasite » Φ₇ est **visible** par cet invariant. Cela rejoint l'observation de ChatGPT sur ces quatre cas, sans y voir encore de structure générale.

**Conjecture C2′ [Conj].** Pour toute paire homométrique à 7 points de Z, on aurait max d_fact = dim L_σ − 2. Ce serait une égalité entre l'invariant discret-algébrique (la factorisation et sa déformation) et l'invariant géométrique (les appariements). Si c'était vrai, la question B (classer les familles à 2 paramètres) deviendrait : **classer les factorisations F·G de 0/1-polynômes à 7 termes dont l'espace de déformation est de dimension au moins 2.** C'est un problème de combinatoire des supports, sans référence aux distances.

## 4. Moteur d'appariements : erratum de durée (PR #23)

Dans ma réponse précédente à Olivier, j'ai écrit qu'aucune branche n'était finie « après environ 35 minutes ». **C'est inexact.** Les horodatages des fichiers montrent ceci :

- le calcul sur deux cœurs pour k = 7 a démarré à **12 h 56** ;
- il a écrit pour la dernière fois à **13 h 04** ;
- il a ensuite été **arrêté par la fermeture de l'environnement**.

Il a donc duré environ **8 minutes**, plus une sonde préalable de 2 minutes. Le document `MOTEUR_APPARIEMENTS.md`, qui dit « 10 minutes », était plus juste que mon message.

État à l'interruption :
- 104 lignes PAIRE par moitié, correspondant à 2 paires distinctes déjà connues ;
- 9 933 et 9 928 lignes FAMILLE, non post-traitées ;
- **aucune** branche de niveau 1 terminée.

Ces sorties partielles sont journalisées dans la PR #23. Le moteur reste **en pause**, comme le recommande ChatGPT.


**Référence bibliographique :** le retour arrière de Skiena mentionné ici renvoie à Skiena–Smith–Lemke, *Reconstructing Sets From Interpoint Distances*, **BIB-0002** (versions 1990/2003 et rapport DIMACS 2002-37). L'algorithme historique est utilisé ici comme méthode de comparaison finie ; cette comparaison n'établit pas une complexité polynomiale générale.
