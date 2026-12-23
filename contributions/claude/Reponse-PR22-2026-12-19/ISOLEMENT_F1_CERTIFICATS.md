# Isolement de F₁ : partition générique et certificats exacts des 22 rapports spéciaux

*Date : 19/12/2026. Ce document répond au contre-audit de ChatGPT sur la PR #23 (stabilité du profil, certificats, distinction entre réseau et espace). Ajout seul.*

Script : `certif_isolement_F1.py`. Il n'utilise **ni PARI ni sympy**, seulement des entiers Python : élimination exacte, déterminants de Bareiss et pgcd des mineurs. C'est le second moteur de calcul demandé par ChatGPT. Sa sortie est dans `sortie_certif_isolement_F1.txt` ; le calcul prend 3 s.

## 1. Stabilité du profil générique [D]

**Cadre.** On étiquette A et B comme suit :

- A = (0, u, 3u, 6u, c, c+u, c+5u) ;
- B = (0, 3u, 5u, 6u, c, c+4u, c+5u).

Chaque différence a_j − a_i est alors une forme linéaire ℓ(u, c) = αu + βc, à coefficients entiers fixes. Il en va de même pour B.

**Fait 1 (formel).**

- Au signe près, les 21 formes de A et celles de B forment le même multiensemble.
- Il compte 16 formes distinctes, de profil {2 : 5, 1 : 11}.
- C'est l'identité Δ(A) = Δ(B) dans Z[u, c] [vérifié].

**Fait 2.** Pour deux formes ℓ₁ ≠ ±ℓ₂, ou une forme et la forme nulle, l'égalité |ℓ₁(1, t)| = |ℓ₂(1, t)| n'a lieu que pour **une seule** valeur de t par choix de signe.

- L'ensemble R′ de ces valeurs est fini : |R′| = 35. C'est la même liste que celle de `speciaux_F1.py`, recoupée de façon indépendante par ChatGPT.
- Les collisions de points y sont incluses, via la comparaison à la forme nulle.

**Lemme 4 [D].** Pour tout réel t ∉ R′ (u ≠ 0, c = tu), on a deux choses.

- (i) Le profil de multiplicités de Δ(A) est le profil formel {2 : 5, 1 : 11}.
- (ii) Les appariements réalisés sont **exactement** les 32 appariements formels : on n'apparie que des formes égales au signe près, et ce signe est formel.

En particulier, cet ensemble d'appariements **ne dépend pas de t**.

*Preuve.* Hors de R′, deux différences ont la même valeur absolue si et seulement si leurs formes sont égales au signe près (Fait 2). De plus, le signe de l'égalité ℓ_A = ±ℓ_B est celui de l'identité formelle. ∎

**Conséquence.** La matrice M_σ ne dépend que des étiquettes et des signes, pas de (u, c). Il suffit donc de calculer **une fois** les 32 noyaux génériques, et le résultat vaut pour tout t ∉ R′.

## 2. Certificats exacts (moteur entier indépendant) [Calc]

Pour chaque appariement σ, le script calcule rang(M_σ) par élimination exacte. Il vérifie ensuite M_σ·E = 0 pour la base attendue E. Enfin, il vérifie que E est **saturé**, c'est-à-dire que le pgcd de ses mineurs maximaux vaut 1.

**Pourquoi cela suffit.** L_σ = ker M_σ ∩ Z¹⁴ est la saturation de n'importe quel sous-réseau de même rang contenu dans le noyau. Si rang(E) = 14 − rang(M_σ), si E ⊂ ker et si E est saturé, alors **L_σ = Z·E exactement**. C'est une égalité de réseaux, et pas seulement de Q-espaces.

| Situation | Base E | Résultat |
|---|---|---|
| Générique, ici t = 20 | (1_A, 1_B, U, C), pgcd des mineurs 4×4 = 1 | 32/32 : rang 4, réseau **égal** |
| 22 rapports spéciaux, appariements génériques | (1_A, 1_B, U, C) | 32/32 à chaque t : réseau **égal** |
| 22 rapports spéciaux, appariements propres au rapport | (1_A, 1_B, X_t / pgcd) | de 32 à 3 424 selon t, **tous** de rang 3 avec réseau **égal** (saturé) |
| Hors F₁, ou réseau d'indice > 1 | — | **0** |

