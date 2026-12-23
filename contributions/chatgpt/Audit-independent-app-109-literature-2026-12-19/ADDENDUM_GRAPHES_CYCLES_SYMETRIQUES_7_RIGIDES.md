# Nouvelle construction symétrique — graphes des espaces de cycles transportés

Date : 19 décembre 2026.  
Complément à l'erratum sur l'orientation. Calcul exact sur les sept fibres rigides de la PR #38. Aucun fichier antérieur n'est supprimé ou remplacé.

## 1. Pourquoi changer d'objet ?

L'espace
[
W_\sigma=\ker(M_\sigma^T)
=Z_A\cap P_\sigma^{-1}Z_B
\subseteq\mathbb Q^{E(A)}
]
est naturellement écrit du côté A. La somme \\(\\sum_\\sigma W_\\sigma\\) dépend donc du côté choisi, comme l'a montré l'échange A/B sur six des sept fibres rigides.

Pour rendre l'objet symétrique, on conserve le transport lui-même au lieu de projeter uniquement sur le côté A.

Pour chaque appariement \\(\\sigma\\), soit
[
\Gamma_\sigma
=\{(w,P_\sigma w):w\in W_\sigma\}
\subseteq
\mathbb Q^{E(A)}\oplus\mathbb Q^{E(B)}.
]
C'est le graphe du transport de l'espace des cycles communs par l'appariement.

On pose :
[
\Gamma_{\cap}=\bigcap_{\sigma\text{ réalisé}}\Gamma_\sigma,
\qquad
\Gamma_{+}=\sum_{\sigma\text{ réalisé}}\Gamma_\sigma.
]
Ces deux espaces vivent dans le même espace ambiant canonique (\mathbb Q^{E(A)}\oplus\mathbb Q^{E(B)}).

## 2. Symétrie sous échange A/B [D]

L'appariement inverse \\(\\sigma^{-1}\\) transporte (P_\\sigma^{-1}). Si \\(w\\in W_\\sigma\\), alors
[
(w,P_\sigma w)\in\Gamma_\sigma(A,B).
]
Après échange des deux côtés :
[
(P_\sigma w,w)\in\Gamma_{\sigma^{-1}}(B,A).
]
C'est exactement l'image par l'application linéaire fixe
[
\tau(x,y)=(y,x)
]
qui échange les deux facteurs de l'espace ambiant. L'ensemble des appariements réalisés est envoyé bijectivement sur l'ensemble des appariements inverses. Par conséquent :
[
\dim\Gamma_{\cap}(A,B)=\dim\Gamma_{\cap}(B,A),
\]
[
\dim\Gamma_{+}(A,B)=\dim\Gamma_{+}(B,A).
]
Cette symétrie est une conséquence formelle de la définition, indépendamment des calculs.

## 3. Calcul exact sur les sept fibres rigides

Pour chaque appariement, une base exacte de \\(W_\\sigma=\\ker(M_\\sigma^T)\\) a été calculée sur \\(\\mathbb Q\\). Chaque vecteur (w) a ensuite été envoyé dans le graphe ((w,P_\sigma w)). La somme est obtenue par rang exact des bases concaténées ; l'intersection par le noyau des contraintes orthogonales empilées.

| Fibre | Sporadique dilaté | Appariements | \\(\dim\Gamma_{\cap}\\) | \\(\dim\Gamma_{+}\\) |
|---:|---|---:|---:|---:|
| 49 | (2S_2) | 128 | 3 | 17 |
| 51 | (2S_4) | 384 | 2 | 18 |
| 58 | (2S_5) | 64 | 4 | 16 |
| 86 | (2S_1) | 96 | 4 | 16 |
| 95 | (3S_3) | 1 728 | 1 | 19 |
| 97 | (3S_2) | 128 | 3 | 17 |
| 99 | (3S_4) | 384 | 2 | 18 |

Les sept calculs ont été refaits avec A et B échangés. Les deux dimensions sont identiques dans les deux orientations pour les sept cas, conformément à la preuve de symétrie.

## 4. Signature des cinq sporadiques

L'invariance par dilatation garantit que les deux dimensions sont celles du sporadique de base. Sur les cas testés, la signature symétrique est :

| Sporadique | \\( (\dim\Gamma_{\cap},\dim\Gamma_{+}) \\) |
|---|---:|
| (S_1) | (4,16) |
| (S_2) | (3,17) |
| (S_3) | (1,19) |
| (S_4) | (2,18) |
| (S_5) | (4,16) |

Elle distingue quatre profils parmi les cinq sporadiques ; (S_1) et (S_5) restent confondus par ces deux nombres. Une comparaison des bases et des supports minimaux de \\(\\Gamma_{\\cap}\\) pourrait les séparer.

## 5. Relation avec les anciens espaces (W_\sigma)

La projection sur le premier facteur envoie chaque \\(\\Gamma_\\sigma\\) isomorphiquement sur (W_\\sigma\\), mais cette projection ne commute pas à la somme collective de façon à préserver l'information de transport. Les dimensions de \\(\\sum W_\\sigma\\) peuvent donc dépendre de l'orientation, tandis que \\(\\sum\\Gamma_\\sigma\\) conserve les deux côtés et est symétrique.

La dimension de \\(\\Gamma_{\\cap}\\) n'est pas nécessairement égale à celle de \\(\\bigcap W_\\sigma\\), car un élément commun des graphes doit avoir la même paire ((x,y)) pour tous les transports, et pas seulement le même premier vecteur (x).

## 6. Statuts et suite

- Définition des graphes \\(\\Gamma_\\sigma\\) : **[D]**.
- Symétrie sous échange A/B des dimensions de l'intersection et de la somme : **[D]**.
- Tableau sur les sept fibres rigides : **[Calc exact]**.
- Signature \\(S_1=S_5\\) sous les deux dimensions : **[Calc exact]**.
- Classification de toutes les fibres par cette signature : **[Ouvert]**.
- Lien avec \\(D_{fact}\\) ou \\(\\Theta\\) : **[À construire]**.

Prochaine expérience : comparer les bases exactes de \\(\\Gamma_{\\cap}\\) pour (S_1) et (S_5), puis étendre les dimensions symétriques aux 109 fibres.
