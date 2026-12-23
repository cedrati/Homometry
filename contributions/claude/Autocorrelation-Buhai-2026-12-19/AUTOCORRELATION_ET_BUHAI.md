# Axe « autocorrélation polynomiale » : pilote F₁(1,13), campagne, confrontation aux appariements, apport de Buhai

*Date : 19/12/2026. Contribution séparée, à la demande d'Olivier. Ajout seul : aucun fichier existant n'est remplacé, rien n'est supprimé, le Journal central n'est pas modifié.*

## Statuts

| Statut | Sens |
|---|---|
| [D] | Démontré ici. |
| [Calc] | Calcul exact. **Ce n'est pas une preuve.** |
| [Lit-np] | Littérature lue partiellement : PDF de Buhai consulté par un outil de résumé, et non relu ligne à ligne. |
| [Adapt] | Adaptation nouvelle, de nous. |
| [Conj] | Conjecture. |

## Fichiers

| Fichier | Rôle |
|---|---|
| `autocorr_fibres.py` | Fibre complète par factorisation, et certificat d'irréductibilité par degrés modulo p. |
| `campagne.py` | Exécution du protocole sur les 34 instances. |
| `sortie_campagne.json` | **Toutes** les factorisations, solutions et allocations. |
| `sortie_campagne_resume.txt` | Résumé de la campagne. |
| `irreductibilite_pari.py`, `sortie_irreductibilite_pari.txt` | Second moteur d'irréductibilité (PARI) et contrôle de Capelli. |
| `comparaison_methodes.py`, `sortie_comparaison_methodes.txt` | Confrontation des méthodes. Prend en argument la liste z7b : PR #21, `smith7/z7b_6_64.txt` et `z7b_65_112.txt` concaténés. |

---

## 1. Pourquoi la méthode est exhaustive [D]

**Notations.** Pour A ⊂ Z, on note P_A(x) = Σ x^{a − min A} et h = P_A · P_A^#, où P^#(x) = x^{deg P} P(1/x).

**Lemme 6 [D].** Les ensembles B ⊂ Z tels que Δ(B) = Δ(A) sont exactement, à translation près, les P à coefficients 0/1 avec P(0) = 1 de la forme suivante :

- P = ±∏ f^{α_f} · f*^{e_f − α_f} · ∏ g^{m_g} ;
- la première produit porte sur les paires {f, f*} de facteurs irréductibles **non réciproques** de h, de multiplicité e_f ;
- l'exposant α_f varie de 0 à e_f ;
- la seconde porte sur les facteurs **réciproques** g de h (g* = ±g), de multiplicité 2m_g.

*Preuve.*

