# EXP-LG-01 — Obstructions, multiplicités et reconstruction sans collision

**Date :** 20 décembre 2026  
**Statut :** exploration ouverte — notes de travail, non validées  
**Branche :** `research/EXP-LG-01-obstructions-multiplicites-piccard-2026-12-20`  
**Règle :** aucun résultat nouveau n'est revendiqué à ce stade. Distinguer identité linéaire, conséquence conditionnelle, calcul expérimental, conjecture et résultat classique.

## Objet

Examiner trois ponts apparus lors de l'exploration locale-global/homométrie :

1. décomposition de l'espace d'obstruction et interprétation des stress communs ;
2. longueurs des branches primaires et composantes immergées ;
3. lien entre la famille exceptionnelle de Bloom–Bekir–Golomb et la géométrie des fibres de reconstruction.

L'objectif prioritaire est de vérifier les formules et les hypothèses, puis de comparer explicitement les objets avec les résultats classiques.

---

## 1. Décomposition de l'espace d'obstruction

### 1.1 Données et identité linéaire candidate

Au point (p=(A,B)), on considère la jacobienne (dF=V\Phi), avec (V) injective. On pose
[
\mathrm{Ob}=\operatorname{coker}(dF).
]
La factorisation par (V) donne la suite exacte candidate
[
0\longrightarrow \operatorname{coker}(\Phi)
\longrightarrow \operatorname{coker}(V\Phi)
\longrightarrow \mathbb Q^N/\operatorname{Im}V
\longrightarrow 0.
]
En dimension finie,
[
\operatorname{coker}(\Phi)\simeq (\ker\Phi^T)^*.
]
Avec (W_{\rm commun}=\ker\Phi^T), cela conduit à
[
0\longrightarrow W_{\rm commun}^*
\longrightarrow \mathrm{Ob}
\longrightarrow \mathbb Q^N/\operatorname{Im}V
\longrightarrow 0
]
et à l'identité de dimensions
[
\dim\mathrm{Ob}=c+(N-|L|),\qquad c=\dim W_{\rm commun}.
]

**Statut :** identité linéaire à confirmer avec les conventions exactes de matrices, dimensions et applications du dossier.

### 1.2 Interprétation géométrique proposée

Claude propose que les (N-|L|) relations de coïncidence soient des obstructions actives, tandis que les (c) directions provenant de (W_{\rm commun}^*) seraient inertes, au sens où l'application de Kuranishi n'aurait aucune composante dans ces directions.

Cette dernière affirmation n'est **pas** une conséquence de la seule suite exacte linéaire. Il faut :
- construire l'application de Kuranishi dans le cadre précis du schéma étudié ;
- identifier les équations qui la définissent ;
- vérifier l'annulation des composantes le long de (W_{\rm commun}^*), y compris aux ordres supérieurs ;
- établir que le nombre d'équations indépendantes d'obstruction est bien (N-|L|).

Sous ces hypothèses, une borne de type Krull serait
[
\dim_p H\geq 2k-(N-|L|)=2k-N+c.
]
Cette borne peut être non informative si son membre de droite est négatif.

### 1.3 Données rapportées à auditer

| Exemple rapporté | dim Ob | Décomposition | dim T | 2k-N+c |
|---|---:|---:|---:|---:|
| Bloom, k=6 | 7 | 7+0 | 4 | 4 |
| cas k=8 | 17 | 1+16 | 5 | -11 |

**Questions ouvertes :**
- Que signifie exactement « obstruction inerte » dans le modèle local ?
- La composante Kuranishi correspondante est-elle nulle identiquement ou seulement au premier ordre ?
- Quelle est la définition précise de l'excès d'intersection invoqué et quelles hypothèses permettent de conclure ?
- Les 89 cas annoncés sont-ils le même corpus que les 90 validations CAS évoquées dans le dossier de consolidation ?

---

## 2. Multiplicités des branches et premiers immergés

### 2.1 Raffinement proposé

Le défaut tangent (E_{\rm tangent}) ne sépare pas à lui seul :
- l'épaississement générique d'une branche de dimension maximale ;
- la présence d'un premier associé immergé ;
- la coexistence des deux phénomènes.

Pour un schéma dont les composantes de dimension maximale sont des branches linéaires (K), la formule d'associativité suggérée est
[
e(H,p)=\sum_{K\text{ maximal}}\ell_K,
]
où (\ell_K) est la longueur générique le long de (K), et où le degré de chaque branche linéaire vaut 1. Les composantes immergées ne sont pas comptées dans cette somme.

Il serait donc utile de conserver un invariant enrichi :
[
\mathcal S(H,p)=
\big((\ell_K)_{K\text{ maximal}},\ \operatorname{Ass}_{\rm immergés}(H,p)\big).
]

### 2.2 Inégalité à vérifier

Claude rapporte, sous l'hypothèse (J_1^2\subseteq I),
[
\ell_K\leq 1+E_{\rm tangent}.
]
Cette inégalité est **conjecturale / conditionnelle à ce stade**. La semi-continuité de la dimension tangente ne suffit pas à elle seule à la démontrer. Il faut établir le mécanisme algébrique reliant l'inclusion (J_1^2\subseteq I), la structure primaire et la longueur générique.

### 2.3 Exemples rapportés

- (s^2=0) : longueur 2, défaut tangent 1.
- (I=(x^2y,xy^2)) : deux axes comme composantes minimales, longueur générique 1 sur chaque axe et phénomène immergé à l'origine.

Ces exemples doivent être recalculés avec les conventions exactes de multiplicité, de saturation et de premiers associés utilisées dans le dossier.

### 2.4 Données expérimentales rapportées par Claude

