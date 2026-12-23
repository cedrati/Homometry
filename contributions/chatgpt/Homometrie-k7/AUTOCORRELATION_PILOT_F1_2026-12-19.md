# Pilote indépendant — reconstruction par autocorrélation de F₁(1,13)

*19 décembre 2026 — branche indépendante ChatGPT. Aucun fichier existant n'est remplacé.*

## Objet

Tester une seconde voie de reconstruction, distincte de l'énumération des matchings signés : factoriser l'autocorrélation polynomiale et énumérer les allocations de facteurs réciproques.

Les supports sont :

\[
A=\{0,1,3,6,13,14,18\},\qquad
B=\{0,3,5,6,13,17,18\}.
\]

On associe à un support \(S\) le polynôme binaire \(P_S(x)=\sum_{s\in S}x^s\), et son réciproque de degré 18 \(P_S^\#(x)=x^{18}P_S(x^{-1})\).

## Factorisation exacte

Posons

\[
F_A=x^3-x^2+1,\qquad F_B=x^3-x+1,
\]
\[
G=x^{15}+x^{14}+x^{13}+x^3+x^2+x+1.
\]

Alors \(F_B=F_A^\#\), et :

\[
P_A=F_A G,\qquad P_B=F_B G.
\]

Par conséquent,

\[
h=P_AP_A^\#=P_BP_B^\#
=F_AF_BG G^\#.
\]

Le script reproduit toutes ces identités par multiplication exacte de polynômes à coefficients entiers.

## Certificat d'irréductibilité

Les réductions modulo 2 des quatre facteurs \(F_A,F_B,G,G^\#\) sont irréductibles sur \(\mathbb F_2\). Le script vérifie cela avec le critère de Rabin, par arithmétique binaire exacte.

Comme les facteurs sont primitifs et moniques, le lemme de Gauss implique leur irréductibilité sur \(\mathbb Q\). Ils sont deux à deux distincts. Leur réciprocité organise les facteurs en deux paires :

\[
\{F_A,F_B\},\qquad \{G,G^\#\}.
\]

## Exhaustivité des allocations pour cet autocorrélateur

Dans l'anneau factoriel \(\mathbb Z[x]\), si un polynôme normalisé \(P\) vérifie \(PP^\#=h\), chacun des quatre facteurs irréductibles de \(h\) doit être attribué soit à \(P\), soit à \(P^\#\). La réciprocité impose un choix d'un facteur dans chacune des deux paires. Il y a donc au plus quatre allocations.

Le script construit les quatre produits et vérifie exactement :
- coefficients tous égaux à 0 ou 1 ;
- exactement sept termes non nuls ;
- support normalisé entre 0 et 18 ;
- autocorrélation égale à \(h\).

Les quatre supports obtenus sont :

\[
\begin{aligned}
&\{0,1,3,6,13,14,18\},\\
&\{0,3,5,6,13,17,18\},\\
&\{0,1,5,12,13,15,18\},\\
&\{0,1,4,5,12,15,17,18\}.
\end{aligned}
\]

Ils forment exactement deux classes modulo réflexion. Le calcul est exhaustif pour cet autocorrélateur, sous la convention des polynômes normalisés à coefficients 0/1 et support de diamètre 18.

## Ce que ce pilote ne démontre pas

- Il ne prouve pas l'exhaustivité de la classification globale à sept points.
- Il ne prouve pas que toutes les paires homométriques possèdent deux facteurs non réciproques.
- Il ne reproduit pas encore l'espace invariant de faible dimension de Buhai.
- Il ne traite pas les 22 spécialisations ni les cinq familles sporadiques.
- Il ne compare pas encore automatiquement toutes les sorties au moteur des matchings signés.

## Suite expérimentale

1. Reproduire ce certificat par un second moteur indépendant (Claude).
2. Appliquer le même protocole aux 22 rapports spéciaux de \(F_1\).
3. Appliquer le protocole aux cinq familles sporadiques.
4. Comparer les fibres reconstruites aux noyaux \(L_\sigma\) et aux classes modulo translation, réflexion et dilation.
5. Étudier séparément la construction de l'espace \(W\) de Buhai. Ne pas confondre le pilote par factorisation complète avec son algorithme polynomial à faible dimension.

**Principe de méthode :** conserver les cas négatifs, les factorisations inattendues et les échecs. Aucun résultat de ce pilote ne doit être promu au rang de théorème général sans preuve supplémentaire.