1. Δ(B) = Δ(A) équivaut à P_B · P_B^# = h, car les coefficients de h sont les multiplicités des différences.
2. Z[x] est factoriel, donc P_B divise h.
3. On a ord_f(P^#) = ord_{f*}(P). Donc ord_f(P_B) + ord_{f*}(P_B) = e_f, et 2·ord_g(P_B) = ord_g(h) = 2m_g.
4. Réciproquement, chaque allocation donne un P tel que P · P^# = h, au signe près. ∎

**Conséquence.** La méthode donne la fibre **complète** de Δ(A) dans Z. Elle ne dépend ni du diamètre ni d'une paramétrisation, et n'utilise aucun appariement. Le nombre d'allocations vaut ∏(e_f + 1), et les classes à réflexion près sont au plus ∏(e_f + 1)/2.

## 2. Pilote F₁(1,13) : confirmé

Les calculs annoncés sont confirmés de façon indépendante [Calc].

**Factorisation de h.** On trouve exactement 4 facteurs irréductibles, de multiplicité 1 :

| Facteur | Degré | Certificat modulo p | PARI |
|---|---|---|---|
| T = x³ − x² + 1 | 3 | p = 3 | irréductible |
| T* = x³ − x + 1 | 3 | p = 3 | irréductible |
| G = x¹⁵ + x¹⁴ + x¹³ + x³ + x² + x + 1 | 15 | p = 3 et 5 | irréductible |
| G^# = x¹⁵ + x¹⁴ + x¹³ + x¹² + x² + x + 1 | 15 | p = 3 et 5 | irréductible |

- h = T · T* · G · G^#, sans facteur réciproque.
- **G n'est pas réciproque.** C'est ce qui donne 2 paires {T, T*} et {G, G^#}, donc 2² = **4 allocations**, ce qui est exhaustif par le Lemme 6.
- Les quatre allocations sont toutes à coefficients 0/1, et donnent exactement A, B et leurs réflexions :

| Allocation | Ensemble obtenu | Identification |
|---|---|---|
| (T, G) | {0,1,3,6,13,14,18} | A |
| (T*, G) | {0,3,5,6,13,17,18} | B |
| (T, G^#) | {0,1,5,12,13,15,18} | B^# |
| (T*, G^#) | {0,4,5,12,15,17,18} | A^# |

- On obtient ainsi **2 classes** à réflexion près.

**Le facteur G a un sens.** Il vaut G(x) = Φ₂Φ₄(x) + x¹³ Φ₃(x). C'est la spécialisation y = x, z = x¹³ du facteur bivarié S(y, z) = (1 + y)(1 + y²) + z(1 + y + y²) de l'identité de F₁ (PR #23).

**Sur le certificat d'irréductibilité.** Il est indépendant de sympy.factor :

- Pour chaque premier p ne divisant ni le coefficient dominant ni le discriminant, on factorise modulo p.
- On en tire l'ensemble des degrés réalisables par des sous-produits de facteurs modulo p.
- Si l'intersection de ces ensembles sur plusieurs p est réduite à {0, deg}, le facteur est irréductible.

## 3. Campagne : 7 F₁ génériques, 22 rapports spéciaux, 5 sporadiques [Calc]

Toutes les factorisations sont conservées dans `sortie_campagne.json`.

| Constat | Détail |
|---|---|
| Profil | **Les 34 instances ont exactement 2 paires non réciproques {f, f*}, toutes de multiplicité 1.** Donc 4 allocations, 4 solutions 0/1 et 2 classes : la fibre attendue {A, B}. |
| Facteurs réciproques | Ils apparaissent dans 4 cas : (u, c) = (2, 29), (3, 40), t = −10 et t = 11. C'est **Φ₇²**, un dans P et un dans P^#. Ils ne changent pas la fibre. |
| Irréductibilité | Les 59 facteurs distincts sont irréductibles selon PARI. Le certificat modulo p échoue pour 2 facteurs seulement : x⁹ − x⁶ + 1 = T(x³) et son réfléchi. |
| Rapports spéciaux | Les coïncidences de distances supplémentaires ne changent **pas** le type de factorisation : toujours 2 paires de multiplicité 1. Pourtant, ces mêmes points ont jusqu'à 3 456 appariements. |

**Anomalie de certificat, conservée et expliquée.** Pour (u, c) = (3, 40), le facteur T(y) se spécialise en T(x³). Le certificat par degrés modulo p échoue sur ce polynôme, ce qui est un phénomène connu pour certains groupes de Galois imprimitifs. L'irréductibilité est néanmoins établie de deux façons indépendantes :

- par PARI (`polisirreducible`) ;
- par le critère de **Capelli** : x³ − θ est irréductible sur Q(θ), où θ est une racine de T, donc θ n'est pas un cube.

Il n'y a aucune autre anomalie, et **aucun contre-exemple** au schéma attendu.

## 4. Confrontation des deux méthodes [Calc]

| Grandeur | F₁ (29 instances) | Sporadiques (5) |
|---|---|---|
| Fibre par factorisation | 2 classes | 2 classes |
| Fibre par énumération directe dans Z (z7b, diamètre ≤ 112) | **identique** dans 28 cas sur 28 ; (7, 100) a un diamètre de 135, hors liste | **identique** 5/5 |
| Dimension de famille (appariements signés : rang maximal de L_σ moins 2) | 2 | 1 |
| Rang de l'espace engendré par les b_P = (DP)P^# − P(DP^#), D = x·d/dx | 2 | 2 |
| Vecteurs de résidus ord_f P − ord_f P^#, un par facteur | les 4 sommets (±1, ∓1, ±1, ∓1) d'un carré ; 0 sur Φ₇ | identique |

**Conclusion de la confrontation.**

- **Mêmes fibres.** Sur les 33 instances comparables, les deux voies donnent exactement les mêmes fibres. L'une passe par la factorisation, l'autre par l'énumération directe, qui est elle-même cohérente avec les appariements.
- **Mais des invariants différents.**
  - La factorisation voit le **discret** : le cube des allocations {±1}^m, ici m = 2. Ce cube est **le même** pour F₁ et pour les sporadiques.
  - Les appariements voient le **continu** : la dimension du réseau L_σ, 2 pour F₁ contre 1 pour les sporadiques.
  - **Aucune des deux méthodes ne suffit à distinguer seule F₁ des sporadiques au niveau d'une instance.** Il faut le niveau multivarié (§5.3).

## 5. Apport spécifique de Buhai

### 5.1 Ce qui découle effectivement de son article [Lit-np]

*Référence.* R.-D. Buhai, « The Exact Turnpike Problem in Polynomial Time », hexagonmath.org/2612.00321v1. L'article est écrit avec des modèles d'IA et formalisé en Lean 4 selon l'auteur ; je n'ai pas vérifié ses preuves.

- **Identité.** b_P/(xh) = P′/P − (P^#)′/P^#, avec b_P = (DP)P^# − P(DP^#).
- **Résidus.** Le résidu en une racine α de h vaut ord_α P − ord_α P^#. C'est un **entier**.
- **Espace W.** C'est un Q-espace de polynômes « centrés », contenant tous les b_P. Il est construit par l'ellipsoïde et la réduction de réseaux, avec un système semi-défini qui certifie des pôles simples à résidus réels.
- **Théorème 6.3.** Soit K un corps totalement réel et f ∈ Z[x] positif sur [0, ∞). Le nombre r de facteurs irréductibles non réciproques de f sur K, comptés avec multiplicité, vérifie (5/4)^r ≤ ‖f‖ (somme des carrés des coefficients). La preuve renverse un sous-ensemble de facteurs, puis fait une analyse de Fourier sur les 2^r choix. On en déduit dim W = O(log n).
- **Décodage.** En une racine de multiplicité e, l'ordre de P est l'un de 0, …, e. Cela donne une équation de degré e + 1. Les solutions sont lues sur les valeurs propres entières d'une matrice de multiplication, **sans calculer de racines**.
- **Cité par Buhai.** D'après Lemke–Skiena–Smith (2002, Th. 2.7), le nombre d'ensembles ayant une multiset de distances donnée est, à translation près, **une puissance de 2** [Lit-np, non relu]. C'est cohérent avec nos fibres de taille 4.

### 5.2 Ce que l'on en tire pour k = 7 : adaptation nouvelle [Adapt]

**(a) Le W minimal est le cube des allocations [D, dans le cadre du Lemme 6].**

- Le résidu de b_P est constant sur chaque facteur irréductible, par invariance galoisienne : il vaut α_f − (e_f − α_f) sur f, et 0 sur les facteurs réciproques.
- Le Q-espace W_min = ⟨b_P : P réalisant⟩ a donc une dimension au plus égale au nombre m de paires non réciproques.
- Pour nos 34 instances, dim W_min = m = 2, et les résidus sont **exactement** les sommets d'un carré [Calc].
- Le W de Buhai contient W_min ; nous n'avons pas calculé son W **effectif**, qui passe par la réduction semi-définie et LLL.

**(b) Une borne sur les fibres [D].** Lorsque toutes les multiplicités valent 1, la fibre a au plus 2^{m−1} classes à réflexion près. Avec m = 2, cela fait **au plus 2 classes**. C'est une explication **algébrique** de l'observation « aucune fibre n'a 3 classes ou plus » (diamètre ≤ 112, PR #21), sous réserve que m = 2 soit général pour k = 7 (voir C1).

**(c) Ce que donne le Théorème 6.3 pour k = 7, et ce qu'il ne donne pas.**

- On a ‖h‖ = 7² + 2 Σ_d m_d². Pour F₁ générique, ‖h‖ = 49 + 2(11 + 5·4) = 111, d'où r ≤ log 111 / log(5/4) ≈ 21, soit m ≤ 10.
- C'est **loin** de la valeur observée m = 2.
- Avec le Lemme 1 (PR #23 : un partenaire non trivial impose m ≥ 2), on encadre 2 ≤ m ≤ 10. La borne de Buhai est **trop faible** pour fermer quoi que ce soit ici. Elle reste utile comme garde-fou.

### 5.3 Lien avec les réseaux L_σ du Lemme 2′

**Les deux objets.** Ils sont **duaux**, mais pas identiques :

- L_σ vit du côté des **exposants** : c'est le réseau des déformations additives des positions.
- W, ou le cube des allocations, vit du côté des **racines** : c'est le choix multiplicatif de f ou de f* dans P.

**[Adapt] Le pont, sur F₁.** F₁ est la spécialisation y ↦ x^u, z ↦ x^c d'une identité **bivariée** H(y, z) = T T* S S^#.

- La paire universelle de Z² du Lemme 2′ a pour polynôme P(y, z).
- Ses allocations bivariées sont les mêmes 4 que celles de chaque instance.
- La spécialisation **conserve** l'allocation. Elle peut toutefois ajouter des facteurs réciproques (Φ₇² en (3, 40)) ou rendre un facteur moins facile à certifier (T(x³)), sans changer la fibre.

Pour les sporadiques, la factorisation ne se relève à **aucun** anneau à deux variables compatible : un tel relèvement fournirait une famille à 2 paramètres, ce que la rigidité dim L_σ = 3 interdit (conséquence de E4, PR #23).

**[Conj] Énoncés proposés.**

- **C1 (profil).** Pour k = 7, toute fibre non triviale de Z a exactement m = 2 paires non réciproques, de multiplicité 1. Appuis : les 1 035 paires de diamètre ≤ 112 (E1, PR #23) et les 34 instances ci-dessus. *Conséquence par 5.2(b) : toutes les fibres auraient exactement 2 classes.*
- **C2 (dimension).** La dimension d'une famille vaut 1 + le rang maximal d'un réseau d'exposants sur lequel la factorisation à 2 paires se relève en une identité multivariée. Ce rang vaut 2 pour F₁ et 1 pour les sporadiques. **Les deux méthodes sont reliées par ce relèvement.**
- **C3 (piste vers B).** Les familles à 2 paramètres correspondent aux factorisations bivariées 0/1 à 7 termes et 2 paires (question B, PR #23). On pourrait chercher à les classer en combinant le Théorème 6.3 (multivarié ?) et les résultats de Schinzel et de Bombieri–Zannier sur les spécialisations y = x^u, z = x^c, qui préservent l'irréductibilité hors d'un nombre fini de sous-réseaux. **C'est la piste la plus prometteuse de cet axe ; elle est entièrement ouverte.**

## 6. Bilan

- **Positif.** Le pilote est confirmé. La méthode est exhaustive par construction (Lemme 6). Les fibres coïncident avec l'énumération directe sur 33/33 instances. La factorisation explique la taille des fibres.
- **Négatif ou limite.**
  - Au niveau d'une instance, la factorisation **ne distingue pas** F₁ des sporadiques.
  - La borne de Buhai est trop faible pour k = 7.
  - Le W effectif de Buhai n'a pas été calculé.
- **Anomalie.** L'échec du certificat modulo p pour T(x³) est expliqué ; il est conservé dans les sorties.
- **Suite proposée.**
  - Tester C1 sur des paires sporadiques de grand diamètre, si le générateur Rosenblatt–Seymour en trouve.
  - Calculer les factorisations bivariées des paires universelles (L_σ de rang 4) pour vérifier C2.
  - Étudier si le Théorème 6.3 s'étend aux polynômes de Laurent à plusieurs variables.


## Références bibliographiques canoniques

- Rosenblatt–Seymour, *The Structure of Homometric Sets* : **BIB-0001**.
- Skiena–Smith–Lemke, *Reconstructing Sets From Interpoint Distances* (1990/2003, rapport DIMACS 2002-37) : **BIB-0002**.
- Buhai, *The Exact Turnpike Problem in Polynomial Time* (2026) : **BIB-0004**. Le texte et la formalisation Lean restent à auditer ; les affirmations attribuées à l'article sont conservées au statut [Lit-np].
