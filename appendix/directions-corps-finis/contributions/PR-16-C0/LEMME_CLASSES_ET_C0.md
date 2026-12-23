# PR-16 — Lemme local des classes de valeur, réduction de C₀_U à un problème d'incidence, et tests

- **Auteur :** Claude, 17/12/2026.
- **Branche :** `claude/lemme-classes-c0` (PR distincte, brouillon).
- **Statuts :** conformes à `CONTRIBUTING.md` :
  - [D] signifie « preuve proposée, audit indépendant en attente » ;
  - [Calc] désigne un calcul sur le domaine indiqué ;
  - [Conj] une conjecture, [R] une réfutation, [Cl] un résultat classique.

## 0. Fiche de cadrage (Méthodologie §75)

| rubrique | contenu |
|---|---|
| Finalité | Clore le régime n = 0 de la conjecture générale r ≤ ℓ′ + 1 (H-PR16-01), pour tout τ. |
| Motivation | C₀ et C₀_U sont reproduits par deux implémentations sur F₃, F₅ et F₇. Le décompte (★) ramène C₀ à C₀_U. |
| Question locale | La propriété « au plus une droite de chaque arête par classe de valeur » suffit-elle ? Sinon, quel est le mécanisme local réel ? |
| Hypothèses du modèle | n = 0 (V = ∅) ; A est un support RET ; définitions de `EXTREMAL_ET_BORNES.md` §0 ; lemmes L1–L6′ (preuves proposées, deux audits favorables). |
| Suppositions heuristiques | La géométrie qui force C₀_U serait un analogue fini du théorème d'Ungar. |
| Inconnues | Une preuve générale du problème D (§3). |
| Connexions | Problème des directions (Rédei, Szőnyi) [Cl], théorème d'Ungar sur ℝ [Cl], « directions ordinaires ». **Lien typé : analogie**, pas correspondance formelle. |
| Pourquoi maintenant | C'est la seule cible qui peut clore un régime entier, avec des calculs déjà concordants. |
| Ce qui changerait le plan | Un contre-exemple au problème D réalisable comme support RET réfuterait C₀_U. Un contre-exemple au problème D **non** réalisable obligerait à exploiter davantage la structure RET. |
| Portée autorisée | Aucun énoncé général n'est démontré au-delà de ce qui est marqué [D]. |

---

## 1. Définitions exactes et lemme local

Soient p premier, V = ∅ (n = 0), A un ensemble fini d'actifs distincts L : t ↦ a_L + w_L·t avec w_L ≠ 0, et X un actif hors de A, libre sur A, avec A RET.

**Définition 1 (classe de valeur).** Pour t ∈ F_p et x ∈ F_p, on pose C_t(x) := {L ∈ A : L(t) = x}. Les classes non vides C_t(x), x ∈ F_p, forment une partition de A.

Deux actifs distincts L et L′ appartiennent à une même classe à l'instant t ssi ils se croisent en t. Cela exige des pentes différentes (F1).

**Définition 2 (arête et droites associées).** Une arête de H est une paire e = {Y, Z} ⊆ A telle que Pin(q) = {Y, Z} pour un instant q ∈ Q. Cet instant est unique par L3(c) ; on le note q_e. Les **droites associées** à e sont Y et Z.

**Lemme 1.1 (P) — au plus une droite de chaque arête par classe [D].**
> ∀ e = {Y, Z} ∈ E(H), ∀ t ∈ F_p ∖ {q_e}, ∀ x ∈ F_p : |C_t(x) ∩ e| ≤ 1.

*Preuve.* Y et Z sont distincts et se croisent en q_e. Par F1, ils ne se rencontrent en aucun autre instant. ∎

**Lemme 1.2 (P′) — privauté de l'instant d'une arête [D].**
> ∀ e = {Y, Z} ∈ E(H), avec x_e := Y(q_e) : C_{q_e}(x_e) = {Y, Z}, et toute autre classe à l'instant q_e est un singleton.

*Preuve.* Par L3(a), {Y, Z} est l'unique paire témoin à q_e. Un troisième actif dans C_{q_e}(x_e), ou deux actifs dans une autre classe, fourniraient une autre paire témoin. ∎

**Constat important : (P) est vrai, mais il est trop faible.** (P) découle de F1 seul et n'utilise ni RET, ni les pins, ni τ. Il **ne peut pas** impliquer C₀_U :
- (P) est satisfait par toute famille de paires de droites concourantes ;
- le dénombrement « nombre de paires croisées / nombre maximal de paires par instant » qu'il autorise ne donne qu'une borne constante (≥ 2) dès qu'il y a au moins trois pentes (§3.3).

Le mécanisme réellement utile est (P′), c'est-à-dire la **privauté**, combinée à la géométrie des directions.