Sur 89 cas :
- 44 réduits ;
- 23 génériquement réduits avec premier immergé (T_3) ;
- 21 épaissis le long d'une branche (ℓ=2,3,4) ;
- 1 cas présentant les deux phénomènes.

Claude rapporte aussi :
- (E_{\rm tangent}=1), une seule branche : 17 cas avec ℓ=2 ;
- (E_{\rm tangent}=1), une seule branche : 12 cas avec ℓ=1 et un premier immergé ;
- l'inégalité vérifiée dans 45 cas, avec égalité dans 19 des 22 cas épaissis.

**À ne pas considérer comme résultats stabilisés** avant reproduction des calculs et réconciliation du corpus 89/90.

---

## 3. Reconstruction sans collision : Piccard, Bloom, Bekir–Golomb

### 3.1 Antériorité à intégrer

La littérature sur les règles de Golomb et la récupération de phase unidimensionnelle contient une classification essentielle :
- Piccard (1939) a formulé une assertion d'unicité pour les ensembles dont les distances sont distinctes ;
- Bloom (1977) a mis en évidence une exception à six marques, avec la paire
[
A=\{0,1,4,10,12,17\},\qquad
B=\{0,1,8,11,13,17\};
]
- Bekir–Golomb (2007) ont caractérisé les exceptions : la non-unicité sans collision est liée à la famille exceptionnelle à six marques ;
- Ranieri, Chebira, Lu et Vetterli (2013), *Phase Retrieval for Sparse Signals: Uniqueness Conditions*, replacent ce phénomène dans le cadre de la récupération de phase parcimonieuse.

Ces références et les énoncés exacts doivent être lus dans les sources primaires avant toute formulation définitive.

### 3.2 Question géométrique centrale

Comparer la famille exceptionnelle de dimension 2 associée à Bloom–Bekir–Golomb avec notre espace de déformation factorielle (V_{\rm fact}), notre invariant (d_{\rm app}), les branches de la fibre et les invariants tangentiels.

Question centrale :
[
\text{La famille exceptionnelle classique est-elle exactement réalisée par notre }V_{\rm fact}\text{ ?}
]

Une égalité de dimensions (2 dans les deux descriptions) ne constitue pas une identification. Il faut construire une application naturelle entre les paramétrisations, démontrer son injectivité/surjectivité sur les domaines pertinents, et comparer les équations.

### 3.3 Tests prioritaires

1. Reprendre la paramétrisation générale de la famille exceptionnelle.
2. Calculer explicitement (T_pH), (V_{\rm fact}), (d_{\rm app}), les branches et les invariants de singularité.
3. Vérifier si l'ambiguïté globale peut coexister avec une fibre localement lisse en chaque point pertinent.
4. Identifier les configurations à collisions et déterminer ce qui se généralise, sans extrapoler le théorème sans collision.
5. Comparer les résultats à la méthode polynomiale et à la factorisation d'autocorrélation déjà étudiée dans PR #27.

### 3.4 Conjecture locale à ne pas confondre avec le théorème classique

L'observation rapportée « (m_{\max}\leq 3\Rightarrow H\) lisse » (1174/1174) reste une conjecture ou une observation expérimentale dans notre modèle. Elle n'est pas automatiquement impliquée par le résultat classique portant sur le cas sans collision (m_{\max}=1).

---

## 4. Pistes écartées provisoirement

- Homologie du « complexe des longueurs » : reformulation sans invariant ou calcul supplémentaire identifié.
- Géométrie tropicale / arrangements : pas de formule distincte de la décomposition en chambres déjà abordée dans PR #42.
- Hodge pondéré : aucune identité nouvelle identifiée au-delà des orthogonalités déjà connues.
- Bézout / intersection complète : Claude rapporte 0 intersection complète sur 89 cas ; conclusion à réexaminer avec les définitions et le corpus exacts.

Ces pistes sont écartées **provisoirement**, non réfutées en général.

---

## 5. Ordre de travail recommandé

1. **Audit bibliographique** : récupérer les textes primaires Piccard, Bloom, Bekir–Golomb, Ranieri et al. ; consigner les énoncés exacts et leurs hypothèses.
2. **Reproduction ciblée** : reconstruire la famille exceptionnelle de six marques et nos invariants sur une paramétrisation symbolique.
3. **Comparaison des familles** : établir ou réfuter l'identification avec (V_{\rm fact}).
4. **Audit commutatif-algébrique** : vérifier les longueurs primaires, les premiers associés immergés et l'inégalité proposée.
5. **Audit Kuranishi** : établir ou réfuter l'annulation des composantes d'obstruction dites inertes.
6. **Réconciliation des corpus** : documenter précisément les différences entre 89, 90 et les autres décomptes de calculs.

## 6. Statuts épistémiques

| Élément | Statut actuel |
|---|---|
| Décomposition de dimension du cokernel via (V\Phi) | Identité linéaire candidate, à vérifier sur les conventions du dossier |
| Stress communs = obstructions inertes | Interprétation à démontrer aux ordres supérieurs |
| Borne (\dim_p H\geq 2k-N+c) | Conséquence conditionnelle |
| Formule d'associativité des multiplicités | Résultat classique, application à vérifier |
| (\ell_K\leq1+E_{\rm tangent}) | Conjecture / résultat expérimental à auditer |
| Exception de Bloom à six marques | Résultat classique à documenter sur sources primaires |
| Identification (V_{\rm fact}\) = famille exceptionnelle | Question ouverte |
| Lissité pour (m_{\max}\leq3) | Observation expérimentale / conjecture |
| Comptages 89, 90, 1174 | À réconcilier et reproduire |

**Aucune PR n'est créée. Aucune modification du Journal central n'est demandée par cette note.**
