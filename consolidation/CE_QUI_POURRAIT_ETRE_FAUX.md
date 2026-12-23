# Ce qui pourrait être faux — objections sérieuses et tentatives de réfutation

```text
Auteur principal et responsable scientifique : Olivier CEDRATI — co-contributeurs IA : ChatGPT (OpenAI), Claude (Anthropic)
```

Les objections sont classées de la plus menaçante à la moins menaçante. Pour chacune : ce qui est en jeu, ce qui a été tenté pour la réfuter, et ce qui reste ouvert.

## 1. Aucune preuve n'a été relue par un humain

- **En jeu :** tout ce qui porte le statut [D].
- **Tenté :** des audits croisés entre deux IA (ChatGPT et Claude).
- **Limite :** ces audits ne valent pas validation. Les deux systèmes peuvent partager des angles morts et ont tendance à lire favorablement le travail de l'autre. Des erreurs de ce type ont déjà été trouvées et corrigées en route :
  - « (Max_σ) nécessaire » (PR #30) ;
  - Lemme M → M′ (PR #31/#33) ;
  - orientation de W_somme (PR #37) ;
  - « germe » à lire « germe réduit » (PR #43) ;
  - « aucune composante immergée » (PR #44, corrigé ici).
- **Conclusion :** d'autres erreurs du même type sont probables.

## 2. Théorème 3′ (PR #30/#31/#33)

- **En jeu :** toute identification D_fact = d_app, donc la formule D_fact = 12 − |L| + c (Cor8) et V_fact = T.
- **Tenté :** vérification calculatoire sur 241 + 40 paires et 686 choix de facteurs, sans écart.
- **Limite :** ce n'est pas une preuve. Les hypothèses (H1), (H2) et (Max_σ) ont été vérifiées sur F₁ par calcul (12 rapports exceptionnels, tous des collisions ou des cas triviaux).
- **À relire en priorité.**

## 3. Théorème R : l'étape locale

**Objections possibles.**

- (a) Le lemme étale exige une action **fidèle** sur une variété affine **normale**. C'est le cas pour S_N sur A^N, mais cela doit être vérifié dans la source exacte.
- (b) Le passage de « Y′ → Y étale en y′ » à « le germe de A^N ×_Y A^N en (d, d) est celui de A^N ×_{Y′} A^N » utilise que la diagonale de Y′ → Y est une immersion ouverte **au voisinage** de (y′, y′), puis un changement de base. Il faut vérifier que l'on reste dans le lieu où Y′ → Y est non ramifié.
- (c) L'égalité des germes a été prouvée pour des germes **Zariski** (local ring). Le passage aux germes analytiques et aux complétions est standard (anneaux excellents), mais il n'est pas écrit.
- (d) L'identification de l'idéal du produit fibré par G_d avec les sommes de puissances par bloc d'ordre ≤ m_ℓ utilise les générateurs des invariants de Π S_{m_ℓ}. Il faut vérifier qu'il ne manque pas de générateurs mixtes entre blocs. Ce n'est pas le cas pour un produit direct agissant sur des coordonnées disjointes, mais cela doit être écrit.

**Tenté :**

- contrôle-jouet Singular en ordre local : égalité pour d = (1,1,2) ; les cas N = 4 n'ont pas abouti en 40 minutes ;
- recoupement de toutes les conséquences sur les 90 cas : rad I = J et premiers minimaux = branches, par Singular.

Ces conséquences ne dépendent que de l'**ensemble** sous-jacent. Elles ne testent donc pas la structure schématique. **La partie schématique (réduction, immergés, nilpotence) n'est testée par aucun calcul indépendant du Théorème R.**

## 4. Derksen–Sidman et le degré de vérification

- **En jeu :** le critère « réduit ⇔ dim I_d = dim J_d pour d ≤ b ».
- **Objection :** la borne porte sur l'idéal d'une réunion de sous-espaces. Il faut prendre b = nombre de **branches** (sous-espaces maximaux), et non le nombre de K_σ distincts. C'est ce qui est fait : les autres K_σ sont contenus dans les branches et ne changent pas l'idéal.
- **Tenté :** Singular calcule le radical et le test de réduction sans passer par ce critère. Concordance 90/90.

## 5. Preuve par épuisement sur F₁ (Théorème 7, PR #42)

- **Objections :**
  - (a) la liste des valeurs critiques pourrait être incomplète ;
  - (b) le type combinatoire pourrait changer sans être détecté ;
  - (c) le moteur pourrait être faux.
- **Tenté :**
  - (a) les 35 valeurs ont été reconstruites ici par deux constructions distinctes, et elles coïncident (par construction, voir plus bas) ;
  - (b) le type ne dépend que des signes et des égalités des formes linéaires, qui ne changent qu'en leurs zéros, tous inclus ;
  - (c) non réfuté : c'est une preuve assistée par ordinateur, avec un seul moteur principal (plus une concordance avec PR #36 pour d_app).

## 6. Les « convergences remarquables » sont plus faibles qu'annoncé

- **35 murs = 35 valeurs critiques** : c'est vrai, mais **par construction**. Mêmes équations sur les mêmes formes ; celles de B sont celles de A au signe près, et les collisions sont déjà des murs. Ce n'est pas une confirmation indépendante.
- **I = I_{≤2}** : expliqué théoriquement (Lemme N) dans 44 cas seulement. Les 46 autres sont **purement expérimentaux**, même s'ils sont certifiés.
- **Lissité pour k = 7** : elle ne vaut que sur des corpus finis, plus F₁ et les sporadiques. L'explication par la multiplicité maximale ≤ 3 est une simple corrélation sur ces corpus.

## 7. Exhaustivité des corpus

- **En jeu :** toutes les statistiques (« 90 singularités », « 44 collisions », etc.) et la non-existence de contre-exemples dans les domaines annoncés.
- **Objection :** une seule fonction d'énumération, jamais recoupée par un algorithme indépendant. z7b n'a pas été revérifié.
- **Effet si elle est fausse :** les statistiques changeraient, mais pas les énoncés [D] ni les certificats individuels.

## 8. Composantes immergées : un résultat qui contredit une affirmation antérieure

La PR #44 (§3, tableau) affirmait qu'aucune composante immergée n'apparaissait dans les corpus. Singular en trouve 25, toutes supportées sur T₃. L'affirmation restante (aucun point non réduit **sans** défaut tangent) est intacte.

**Leçon :** une absence ne doit être affirmée qu'après un calcul qui peut la détecter.

## 9. Généralisation au homomorphic sensing

- **Objection :** la PR #44 parlait du « cadre du homomorphic sensing ». Le Théorème R exige un **groupe fini agissant linéairement**. Or le homomorphic sensing général utilise des ensembles finis d'applications linéaires quelconques, éventuellement non inversibles et sans structure de groupe.
- **Correction (ici) :** la généralisation est restreinte aux actions linéaires de groupes finis en caractéristique 0.

## 10. Nouveauté

- **Objection :** la structure en sous-espaces, l'usage des sommes de puissances et les arrangements de sous-espaces sont déjà présents dans la littérature (Tsakiris et coauteurs, Derksen–Sidman, Buchweitz–Faber–Ingalls).
- **Statut :** aucune nouveauté n'est revendiquée. Seul un spécialiste peut dire si la structure schématique locale aux points non génériques est connue.

## Tentatives de réfutation menées dans cette consolidation

| Tentative | Résultat |
|---|---|
| Premiers associés par deux algorithmes (GTZ, SY) | A **réfuté** l'affirmation de la PR #44 sur les immergés ; tout le reste concorde. |
| I = I_{≤2} par un second moteur (Singular) | Confirmé 90/90. |
| Vérificateur autonome, avec complétude, sans import | 754/754, 0 échec. |
| Produits mixtes de J₁ | Aucun produit hors de I₂ ; l'indice du nilradical est confirmé par Singular. |
| Mécanisme théorique de I = I_{≤2} | Partiel (44/90) ; le reste est **non expliqué**. |
| Invariant de transition k = 7 → 8 | Aucun invariant simple ; une corrélation seulement. |
| Bijection murs ↔ valeurs critiques | Vraie, mais tautologique. |