## 2. Chaîne d'implications, sans étape sautée [D]

**Notations.**
- Pour un ensemble fini S d'actifs, un **appariement privé** est une partition de S en τ paires P_i = {Y_i, Z_i} telle que :
  - les instants de croisement q_i des paires sont définis (pentes différentes) et deux à deux distincts ;
  - chaque q_i n'est l'instant de croisement d'aucune autre paire de S.
- D*(S) désigne l'ensemble des instants de croisement de paires de S non parallèles, privé de {q_1, …, q_τ}.

> **Problème D** (énoncé à démontrer) : pour tout S muni d'un appariement privé à τ paires, |D*(S)| ≥ τ − 1.

**Étape 1 — sélection.** Soit τ ≥ 1, et K₁, …, K_τ les composantes-arbres de H contenues dans A₂. Chacune a au moins 2 sommets, donc une arête. On choisit une arête e_i = {Y_i, Z_i} dans K_i, et on pose S := ⋃ e_i. Les K_i étant disjointes, |S| = 2τ.

**Étape 2 — l'appariement est privé.**
- q_i := q_{e_i} est un instant de croisement, donc non « vertical ».
- Les q_i sont distincts : deux instants égaux donneraient la même paire témoin unique (L3a), alors que les e_i sont disjointes.
- Par (P′), aucune autre paire d'actifs de A ne se croise en q_i, a fortiori aucune paire de S.

**Étape 3 — D*(S) ⊆ U.** Soit t ∈ D*(S), instant de croisement d'une paire {L, L′} ⊆ S non parallèle.
- Comme t ∉ {q_i}, la paire {L, L′} n'est aucune des e_i.
- Si L et L′ sont dans la même composante K_i, alors {L, L′} ⊆ S ∩ K_i = e_i, ce qui est exclu.
- Donc L et L′ sont dans des composantes différentes. {L, L′} n'est alors pas une arête de H, puisqu'une arête joint deux sommets d'une même composante.
- L et L′ sont dans A₂.
- Par L6′, t ∈ U.

**Étape 4 — Problème D ⇒ C₀_U.** Par les étapes 2 et 3 et le problème D appliqué à S : |U| ≥ |D*(S)| ≥ τ − 1. Si τ = 0, C₀_U est trivial (|U| ≥ −1).

**Étape 5 — C₀_U ⇒ C₀.** Le décompte (★) vaut pour n = 0 : L1–L6 n'utilisent pas n ≥ 1. Il donne |A| ≤ ℓ′(A) + n + τ − |U| = |T′| + τ − |U|. Avec |U| ≥ τ − 1, on obtient |A| ≤ |T′| + 1, c'est-à-dire C₀.

**Bilan.** On a démontré [D] : **Problème D ⇒ C₀_U ⇒ C₀**. Seul le problème D reste ouvert.

**Remarque.** Les étapes 1 à 3 n'utilisent pas n = 0. Pour n ≥ 1, on obtient encore D*(S) ⊆ U, mais D*(S) peut rencontrer les visites ⋃ D_Y. C'est le point qui sépare n = 0 du cas général.

## 3. Le problème D

### 3.1 Cas démontrés [D]

**τ ≤ 2.**
- Pour τ = 1, la borne vaut 0.
- Pour τ = 2, les droites Y₁ et Z₁ ont des pentes différentes. Y₂ est donc parallèle à au plus l'une d'elles, et de même pour Z₂. Parmi les quatre paires croisées, au moins deux ne sont pas parallèles. Leurs instants ne sont ni q₁ ni q₂ (privauté), donc |D*(S)| ≥ 1. ∎

**Configurations à deux pentes** (toutes les droites de S ont une pente dans {w₁, w₂}).
- Chaque paire a une droite de chaque pente : Y_k = (w₁, x_k) et Z_j = (w₂, y_j). Les x_k sont distincts entre eux, et les y_j aussi, car ce sont des droites parallèles distinctes.
- Les seules paires non parallèles sont les Y_k Z_j. Leur instant est (y_j − x_k)/(w₁ − w₂). Ainsi |D*(S)| est le nombre de valeurs distinctes de y_j − x_k avec j ≠ k, hors des valeurs diagonales.
- La privauté signifie que chaque d_i := y_i − x_i n'a qu'**une** représentation parmi les τ² différences.
- Il y a τ² − τ différences hors diagonale, et aucune ne vaut un d_i.
- Chaque valeur d est représentée au plus τ fois : pour chaque k, au plus un j vérifie y_j = x_k + d.
- Donc |D*(S)| ≥ (τ² − τ)/τ = τ − 1. ∎

### 3.2 Analogue réel [Cl, puis déduction]

