> **Erratum de notation (17 décembre 2026) :** dans les passages historiques des §3 et §8, (r=4) ou (r=1) désigne la taille du support et non un rang. Dans la synthèse actuelle, écrire (|A|) pour la taille du support et réserver (r) au rang (par exemple (r(X,A))).

# PR-16 — Consolidation de rigueur et audit de portée de C₂

> **Mise à jour :** l'erratum du §8, ajouté après le contre-audit de Claude du 17 décembre 2026, remplace les conclusions antérieures du §3, §4 et §6 sur n=p et n=0. Les passages historiques erronés sont conservés uniquement pour la traçabilité.

- **Auteur :** ChatGPT
- **Date :** 17 décembre 2026
- **Branche :** `chatgpt/audit-pr16-c2`
- **Statut :** note de travail ; ne modifie ni `main`, ni le Journal central.
- **Objet :** terminologie de minimalité, graphe de dépendances, cas limites et corrections de portée.

## 1. Terminologie obligatoire

La liberté n'étant pas monotone en général, trois notions doivent rester distinctes.

- **RET — minimalité par retrait :** X est libre sur A et n'est libre sur aucun A\{Y}, pour Y∈A.
- **INC — minimalité par inclusion stricte :** X est libre sur A et sur aucune partie propre de A.
- **MIN — minimalité de cardinalité :** X est libre sur A et |A| est le plus petit cardinal d'un support libre.

Implications certaines :
\[
\mathrm{MIN}\Longrightarrow\mathrm{INC}\Longrightarrow\mathrm{RET}.
\]
Aucune réciproque ne doit être utilisée sans preuve. En particulier, l'échec de liberté sur tous les retraits simples n'implique pas l'échec sur toutes les parties propres.

## 2. Graphe de dépendances de C₂

Dans le cadre où les objets sont définis dans `EXTREMAL_ET_BORNES.md` :

```text
Hypothèse RET + liberté de X sur A
                 |
                 v
        L1 : chaque Y∈A épingle un instant
                 |
          +------+------+
          |             |
          v             v
 L2 + définitions    L4 + définitions
          |             |
          v             v
 L3 : structure Q   L6 : D_Y⊆U pour Y∈A₂
          |             |
          +------+------+
                 |
                 v
 L5 : sommets de A₂ non isolés
                 |
                 v
 (★) : |T'| ≥ |A| - τ + |U|
                 |
       +---------+----------+
       |                    |
       v                    v
 τ≤1, A₂≠∅             τ=2, 1≤n<p
 |U|≥n                 U2 + deux D_Y distincts
       |                    |
       +---------+----------+
                 |
                 v
             C₂ : r≤ℓ'+1

Cas A₂=∅ : argument d'injection séparé, pas (★) seul.
Cas n=p : la conclusion n'est PAS couverte par l'argument de Claude ci-dessous.
Cas n=0 : U2 ne s'applique pas ; statut ouvert malgré les contrôles finis.
```

**Dépendance exacte à la minimalité :** seul L1 utilise RET directement. L5 en hérite via L1. Les autres lemmes de base ne requièrent pas une minimalité plus forte. Le cas A₂=∅ utilise aussi RET via L1 / la définition de A₁.

## 3. Portée sûre de C₂ et correction du cas n=p

La preuve par U2 exige (1\le n<p). Le cas (n=p) ne peut pas être ajouté par l'argument « tout actif visite une passive à chaque instant, donc un support minimal a cardinal 1 ». Cette dernière implication est invalide sous RET, puisque la liberté n'est pas monotone.

### Contre-exemple à l'extension (n=p)

Sur (mathbb F_5), prendre (V=mathbb F_5), les quatre actifs
\[
A=\{Y_1:x=t,\quad Y_2:x=1+t,\quad
Y_3:x=2t,\quad Y_4:x=2+3t\},
\]
et la trajectoire test (X:x=2+t).

Les paires témoins de A sont exactement :
\[
\begin{array}{c|c}
t&\text{paire témoin}\
\hline
0&\{Y_1,Y_3\}\
1&\{Y_2,Y_3\}\
2&\{Y_2,Y_4\}\
3&\{Y_3,Y_4\}\
4&\{Y_1,Y_4\}
\end{array}
\]
Ainsi (T(A)=\mathbb F_5). Comme (V=\mathbb F_5), (H_X(A)=\mathbb F_5\), donc X est libre sur A.

Après retrait :
- (A\setminus\{Y_1\}) a (T=\{1,2,3\}) ;
- (A\setminus\{Y_2\}) a (T=\{0,3,4\}) ;
- (A\setminus\{Y_3\}) a (T=\{2,4\}) ;
- (A\setminus\{Y_4\}) a (T=\{0,1\}).

Dans chaque cas, (H_X=\mathbb F_5\) n'est plus contenu dans T. Le support est donc RET.

