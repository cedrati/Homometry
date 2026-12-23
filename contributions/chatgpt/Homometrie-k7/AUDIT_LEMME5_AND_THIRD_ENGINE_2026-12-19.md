# Audit indépendant — troisième certificat F₁ et Lemme 5

*19 décembre 2026 — ajout autonome, sans modification des fichiers de Claude.*

## I. Troisième moteur pour l'isolement de F₁

### Résultat de calcul

Le script \`THIRD_ENGINE_CERTIFICATS_F1.py\` a été exécuté. Il reconstruit les rapports exceptionnels et parcourt les appariements avec une implémentation distincte :

- 35 rapports exceptionnels retrouvés ;
- 22 rapports admissibles non triviaux ;
- 13 440 appariements spéciaux parcourus ;
- 32 appariements génériques pour chaque rapport spécial ;
- aucun cas non classé.

Le représentant générique \(t=20\) donne 32 appariements, tous de rang rationnel 10 et de noyau entier égal au réseau \(E_{F_1}\).

Pour chacun des 22 rapports spéciaux, les appariements se répartissent en :
- 32 appariements génériques de rang 10, dont le noyau entier est \(E_{F_1}\) ;
- les appariements propres au rapport, de rang 11, dont le noyau entier est \(\langle 1_A,1_B,X_t\rangle\).

### Pourquoi le certificat modulo p est exact

Pour chaque matrice \(M_\sigma\), le programme vérifie sur les entiers que \(M_\sigma E=0\). Il exhibe un mineur maximal de \(E\) égal à ±1, donc les vecteurs de \(E\) sont indépendants et engendrent un sous-réseau primitif de \(\mathbb Z^{14}\).

Il calcule ensuite le rang de \(M_\sigma\) modulo le premier \(p=1\,000\,003\). On sait toujours :
\[
\operatorname{rang}_{\mathbb F_p}(M_\sigma\bmod p)
\leq \operatorname{rang}_{\mathbb Q}(M_\sigma).
\]
D'autre part, l'inclusion exacte de \(s\) vecteurs indépendants dans le noyau donne :
\[
\operatorname{rang}_{\mathbb Q}(M_\sigma)\leq 14-s.
\]
Lorsque le rang modulaire vaut \(14-s\), les deux bornes coïncident. Le noyau rationnel est donc exactement l'espace engendré par \(E\), et le mineur unité garantit que le réseau entier est exactement \(\mathbb Z E\).

C'est un certificat déterministe, pas une inférence probabiliste. La réduction modulo p ne sert qu'à fournir une borne inférieure du rang ; l'inclusion exacte fournit la borne supérieure.

### Témoins de saturation

- \(E_{F_1}\) : colonnes (1, 2, 5, 8), déterminant \(+1\).
- Les témoins \(3\times3\) des 22 réseaux spéciaux sont imprimés dans \`THIRD_ENGINE_SORTIE_F1.txt\`.

### Portée

Cette troisième vérification confirme les noyaux associés aux appariements effectivement réalisés par les 22 spécialisations de \(F_1\), ainsi que le cas générique. Elle ne classe pas les appariements arbitraires qui pourraient provenir d'une paire inconnue. Elle renforce donc la proposition d'isolement local de \(F_1\), sans prouver la conjecture globale B.

## II. Relecture du Lemme 5 : finitude des classes planes implique absence de rang supérieur

**Verdict : l'argument est mathématiquement convaincant sous la convention de l'étude, avec deux précisions à rendre explicites dans l'énoncé.**

### Le mécanisme

Soit \(X=(x_1,\ldots,x_7)\) de rang affine \(m\geq3\), et \(Y=(y_1,\ldots,y_7)\) une paire homométrique non triviale dans \(\mathbb Q^m\). Pour une application linéaire \(\pi:\mathbb Q^m\to\mathbb Q^2\), l'égalité des multiensembles de différences vectorielles est préservée par application de \(\pi\).

Pour un \(\pi\) générique :
- les points projetés restent distincts ;
- le rang affine projeté vaut 2 ;
- la paire projetée reste non triviale.

La dernière propriété demande une phrase de preuve : pour chaque permutation et signe, la condition de trivialité après projection définit un sous-espace linéaire propre de l'espace des applications \(\pi\), sauf si la paire initiale était déjà triviale. Il y a un nombre fini de permutations et de signes ; une réunion finie de sous-espaces propres ne peut couvrir l'espace des projections sur \(\mathbb Q\).

### L'espace des relations affines

Posons
\[
H=\{\lambda\in\mathbb Q^7:\sum_i\lambda_i=0\},\qquad
T_X(\lambda)=\sum_i\lambda_i x_i.
\]
Comme \(X\) a rang affine \(m\), \(T_X:H\to\mathbb Q^m\) est surjective. L'espace des relations affines de \(\pi(X)\) est exactement
\[
\operatorname{Rel}(\pi X)=T_X^{-1}(\ker\pi).
\]
Par conséquent,
\[
T_X(\operatorname{Rel}(\pi X))=\ker\pi.
\]

Si les paires planes appartiennent à un nombre fini de classes modulo applications affines injectives et étiquetage, alors les sous-espaces \(\operatorname{Rel}(\pi X)\) possibles appartiennent à une famille finie : une application affine injective préserve les relations affines, et les changements d'étiquettes sont finis.

Or il existe une infinité de noyaux \(\ker\pi\) de dimension \(m-2\). Par le principe des tiroirs, deux projections génériques distinctes \(\pi_1,\pi_2\) ont le même espace de relations \(R\). L'image \(T_X(R)\) vaut alors à la fois \(\ker\pi_1\) et \(\ker\pi_2\), contradiction.

### Deux précisions à expliciter

1. **Convention de l'homométrie.** La preuve utilise l'égalité du multiensemble des différences vectorielles. Si l'on ne connaissait que l'égalité des longueurs euclidiennes, une projection linéaire arbitraire ne préserverait pas l'homométrie.
2. **Lien avec la question A.** Pour passer de « aucune paire de rang affine \(m\geq3\) » à « aucun noyau admissible \(L_\sigma\) de rang \(r\geq5\) », il faut rappeler le fait du Lemme 2′ : après quotient des deux translations, un réseau admissible de rang \(r\) fournit une paire universelle de rang affine exactement \(r-2\). Il faut aussi rappeler que l'admissibilité permet de choisir un paramètre rationnel hors de la réunion finie des sous-espaces de collision et de trivialité. Ces points sont cohérents avec la construction décrite, mais méritent d'être écrits dans le chaînage du corollaire.

Sous ces précisions, l'implication
\[
\text{finitude des classes planes}\Longrightarrow
\text{absence de rang affine }\geq3
\Longrightarrow A
\]
est valide.

Si B affirme que \(F_1\) est l'unique classe plane, elle implique bien A. La question C demeure une piste possible vers B, non une hypothèse utilisée dans cette implication.

## III. Conclusion épistémique

- Isolement local de \(F_1\) : renforcé par un troisième certificat indépendant ; statut [D-cand] en attendant une intégration formelle des lemmes.
- Lemme 5 : argument de projection accepté sous les deux précisions ci-dessus ; statut [D-cand] tant que le lien complet avec les réseaux admissibles n'est pas rédigé.
- Exhaustivité plane B : toujours ouverte.
- Réduction à deux lignes C : toujours conjecturale.
- Le moteur général d'appariements \(k=5,6\) reste à coder et valider ; aucune conclusion n'est anticipée ici.