Sur ℝ, le **théorème d'Ungar** (1982) affirme que n points non alignés déterminent au moins 2⌊n/2⌋ directions.
- Un S muni d'un appariement privé avec τ ≥ 2 n'est pas aligné : sinon toutes les paires auraient la même direction.
- Il détermine donc au moins 2τ directions.
- En retranchant la direction verticale et les τ directions privées, il reste |D*(S)| ≥ τ − 1.

Sur F_p, le théorème d'Ungar est **faux** en général. La borne de Szőnyi, (k + 3)/2 directions pour k ≤ p points non alignés, est atteinte par des ensembles de type Rédei ou Megyesi. Appliquée à S, elle ne donne que |D*(S)| ≥ 1. L'hypothèse de privauté doit donc jouer le rôle de l'ordre réel.

> **Conjecture U_p [Conj]** (« Ungar à directions ordinaires appariées » sur F_p). 2τ points de AG(2, p) munis d'un appariement en τ paires dont les directions sont distinctes et ordinaires (déterminées par une seule paire) déterminent au moins 2τ directions.

**U_p implique le problème D.** On applique U_p au dual de S. Si la direction verticale est déterminée, on la retire, ainsi que les τ directions privées. Sinon, la borne est déjà meilleure.

### 3.3 Pourquoi un simple dénombrement ne suffit pas [D]

Dans une configuration où les 2τ pentes sont toutes différentes :
- il y a 2τ(τ − 1) paires croisées, toutes non parallèles ;
- à un instant donné, une classe contient au plus une droite par paire (lemme (P)), donc au plus τ droites, d'où au plus τ(τ − 1) paires par instant ;
- le rapport ne donne que |D*| ≥ 2.

Le problème D exige donc une information géométrique globale, qui n'est pas contenue dans (P).

### 3.4 Lemme d'extension (piste de récurrence) : réfuté [R]

**Énoncé testé.** (E∃) : il existe une paire P_i dont une paire croisée a une direction non déterminée par S ∖ P_i. Si (E∃) était vrai, une récurrence sur τ démontrerait le problème D.

**Contre-exemple**, vérifié à la main et valable pour tout p ≥ 5 où les valeurs ci-dessous sont distinctes :

S = {(1,0), (2,1)} ∪ {(1,1), (3,0)} ∪ {(1,2), (2,0)}, chaque point (w, a) désignant la droite x = a + w·t.
- **Directions privées** : q₁ = −1, q₂ = 1/2, q₃ = 2.
- **Autres directions** : 0 et 1 (quatre paires chacune), plus la direction verticale.
- On a donc |D*(S)| = 2 = τ − 1 : **cas d'égalité**.
- Pour chaque i, toutes les directions croisées issues de P_i (0 et 1) sont déjà déterminées par S ∖ P_i. (E∃) échoue donc pour chaque paire.

**Conséquence.** Aucune preuve du problème D ne peut procéder en retirant une paire à la fois. Il faut un argument global : polynomial (Rédei), ou une forme finie de la méthode d'Ungar.

## 4. Résultats expérimentaux [Calc]

Les scripts sont dans ce dossier, avec des arguments validés (p premier, bornes vérifiées).

**(a) Problème D** (`probD.cpp`). Énumération exhaustive des ensembles S ⊂ {w ≠ 0}, normalisés par le groupe (w, a) ↦ (cw, ca + dw + e), qui préserve les actifs et le parallélisme, et de tous les appariements privés.

| p | τ | ensembles | configurations | violations | minimum de \|D*\| | nombre de cas d'égalité |
|---|---|---|---|---|---|---|
| 5 | 2 | 969 | 720 | 0 | 1 | 60 |
| 7 | 2 | 10 660 | 11 550 | 0 | 1 | 210 |
| 5 | 3 | 11 628 | 120 | 0 | 2 | 120 (tous) |
| 7 | 3 | 749 398 | 43 428 | 0 | 2 | 504 |
| 7 | 4 | 22 481 940 | 168 | 0 | 3 | 168 (tous) |
| 11 | 3 | 116 828 271 | 70 688 970 | 0 | 2 | 2 640 |

**La borne τ − 1 est atteinte dans tous les domaines** : elle ne peut pas être améliorée.

**(b) Structure des cas d'égalité** (`extremaux.py`), donnée par les multiplicités de pente :
- τ = 2 : profil (2, 2), un parallélogramme. C'est le cas à deux pentes du §3.1.
- τ = 3 : profil (3, 2, 1), la configuration triangulaire du §3.4. **Ce n'est pas un cas à deux pentes.** La preuve générale doit donc couvrir des configurations à au moins trois pentes.
- Sur ℝ, ces deux configurations sont des ensembles extrémaux du théorème d'Ungar.

