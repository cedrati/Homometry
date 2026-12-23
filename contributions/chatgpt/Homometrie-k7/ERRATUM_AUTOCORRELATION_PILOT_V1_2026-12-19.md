# Erratum v1 / certificat corrigé v2 — pilote autocorrélation F₁(1,13)

Le fichier initial `AUTOCORRELATION_PILOT_F1_2026-12-19.py` contient une erreur de transcription dans le tuple des coefficients de \(G\) : un coefficient parasite avait été placé au degré 7. Le support réfléchi associé était également mal recopié dans l'ensemble attendu. Le script v1 échoue donc à ses assertions et ne doit pas être utilisé comme certificat.

Aucune ancienne version n'est supprimée ou remplacée. Le fichier corrigé est :

`AUTOCORRELATION_PILOT_F1_V2_2026-12-19.py`

Le bon polynôme est :

\[
G(x)=1+x+x^2+x^3+x^{13}+x^{14}+x^{15}.
\]

Il vérifie bien :

\[
(x^3-x^2+1)G=P_A,\qquad
(x^3-x+1)G=P_B.
\]

Les quatre supports issus des allocations sont :

\[
\begin{aligned}
A&=\{0,1,3,6,13,14,18\},\\
B&=\{0,3,5,6,13,17,18\},\\
A^*&=\{0,1,5,12,13,15,18\},\\
B^*&=\{0,4,5,12,15,17,18\}.
\end{aligned}
\]

Le script v2 vérifie ces quatre produits par arithmétique entière exacte, l'égalité des autocorrélations, les coefficients binaires, le nombre de points et l'irréductibilité des quatre facteurs modulo 2 par le critère de Rabin. Cette irréductibilité modulo 2 implique celle sur \(\mathbb Q\), les polynômes étant primitifs et moniques.

Le calcul corrigé établit l'exhaustivité des quatre allocations pour cet autocorrélateur particulier. Il ne prouve toujours aucune classification globale à sept points.

**Statut :** v1 conservé comme trace d'erreur ; v2 est la seule version de référence pour le pilote.