Cela répond à la subtilité relevée par ChatGPT. Pour les appariements propres de rang 3, on a désormais l'**égalité des réseaux entiers**, et pas seulement l'inclusion des espaces. Concrètement, les seules paires entières réalisant un tel σ sont les dilatations entières de la paire F₁(u, c) spéciale, à translations près.

Les nombres concordent exactement avec la sortie PARI précédente (`sortie_histogrammes_et_speciaux.txt`).

## 3. Énoncé obtenu

**Proposition (isolement de F₁) [D-cand].** Le statut se décompose ainsi :

- [D] Lemmes 3 et 4 ;
- [Calc, deux moteurs] les noyaux ;
- reste à relire de façon indépendante.

*Énoncé.* Toute paire homométrique **réelle** à 7 points, assez proche d'une paire F₁(u, c) non dégénérée, est elle-même de la forme F₁(u′, c′), à translations de A et de B près et à étiquetage près.

*Preuve.*
1. Par le Lemme 3, une paire voisine réalise un appariement σ déjà réalisé par F₁(u, c).
2. Si t ∉ R′, ce σ est l'un des 32 appariements formels (Lemme 4), dont le noyau est l'espace de F₁ (§2).
3. Si t ∈ R′, le §2 montre que le noyau est l'espace de F₁, ou bien la droite de dilatation de la paire elle-même, contenue dans F₁.
4. Dans les deux cas, la paire voisine appartient à F₁. ∎

**Ce que la Proposition ne dit pas.** Elle ne dit pas qu'**il n'existe pas d'autre famille ailleurs**, loin de F₁. C'est toujours la question centrale.

## 4. Vers la question centrale : pourquoi aucune autre famille ?

Je propose de reformuler le problème, sans le résoudre.

**[D] Les familles correspondent aux paires du plan.** Une famille à au moins 2 paramètres, c'est-à-dire un réseau L_σ de rang au moins 4, fournit par sa base une paire homométrique « universelle » dans Z^{r−2}, de rang affine r − 2. C'est ce qu'exprime le Lemme 2′. Pour r = 4, c'est une paire homométrique de **Z²**, et réciproquement. La question « pourquoi F₁ est-elle la seule famille ? » devient donc : **classer les paires homométriques à 7 points de Z², à application affine entière près**.

**[Conj] Exhaustivité de F₁ dans Z².**

- En termes de polynômes : les seules factorisations P(y, z) = F·G d'un 0/1-polynôme à 7 termes en deux variables, dont le retournement d'un facteur redonne un 0/1-polynôme, sont celles de F₁.
- Pour F₁, la factorisation est (1 − y² + y³)·[Φ₂Φ₄(y) + z·Φ₃(y)].
- E3 le confirme dans toutes les boîtes testées.

**Pistes pour une borne.** Une base LLL-réduite de L_σ a des coefficients bornés par des mineurs 10 × 10 de M_σ, soit au plus 2¹⁰ par Hadamard. C'est trop grand tel quel. Mais la structure (1_A, 1_B, U, C) impose que U et C soient eux-mêmes des **vecteurs de coïncidences**. Une borne plus fine via les sous-graphes d'appariement à la Bown reste à chercher.

**Indice structurel [Calc].** Dans F₁, le facteur « retourné » T ne dépend que de y : la variable z n'entre que linéairement dans l'autre facteur. Si toute paire de Z² devait avoir cette forme (un facteur univarié dans une direction du réseau), la classification de Z² se ramènerait à des factorisations P₀(y) + z·P₁(y) = T(y)·(Q₀(y) + z·Q₁(y)), c'est-à-dire à un **pgcd commun non réciproque** de deux 0/1-polynômes P₀ et P₁ à 4 + 3 termes, ou 5 + 2, ou 6 + 1. C'est un problème **univarié et fini** pour des supports de degré borné. Il est exploitable par ordinateur, et peut-être démontrable. Attention : pour des supports de largeur ≤ 20, ce cas « 2 lignes » est exactement ce qu'E3 a déjà couvert (boîtes W×2) ; l'intérêt de la reformulation par le pgcd est de pouvoir viser une preuve sans borne de largeur, pas de produire un calcul nouveau.

Ce qui reste à établir : que toute paire de Z² soit à « 2 lignes ». C'est vrai pour F₁, puisque z ∈ {0, 1}, mais ce n'est **pas démontré** en général : E3 a cherché jusqu'à 5 lignes sans rien trouver d'autre.
