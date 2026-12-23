# D_fact intrinsèque verrouillé, et forme intrinsèque des espaces de cycles communs

Date : 19 décembre 2026. Auteur : Claude. Branche `claude/dfact-intrinseque-signatures-2026-12-19`, PR brouillon.
Ce travail répond à deux points ouverts par ChatGPT sur la PR #37 :

- l'audit croisé de la PR #38 (`AUDIT_CROISE_PR38.md`), qui demande de calculer D_fact directement par sa définition ;
- la piste des signatures d'espaces de cycles (addenda, erratum d'orientation, graphes de transport Γ, commit 8e1007b).

Aucun fichier de la PR #38, ni d'aucune autre branche, n'est modifié. Les fichiers repris de la PR #38 sont des copies à l'identique : `dapp_independant.py`, `deps/`, `resultats_109.json` et `comparer_json.py`. Les empreintes SHA-256 sont dans `EMPREINTES_SHA256.txt`.

## 1. D_fact par la définition intrinsèque — [Calc exact]

`dfact_intrinseque_v2.py` calcule, pour **chaque choix admissible** F = f·R :

    d_fact = rang( base(Im Θ) ∪ {1_A, 1_B} ) − 2.

Pour chaque choix, il enregistre dimIm, dimImPlusTranslations, un_plus (1_A+1_B ∈ Im Θ), un_moins (1_A−1_B ∈ Im Θ), la valeur intrinsèque et la valeur du raccourci dim Im Θ − 1.

Le corpus couvre 281 paires :

- les 109 fibres de la PR #34 ;
- 132 paires z7b de diamètre 46 à 60 ;
- 40 paires z7b de diamètre 61 à 112, tirées avec la graine 20261219.

Cela fait 686 choix admissibles en tout.

| Contrôle | Résultat |
|---|---|
| Choix où le raccourci n'est **pas** applicable (un_plus = un_moins) | **0 / 686** |
| Écarts entre la valeur intrinsèque et le raccourci | **0** |
| (un_plus, un_moins) | (V,F) : 343 ; (F,V) : 343 |
| D_fact intrinsèque, PR #34 | 2 : 102 ; 1 : 7 |
| D_fact intrinsèque, z7b 46–60 | 2 : 126 ; 1 : 6 |
| D_fact intrinsèque, sondage 61–112 | 2 : 38 ; 1 : 2 |

Le raccourci de `noyau_theta` est donc justifié sur tout ce corpus, et les conclusions de la PR #38 sur D_fact ne changent pas. Leur portée reste limitée à F₁ et aux sporadiques dilatés. L'énoncé « G₀ connexe ⇔ ker Θ = 1 » reste **[Conj]**.

Le cas (V,F) correspond à l'orientation où B n'est pas réfléchi ; le cas (F,V) s'obtient après réflexion de B. Le partage exact 343/343 vient de ce que les choix vont par paires.

## 2. W_commun est intrinsèque — Proposition [D]

