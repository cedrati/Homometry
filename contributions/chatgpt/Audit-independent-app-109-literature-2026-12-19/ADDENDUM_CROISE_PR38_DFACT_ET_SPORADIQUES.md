# Complément — corroboration indépendante de D_fact et lien avec les espaces cycliques

Date : 19 décembre 2026.  
Complément à `AUDIT_CROISE_PR38.md`. Aucune modification de la PR #38.

## 1. Corroboration indépendante de la valeur de D_fact

La réserve de l'audit précédent porte sur la formule raccourcie utilisée dans le moteur PR #38 :
[
d_{fact}=\dim\operatorname{Im}\Theta-1.
]
La définition intrinsèque est, elle :
[
d_{fact}=\dim(\operatorname{Im}\Theta+\langle1_A,1_B\rangle)-2.
]

Il existe toutefois un contrôle indépendant déjà versionné dans la PR #36 : `audit_freiman_dfact_109.py`. Ce moteur construit explicitement la matrice de l'application \\(\\Theta\\), calcule une base du noyau des contraintes d'exposants, ajoute séparément les deux vecteurs de translation, puis calcule directement le rang augmenté moins 2. Il ne construit aucune matrice d'appariement.

Le rapport PR #36 indique 250 choix factoriels admissibles sur les 109 fibres et donne le profil :
- (D_{fact}=1) : 7 fibres ;
- (D_{fact}=2) : 102 fibres.

La PR #38 annonce exactement le même profil, et son tableau fibre par fibre indique l'accord 109/109 avec PR #36.

**Conclusion révisée :** la valeur agrégée (D_{fact}) sur les 109 fibres est corroborée par deux moteurs de calcul différents, dont l'un applique directement la définition intrinsèque. La réserve de l'audit PR #38 devient donc une demande de transparence et de solidité interne du script, non une remise en cause des 109 valeurs. Il reste souhaitable que la PR #38 remplace le raccourci par le rang augmenté direct et conserve les deux indicateurs de translation dans ses sorties.

## 2. Croisement avec la géométrie collective des cycles

Les sept fibres où (d_{app}=D_{fact}=1) sont précisément les sept dilatations sporadiques identifiées dans la PR #38 :

| Fibre | Identification PR #38 | (dim W_{commun}) dans l'audit des cycles |
|---:|---|---:|
| 49 | (2S_2) | 3 |
| 51 | (2S_4) | 2 |
| 58 | (2S_5) | 4 |
| 86 | (2S_1) | 4 |
| 95 | (3S_3) | 1 |
| 97 | (3S_2) | 3 |
| 99 | (3S_4) | 2 |

Les dimensions communes ne sont donc pas constantes sur la classe des cas rigides (d_{app}=1). Elles distinguent ici (S_2), (S_3) et (S_4), mais ne séparent pas (S_1) de (S_5) par la seule dimension.

### Invariance par dilatation

Pour (lambda\ne0), remplacer ((A,B)) par ((lambda A,lambda B)) ne change aucune égalité entre distances :
[
|a_j-a_i|=|a_\ell-a_k|
\iff
|\lambda a_j-\lambda a_i|=|\lambda a_\ell-\lambda a_k|.
]
Les ensembles d'appariements réalisés sont identiques. Les matrices (M_\sigma), à la convention de coordonnées près, sont donc identiques ; il en va de même de (W_\sigma), de leur intersection et de leur somme.

Ainsi, les signatures cycliques des sept fibres sont celles des sporadiques de base, et non des effets nouveaux produits par les facteurs 2 ou 3.

## 3. Lecture conjointe

Nous avons désormais deux diagnostics complémentaires sur les sept cas rigides :

- (d_{app}=D_{fact}=1) et l'égalité d'espaces (operatorname{Im}\Theta+\langle1_A,1_B\rangle=\ker M_\sigma) décrivent la rigidité de la déformation homométrique ;
- (dim W_{commun}) décrit la persistance des relations cycliques à travers tous les appariements.

La seconde quantité n'est pas déterminée par la première : les sept cas ont tous (d_{app}=1), mais leurs dimensions communes prennent les valeurs 1, 2, 3 et 4.

C'est une première indication que la géométrie collective des appariements apporte une stratification plus fine que la seule dimension locale de la fibre. Cela reste un résultat sur ce corpus fini et les cinq sporadiques identifiés, pas encore un invariant classifiant.

## 4. Statuts

- (D_{fact}) sur les 109 fibres, confirmé par PR #36 via la définition directe et par PR #38 via son moteur : **[Calc exact, deux implémentations]**.
- Correspondance des espaces sur 109 fibres : **[Calc exact annoncé par PR #38, test d'inclusion et d'égalité présent dans le code]**.
- Identification des sept cas comme dilatations sporadiques : **[Calcul exact + invariance par dilatation]**.
- Dimensions de (W_{commun}) des sept cas : **[Calc exact]**.
- Capacité de (dim W_{commun}) à classer tous les sporadiques ou toutes les fibres : **[Ouvert]**.
