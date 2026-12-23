# Audit des moteurs : indépendance, limites et certificats

```text
Auteur principal et responsable scientifique : Olivier CEDRATI — co-contributeurs IA : ChatGPT (OpenAI), Claude (Anthropic)
```

## 1. Inventaire

| Moteur | Langage et arithmétique | Rôle | PR |
|---|---|---|---|
| Fibres (C++) | C++, entiers | Énumération des 109 fibres de diamètre 26 à 45 | #34 (régénéré en #38) |
| `noyau_theta.py` | Python, Fractions | Θ, E(F,G), choix de facteurs, D_fact | #27 |
| `dapp_independant.py` | Python, rang entier et Fractions | d_app, K_σ | #38 |
| `cycles_communs.py`, `graphes_transport.py` | Python, Fractions ; *exécutent* `dapp_independant` | W_commun, Γ | #39 |
| `audit_*` (ChatGPT) | Python, auteur distinct | d_app, W_commun, signatures | #37 |
| `dualite.py`, `f1_chambres.py` | Python, Fractions ; *exécutent* `dapp_independant` | Φ, T, V_fact, chambres de F₁ | #42 |
| `contre_exemples_k.py`, `lissite_rapide.py` | Python, Fractions (rref réécrit) | Corpus k ≠ 7, test L5 | #42 |
| `branches.py` | Python, Fractions (rref réécrit) | Lemme B, branches, excès | #43 |
| `enum_appariements.c` | C, **modulo deux premiers** et empreintes 64 bits | Énumération exhaustive de contrôle | #43 |
| `audit_k8_sympy.py`, `audit_exemples_sympy.py` | sympy (rationnels) | Certificats matriciels | #43 |
| `reduction.py`, `radical.py` | Python ; bases en Fractions, **rangs par python-flint** (fmpz_mat) | Critère de réduction, radical, nilpotence | #44 |
| **Singular 4.4.1** (passagemath-singular 10.8.17) | Code externe | std, radical, minAssGTZ, primdecGTZ, primdecSY | consolidation |
| `verifier_certificats.py` | Python, Fractions, **aucun import du dépôt** | Vérification autonome des 754 certificats | consolidation |

## 2. Dépendances communes : ce qui n'est pas indépendant

1. **Même auteur.** Presque tous les moteurs Python sont de Claude, y compris le vérificateur « autonome ». Les conventions (signe de Φ, étiquetage trié, lignes de M_σ, indexation des classes) ont été retapées plusieurs fois par la même main. Des erreurs corrélées sont donc possibles. Seuls les audits de ChatGPT (PR #37), Singular et sympy ont un autre auteur.
2. **Exécution de code partagé.** `cycles_communs`, `dualite` et `f1_chambres` *exécutent* `dapp_independant.py`, et `reduction` et `radical` *exécutent* `branches.py`. Ils partagent donc le même calcul de noyau.
3. **Base de T.** Singular reçoit *notre* base de ker Φ et *nos* polynômes P_{ℓ,q}. Il vérifie donc l'algèbre de l'idéal I, **pas** sa construction à partir de (A, B). Cette construction est revérifiée par `verifier_certificats.py` (Φ·base = 0, dimension, signatures, P recalculés), qui est un code distinct mais du même auteur.
4. **Corpus.** Les énumérations de k = 6, 8, 9 et 10 utilisent une même fonction, copiée entre les PR #42, #43 et #44. Leur exhaustivité n'a pas été contrôlée par une méthode indépendante. Le fichier z7b est repris des PR antérieures sans revérification d'exhaustivité.
5. **Théorème R.** Aucun moteur ne vérifie que I est *le bon* idéal local de H_k : c'est l'objet d'une preuve (§6 de la note), complétée seulement par un contrôle-jouet. Tous les résultats X1 à X4 portent sur I.

## 3. Contrôles réellement indépendants obtenus

| Résultat | Moteur A | Moteur B, indépendant | Concordance |
|---|---|---|---|
| I = I_{≤2} (90 cas) | Certificats rationnels (flint et Fractions) et vérificateur autonome | Singular : `reduce(I, std(I2)) == 0` | 90/90 (89 + cas long) |
| rad I = J | Nos générateurs de J (Derksen–Sidman, algèbre linéaire) | Singular : `radical` | 90/90 |
| Branches = premiers minimaux | `branches.py` (Lemme B) | Singular : `minAssGTZ` | 90/90 |
| Réduction | Critère I_d = J_d (flint) | Singular : `reduce(radical, std(I)) == 0` | 90/90 |
| Indice du nilradical | Exposants (flint) | Singular : plus petit s avec rad^s ⊂ I | 90/90 |
| Premiers immergés | — | Singular : primdecGTZ et primdecSY | 89/89 (le cas long par GTZ seul) |
| Branches k = 8 et 9 | `branches.py` | C modulo p (énumération exhaustive), sympy | 5/5 paires |

## 4. Limites et statut de chaque certificat

- **Moteur C** : contrôle modulo deux premiers, avec identification des sous-espaces par empreintes 64 bits. Ce **n'est pas** un certificat rationnel autonome : sur Q, le rang est supérieur ou égal au rang modulo p, et des collisions d'empreintes sont possibles. Sa valeur vient de la concordance avec le moteur rationnel.
- **Rangs flint** : arithmétique entière exacte, avec des lignes rendues entières par multiplication par le ppcm des dénominateurs. Une erreur de conversion est possible en principe, mais elle est recoupée par Singular.
- **Sélection modulo p dans `certificats.py`** : elle ne sert qu'à choisir la famille libre. Chaque certificat est ensuite **vérifié exactement sur Q**, une fois dans le moteur et une fois par le vérificateur autonome.
- **Singular** : nous utilisons ses algorithmes comme une boîte noire fiable. Les décompositions primaires (GTZ et SY) concordent entre elles. Le cas long n'a été traité que par GTZ.
- **Contrôle-jouet du Théorème R** : il valide l'étape locale (produit fibré par S_N contre produit fibré par le stabilisateur) sur d = (1,1,2). Les cas d = (1,1,1,2) et (1,1,2,2) n'ont **pas abouti** en 40 minutes chacun.

## 5. Entrées, conventions et cas limites vérifiés

- **Étiquetage** : A et B sont triés et translatés pour que min = 0. Le signe ε = +1 est forcé (PR #38). La réflexion de B est gérée explicitement dans le passage factoriel (PR #39).
- **Classes de longueur** : les multiplicités de A et de B sont égales (assertion dans `enum_appariements.c` et dans les moteurs). Une classe de multiplicité 1 n'est jamais fautive (somme égale ⇒ valeur égale).
- **Base de T** : forme échelonnée réduite, variables libres dans l'ordre croissant. La convention est documentée dans `certificats_quadratiques.json.gz` (champ `convention`).
- **Monômes** : listes triées d'indices de variables, avec répétitions.
- **Cas limites** : paires triviales exclues ; collisions de F₁ exclues ; k ≤ 5 sans paire non triviale dans les domaines énumérés (cohérent avec les plus petits exemples connus, à k = 6).

## 6. Ce qu'une relecture du code devrait cibler en priorité

1. La construction de M_σ et de Φ : signes, étiquettes, indexation de B par classe.
2. La fonction d'énumération des corpus, en particulier la forme canonique par réflexion.
3. `generateurs()` dans `reduction.py` : restriction à T, et exclusion des classes non fautives.
4. `contraintes_J()` : la substitution a = Σ t_j k_j.
5. Le passage factoriel (PR #27 et #38) : dépendance directe de D_fact.