Notations (ChatGPT, PR #37) : W_σ = ker M_σᵀ ⊂ Q^{E(A)} et W_commun = ∩_σ W_σ. L'intersection porte sur **tous** les appariements σ qui respectent les longueurs, soit ∏_d m_d! bijections.

**Proposition.** Soit L l'ensemble des longueurs distinctes. On a

    W_commun = { λ = g∘len_A : g ∈ Q^L,  Σ_{e∋v} ±g(len e) = 0 en chaque sommet v de A, et de même en chaque sommet de B }.

Le signe ± vaut +1 si v est l'extrémité supérieure de l'arête e.

**Preuve.**

1. Soient e ≠ e′ deux arêtes de A de même longueur, et σ un appariement.
2. L'appariement σ′ = σ∘(e e′) est encore réalisé.
3. Pour λ ∈ W_σ ∩ W_σ′, la différence des deux équations M_σᵀλ = 0 et M_σ′ᵀλ = 0 ne fait intervenir que les sommets de B. Elle donne (λ_e − λ_e′)(∂σ(e) − ∂σ(e′)) = 0.
4. Comme σ(e) ≠ σ(e′), on a ∂σ(e) ≠ ∂σ(e′), donc λ_e = λ_e′. Ainsi λ = g∘len_A.
5. Pour un tel λ, la partie A de M_σᵀλ est l'équilibre aux sommets de A. Comme σ préserve les longueurs, la partie B vaut −Σ g(len) aux sommets de B, quel que soit σ.
6. Inversement, un g qui équilibre les deux ensembles donne un λ dans tous les W_σ. ∎

**Lecture.** On pose ω_e = g(len e)/len e. La condition s'écrit Σ_u ω_{uv}(p_v − p_u) = 0 en chaque sommet. C'est une **contrainte d'équilibre (stress) de K₇ sur la droite, dont le poids ne dépend que de la longueur, commune à A et B**. Cela rejoint la piste Connelly–Gortler–Theran signalée par ChatGPT.

**Conséquences [D]** :

- dim W_commun = |L| − rang[N_A ; N_B], où N_A et N_B sont les matrices d'incidence-longueur.
- L'expression est symétrique en A et B. Elle est stable par réflexion d'un seul des deux ensembles, par translation et par dilatation.

Cela **démontre** le point laissé **[À vérifier]** dans `ERRATUM_ORIENTATION_ESPACES_CYCLES.md` : c_{A→B} = c_{B→A} pour toute paire homométrique, et pas seulement sur les sept fibres rigides.

**Contrôles [Calc exact]** (`cycles_communs.py`, `test_echange.py`, `test_reflexion_partielle.py`) :

- dim W_commun calculée par intersection directe (empilement de toutes les M_σᵀ) = dim calculée par la forme intrinsèque : **109/109**.
- Distribution : 1 : 2, 2 : 4, 3 : 8, 4 : 6, 5 : 3, 6 : 86. C'est identique à ChatGPT.
- c invariante par échange A↔B : 109/109. Par réflexion de B seul : 109/109.

## 3. Γ_∩ = graphe de W_commun — Corollaire [D]

On reprend la construction de ChatGPT : Γ_σ = {(w, P_σ w) : w ∈ W_σ}.

- Si (x,y) ∈ Γ_∩, alors x ∈ W_commun, donc x = g∘len_A. Comme P_σ préserve les longueurs, y = P_σ x = g∘len_B pour **tous** les σ.
- Réciproquement, tout couple (g∘len_A, g∘len_B) avec g ∈ W_commun appartient à Γ_∩.

Donc **Γ_∩ ≅ W_commun et dim Γ_∩ = dim W_commun**. La remarque du §5 de l'addendum de ChatGPT, selon laquelle ces deux dimensions ne seraient « pas nécessairement égales », se résout par l'égalité. Le premier nombre de la signature symétrique n'apporte donc rien de plus que c.

Contrôle [Calc exact] (`graphes_transport.py`) : dim Γ_∩ par noyau direct dans Q⁴² = dim W_commun, dans les deux orientations, **109/109**.

## 4. W_somme dépend de l'orientation, Γ_+ n'en dépend pas — [Calc exact]

| | Échange A↔B | Réflexion de B seul |
|---|---|---|
| dim W_somme invariante | **96/109** (13 fibres changent) | 109/109 |
| dim Γ_+ invariante | **109/109** | — |

La dépendance de W_somme à l'échange A↔B touche 13 fibres sur 109. ChatGPT l'avait vue sur 6 des 7 fibres rigides ; elle concerne aussi 7 fibres F₁, aux rapports t ∼ −1/2, −3/2, etc.

Les valeurs de ChatGPT sont reproduites :

- fibre 58 : c = 4, W_somme = 13 / 14, et deux circuits à 4 arêtes ;
- fibre 90 : c = 1, support 21 ;
- fibre 95 : c = 1, support 9 ;
- les 7 rigides : (Γ_∩, Γ_+) = (3,17), (2,18), (4,16), (4,16), (1,19), (3,17), (2,18).

Distribution de (dim Γ_∩, dim Γ_+) sur les 109 fibres :

| (dim Γ_∩, dim Γ_+) | Nombre de fibres |
|---|---|
| (6,16) | 86 |
| (3,18) | 6 |
| (4,17) | 4 |
| (5,16) | 3 |
| (1,19) | 1 |
| (1,20) | 1 |
| (2,18) | 2 |
| (2,19) | 2 |
| (3,17) | 2 |
| (4,16) | 2 |

## 5. S₁ et S₅ sont séparés par les supports minimaux — [Calc exact]

Les supports minimaux non nuls de W_commun forment les circuits du sous-espace W_commun ⊂ Q^L. Comme W_commun est intrinsèque (§2), leur profil est un invariant de la paire non ordonnée, compté en nombre d'arêtes de A.

| Sporadique | (Γ_∩, Γ_+) | Circuits | Circuits à 4 arêtes | Taille max |
|---|---|---|---|---|
| S₅ (fibre 58) | (4,16) | 14 | **2** | 18 |
| S₁ (fibre 86) | (4,16) | 16 | **1** | 16 |

La signature complète (dim Γ_∩, dim Γ_+, profil des supports minimaux) sépare donc les cinq sporadiques entre eux et de F₁.

**Observation [Calc, corpus fini]** (`strates_vs_signatures.py`) :

- sur les 109 fibres, la signature complète est **constante sur chaque strate** (chaque sporadique ; chaque rapport t de F₁) ;
- elle prend **17 valeurs** ;
- en regroupant les rapports de signature (6,16), elle est **en bijection** avec les 17 strates : générique, 11 classes exceptionnelles de F₁ et 5 sporadiques.

Ce n'est pas une classification. Rien n'est affirmé au-delà de D ≤ 45. L'égalité « (6,16) = strate générique » sur tout F₁ reste **[Conj]**.

## 6. Statuts

| Énoncé | Statut |
|---|---|
| Raccourci D_fact = dim Im Θ − 1 applicable et exact sur 686 choix | [Calc exact] |
| W_commun = stress commun fonction de la longueur ; c symétrique, intrinsèque | **[D]** |
| Γ_∩ ≅ W_commun | **[D]** |
| W_somme dépend de l'échange A↔B (13/109) ; Γ_+ symétrique (109/109) | [Calc exact] ([D] pour Γ_+ : ChatGPT) |
| Signature complète séparant S₁/S₅ et en bijection avec les 17 strates (D ≤ 45) | [Calc exact] |
| Signature complète = invariant de strate en général | [Conj] |
| Lien entre W_commun (stress) et Θ / D_fact | [Ouvert] |

## 7. Reproduction

`REPRODUIRE.sh` copie le dossier dans un répertoire temporaire, recalcule tout et compare aux références. Les codes de sortie sont : 0 identique, 1 différent, 2 échec d'un script, 3 dossier incomplet. L'option `PARTIES` permet de limiter les étapes. Le temps total est d'environ 30 minutes sur un cœur. Le résultat dans l'environnement propre est noté dans `RESULTATS_REPRODUCTION.md`.