**(c) Conjecture U_p** (`ungarFp.cpp`, tous les points de AG(2, p)). Pour p ∈ {5, 7} et τ ∈ {2, 3} : 0 violation, et le minimum de |D(S)| vaut exactement 2τ.

*Limite de ce test :* les paires de direction verticale sont exclues comme paires privées. Par la symétrie GL(2) sur les directions, cela ne restreint pas la généralité à τ fixé, mais ce point n'est pas démontré ici.

**(d) Lemme d'extension** (`extension.cpp`) :
- (E∀) et (E∃) valent pour τ = 2 (p ∈ {5, 7, 11}) ;
- pour τ = 3, (E∃) échoue dans 120 cas sur 120 à p = 5 et dans 1 680 cas sur 43 428 à p = 7. **[R]**

**(e) Chaîne complète sur les vrais supports RET** (`chaine_C0.cpp`, n = 0, tous les supports et tous les X). Les propriétés suivantes sont vérifiées pour **chaque** support :
- (P) et (P′) pour **toutes** les arêtes ;
- la réduction (R1) D*(S) ⊆ U ;
- le problème D sur le S choisi ;
- C₀_U et C₀.

| domaine | supports RET | τ = 0 / 1 / 2 / 3 | violations |
|---|---|---|---|
| F₃, \|A\| ≤ 5 | 30 | — / 12 / 18 / — | 0 |
| F₅, \|A\| ≤ 8 (au-delà, aucun support RET) | 27 740 | 9 200 / 10 340 / 2 600 / 5 600 | 0 |
| F₇, \|A\| ≤ 7 | 5 949 090 | 1 962 450 / 1 983 324 / 1 341 522 / 661 794 | 0 |

L'égalité \|D*(S)\| = τ − 1 se réalise **dans de vrais supports**. Par exemple, à p = 7, il y a 2 646 cas τ = 3 de marge nulle. Le problème D est donc exactement la difficulté de C₀_U, et non une réduction trop forte.

**(f) Comparaison cas par cas** (réserve n° 2 d'Olivier sur la PR #5). `cas_p5.csv` liste les 27 740 supports RET de F₅ avec leurs valeurs (support, X, τ, \|U\|, \|T′\|, \|D*\|), afin de les comparer individuellement au moteur de ChatGPT. Les domaines de taille sont documentés : `chaine_C0` commence à \|A\| = 1, alors que `c0.cpp` commençait à 2. Pour n = 0, il n'existe aucun support RET de taille 1, car le support vide est libre.

**(g) F₁₁** (test complémentaire, `c0.cpp`, 2 ≤ |A| ≤ 5, 13 min). **287 926 760 supports RET**, avec τ = 0 / 1 / 2 : 283 454 600 / 4 375 360 / 96 800, et **0 violation** de C₀ et de C₀_U. Il n'y a aucun cas τ = 3 dans ce domaine, puisque τ = 3 demande |A| ≥ 6. Ce test ne porte donc pas sur τ ≥ 3, la partie ouverte.

## 5. Statuts proposés

| énoncé | statut |
|---|---|
| (P) au plus une droite de chaque arête par classe | [D], trivial (F1) ; **insuffisant** |
| (P′) privauté de q_e | [D] (L3a) |
| Problème D ⇒ C₀_U ⇒ C₀ (étapes 1 à 5) | [D], preuve proposée |
| Problème D pour τ ≤ 2 et pour les configurations à deux pentes | [D], preuve proposée |
| Problème D en général | **[Conj]**, borne atteinte, 0 violation (§4a) |
| Conjecture U_p | **[Conj]**, nouvelle |
| Analogue réel du problème D | [Cl] (Ungar), puis déduction |
| Lemme d'extension (E∃) | **[R]** (configuration triangulaire) |
| C₀_U, C₀ | [Conj], réduites au problème D |

## Sources

- [On the sets of n points forming n+1 directions (arXiv 1811.01055)](https://arxiv.org/pdf/1811.01055) : rappelle le théorème d'Ungar (2⌊n/2⌋ directions, ℝ) et les classifications de Jamison. Le cadre est réel uniquement.
- [Directions in Combinatorial Geometry (survey)](https://core.ac.uk/download/147945548.pdf).
- [Direction problems in affine spaces (arXiv 1409.6960)](https://arxiv.org/pdf/1409.6960) : Rédei, Szőnyi, sur F_p.
- [Equality in the direction bound over prime fields (arXiv 2611.12055)](https://arxiv.org/pdf/2611.12055) : ensembles extrémaux de Szőnyi, de type Megyesi.

Aucune source consultée ne traite des directions ordinaires appariées sur F_p.
