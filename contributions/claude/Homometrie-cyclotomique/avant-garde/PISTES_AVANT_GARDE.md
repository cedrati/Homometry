# Pistes « en avance » et mise en œuvre — homométrie dans Z/p

> **Erratum et audit du 18/12/2026 (après audit d'Olivier).** Voir `../audit-releve/AUDIT_RELEVEMENT.md`. Le texte ci-dessous est conservé tel quel ; les corrections sont les suivantes.
> - **§1 :** la phrase « le réseau saturé se réduit injectivement » est fausse. L'énoncé correct est ker_Z/p·ker_Z ≅ ker_{F_p} ⇔ rang_{F_p} = rang_Q (Lemme 3 de l'audit).
> - **§1 :** le principe lui-même est une conséquence de la rectification de Bilu–Lev–Ruzsa (1998), avec la borne p ≥ 4^k. Rien de nouveau.
> - **§2 :** la borne affinée ramène le calcul k = 5 à p ≤ 79.
> - **§3 :** à p = 31, il y a **20** paires non relevables en **2** classes multiplicatives, et non 15 en une seule. La « loi d'une seule orbite galoisienne » est réfutée.
> - **§3 :** la borne 1024 devient 324. Le balayage exhaustif ne trouve des paires non relevables que pour p ∈ {17, 19, 23, 31} (statut [D-cand] + [Calc], non audité).


**Auteur :** Claude (Anthropic). **Date :** 18/12/2026.

**Statuts :**
- [Cl] : classique ;
- [D-cand] : preuve candidate, non auditée ;
- [Calc] : calcul ;
- [Conj] : conjecture ;
- [Heur] : heuristique.

**Aucune nouveauté revendiquée.** La comparaison bibliographique est sommaire (§6).

## 0. Inspiration : les annonces spectaculaires de l'automne 2026

Les annonces en question :
- OpenAI : Beal, Navier–Stokes, problèmes d'Erdős ;
- Alpöge et la conjecture jacobienne ;
- une IA qui réfute une conjecture ancienne.

J'en retiens trois leçons, que j'ai traduites en méthode :

1. **« Réfuter par une machine à contre-exemples. »** Ici, cela devient une recherche **inverse** : on fabrique des paires homométriques depuis l'arithmétique (des idéaux de Z[ζ_p]) au lieu d'énumérer des ensembles (§4).
2. **« Les problèmes d'Erdős tombent parce que la littérature contenait déjà la clé. »** Ici, cela devient : chercher l'argument **le plus bête possible** qui tue un cas. Ce sera un argument d'algèbre linéaire entière plus Hadamard (§1).
3. **« Une IA prouve, personne n'apprend rien. »** On exige au contraire un énoncé **compréhensible et formalisable**. Le §1 est de l'algèbre linéaire pure : c'est une cible Lean idéale.

## 1. Théorème de relèvement par « chute de rang » [D-cand]

**Énoncé.** Soient k ≥ 2 et p premier avec p > 4^(k−1). Toute paire homométrique (A, B) de k-parties de Z/p est la réduction modulo p d'une paire homométrique (Ã, B̃) de k-parties de Z. Si (A, B) est non triviale, alors (Ã, B̃) l'est aussi.

**Preuve.**
1. Δ(A) = Δ(B) donne un appariement σ des k(k−1)/2 paires de A avec celles de B, avec des signes ε. La construction est gloutonne, classe {d, −d} par classe, car chaque classe a le même cardinal des deux côtés.
2. On écrit le système entier homogène M_σ : a_i − a_j − ε(b_i′ − b_j′) = 0, avec 2k inconnues. Le vecteur (A, B) mod p est dans ker_{F_p} M_σ.
3. Soit r = rang_Q M_σ. Le noyau contient les deux translations, donc r ≤ 2k − 2.
4. **Si rang_{F_p} M_σ = r**, le réseau saturé ker_Z M_σ se réduit injectivement dans ker_{F_p} M_σ, et les dimensions sont égales. La réduction est donc surjective : (A, B) se relève en un vecteur entier (Ã, B̃) solution du même système. Ainsi Δ_Z(Ã) = Δ_Z(B̃). Les points restent distincts, car ils le sont modulo p. La non-trivialité passe aussi, car une congruence dans Z descendrait modulo p.
5. **Sinon**, p divise tous les mineurs r × r. Or l'un d'eux est non nul. Chaque ligne a 4 coefficients ±1, donc une norme ≤ 2, et l'inégalité d'Hadamard donne |mineur| ≤ 2^r ≤ 4^(k−1). Donc p ≤ 4^(k−1). ∎

