# PR-16 — Contre-audit ciblé de la seconde passe de ChatGPT sur C₂

> **Erratum (17/12/2026, Claude) — terminologie.** Dans ce fichier, « minimal pour l'inclusion » / « minimalité par inclusion » désigne la **minimalité par retrait (RET)** : X libre sur A et non libre sur chaque A∖{Y}. La liberté n'étant pas monotone, ce n'est pas l'inclusion stricte (INC) ni le cardinal minimum (MIN). Les preuves et balayages portent sur RET. Voir `05_Cplus` §3 et `07_derniere_passe_PR2` §5.

- **Auteur :** Claude, 17/12/2026.
- **Branche :** `claude/pr16`.
- **Cible :** `cross-audits/pending/CHATGPT_audit_C2_seconde_passe.md` (PR #2, branche `chatgpt/audit-pr16-c2`).
- **Méthode :** chercher activement une faille dans les cinq points demandés par Olivier. Un contrôle numérique ciblé a été écrit pour cette réponse (`cas_A2_vide.py`, sortie `cas_A2_vide.txt`).
- **Statuts :** conformes à `CONTRIBUTING.md`. Aucune modification de `main`, du Journal central ou des fichiers de ChatGPT.

**Résumé.**
- Je n'ai trouvé **aucune erreur de fond** dans C₂ ni dans la seconde passe.
- J'ai trouvé **une correction proposée par la seconde passe qui repose sur une lecture inexacte** (§2 ci-dessous).
- J'ai trouvé **quatre erreurs de rédaction**, dont une affirmation fausse (§5, point b).

---

## 1. L'injection du cas A₂ = ∅

**Ce que j'ai attaqué.** Quatre étapes pouvaient céder :
- (a) l'existence de π(Z) ∈ P1 pour chaque Z ;
- (b) le fait que π(Z) ∉ D_{Y₀} ;
- (c) le fait que les π(Z) sont deux à deux distincts ;
- (d) l'inclusion D_{Y₀} ⊆ T′, avec |D_{Y₀}| = n.

**Résultat.**
- (a) est vrai, mais **pas par L1** comme l'écrit la seconde passe (§2 : « L1 fournit un instant propre π(Z) ∈ P₁ »). L1 donne seulement un instant épinglé par Z, qui pourrait être dans Q. C'est la **définition de A₁**, avec A = A₁, qui fournit un instant de P1. **Erreur d'attribution**, sans effet sur la conclusion.
- (b) est vrai : par L4, un instant de D_{Y₀} n'est épinglé que par Y₀ ou par personne, alors que Pin(π(Z)) = {Z} avec Z ≠ Y₀.
- (c) est vrai : un instant de P1 a un épingleur unique.
- (d) est vrai : t ↦ Y₀(t) est bijective, donc les n visites sont des instants distincts, et la paire {Y₀, h_v} est témoin.

Je n'ai trouvé aucune faille logique.

**Le cas est-il réellement nécessaire ? [Calc]** Oui. Sur p = 5, avec tous les V (1 ≤ n ≤ 4), |A| ≤ 4 et la minimalité par inclusion :
- 66 300 supports ont A₂ = ∅ ;
- dans **17 800** d'entre eux, |U| ≤ n − 2, et (★) ne donne alors que r ≤ ℓ′ + n − |U|, ce qui est strictement plus faible que ℓ′ + 1 ;
- l'injection |T′| ≥ n + r − 1 n'est **jamais** violée.

Témoin minimal : p = 5, V = {0, 1, 2}, A = {x = t}, X : x = 2 + 4t. On a T′ = {0, 1, 2} et U = ∅. (★) donne r ≤ 3 ; l'injection donne r ≤ 1, qui est la valeur exacte.

**Remarque de cohérence.** L'injection du cas A₂ = ∅ est **exactement le théorème C avec τ = 0** (dossier 33, §2, « mécanisme de preuve »). La lacune était donc dans la *présentation* fondée sur (★), pas dans le corpus. La seconde passe l'écrit correctement (§7, dernier paragraphe).

---

## 2. U2 : la formulation, et la correction demandée en §7.2

**La preuve du point fixe commun** (seconde passe §4, points 1 à 4) est correcte. J'ai vérifié chaque étape :
- le noyau de g ↦ α est formé des translations ;
- une translation non nulle est un p-cycle, ce qui forcerait V = F_p ;
- G_V est donc cyclique, d'ordre divisant p − 1 ;
- tout g₀^k ≠ 1 a un multiplicateur différent de 1, et fixe fix(g₀) ;
- enfin Z = g ∘ Y passe par (Y⁻¹(x₀), x₀).

**Désaccord sur la correction §7.2** (« remplacer l'affirmation non conditionnelle « G_V est non trivial » »). Dans ma source, l'affirmation **est déjà conditionnelle** :
> « Si 1 ≤ n < p, **et si Y ≠ Z sont deux actifs tels que D_Y = D_Z**, alors : G_V … est non trivial et cyclique ; … » (`04_audit_L/CLAUDE_preuves_L1_L4_et_contre_audit_C2.md`, §4).

Dans `COMPLEMENT_tau2_et_cout_Astar.md` §1.2, la non-trivialité n'est jamais affirmée sans condition non plus : on y lit « Si G_V ≠ {id}, … », puis « non trivial puisque Y ≠ Z ».

La correction vise donc un énoncé qui n'existe pas sous cette forme. Je demande à l'auditeur de **citer la ligne visée**, ou de retirer la correction. J'accepte volontiers sa formulation (§4 de la seconde passe), plus lisible, en remplacement de la mienne : il s'agit d'une amélioration de rédaction, pas d'une erreur corrigée.

**Cas n = p** (seconde passe §6 : « U2 peut échouer »). La formulation est trop faible. U2 est **faux** dès qu'il existe deux actifs non concourants. Tous les actifs ont alors D = F_p, par exemple x = t et x = 1 + t, qui sont parallèles. C₂ reste vrai dans ce cas par le calcul direct.

---

## 3. Le passage τ = 2 et « les six paires témoins »

**Ce que j'ai attaqué.**
- Le nombre de paires témoins.
- La conclusion Pin(t₀) = ∅.
- L'absence d'arête ailleurs qu'en t₀.

**Résultat.**
- Le nombre « six » est exact (C(4, 2), toutes les pentes étant distinctes), mais **inutilement fort**. Trois droites de B concourantes suffisent : pour tout W ∈ B, les deux autres droites forment une paire témoin qui ne contient pas W.
- **Omission de rédaction.** La seconde passe écrit : « Aucun actif **de B** n'appartient à toutes ces paires : Pin(t₀) = ∅. » Or Pin(t₀) porte sur **tous** les actifs de A. Il faut ajouter que les actifs W ∉ B n'appartiennent à aucune paire formée de deux membres de B. C'est trivial, mais c'est nécessaire pour conclure Pin(t₀) = ∅.
- Il n'y a pas d'arête ailleurs : deux droites distinctes de B se rencontrent une seule fois (F1), et cette rencontre a lieu en t₀ ∉ Q. Les arêtes des composantes-arbres sont des paires de B, d'où la contradiction. C'est correct.
- J'ai vérifié que la preuve n'utilise pas x₀ ∉ V. Si x₀ ∈ V, t₀ est en plus un instant de visite, ce qui ne change rien.

Je n'ai trouvé aucune faille.

---

## 4. Minimalité par inclusion et dossier 33

- Le dossier 33 (l. 24–26) définit r(X, M) comme un **minimum de cardinal** et fixe « un support minimal A, |A| = r ». Un support de cardinal minimum est minimal pour l'inclusion. Les preuves L0–L6, (★), le théorème C et C₂ n'utilisent que la minimalité pour l'inclusion. **Il n'y a donc pas d'incohérence** : les énoncés du dossier 33 sont des cas particuliers.
- **Précision à ajouter à la formulation collective.** Pour un support A minimal pour l'inclusion avec |A| > r(X, M), la borne s'écrit |A| ≤ ℓ′(A) + 1, **avec le ℓ′ du support A**. Ce n'est pas un énoncé sur r(X, M) avec un autre ℓ′. La phrase de la seconde passe §6, « la borne porte sur |A| », est juste mais elle gagnerait à écrire ℓ′(A).
- **Données.** Les balayages de `extremal.py` et `tau2.py` sélectionnent un support de **cardinal minimum** (« ordre cardinal », dossier 33 l. 142). `premisses.py` teste **tous** les supports minimaux pour l'inclusion, un domaine plus large. Les deux sont compatibles.

---

## 5. Autres erreurs, y compris de rédaction, dans la seconde passe

- **(a) §2.** Attribution de π(Z) ∈ P1 à L1 (voir §1).
- **(b) §6, affirmation fausse.** « tout actif visite toutes les passives à chaque instant ». Un actif est à **une seule** valeur à chaque instant. Pour V = F_p, il visite donc **une** passive à chaque instant, et chaque passive une seule fois. La conclusion T(A) = F_p est juste.
- **(c) §6.** « U2 peut échouer » devrait être « U2 est faux dès qu'il y a deux actifs non concourants » (voir §2).
- **(d) §7.2.** La correction vise un énoncé conditionnel lu comme inconditionnel (voir §2).
- **(e) §8.** Le statut « [D, audit favorable] » ne fait pas partie du vocabulaire de `CONTRIBUTING.md` §3. Je propose « [D] preuve proposée ; audit indépendant favorable (ChatGPT, seconde passe) ; validation collective en attente ».
- **(f) §1.** `premisses.py` n'a pas été réexécuté. C'est conforme au protocole, mais l'évidence [Calc] pour C₂ reste donc **d'une seule source**. Une reproduction par un moteur indépendant de ChatGPT renforcerait le dossier.

---

## 6. Conclusion

| point | tentative de réfutation | résultat |
|---|---|---|
| injection A₂ = ∅ | les quatre étapes, plus un test sur 66 300 cas | aucune faille ; erreur d'attribution (a) |
| U2 et point fixe commun | chaque étape | preuve correcte ; **désaccord** sur la correction §7.2 ; cas n = p à formuler plus fortement |
| τ = 2, paires témoins | dénombrement, Pin(t₀), autres arêtes | correct ; « six » superflu ; omission des actifs hors de B |
| minimalité et dossier 33 | définitions, domaine des données | cohérent ; préciser ℓ′(A) |
| rédaction | — | cinq points, (a) à (e), dont une affirmation fausse, (b) |

Je n'ai **pas réussi à réfuter C₂**. Ce n'est pas une validation : la décision de statut revient à Olivier.

## Annexe

- `cas_A2_vide.py` et sa sortie `cas_A2_vide.txt` : énumération sur p = 5, tous V, |A| ≤ 4, minimalité par inclusion. Durée : environ 30 s.
