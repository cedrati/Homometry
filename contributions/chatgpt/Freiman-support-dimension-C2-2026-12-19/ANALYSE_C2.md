# Dimension de Freiman des supports factoriels — sonde indépendante pour C2

Date : 19 décembre 2026  
Branche : `chatgpt/freiman-support-dimension-c2-2026-12-19`  
Base : `main`.

## Question

PR #27 constate que la factorisation univariée donne le même cube discret de quatre allocations pour F₁ et les cinq sporadiques, tandis que les réseaux d'appariements distinguent les dimensions continues. Le texte de PR #27 suggère que les sporadiques ne peuvent pas avoir de relèvement bivarié parce que leur réseau d'appariements est rigide. Cette justification est circulaire si la rigidité du réseau est ensuite utilisée pour conclure à l'absence du relèvement.

On cherche donc un invariant calculé **uniquement à partir des supports des facteurs irréductibles univariés**, sans utiliser les matrices d'appariement.

## Définition candidate : dimension de Freiman du support

Pour un facteur (f(x)=sum_{ain E}c_a x^a), on oublie les coefficients et on considère son support fini (Esubsetmathbb Z).

On introduit les générateurs formels (e_a), en fixant (e_0=0) après translation. Pour chaque relation de sommes de deux termes
[
a+b=c+d quad (a,b,c,din E),
]
on impose
[
e_a+e_b-e_c-e_d=0.
]
Le rang rationnel du quotient est
[
d_F(E)=|E|-1-operatorname{rank}_{mathbb Q}(R_E),
]
où (R_E) est la matrice de ces relations.

Cette quantité est la dimension du modèle universel rationnel de Freiman d'ordre 2 du support. Elle ne dépend ni des matchings signés ni de leurs noyaux.

On définit ensuite l'invariant-borne candidat
[
ho_F(h)=min_{fmid h, f mathrm{irréductible}}d_F(operatorname{supp}f).
]
Le minimum est un choix volontaire : un relèvement simultané de toute la factorisation doit pouvoir relever chacun de ses facteurs. Une obstruction sur un seul support limite donc le rang commun. Cette interprétation reste à justifier dans un cadre précis de relèvements polynomiaux.

## Calcul sur les 34 instances de PR #27

Le script `freiman_support_audit.py` lit le fichier source `sortie_campagne.json` de la PR Claude #27. Il construit les relations de sommes exactes et calcule les rangs sur (mathbb Q) avec SymPy. Aucun calcul flottant ni aucune matrice d'appariement n'intervient.

Résultat du calcul :

| Type de source | Instances | (ho_F=1) | (ho_F=2) |
|---|---:|---:|---:|
| F₁ génériques | 7 | 2 | 5 |
| F₁ spéciaux | 22 | 4 | 18 |
| Sporadiques | 5 | 5 | 0 |

Les exceptions F₁ de dimension 1 sont :
- génériques : ((u,c)=(2,29)), ((3,40)) ;
- spéciales : (t=-3/2,-1/2,3/2,5/2).

Elles sont des spécialisations particulières de F₁, et non des sporadiques supplémentaires. Elles montrent qu'il faut distinguer l'invariant d'une instance de l'invariant générique de sa famille.

**Observation importante :** dans chacune des cinq instances sporadiques, au moins un facteur irréductible a un support de dimension de Freiman 1. Pour S5, un autre facteur a un support de dimension 2, mais le minimum sur les facteurs reste 1. C'est précisément pourquoi le minimum, plutôt que le maximum, est testé.

Pour F₁ générique non dégénéré, les quatre facteurs ont des supports de dimension 2. Le facteur à sept termes de l'exemple ((u,c)=(1,13)) a le support
[
{0,1,2,3,13,14,15},
]
qui admet le modèle bivarié
[
{(0,0),(1,0),(2,0),(3,0),(0,1),(1,1),(2,1)}.
]
La projection ((a,b)mapsto a+13b) redonne exactement le support univarié.

Les supports des facteurs de S1, S3, S4 et S5 de sept termes ont dimension 1 ; S2 possède des facteurs de neuf termes dont le support a également dimension 1.

## Ce que cela suggère pour C2

Candidat à tester :
[
	ext{rang admissible d'un relèvement commun}
 leq ho_F(h).
]
Dans les cas F₁ génériques non dégénérés, les données donnent (ho_F=2). Dans les cinq sporadiques, elles donnent (ho_F=1). C'est la première piste de séparation entre F₁ et les sporadiques qui ne part pas des réseaux d'appariements.

Mais trois précautions sont essentielles :

1. (d_F(E)) classe les modèles de Freiman d'ordre 2 du **support** ; cela ne garantit pas à lui seul que le facteur multivarié obtenu conserve les coefficients, l'irréductibilité, les propriétés 0/1 du produit ou l'allocation.
2. Le passage de plusieurs modèles de facteurs à un relèvement commun compatible est encore à démontrer. Le minimum est une obstruction candidate, pas encore un théorème.
3. Le calcul porte sur les 34 instances de PR #27, et non sur les 109 fibres de diamètres 26–45 de PR #34. Les deux campagnes ne sont pas déclarées disjointes.

## Conclusion épistémique

- Définition et calcul de (d_F) sur les supports donnés : **[D/Calc exact]**.
- Séparation des cinq sporadiques ((ho_F=1)) et des F₁ génériques non dégénérés ((ho_F=2)) dans les 34 cas : **[Calc exact]**.
- Interprétation de (ho_F) comme borne du rang d'un relèvement multivarié commun : **[Conj]**.
- Égalité avec la dimension de famille (=dim L_sigma-2) : **[Conj, non testée ici]**.
- C2 universelle : **[Ouverte]**.

Aucun fichier existant n'est modifié. PR #27, PR #34, les branches Claude, `main` et le Journal central restent intacts.