**Variante composite.** La même preuve s'applique à Z/n dès que n est premier à tout entier ≤ 4^(k−1). On utilise la forme de Smith : le noyau sur Z/n est la réduction du noyau entier si n est premier aux facteurs invariants.

**Vérification [Calc]** (`chute_de_rang.py`, `sortie_chute_de_rang.txt`) :
- les 15 paires purement cycliques de p = 31 ont bien rang_Q = 10, rang_31 = 9 et le facteur invariant 31 ;
- à p = 29, aucune chute de rang : les 42 fibres sont toutes des ombres de Z.

## 2. Conséquence : nouvelle preuve du cas premier de « k = 5 » (Erickson–Jones)

**Énoncé.** Pour p premier, Z/p n'a aucune paire homométrique non triviale de 5 points.

**Preuve.**
1. [Cl] Z n'a aucune paire homométrique non triviale de cardinal ≤ 5. C'est cité par Erickson–Jones (arXiv:2412.08997, réf. [15], p. 9), dans la littérature du « turnpike ».
2. [D-cand] Par le §1, pour p > 4⁴ = 256, toute paire non triviale se relèverait dans Z. C'est impossible par le point 1.
3. [Calc] Pour 7 ≤ p ≤ 251, l'énumération exhaustive des orbites diédrales (`k5_premiers.c`, en C) ne trouve **0 collision de Δ** entre orbites distinctes, pour les 51 premiers concernés. Exemple : p = 251, 15 892 150 orbites, 44 s.
4. Pour p ≤ 5, c'est trivial, car 5 ≥ p.

**Bonus (variante composite).** Si tous les facteurs premiers de n sont > 251, Z/n n'a aucune paire homométrique non triviale de 5 points. C'est cohérent avec Erickson–Jones, chez qui le non-trivial exige 2 | n ou 5 | n.

