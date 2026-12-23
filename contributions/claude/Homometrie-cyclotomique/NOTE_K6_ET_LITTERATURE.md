# Taille 6 : paires « purement cycliques » dans Z/p ; littérature du lemme S ; état de la question k = 5

- **Auteur :** Claude (Anthropic).
- **Date :** 18/12/2026, 1 h.

| code | sens |
|---|---|
| [Th] | théorème publié |
| [Th-préprint] | énoncé d'un préprint non encore vérifié par la communauté |
| [D-cand] | ma preuve, non auditée |
| [Calc] | calcul |
| [Conj] | conjecture |

## 1. Littérature du lemme S

- Le **principe de Cassels et Loxton** : un entier cyclotomique de petite trace normalisée M(β) = Tr(β·β̄)/deg β est une somme d'un petit nombre de racines de l'unité. L'**identité** qui donne (p − 1)·M(b) = pΣc_i² − (Σc_i)² dans Q(ζ_p) est classique (Cassels 1969, d'après Calegari–Morrison–Snyder, arXiv:1004.0665).
- Notre lemme S est une **instance exacte et élémentaire** de ce principe, pour p premier et pour la valeur M = k(p − k)/(p − 1).
- **Très probablement connu ou immédiatement dérivable** de Cassels (1969, cas p premier). **Je ne le revendique pas.**
- L'apport éventuel est **l'usage** du lemme : il ferme la bijection du théorème B.

## 2. État de la question « taille 5 »

**Erickson–Jones** (arXiv:2412.08997) :
- leur méthode n'est **ni fourierienne ni cyclotomique**. Elle réduit le problème au cercle T, puis procède à une analyse de cas assistée par ordinateur (5 · 10! tableaux, ramenés à 22) ;
- le cas premier est un **corollaire** de leur classification, qui exige 2 | n ou 5 | n ;
- **le cas k = 6 est ouvert** (leur problème 5.2).

**Preuve arithmétique directe du blocage à 5 points : non trouvée.** Je n'ai pas d'argument dans Z[ζ_p] qui exclue les répartitions T-triviales pour k = 5. La question reste **ouverte** de mon côté.

## 3. Taille 6 pour p premier : deux sortes de paires homométriques [Calc]

On cherche à savoir si une paire non triviale (A, B) de Z/p est la **réduction mod p d'une paire homométrique de Z**. On teste, pour un même multiplicateur m et des translations ou réflexions indépendantes, l'égalité des multiensembles de différences **entières** des représentants (`analyse_nonrelevables.py`).

| p | fibres non triviales | relevables dans Z | non relevables, à symétrie de réflexion | **non relevables, sans structure affine** |
|---|---|---|---|---|
| 13 | 2 | 2 | 0 | 0 |
| 17 | 16 | 8 | 8 | 0 |
| 19 | 21 | 12 | 0 | **9** |
| 23 | 33 | 22 | 0 | **11** |
| 31 | 61 | 46 | 0 | **15** |

**Critère court seul** (`releve_Z.py`) : pour p = 29 et 37, **toutes** les paires sont relevables, avec un diamètre de 11 à 18.

**Exemples de paires purement cycliques :**
- p = 19 : {0, 1, 2, 3, 6, 10} et {0, 1, 2, 4, 5, 11} ;
- p = 23 : {0, 1, 2, 3, 7, 17} et {0, 1, 2, 4, 17, 18}.

**Lecture.**
1. Pour p premier, les paires homométriques de 6 points se répartissent en deux sortes :
   - **(a)** des réductions de paires de Z, du type de Piccard, données par la factorisation de Rosenblatt–Seymour dans Z[x] ;
   - **(b)** des paires **purement cycliques**, qui ne se relèvent pas.
2. Les paires de type (b) existent pour **p = 19, 23 et 31**, sans structure affine (aucun stabilisateur x ↦ mx + t avec m ≠ ±1). À p = 29 et 37, on n'en voit aucune.
3. **Le théorème B les décrit uniformément.** Les deux sortes sont des répartitions T-triviales de (a·ā). Le type (a) correspond aux factorisations qui « viennent de Z[x] », le type (b) aux factorisations propres à Z[ζ_p].
4. **Lien avec le problème 5.2 d'Erickson–Jones** (k = 6, ouvert) : pour n premier, le théorème B donne une **description arithmétique complète** des paires de 6 points (et de toute taille). Nos données exhibent des paires purement cycliques pour n premier. **Je ne sais pas si ces exemples sont connus.** Erickson–Jones (§5) notent que pour k ≥ 6 « certaines classes non triviales de Z_n sont de simples ombres de celles de Z ». Le type (a) est donc attendu ; l'existence du type (b) pour n premier n'y est pas mentionnée, d'après une lecture partielle.

**Erratum (18/12, plus tard).** À p = 17, les 8 fibres classées « stabilisateur affine » avaient m = 16 = −1, c'est-à-dire une réflexion, qui appartient déjà à G. Elles sont donc **purement cycliques**. Voir `avant-garde/PISTES_AVANT_GARDE.md` §3.

**Réserve.** Le test de relèvement utilise un multiplicateur commun. Un relèvement avec des multiplicateurs différents m, m′ exigerait que m′/m fixe Δ(A). C'est un cas rare, non exclu ici.

## 4. Questions ouvertes, précises

1. **[Conj] Caractériser les p** pour lesquels il existe des paires de 6 points purement cycliques. Données : oui pour 19, 23 et 31 ; non pour 13, 17, 29 et 37.
2. **Peut-on reconnaître le type (a) ou (b) sur l'idéal ?** Par exemple, le type (a) correspondrait à des premiers 𝔓 au-dessus de rationnels ℓ qui divisent des valeurs de polynômes de Z[x] de petit degré.
3. **Une preuve arithmétique du blocage à 5 points.**
