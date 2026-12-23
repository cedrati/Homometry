# Erratum — dépendance à l'orientation de la famille des espaces cycliques

Date : 19 décembre 2026.  
Ce document complète les addenda sur (W_{\mathrm{commun}}) et (W_{\mathrm{somme}}). Les anciens calculs et rapports sont conservés ; la présente note précise leur portée.

## 1. Le problème de fond

Pour un appariement \\(\\sigma\\), la matrice \\(M_\\sigma\\) a 21 lignes, indexées par les arêtes de A, et 14 colonnes, indexées par les sommets de A et B. Ainsi
[
W_\sigma=\ker(M_\sigma^T)
\]
est un sous-espace de l'espace des coordonnées d'arêtes de A, \\(\\mathbb Q^{E(A)}\\).

La famille \\(\\{W_\\sigma\\}_\\sigma\\) peut donc être agrégée par somme ou intersection une fois A choisi comme côté de référence. Mais échanger A et B place les espaces correspondants dans \\(\\mathbb Q^{E(B)}\\). Il n'existe pas a priori une identification unique entre ces deux espaces qui soit simultanément compatible avec tous les appariements : chaque \\(\\sigma\\) induit sa propre permutation d'arêtes.

Par conséquent, les dimensions calculées pour \\(W_{\\mathrm{commun}}(A,B)\\) et \\(W_{\\mathrm{somme}}(A,B)\\) sont, à ce stade, des invariants de la **paire ordonnée** (A comme côté de référence), pas encore des invariants de la fibre non ordonnée.

## 2. Contrôle exact sur les sept fibres rigides

Les sept fibres (d_{app}=1), identifiées dans la PR #38 comme dilatations sporadiques, ont été recalculées dans les deux orientations. Les calculs sont exacts sur \\(\\mathbb Q\\), avec tous les appariements compatibles.

| Fibre | Sporadique | Orientation (A,B) : \\(c,s\\) | Orientation (B,A) : \\(c,s\\) |
|---:|---|---:|---:|
| 49 | (2S_2) | (3,14) | (3,15) |
| 51 | (2S_4) | (2,15) | (2,14) |
| 58 | (2S_5) | (4,13) | (4,14) |
| 86 | (2S_1) | (4,14) | (4,14) |
| 95 | (3S_3) | (1,15) | (1,14) |
| 97 | (3S_2) | (3,14) | (3,15) |
| 99 | (3S_4) | (2,14) | (2,15) |

Ici (c=\dim W_{\mathrm{commun}}) et (s=\dim W_{\mathrm{somme}}).

**Observation décisive :** la dimension de la somme change dans six des sept cas lorsqu'on échange A et B. Par exemple, la fibre 58 donne (s=13) dans un sens et (s=14) dans l'autre. Le profil antérieur de (W_{\mathrm{somme}}) est donc bien un profil exact pour l'orientation de référence utilisée dans l'énumération, mais il ne peut pas être présenté comme un invariant de la paire non ordonnée.

Dans ces sept cas, (c) reste identique sous échange ; ce contrôle sur sept cas ne suffit pas à démontrer l'invariance générale de (c).

## 3. Correction de la formulation

Les objets doivent être nommés :
[
c_{A\to B}=\dim\bigcap_\sigma W_\sigma(A,B),
\qquad
s_{A\to B}=\dim\sum_\sigma W_\sigma(A,B).
]

Pour une paire non ordonnée, on peut envisager les signatures symétrisées :
[
\mathcal C(A,B)=\{c_{A\to B},c_{B\to A}\},
\qquad
\mathcal S(A,B)=\{s_{A\to B},s_{B\to A}\},
]
où les accolades désignent des multiensembles, afin de conserver les éventuelles multiplicités.

Une autre voie consiste à construire un espace ambiant canonique indépendant du choix du côté A/B, par exemple à partir du couple de matroïdes graphiques et des graphes des applications de transport. Cette construction n'est pas encore faite.

## 4. Invariance par dilatation

Pour un \\(\\lambda\\ne0\\), les classes d'égalités entre distances sont conservées sous \\(A,B\\mapsto\\lambda A,\\lambda B\\). Les matrices (M_\\sigma) sont donc identiques à permutation fixe des étiquettes près, dans une orientation donnée. Les profils orientés (c_{A\to B}) et (s_{A\to B}) sont invariants par dilatation.

Cela ne répare pas la dépendance au choix du côté de référence : l'échange A/B reste une opération distincte.

## 5. Statuts corrigés

- Profils orientés (c_{A\to B}), (s_{A\to B}) sur les 109 fibres : **[Calc exact]**.
- Dépendance de (s) à l'échange A/B : **[Calc exact]**, observée sur six des sept fibres rigides.
- Invariance de (c) sous échange A/B pour toutes les fibres : **[À vérifier]**.
- Signature symétrisée \\( (\mathcal C,\mathcal S) \\) : **[À construire]**.
- Interprétation comme invariant intrinsèque d'une fibre non ordonnée : **[Ouvert]**.

Cette correction n'annule pas les calculs précédents ; elle empêche seulement de leur attribuer une invariance qui n'a pas été établie.