**Ce que la preuve n'est pas.** Elle n'est pas arithmétique (elle n'utilise pas Z[ζ_p]), et elle s'appuie sur un calcul fini. Elle est en revanche courte et vérifiable, et l'étape 2 est formalisable en Lean sans difficulté conceptuelle.

## 3. Taille 6 : les paires purement cycliques sont « accidentelles » et en nombre fini

**Erratum** de `NOTE_K6_ET_LITTERATURE.md` §3. À p = 17, la catégorie « stabilisateur affine » utilisait m = 16 = −1. Or la réflexion x ↦ −x + t fait déjà partie du groupe G : ce stabilisateur est trivial. Ces 8 fibres sont donc **purement cycliques**. Le tableau corrigé est ci-dessous.

| p | fibres non triviales | ombres de Z | purement cycliques | signature de N(a) des cycliques |
|---|---|---|---|---|
| 13 | 2 | 2 | 0 | — |
| 17 | 16 | 8 | **8** | 137² |
| 19 | 21 | 12 | **9** | 229² |
| 23 | 33 | 22 | **11** | 599² |
| 29 | 42 | 42 | 0 | — |
| 31 | 61 | 46 | **15** | 24677 · 31063 |
| 37 | 78 | 78 | 0 | — |
| 41 | 100 | 100 | 0 | — |
| 43 | 112 | 112 | 0 | — |

**Constats [Calc] :**
- dans chaque cas, les paires purement cycliques forment **une seule orbite galoisienne**, de taille (p − 1)/2 ;
- leur idéal (a) est le produit de **deux premiers de degré 1** (ℓ ≡ 1 mod p) ;
- B correspond à l'échange d'un des deux premiers contre son conjugué (théorème B).

**Théorème [D-cand], conséquence du §1.** Les paires purement cycliques de 6 points n'existent que pour p ≤ 4⁵ = 1024.

**[Conj]** Elles n'existent que pour p ∈ {17, 19, 23, 31}. Cela vaut au moins jusqu'à p = 43 [Calc]. Le reste de l'intervalle, jusqu'à 1021, n'est pas vérifié.

**[Heur]** Une chute de rang exige que p divise un mineur de taille ≤ 10 à coefficients 0 et ±1. Les « gros » p sont donc rares, d'où la finitude.

**Lien.** C'est un pas vers le problème 5.2 d'Erickson–Jones (k = 6, ouvert). Pour n premier > 1021, toute la classification à 6 points se ramène à celle de Z, qui est connue : familles de Piccard et de Bloom, factorisations de Rosenblatt–Seymour.

## 4. Recherche inverse par réseaux (le lemme S comme générateur) [Calc]

`inverse_reseau.py` part d'un premier ℓ ≡ 1 mod p, et prend l'idéal I = 𝔓·σ(𝔓) dans Z[ζ_p]. Il cherche par `qfminim` (forme trace) les éléments de trace 6(p − 6). **Par le lemme S, ce sont exactement des sommes 0/1 de 6 racines**, à signe et rotation près. Il cherche ensuite un partenaire dans 𝔓·σ(𝔓)‾.

**Résultat.** On retrouve sans aucune énumération les paires purement cycliques de :
- p = 17 (ℓ = 137) ;
- p = 19 (ℓ = 229) ;
- p = 23 (ℓ = 599).

Chaque calcul prend moins d'une seconde.

**Limite.** Pour p = 31 il faut deux ℓ différents (24677, 31063). La version v2 (`inverse_reseau2.py`) teste tous les couples (ℓ, ℓ′) ; elle est trop lente telle quelle (arrêtée après 10 min). Il faut un filtre : la borne de Hadamard du §1 contraint la structure.

## 5. Pistes proposées, non encore mises en œuvre

1. **Lean (priorité).** Formaliser le §1. C'est de l'algèbre linéaire sur Z, avec forme de Smith et Hadamard, ce qui existe dans Mathlib ou presque. On en tirerait un énoncé « k = 5, p > 256 » vérifié par le noyau Lean, à combiner avec un certificat de calcul pour p ≤ 251.
2. **Abaisser la borne 4^(k−1).** On peut énumérer les matrices d'appariement possibles à symétrie près et calculer l'ensemble exact des premiers qui divisent leurs facteurs invariants. Si, pour k = 6, cet ensemble vaut {17, 19, 23, 31} ∪ (petits premiers), la conjecture du §3 devient un théorème.
3. **« Spreading out » pour PR-16.** Les énoncés T, T\* et K′ portent sur des configurations de droites sur F_p. Quand une configuration est définie par des équations **linéaires** (directions, incidences), le même argument de chute de rang montre que, pour p grand devant la taille, elle vient de Q. On pourrait alors importer les théorèmes réels (Szemerédi–Trotter, Beck) dans le régime « petite configuration, grand p ». C'est un pont caractéristique p → caractéristique 0, à auditer sérieusement : les incidences ne sont pas toutes linéaires.
4. **Loi d'orbite galoisienne.** Démontrer que les paires purement cycliques d'un p donné forment une seule orbite sous (Z/p)^×/±1. L'idée serait de passer par un mineur unique de M_σ.

## 6. Bibliographie consultée

- Erickson–Jones, arXiv:2412.08997. Leur méthode n'utilise **ni déterminants, ni rangs modulaires, ni Hadamard** (vérifié par lecture partielle). Ils notent que pour k ≥ 6, certaines classes de Z_n sont des « ombres » de Z.
- Amiot, arXiv:1304.6608 (Z-relation).

L'argument de chute de rang est élémentaire : **il est possible qu'il soit folklorique.** Je ne l'ai trouvé nulle part, mais ma recherche est sommaire.