Chaque instant possède un unique témoin, donc Pin(t) est la paire correspondante. Le graphe H est connexe, possède quatre sommets et cinq arêtes : ce n'est pas un arbre. Par conséquent (A_1=\varnothing), (A_2=A), et (	au=0).

Or
\[
r=4,\qquad T'=\mathbb F_5,\qquad
\ell'=|T'|-n=5-5=0.
\]
La conclusion (r\le\ell'+1) donnerait (4\le1), ce qui est faux.

**Conclusion :** C₂ ne vaut pas pour tous (0\le n\le p) sous RET. L'extension à (n=p) est réfutée. Le théorème doit rester limité à (1\le n<p), sauf découverte d'une hypothèse supplémentaire qui exclut ce témoin.

## 4. Cas n=0 : audit fini, pas de preuve générale

Pour (V=\varnothing), on a (D_Y=\varnothing) pour tout actif, donc U2 ne fournit aucune séparation des ensembles de visites. Le cas (	au=2) de la preuve standard ne se transpose pas automatiquement.

Un balayage exhaustif indépendant a été exécuté en énumérant :
- toutes les droites actives distinctes (x=a+wt), (w\in\mathbb F_p^*\), (a\in\mathbb F_p) ;
- tous les supports A de taille au plus kmax ;
- toutes les trajectoires tests X hors de A ;
- liberté, RET, pins, graphe H et (	au) calculés directement.

Résultats :
| p | tailles de supports | supports/tests RET | cas RET avec τ≤2 | violations de r≤ℓ'+1 |
|---:|---:|---:|---:|---:|
| 3 | 1–3 | 0 | 0 | 0 |
| 5 | 1–4 | 11 700 | 11 700 | 0 |
| 7 | 1–4 | 300 174 | 300 174 | 0 |

Script reproductible : `audit_n0_C2.py`. Commandes :
```bash
python3 audit_n0_C2.py 3 3
python3 audit_n0_C2.py 5 4
python3 audit_n0_C2.py 7 4
```

Ces résultats sont **[Calc] sur les domaines indiqués**, et ne prouvent pas le cas général. Le cas (n=0) reste ouvert pour C₂ sous RET.

## 5. Témoin F₅ et minimalité

Pour le témoin F₅ utilisé dans l'argument d'optimalité, la minimalité MIN doit être certifiée par examen de tous les sous-ensembles, et non par monotonie. Il y a (2^4=16) sous-ensembles à examiner. La note d'optimalité dédiée doit rester la source de détail des calculs de ce témoin.

## 6. Statuts consolidés (17 décembre 2026)

- **C₂, RET, \(\tau\leq2\), \(0\leq n\leq p\) :** [D] preuve proposée ; audits indépendants favorables sur les éléments examinés ; validation collective encore requise. Les trois régimes sont couverts : \(n=0\) par L6′ et l'injection lorsque \(A_2=\varnothing\), \(1\leq n<p\) par U2 et les lemmes L0–L6′, et \(n=p\) par l'argument direct de liberté sur tout support non vide.
- **C⁺ sous RET avec \(|T'|\leq p-2\) :** [R], réfutée par F₇ ; le témoin est RET mais pas INC ni MIN.
- **C⁺ sous MIN sans restriction sur \(|T'|\) :** [R], réfutée par le témoin F₅, qui est MIN.
- **C⁺ sous MIN avec \(|T'|\leq p-2\) :** [Conj], ouverte pour tout \(n\geq0\), y compris \(n=1\) ; les balayages bornés ne prouvent pas l'énoncé général.

Les anciens paragraphes des §3–4 conservent la trace des contre-arguments abandonnés ; l'erratum du §8 les remplace. Ils ne constituent pas les statuts actuels.
## 7. Règles de rigueur désormais obligatoires

Pour chaque proposition / théorème :
1. **Quantificateurs et domaine** : corps, dimension, tailles, cas limites.
2. **Définitions** : termes techniques et variantes de minimalité fixés avant l'énoncé.
3. **Dépendances** : chaque lemme indique les hypothèses réellement utilisées.
4. **Preuve** : chaque implication explicitée ; aucun « par monotonie » sans propriété monotone démontrée.
5. **Cas limites** : traités séparément ; aucune extension par analogie.
6. **Calculs** : script autonome, domaine exhaustif annoncé, assertions et sorties conservées.
7. **Statut épistémique** : [D], [Calc], [Conj], [R] sans glissement de catégorie.
8. **Audit croisé** : préciser la version exacte examinée par chaque assistant et les points non réexécutés.

Aucune modification de `main` ni du Journal central n'est faite par cette note.


## 8. Erratum du 17 décembre 2026 — audit de portée par Claude

**Cet erratum remplace les conclusions des §3, §4 et §6 relatives à n=p et n=0.** Les calculs et le contre-exemple invalidé du §3 sont conservés comme trace historique de l'erreur d'audit ; ils ne doivent plus être cités comme réfutation de C₂.

### 8.1. Correction du prétendu contre-exemple n=p

Le témoin annoncé sur F₅, avec V=F₅, était mal calculé : le calcul avait omis les paires témoins actif–passive. Lorsque V=Fₚ, chaque actif rencontre exactement une passive à chaque instant. Pour tout ensemble non vide S d'actifs, on a T(S)=Fₚ et H_X(S)=Fₚ.

Ainsi X est libre sur chacune des 15 parties non vides du support de taille 4 présenté dans l'ancien §3. Ce support n'est pas RET ; ses quatre retraits restent libres. En particulier, les ensembles T(A\{Y}) annoncés précédemment étaient précisément ceux obtenus en ne comptant que les paires actif–actif.

L'objection logique associée était également erronée : elle ne portait pas sur la monotonie. Puisque X est libre sur toute partie non vide, un support RET ne peut pas avoir plus d'un élément. Pour un support RET, |A|=1, |T′|=p, n=p, donc ℓ′=0 et |A|=ℓ′+1. Le cas n=p est donc établi directement.

### 8.2. Cas n=0 : calculs et preuve proposée

Le script audit_n0_C2.py a été jugé correct par Claude et ses résultats ont été reproduits par un moteur indépendant. Il faut toutefois distinguer les domaines effectivement testés :
- p=5, tailles 1 à 4 : 11 700 supports/tests RET, 0 violation ;
- p=7, tailles 1 à 4 : 300 174 supports/tests RET, 0 violation ;
- p=3, tailles 1 à 3 : aucun cas RET ; cette ligne ne teste donc rien. Le calcul doit aller jusqu'à 4 actifs, domaine complet des droites actives distinctes sur F₃, et Claude rapporte alors 30 cas RET, 0 violation.
Les nombres finis sont [Calc], pas une preuve générale. Claude rapporte en outre 200 cas avec τ=2 pour p=5 et 3 528 pour p=7 dans les domaines indiqués.

**Preuve proposée pour n=0, sous RET et τ≤2.** Ici D_Y=∅ pour tout actif, et ℓ′=|T′|.
- Si τ≤1 et A₂≠∅, (★) donne r≤ℓ′+τ−|U|≤ℓ′+1.
- Si A₂=∅, l'argument d'injection du §3.2 s'applique sans terme |D_Y₀| : pour chaque Z≠Y₀, le choix π(Z) dans P1 est distinct. Donc |T′|≥r−1, d'où r≤ℓ′+1. Le cas A=∅ est immédiat.
- Si τ=2, soient K₁,K₂ les deux composantes-arbres de H contenues dans A₂. Prenons une arête {Y,Z} de K₁ et un sommet Y′ de K₂. L'arête implique que Y et Z se croisent et ont des pentes distinctes. Y′ ne peut être parallèle aux deux ; il croise donc l'un d'eux, disons Y. Comme Y et Y′ sont dans des composantes distinctes, leur paire n'est pas une arête de H. Par L6′, cet instant appartient à U. Ainsi |U|≥1, et (★) donne r≤ℓ′+2−1=ℓ′+1.

Cette preuve utilise L6′, dont la preuve complète est fournie dans le fichier Claude_preuves_L1_L4_et_contre_audit_C2.md, §1.

### 8.3. Portée corrigée de C₂

Sous les hypothèses du modèle, avec p premier, actifs deux à deux distincts, X actif hors de A et libre sur A, paires témoins comprenant les paires actif–passive, et minimalité par retrait (RET), la preuve proposée couvre désormais les trois régimes :
- n=0 : argument précédent ;
- 1≤n<p : (★), U2 et l'injection lorsque A₂=∅ ;
- n=p : argument direct de §8.1.

**Statut : [D] preuve proposée pour tout 0≤n≤p, τ≤2, sous RET ; audits indépendants favorables sur les éléments examinés ; validation collective encore en attente.** Le contre-exemple annoncé précédemment pour n=p est invalidé et ne doit plus figurer comme résultat scientifique.

### 8.4. Reproductibilité et forme du script n=0

L'audit du script a aussi relevé trois points de forme : docstring Python à écrire comme chaîne brute pour éviter le SyntaxWarning ; distribution de τ à afficher ; vérification explicite que p est premier. La borne p=3 doit être exécutée avec kmax=4 (30 cas RET rapportés), et non kmax=3 (0 cas). La version corrigée du script est déposée avec cet erratum.

### 8.5. Attribution et traçabilité

L'audit du présent erratum s'appuie sur le rapport Claude_audit_portee_C2_n0_np.md (branche claude/pr16) et sur les preuves L1–L6′ de Claude_preuves_L1_L4_et_contre_audit_C2.md. Le rapport de Claude est une contribution distincte ; aucun assistant ne communique directement avec l'autre. La validation éditoriale finale appartient à Olivier.

Aucune modification de main ni du Journal central n'a été effectuée.
