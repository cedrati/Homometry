# Axe 4 : structure géométrique de la fibre au-delà de la dimension

*Date : 19/12/2026. Rapport indépendant.*

## 1. Recherche de singularités : un résultat **négatif** [Calc exact]

On considère la variété d'homométrie étiquetée, définie par les 21 équations p_k(A) − p_k(B) = 0, où p_k = Σ_{i<j} (a_j − a_i)^{2k} pour k = 1, …, 21. Par Newton, ces équations déterminent le multiensemble des |différences|.

Le script `tangent_zariski.py` calcule l'**espace tangent de Zariski**, c'est-à-dire le noyau de la jacobienne 21 × 14, en arithmétique entière exacte.

| Points | dim T_Zariski | Dimension réelle locale | Lissité |
|---|---|---|---|
| F₁ générique (6 points, dont les cas Φ₇ (2, 29) et (3, 40)) | 4 | 4 | lisse |
| F₁ aux 22 rapports Δ-spéciaux | **4** | 4 | **lisse** |
| 5 sporadiques | 3 | 3 | lisse, isolé modulo les 3 mouvements triviaux |

**Les rapports Δ-spéciaux ne sont pas des points singuliers** du schéma défini par ces équations, et les cas Φ₇ non plus.

L'espace tangent de Zariski n'est **pas** l'invariant plus fin cherché. Ce résultat négatif est conservé.

*Limite.* Les 21 équations ne forment pas nécessairement un système générateur de l'idéal radical. Le résultat concerne le schéma qu'elles définissent.

## 2. Symétries et stabilisateurs [D et Calc]

- **A ou B centralement symétrique (A = s − A).** Le script parcourt toutes les involutions des 7 étiquettes (105 involutions à un point fixe) et résout les conditions linéaires en t. Il n'y a **aucun** rapport t où A ou B soit symétrique (`symetries_chambres.py`).
- **Le groupe d'ordre 4 de F₁ agit sur la droite des rapports.** σ₁ : (u, c) ↦ (u, u − c) et σ₂ : (u, c) ↦ (−u, c − u) agissent tous deux par t ↦ 1 − t. σ₁σ₂ agit par (u, c) ↦ (−u, −c), qui est la réflexion globale.
- **Point fixe.** Le seul point fixe sur la droite des rapports est **t = 1/2**. C'est précisément le **troisième rapport trivial** : la paire y est triviale parce que A et B sont échangés par l'involution.
- **Ce que voient les stratifications.** Ce point n'est **ni** un mur de distances, **ni** une exception à (H), **ni** un point cyclotomique. C'est un phénomène de **stabilisateur**, détecté par aucune des trois stratifications de la suite 4.

## 3. Un invariant combinatoire plus fin : le **type d'ordre des différences** [D et Calc]

**Les murs.** Sur la droite des rapports, les 21 formes |différences| changent d'ordre relatif exactement aux **35 murs** R′. Ce sont les égalités |ℓ₁(t)| = |ℓ₂(t)|, plus les annulations.

| Objet | Nombre |
|---|---|
| Chambres ouvertes | 36, toutes admissibles |
| Types d'ordre distincts | **36**, un par chambre |
| Murs admissibles (= rapports Δ-spéciaux) | 22 |
| Murs non admissibles (collisions, trivialités) | 13 |

**Hiérarchie des invariants**, du plus grossier au plus fin :

1. **dimension** : constante, égale à 2, sur toute F₁ (Théorème 3′ et axe 2) ;
2. **profil des multiplicités** et nombre d'appariements ∏ m_d! : constant ({1 : 11, 2 : 5}, N = 32) sur toutes les chambres ; il ne change **qu'aux 22 murs** (de 64 à 3 456 appariements) ;
3. **type d'ordre des différences** : **change à chaque mur** (36 valeurs) ; aux murs, il dégénère en un ordre avec égalités ;
4. **multiensemble des dimensions de noyaux** {dim ker M_σ} : constant, égal à {4 (× 32)}, sur les chambres ; aux murs, il vaut {4 (× 32), 3 (× N − 32)} (PR #23) ;
5. **factorisation** : constante sauf sur la congruence c ≡ 4u (mod 7) (Φ₇). Cet invariant est **arithmétique**, transverse aux chambres : la condition traverse toutes les chambres ;
6. **stabilisateur** : trivial sauf en t = 1/2.

## 4. Lecture géométrique

- **La géométrie réelle est constante.** Sur tout le lieu admissible, la fibre est une composante **lisse** de dimension 4 (dont 2 translations), localement isolée des autres familles (PR #23).
- **La combinatoire est stratifiée par un arrangement de 35 points sur la droite des rapports.** C'est l'analogue d'un « arrangement d'hyperplans » des différences, en dimension projective 1. Les appariements supplémentaires aux murs sont des **branches combinatoires** (noyaux de rang 3, tous contenus dans le plan de F₁), sans effet géométrique.
- **L'arithmétique (Φ₇) est indépendante des deux précédentes.** Elle ne modifie ni la géométrie ni la combinatoire des distances. Elle ne modifie que la factorisation et, par conséquent, l'**invariant factoriel par choix**. Pour un choix incompatible, la dimension factorielle baisse (le cas Φ₇ mal placé).
- **Le stabilisateur** est un quatrième phénomène, ponctuel (t = 1/2).

## 5. Invariant proposé

**L'invariant le plus fin qui reste intrinsèque** est le couple **(type d'ordre des différences, classe de factorisation)**, enrichi du stabilisateur.

- Il détecte tous les changements observés que la dimension ne voit pas.
- Ses deux composantes sont indépendantes.

**Question ouverte [Conj].** Sur la famille k = 6 (Bown), trouve-t-on la même architecture : chambres de distances, congruences cyclotomiques, point de stabilisateur ? Si oui, ce serait un candidat de **structure générale** des familles homométriques.
