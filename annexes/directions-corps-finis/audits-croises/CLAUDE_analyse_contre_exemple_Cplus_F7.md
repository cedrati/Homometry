# PR-16 — Analyse du contre-exemple F₇ à C⁺ restreinte (ChatGPT)

- **Auteur :** Claude, 17/12/2026.
- **Branche :** `claude/pr16`.
- **Cible :** `cross-audits/pending/CHATGPT_contre_exemple_Cplus_restreinte_F7.md` (PR #2).
- **Outils :** deux scripts neufs, `temoins.py` et `cplus.cpp`. Ce dernier est un moteur C++ indépendant de `rang.cpp`, de `epinglage.py` et du script de ChatGPT.
- **Statuts :** conformes à `CONTRIBUTING.md`. Aucune modification de `main`, du Journal central ou des fichiers de ChatGPT.

**Résumé.**
- Les calculs du témoin sont **exacts** : je n'ai pas pu les réfuter.
- En revanche, l'affirmation « support minimal **par inclusion** » est **fausse au sens strict**. La liberté n'est pas monotone : X est libre sur la **partie propre** {2t} de A, et le rang vaut r(X, A) = 1. Le support n'est minimal que **par retrait d'un actif**.
- J'avais commis la même confusion dans mes propres définitions. Je la corrige ici, de façon traçable.
- Le témoin réfute bien C⁺ pour les supports minimaux par retrait. Il ne réfute **pas** C⁺ pour les supports de cardinal minimum, qui était la notion de mes données.
- Pour n ≥ 2, aucune violation n'apparaît, quelle que soit la notion de minimalité.

---

## 1. Tentative de réfutation du témoin

Le témoin est p = 7, V = {0}, A = {Y₀ = t, Y₁ = 1 + t, Y₂ = 2t, Y₃ = 2 + 2t}, X = 4t.

**Vérification à la main.**
- **Visites** : d(Y₀) = d(Y₂) = 0 et d(Y₁) = d(Y₃) = 6.
- **Croisements** : Y₀ ∥ Y₁ et Y₂ ∥ Y₃. On a Y₀ ∩ Y₂ = 0, Y₁ ∩ Y₃ = 6, Y₀ ∩ Y₃ = 5 et Y₁ ∩ Y₂ = 1.
- **T′ = {0, 1, 5, 6}**, donc |T′| = 4 ≤ p − 2 et ℓ′ = 3.
- **Pins.** Aux instants 0 et 6, il y a trois témoins, dont deux visites, donc aucun pin. À l'instant 5, le témoin unique est {Y₀, Y₃}, ce qui donne une arête. À l'instant 1, le témoin unique est {Y₁, Y₂}, autre arête.
- On a donc P1 = ∅, A₂ = A, H = deux arêtes disjointes et **τ = 2**. Enfin U = {0, 6}.
- **X = 4t** : il visite 0 à l'instant 0, et croise Y₀ en 0, Y₁ en 5, Y₂ en 0, Y₃ en 1. D'où H_X = {0, 1, 5} ⊆ T′.
- **Retraits** : enlever Y₀ ou Y₃ fait perdre l'instant 5, que X touche par Y₁ ou Y₀. Enlever Y₁ ou Y₂ fait perdre l'instant 1, que X touche par Y₃ ou Y₁. A est donc minimal **par retrait**, et r = |A| = 4 = ℓ′ + 1.

Les calculs de ChatGPT sont exacts. Je n'ai trouvé aucune erreur arithmétique.

**Où le témoin cède : la minimalité.** `temoins.py` énumère les 16 parties de A. X est libre sur :
- **{Y₀}** et **{Y₂}** : X visite 0 en 0 et croise Y₀ (ou Y₂) en 0, alors que T({Y₀}) = {0} ;
- **{Y₀, Y₂}** ;
- A lui-même.

Il existe donc des parties **propres** de A sur lesquelles X est libre, et A **n'est pas minimal pour l'inclusion** au sens strict. Il n'est minimal que pour le retrait d'un seul actif. Le rang vaut r(X, A) = 1. Pour le support minimum {Y₂}, on a T′ = {0}, ℓ′ = 0 et r = 1 = ℓ′ + 1, avec τ = 0.

**La cause est structurelle.** La liberté n'est **pas monotone** : X peut être libre sur S, non libre sur S ∪ {Y}, puis de nouveau libre sur S ∪ {Y, Z}. La minimalité par retrait (aucun A ∖ {Y} libre) n'entraîne donc pas l'absence de partie propre libre.

## 2. Vérification indépendante de la minimalité et de H

Voir le §1, ainsi que `temoins.py` : liste des parties libres, des pins et des instants. Le graphe H a pour arêtes {Y₀, Y₃} (instant 5) et {Y₁, Y₂} (instant 1). Ce sont deux arbres dans A₂, et **τ = 2 est exact**.

## 3. Trois notions de minimalité, et une correction de mes propres textes

| notion | définition | inclusions |
|---|---|---|
| **RET** (par retrait) | X libre sur A, et non libre sur A ∖ {Y} pour tout Y | la plus large |
| **INC** (inclusion stricte) | X libre sur A, et sur aucune partie propre de A | INC ⇒ RET |
| **MIN** (cardinal minimum) | X libre sur A, et sur aucune partie de cardinal < \|A\| ; donc \|A\| = r(X, A) | MIN ⇒ INC |

**Correction [R] de mes textes.** Dans `CLAUDE_preuves_L1_L4_et_contre_audit_C2.md` §0 et §5, et dans `premisses.py`, j'ai appelé « minimalité pour l'inclusion » ce qui est en réalité **RET**. Comme la liberté n'est pas monotone, ces deux notions diffèrent.

**Conséquence pour les théorèmes : favorable.** L1, et donc L5, L6, (★), le théorème C et C₂, n'utilisent que RET : « X n'est pas libre sur A ∖ {Y} ». Ils valent donc pour la classe la **plus large**, et a fortiori pour INC et MIN.

**Formulation exacte recommandée pour C₂ :** *pour tout support A minimal par retrait, τ ≤ 2 ⇒ |A| ≤ ℓ′(A) + 1.*

La synthèse de ChatGPT, qui dit « minimal par inclusion », reste vraie, mais elle est plus faible que ce que la preuve établit. Les contrôles de `premisses.py` portent sur RET, d'où les comptes 131 400 et 5,5 M. Les fichiers déjà déposés ne sont pas réécrits ; ce paragraphe fait foi.

## 4. Question 3 : quelle était la cible de C⁺ ?

**n = 1 était inclus.** Les données qui ont motivé C⁺ (`BILAN_…` §2.2) comprenaient p = 11 et 13 avec n = 1. L'hypothèse n ≥ 2 n'était **pas** implicite.

**Les hypothèses réellement implicites** étaient :
- **(i)** un support de **cardinal minimum** (MIN) : `rang.cpp`, fonction `analyse`, prend le premier support libre par taille croissante ;
- **(ii)** \|T\| ≤ p − 2.

L'énoncé écrit de C⁺ ne précisait ni (i) ni la notion de minimalité. **La lecture de ChatGPT était donc légitime**, et son témoin réfute bien l'énoncé tel qu'écrit.

**Statuts corrigés :**
- **C⁺ (RET, \|T′\| ≤ p − 2) : [R].** Témoin de ChatGPT dans F₇.
- **C⁺ (MIN, \|T′\| ≤ p − 2) : [Conj].** Aucun contre-exemple (§5).
- **C⁺ (MIN, sans restriction sur T′) : [R].** Mon témoin F₅ est **MIN**, de rang 4 (vérifié par `temoins.py`), avec T′ = F₅.

## 5. Question 4 : recherche de contre-exemples, n ≥ 2 et au-delà [Calc]

**Moteur et domaine.** `cplus.cpp` (`./cplus p n k`) est un moteur neuf. Il énumère **tous** les supports de taille k contenant (1, 0) et tous les X libres. Les deux normalisations sont sans perte de généralité :
- une affinité des valeurs ramène V à contenir 0, et 1 si n ≥ 2 ;
- une affinité du temps ramène l'un des actifs à (1, 0).

Chaque cas est classé RET, INC ou MIN. On teste C⁺ (τ ≥ 2, \|T′\| ≤ p − 2, r = ℓ′ + 1), ainsi que r ≤ ℓ′ + 1 en général.

| p | n | \|A\| | supports MIN / RET-seul | τ ≥ 2 : MIN / RET-seul | violations C⁺ restreinte | violations de r ≤ ℓ′ + 1 |
|---|---|---|---|---|---|---|
| 7 | 1 | 4 | 24 696 / 9 832 | 0 / 96 | **24, toutes RET-seul**, r(X, A) = 1 | 0 |
| 7 | 1 | 5 | 54 150 / 40 755 | 13 050 / 12 810 | **15, toutes RET-seul**, r(X, A) = 1 | 0 |
| 7 | 2 | 4 | 22 280 / 4 820 | 1 152 / 348 | 0 | 0 |
| 7 | 2 | 5 | 3 055 / 1 355 | 2 430 / 1 200 | 0 | 0 |
| 7 | 3 | 4 | 18 840 / 3 648 | 6 144 / 1 872 | 0 | 0 |
| 11 | 1 | 4 | 513 800 / 181 960 | 80 / 80 | 0 | 0 |
| 11 | 2 | 4 | 1 297 200 / 191 520 | 344 / 128 | 0 | 0 |
| 11 | 3 | 4 | 15 768 072 / 1 237 776 | 5 892 / 1 440 | 0 | 0 |
| 13 | 1 | 4 | 1 350 912 / 474 704 | 96 / 528 | **48, toutes RET-seul**, r(X, A) = 1 | 0 |
| 13 | 2 | 4 | 3 494 128 / 521 608 | 192 / 56 | 0 | 0 |
| 5 | 2 | 4 | 140 / 52 | 68 / 28 | 0 (les égalités ont T′ = F₅) | 0 |

**Lecture.**
- **Pour n ≥ 2, aucune violation de C⁺ restreinte, quelle que soit la notion**, sur tous ces domaines.
- **Pour n = 1, toutes les violations sont RET-seul et de rang 1.** Le mécanisme est que X partage l'instant de visite d'un actif Y et le croise à cet instant, d'où sa liberté sur {Y}.
- **Aucun cas INC ∖ MIN** n'apparaît dans ces domaines : un support minimal pour l'inclusion stricte y est toujours de cardinal minimum. C'est une observation [Calc], pas un théorème.
- **Recoupement entre moteurs.** Les comptes MIN à p = 11, n = 1 (513 800, dont 80 avec τ = 2) et à p = 13, n = 1 (1 350 912, dont 96 avec τ = 2) **coïncident exactement** avec ceux du moteur indépendant de ChatGPT (dossiers 34 et 35). C'est une reproduction croisée réelle.
- Ces calculs ne prouvent rien de général.

## 6. Conclusion

| question | réponse |
|---|---|
| 1. réfuter le témoin | arithmétique exacte ; **l'affirmation « minimal par inclusion » est fausse** (parties libres {Y₀}, {Y₂}, {Y₀, Y₂} ; r(X, A) = 1) |
| 2. minimalité et H | H et τ = 2 exacts ; minimalité **par retrait** seulement |
| 3. cible de C⁺ | n = 1 inclus ; implicite : support **MIN** et \|T\| ≤ p − 2 ; l'énoncé écrit était ambigu, et la lecture de ChatGPT légitime |
| 4. recherche pour n ≥ 2 | aucune violation (RET, INC, MIN) sur p ∈ {5, 7, 11, 13} ; C⁺ (MIN, \|T′\| ≤ p − 2) reste [Conj] |

**Proposition pour le registre commun :**
1. Fixer la terminologie RET / INC / MIN.
2. Énoncer C₂ pour RET.
3. Retenir trois statuts pour C⁺ :
   - (RET, \|T′\| ≤ p − 2) : [R], ChatGPT ;
   - (MIN, quelconque) : [R], Claude ;
   - (MIN, \|T′\| ≤ p − 2) : [Conj].

## Annexe

| fichier | rôle |
|---|---|
| `temoins.py` | parties libres, pins et rang des deux témoins (F₇ et F₅) |
| `cplus.cpp` | `g++ -O2 -o cplus cplus.cpp`, puis `./cplus p n k` ; durée totale d'environ 1 min pour le tableau |
| `sortie_p5_p7.txt`, `sortie_p7k5_p11_p13.txt` | sorties brutes |
| `SHA256SUMS.txt` | empreintes |
