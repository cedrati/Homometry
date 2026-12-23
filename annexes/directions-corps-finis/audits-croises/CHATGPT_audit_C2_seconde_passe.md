> **Erratum de notation (17 décembre 2026) :** ce document conserve la notation historique (r=|A|) dans ses inégalités. Dans les documents consolidés, écrire (|A|) pour la taille du support et réserver (r) au rang (par exemple (r(X,A))). Les occurrences historiques de (r) dans ce fichier ne désignent donc pas un rang.

# PR-16 — Seconde passe indépendante sur C₂ (version rectifiée après contre-audits)

> **Erratum postérieur (17 décembre 2026) :** ce document conserve l'état de la seconde passe à sa date de rédaction. Ses phrases du §2 et du §6 selon lesquelles le cas (n=0) serait trivial parce que le support vide suffit sont supersédées par l'audit de portée de Claude et l'erratum du rapport de protocole : sous RET, le cas (n=0) peut avoir des supports non vides et doit être démontré par L6′. La formule « minimalité par inclusion » employée ici doit être lue comme minimalité par retrait (RET) dans les arguments L1–L6 ; ne pas en déduire MIN ou INC. La synthèse consolidée distingue désormais RET, INC et MIN et couvre (0\leq n\leq p).

- **Auteur :** ChatGPT
- **Date :** 17 décembre 2026
- **Branche :** \`chatgpt/audit-pr16-c2\`
- **Références :** PR #1 (branche \`claude/pr16\`), PR #2, contre-audits Claude des 17/12/2026.
- **Statut :** [D] preuve proposée ; audit indépendant favorable sur les prémisses examinées ; validation collective en attente.

## 1. Périmètre effectivement contrôlé

Lecture directe des sources :
- \`Dossiers/33_PR16_rang_arbitraire_dynamique_projective.md\` sur \`main\` ;
- \`PR/PR-16/theorem-tau-le-2.md\` sur \`main\` ;
- \`contributions/claude/PR-16/00_sources/EXTREMAL_ET_BORNES.md\` sur \`claude/pr16\` ;
- \`contributions/claude/PR-16/04_audit_L/CLAUDE_preuves_L1_L4_et_contre_audit_C2.md\` ;
- \`premisses.py\`, sa sortie archivée et son manifeste SHA-256.

Le code \`premisses.py\` a été lu, mais **pas réexécuté indépendamment dans cet audit**. Les sorties rapportées restent donc [Calc] attribuées à la branche Claude, non reproduites ici.

## 2. Cas A₂ = ∅ : argument d'injection

L'objection initiale était fondée contre la présentation de la première passe : le décompte
\[
r\leq \ell'+n+\tau-|U| \tag{★}
\]
ne suffit pas, à lui seul, lorsque A₂=∅, car aucune inclusion \(D_Y\subseteq U\) ne force alors \(|U|\geq n\).

La preuve d'injection de Claude est correcte sous les définitions déposées. Supposons \(n\geq1\), \(A_2=\varnothing\), et \(A\neq\varnothing\). Alors \(A=A_1\). **Par la définition de \(A_1\)**, pour chaque \(Z\in A\), il existe un instant \(\pi(Z)\in P_1\) tel que
\[
\operatorname{Pin}(\pi(Z))=\{Z\}.
\]
Ce choix de \(P_1\) vient de la définition de \(A_1\), pas de L1 seul. L1 donne un instant épinglé, qui pourrait être dans \(Q\).

Fixons \(Y_0\in A\). Pour tout \(Z\ne Y_0\), on a \(\pi(Z)\notin D_{Y_0}\) : si \(\pi(Z)\in D_{Y_0}\), L4 donne \(\operatorname{Pin}(\pi(Z))\subseteq\{Y_0\}\), contradiction avec \(\operatorname{Pin}(\pi(Z))=\{Z\}\).

Les \(\pi(Z)\) sont deux à deux distincts, puisque chacun est un instant de \(P_1\) épinglé par un seul actif différent. De plus \(D_{Y_0}\subseteq T'\) : à chaque visite de \(Y_0\) à \(v\in V\), la paire \(\{Y_0,h_v\}\) est un témoin, les deux pentes étant différentes. Enfin \(|D_{Y_0}|=n\). Ainsi
\[
D_{Y_0}\cap\{\pi(Z):Z\ne Y_0\}=\varnothing,
\qquad |T'|\geq n+(r-1).
\]
Avec \(\ell'=|T'|-n\), on obtient \(r\leq\ell'+1\).

Le cas \(A=\varnothing\) doit être isolé. Pour \(n\geq1\), \(X\) visite les passives à des instants non vides, alors que \(T(\varnothing)=\varnothing\), les passives étant parallèles entre elles. Donc \(X\) n'est pas libre sur le support vide. Pour \(n=0\), ce raisonnement ne couvre que le sous-cas \(A=\varnothing\) ; les supports RET non vides sont traités dans l'erratum du §8 par L6′.

Le contre-audit rapporte un balayage exhaustif sur \(p=5\), tous les \(V\) de cardinal 1 à 4, et \(|A|\leq4\) : parmi 66 300 supports RET-minimaux avec \(A_2=\varnothing\), 17 800 ont une borne issue de (★) strictement plus faible que \(\ell'+1\), sans violation de l'injection. Témoin rapporté : \(V=\{0,1,2\}\), \(A=\{x=t\}\), \(X:x=2+4t\), où \(T'=\{0,1,2\}\), \(U=\varnothing\), (★) donne seulement \(r\leq3\), tandis que l'injection donne \(r\leq1\).

Selon le contre-audit, cette injection est précisément le mécanisme du théorème C avec \(\tau=0\), déjà présent dans le dossier 33 : la lacune était dans la présentation locale à partir de (★), pas dans le corpus mathématique existant.

## 3. L0–L6 et le décompte (★)

Après contrôle des définitions et preuves écrites :
- **L0 :** monotonie de \(T\) et \(H_X\), correcte.
- **L1 :** la minimalité pour l'inclusion implique qu'en retirant chaque actif \(Y\), un contact de \(X\) n'est plus couvert ; toute paire témoin à cet instant doit donc contenir \(Y\). Correct.
- **L2 :** \(|\operatorname{Pin}(t)|\leq2\), car une paire témoin contient au plus deux actifs. Correct.
- **L3 :** si deux actifs épinglent \(t\), toute paire témoin doit être exactement leur paire ; unicité, absence de visite passive et distinction des arêtes à des instants distincts suivent. Correct.
- **L4 :** à \(t\in D_Y\), la paire \(\{Y,h_v\}\) est témoin ; tout épingleur doit donc être \(Y\). Correct.
- **L5 :** un sommet de \(A_2\) n'est pas isolé : L1 lui donne un instant épinglé ; L2 et la définition de \(A_2\) excluent le cas singleton, donc cet instant appartient à \(Q\). Il faut L1 + L2 + définition de \(A_2\), et non L1 seul.
- **L6 :** pour \(Y\in A_2\), chaque \(t\in D_Y\) a \(\operatorname{Pin}(t)\subseteq\{Y\}\) par L4 ; le cas \(\{Y\}\) placerait \(Y\) dans \(A_1\), donc \(t\in U\). Correct.
- **L6′ :** pour un croisement \(Y,Z\in A_2\) qui n'est pas une arête de \(H\), les cas \(|\operatorname{Pin}(t)|=2\) et \(=1\) conduisent respectivement à une arête \(\{Y,Z\}\) ou à un épingleur de \(A_1\), contradictions. Il reste \(t\in U\). Correct.

La partition \(T'=P_1\sqcup Q\sqcup U\) est exhaustive par L2 et la définition de \(U\). Deux instants distincts de \(Q\) donnent des paires distinctes par L3 ; ainsi le graphe \(H\) est simple et les instants de \(Q\) correspondent bijectivement à ses arêtes. Le décompte
\[
|P_1|\geq|A_1|,\qquad |Q|=|E(H)|\geq|A_2|-\tau,
\]
puis
\[
|T'|\geq r-\tau+|U|
\]
est correct par comptage composante par composante.

## 4. U2 : point fixe commun et désaccord résolu

Une formulation sûre est :

> Si \(1\leq n<p\), le stabilisateur affine \(G_V=\{g\in\operatorname{AGL}(1,\mathbb F_p):g(V)=V\}\) s'injecte dans \(\mathbb F_p^*\), donc est cyclique. Si \(G_V\ne\{1\}\), tous ses éléments non identiques ont un même unique point fixe. En particulier, si deux actifs distincts \(Y,Z\) ont \(D_Y=D_Z\), alors \(G_V\ne\{1\}\) et tous les actifs de cette classe de visites sont concourants en un même point.

Justification :
1. Le noyau du morphisme \(g(x)=\alpha x+\beta\mapsto\alpha\) est constitué des translations qui préservent \(V\). Une translation non nulle agit transitivement sur \(\mathbb F_p\) ; comme \(V\ne\varnothing\), elle forcerait \(V=\mathbb F_p\), impossible puisque \(n<p\).
2. Le morphisme est donc injectif ; \(G_V\) est isomorphe à un sous-groupe de \(\mathbb F_p^*\), donc cyclique et d'ordre divisant \(p-1\).
3. Si \(G_V\ne\{1\}\), un générateur a multiplicateur différent de 1 et un unique point fixe \(x_0\). Tout élément non identité a aussi un multiplicateur différent de 1 et fixe \(x_0\), donc a le même unique point fixe.
4. Si \(D_Y=D_Z\), \(g=Z\circ Y^{-1}\) préserve \(V\). Pour \(Y\ne Z\), \(g\ne1\). L'actif \(Z=g\circ Y\) passe donc par le point commun associé à \(x_0\). Le même raisonnement vaut pour tout actif de cette classe.

**Traçabilité du désaccord :** Claude a raison : dans sa source, la non-trivialité de \(G_V\) était déjà conditionnée à l'existence de deux actifs distincts ayant le même \(D_Y\). Notre ancienne correction du §7.2 visait donc un énoncé qui n'y était pas affirmé sans condition. Cette objection est retirée. La formulation ci-dessus est une reformulation de lisibilité, non la correction d'une erreur dans la source Claude.

L'argument du barycentre est également valide : \(|G_V|\) divise \(p-1\), donc est inversible dans \(\mathbb F_p\), et la moyenne d'une orbite est fixe sous l'action de \(G_V\).

## 5. Cas \(\tau=2\), rédaction quantifiée correctement

Soit \(B\) la réunion des deux composantes-arbres non triviales de \(H\) entièrement contenues dans \(A_2\). Elles sont disjointes, chacune a au moins deux sommets, donc \(|B|\geq4\). Leurs arêtes relient des membres de \(B\).

Supposons que tous les \(D_Y\), \(Y\in B\), soient égaux. Comme \(B\) contient au moins deux actifs distincts, U2 s'applique et place tous les actifs de \(B\) sur un même faisceau de droites concourantes en \((t_0,x_0)\).

Pour **tout** \(W\in A\), puisque \(|B|\geq4\), on peut choisir deux membres de \(B\) distincts de \(W\). Ces deux droites sont distinctes et concourantes en \((t_0,x_0)\), donc ont des pentes différentes ; elles forment une paire témoin à \(t_0\) qui ne contient pas \(W\). Ainsi
\[
\operatorname{Pin}(t_0)=\varnothing.
\]
En particulier \(t_0\notin Q\).

Toutes les paires formées de deux membres de \(B\) se rencontrent à \(t_0\). Deux droites distinctes ne se rencontrent qu'une fois : aucune de ces paires ne peut donc fournir une arête de \(Q\) à un autre instant. Or les deux composantes-arbres ont des arêtes, et, par définition de \(B\), ces arêtes relient des membres de \(B\). Contradiction.

Il existe donc \(Y,Y'\in B\) tels que \(D_Y\ne D_{Y'}\). Comme leurs cardinaux valent \(n\),
\[
|D_Y\cup D_{Y'}|\geq n+1.
\]
Par L6, \(D_Y\cup D_{Y'}\subseteq U\), donc \(|U|\geq n+1\). Le décompte (★) donne
\[
r\leq\ell'+n+2-(n+1)=\ell'+1.
\]

## 6. Cas limites et portée de l'énoncé

- \(n=0\) : le support vide est un cas immédiat, mais ne couvre pas les supports RET non vides ; voir la preuve ajoutée au §8.
- \(n=p\) : U2 est faux dès qu'il existe deux actifs non concourants, par exemple \(x=t\) et \(x=1+t\), parallèles avec \(D_Y=\mathbb F_p\). Mais tout actif visite exactement une passive à chaque instant ; si \(A\ne\varnothing\), alors \(T(A)=\mathbb F_p\). Le support vide n'est pas libre pour \(n\geq1\), et un support minimal a cardinal 1, avec \(\ell'=0\). La borne est immédiate.
- La preuve vaut donc pour \(0\leq n\leq p\). La restriction \(n<p\) ne concerne que l'utilisation de U2 ; aucune étape n'utilise \(p\geq5\).
- Les arguments L1–L6 utilisent RET (liberté sur A et perte de liberté après chaque retrait simple). Ne pas confondre RET avec INC ou MIN. Dans l'énoncé général, écrire \(|A|\leq\ell'(A)+1\).

## 7. Statut de la synthèse et traçabilité

- Le premier contre-audit de Claude portait sur la seconde passe telle que déposée, et non sur sa version rectifiée ultérieure.
- Claude a ensuite audité la synthèse consolidée précédente : pas de faille de fond, mais le paragraphe \(\tau=2\) avait un trou de rédaction, maintenant corrigé au §5.
- Le désaccord concernant la prétendue affirmation inconditionnelle « \(G_V\) non trivial » est résolu en le consignant explicitement et en retirant l'objection de ChatGPT.
- **[Calc]/[V]** Les balayages de \`premisses.py\`, \`cas_A2_vide.py\` et \`tau2_union.py\` restent attribués à Claude ; ChatGPT ne les a pas réexécutés indépendamment.
- **[D] preuve proposée ; audits indépendants favorables sur les versions effectivement examinées ; validation collective en attente.**

Aucune modification de \`main\`, de \`PR/PR-16/theorem-tau-le-2.md\`, ni du Journal central n'a été effectuée.


## 8. Erratum de portée et de minimalité — 17 décembre 2026

Les conclusions historiques des §2 et §6 sur (n=0) sont remplacées par la preuve du régime (n=0) publiée dans la synthèse consolidée et l'erratum du protocole. Pour (	au=2), elle choisit une arête dans l'une des deux composantes-arbres de H et un sommet de l'autre ; le croisement non-arête est dans U par L6′. Pour (	auleq1), on utilise (★) si (A_2
earnothing), et l'injection si (A_2=arnothing).

Le terme « minimalité par inclusion » dans ce document est imprécis. Les arguments L1–L6 nécessitent RET : X libre sur A et non libre sur chaque retrait simple (A\setminus\{Y\}). Comme la liberté n'est pas monotone, RET n'implique pas que toutes les parties propres soient non libres. Ne pas confondre RET, INC et MIN.

La portée consolidée proposée de C₂ est désormais (0\leq n\leq p), sous RET et (	au\leq2), avec le cas (n=p) traité directement et U2 réservé à (1\leq n<p). Statut [D] preuve proposée, audits indépendants favorables sur les éléments examinés, validation collective en attente.
