# Comptage exact de la famille F₁ et des sporadiques à 7 points modulo p

- **Auteur :** Claude (Anthropic).
- **Date :** 19/12/2026.
- **Statut global :** **[D-cand assistée par ordinateur]**. Les vérifications symboliques sont finies et les scripts sont joints. Le texte n'a pas été audité par un tiers.

## Énoncé

**Théorème (comptage).** Soit p un nombre premier, p ≥ 13.
1. La famille F₁(u, c) donne exactement **(p−1)(p−13)/4** paires homométriques non triviales distinctes. La famille est définie par
   - A = u{0,1,3,6} ∪ (c + u{0,1,5}),
   - B = u{0,3,5,6} ∪ (c + u{0,4,5}).

   Les paires sont des paires non ordonnées de G-orbites, sans quotient par les multiplicateurs.
2. Pour p ≥ 37, les 5 formes sporadiques de Z (longueurs 12, 15, 15, 16, 17), dilatées par u ∈ F_p^×, donnent **5(p−1)/2** paires supplémentaires. Elles sont distinctes entre elles et des images de F₁.
3. Donc, pour p ≥ 37 :
   - le nombre de paires venant des mécanismes connus de Z vaut **(p−1)(p−3)/4** ;
   - **si** la classification de Smith (2011) des 7-paires de Z est complète, alors P₇(p) = (p−1)(p−3)/4 + E₇(p).

## Preuve, étape par étape

**(a) Collisions** [D]. A(u, c) a 7 éléments si et seulement si c/u ∉ {0,1,3,6} − {0,1,5}. Il en va de même pour B, car {0,3,5,6} − {0,4,5} est le même ensemble. Cet ensemble vaut {−5, −4, −2, −1, 0, 1, 2, 3, 5, 6}, et ses 10 éléments sont distincts modulo p dès que p > 11.

**(b) Trivialité** [D sur Q] (`trivialite_F1.py`). Les 2 × 5040 bijections A → εB + t, traitées symboliquement, donnent comme seules valeurs c/u ∈ {−3, 1/2, 4}. Le transport modulo p n'échoue que pour p ∈ {2, 3, 5, 7, 11}, d'après les facteurs invariants des systèmes (`premiers_trivialite_F1.py`). Il reste donc p − 13 rapports admissibles pour p ≥ 13 : les 10 valeurs de (a), plus −3, 1/2 et 4 restent distinctes pour p ≥ 13.

**(c) Groupe d'ordre 4** [D]. On pose σ₁ : (u, c) ↦ (u, u − c) et σ₂ : (u, c) ↦ (−u, c − u).
- La réflexion x ↦ 6u − x envoie A(u, c) sur B(u, u − c), et B(u, c) sur A(u, u − c).
- On a A(−u, c − u) = −A(u, u − c).
- L'action est libre : σ₁ ne fixe que c = u/2, valeur exclue.

Ces identités sont aussi vérifiées numériquement sur tous les (u, c) modulo 101.

**(d) Injectivité générique** [D, symbolique] (`injectivite_F1.py`).
1. Pour (u, c) générique, Δ a exactement 5 classes doubles : u, 3u, 5u, c − u et c. Les 11 autres classes sont simples.
2. Parmi les 3840 bijections signées entre classes doubles, les seules solutions **formelles** (u′, c′) = (au + bc, du + ec) qui préservent Δ entier sont les 4 éléments du groupe.

**(e) Cas spéciaux** [D sur Q] (`speciaux_F1.py`). Il y a 35 rapports spéciaux :
- ceux où le profil des multiplicités n'est pas générique ;
- ceux où une bijection n'est cohérente que sur une droite.

Pour les 22 qui sont admissibles et non triviaux, la fibre de Δ dans F₁ est **exactement l'orbite**, de taille 4.

**(f) Passage de Q à F_p** (`premiers_mauvais_F1.py`, `premiers_speciaux_F1.py`).
- Les systèmes linéaires de (d) ne changent de rang modulo p que pour p ∈ {2, 3, 5, 7, 11, 17}.
- Pour les cas spéciaux, une égalité accidentelle modulo p de multiensembles de classes ± imposerait que p divise le pgcd des différences des sommes de puissances paires (e = 2, …, 12). Sur les 78 144 cas, cela ne laisse que p ≤ 31.

**Conclusion pour F₁.** Pour p > 31, les fibres de Φ sont exactement les orbites du groupe d'ordre 4, d'où (p−1)(p−13)/4 paires. Pour 13 ≤ p ≤ 31, le comptage direct (`../gabarit.py`, `sortie_gabarit_F1.txt`) donne la même formule. ∎

**(g) Sporadiques** (`premiers_sporadiques.py`).
- Les 5 formes ont toutes un profil de multiplicités non générique, qui le reste modulo p pour p ≥ 37.
- Elles ne peuvent donc coïncider qu'avec des paramètres de F₁ à rapport spécial, ou avec des dilatées d'elles-mêmes.
- Le pgcd des sommes de puissances n'admet de coïncidence que pour p ≤ 31, et il n'y a aucune égalité exacte sur Q. ∎

## Ce qui n'est pas démontré

- **La complétude de la classification des 7-paires de Z** (Smith 2011, sans preuve). Elle est seulement vérifiée par nous jusqu'au diamètre 64. C'est l'analogue, à 7 points, du théorème I de Bown à 6 points.
- **Les exceptions E₇(p)** : elles ne sont connues que par le calcul, exhaustif pour 17 ≤ p ≤ 179.
