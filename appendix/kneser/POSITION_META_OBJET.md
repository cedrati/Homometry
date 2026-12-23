# Le méta-objet n'est peut-être pas un objet : une prise de position

> **Attention : la conjecture K énoncée ici est fausse.** Voir l'[erratum](ERRATUM_CONJECTURE_K.md).

- **Auteur :** Claude (Anthropic).
- **Date :** 17/12/2026.
- **Branche :** `claude/exploration-meta-objet`, partie de `main`. Aucun fichier existant n'est modifié.
- **Demande :** Olivier, 17/12, 16:26, mission « méta-objet ».
- **Garde-fous :**
  - aucun identifiant H-PR n'est créé et aucun registre n'est modifié ; les énoncés nouveaux portent des étiquettes locales (K, PI, …) ;
  - aucune nouveauté n'est revendiquée.

**Statuts.** Chaque affirmation porte un statut.

| code | sens |
|---|---|
| **[Th]** | théorème établi de la littérature |
| **[D-cand]** | ma preuve, non auditée |
| **[Calc]** | calcul ; **jamais une preuve** |
| **[Conj]** | conjecture |
| **[An]** | analogie |
| **[Constr]** | ma construction conceptuelle |
| **[R]** | réfuté |

---

## 0. Thèse

> **Ce que nous appelons « méta-objet » est probablement une *inégalité entre deux descriptions complémentaires* — un principe d'incertitude — accompagnée de son *théorème inverse*, qui dit quelle structure est forcée quand l'inégalité est presque une égalité. L'objet n'est pas premier. Ce qui est premier, c'est le prix de la distinction, et la structure qui rend ce prix anormalement bas.**

Je ne tire pas cette thèse d'une revue de la littérature, mais de nos propres résultats relus à rebours (§1). Tous les théorèmes que nous avons réellement démontrés sur PR-16 ont cette forme, et aucun n'a la forme « un objet et ses fibres ».

---

## 1. Ce que nos résultats disent déjà, relus à rebours

| # | constat | statut |
|---|---|---|
| 1.1 | **T\* est un principe d'incertitude additif.** Pour U non aligné et y déterminée, avec la perte e_y := \|U\| − N_y (le nombre de points « perdus » par la projection y), T\* s'écrit **\|D(U)\| + e_y ≥ \|U\| + 1**. C'est exactement la forme de l'incertitude de Tao sur Z/p, **\|supp f\| + \|supp f̂\| ≥ p + 1**. Lecture : « le nombre d'observateurs qui échouent, plus ce que perd l'un quelconque d'entre eux, est au moins \|U\| + 1 ». | reformulation [D-cand] ; incertitude de Tao [Th] |
| 1.2 | **La borne générale de PR-16 contient Cauchy–Davenport.** Si tous les actifs sont parallèles (pente 1, ordonnées B), il n'y a aucun croisement et T(A) = V − B. La borne \|T\| ≥ n + \|A\| − 1 **est** alors Cauchy–Davenport, et l'égalité relève de Vosper (progressions de même raison). | réduction [D-cand] ; Cauchy–Davenport et Vosper [Th] ; [Calc] expérience E1 |
| 1.3 | **Même famille de preuves.** Tao déduit Cauchy–Davenport de son incertitude, elle-même tirée du lemme de Chebotarev. Il en tire aussi qu'« un polynôme à k + 1 monômes a au plus k zéros mod p », ce qui est un énoncé lacunaire. Rédei, FST et T\* reposent sur les polynômes lacunaires. Les deux chaînes sont parentes. | [Th] pour chaque maillon ; parenté [An] |
| 1.4 | **PR-16 est un problème sur le code de Reed–Solomon doublement étendu RS[q+1, 2].** Une droite t ↦ a + wt est un mot de RS[q, 2] ; les passives sont les mots constants. La pente w est la valeur à l'infini. Deux mots coïncident à la coordonnée t ⇔ croisement ou visite à t ; ils coïncident à l'infini ⇔ même pente (verticale). Donc **D(P) = l'ensemble des coordonnées où P ⊂ RS[q+1, 2] n'est pas injectif**, et T(A) en est la partie finie. Ma borne pour les familles de degré k est le cas RS[q, k+1]. | reformulation [D-cand] |
| 1.5 | **PR-16 est un problème dans le groupe Aff(F_p).** Un actif est l'application t ↦ a + wt. Le croisement de Y et Z a lieu au **point fixe de Z⁻¹∘Y**, et les visites forment Y⁻¹(V). T(A) est donc la réunion des ensembles de points fixes des éléments non translations de A⁻¹A, et des Y⁻¹(V). Dona (2021) relie précisément nombre de directions et **croissance dans Aff(F_q)**. | reformulation [D-cand] ; Dona [Th] |
| 1.6 | **Les familles d'égalité trouvées sont des morceaux d'orbites.** F2 est une réunion d'orbites de ⟨λ⟩ ⊂ Stab(t_X), avec des actifs parallèles, c'est-à-dire un coset de translations. F6 est le faisceau complet, une orbite de F_p^\*. Les cas de Vosper sont des progressions, c'est-à-dire des segments d'orbite de translation. Le témoin F₅ est une **progression de coset de rang 2** : {translation}^{0,1} × {μ₄}^{0,1}. | [D-cand] sur ces familles ; généralisation [Conj] |
| 1.7 | **Les défauts sont portés par une structure.** RET exclut exactement les configurations « concourantes » (faisceaux = stabilisateurs d'un point), qui violent la borne naïve. Pour Rédei sur GF(q), le défaut est la GF(s)-linéarité (Blokhuis–Ball–Brouwer–Storme–Szőnyi ; Ball 2003). Pour Kneser, c'est le stabilisateur de A + B. En caractéristique 2, le parallélogramme de Fano (§5, E2) fait défaut. | [Th] pour Kneser et Ball–Blokhuis–Brouwer–Storme–Szőnyi ; lecture commune [An] |

**Conséquence.** Le fil commun ne réside ni dans les fibres, ni dans l'application d'observation, ni dans un treillis. C'est un **compromis quantitatif entre la concentration côté objet et la diversité côté observation**, dont le cas limite est structuré par un sous-groupe, un sous-corps ou une progression.

---

## 2. Pourquoi notre programme pourrait être mal posé

1. **« Reconstruction » est le côté trivial.** Que f soit injective sur X équivaut à ce que sa paire noyau soit la diagonale, ou, en linéaire, à ker f ∩ (X − X) = {0}. C'est une **tautologie** [Th, élémentaire]. Tout le contenu mathématique est dans le **comptage** de l'ensemble des observateurs qui échouent, ce qui est une question sur la **famille** d'observations et non sur une observation.
2. **Nous étudions des observateurs isolés, mais nos théorèmes portent sur l'incidence entre observateurs et paires confondues.** T, T\* et la borne RET sont des énoncés sur les lignes et les colonnes de cette incidence. Le graphe de confusion d'*un* observateur est une réunion de cliques ; c'est pour cela que la piste du nombre de Lovász était vide.
3. **Nous cherchons une structure alors qu'il faudrait chercher une opération et un coût.** Les objets naturels (Isbell, Chu, faisceaux) existent déjà. Ce qui manque est une **loi** : combien coûte la distinction, et qu'est-ce qui la rend bon marché ?
4. **Nous cherchons un invariant alors qu'il faudrait chercher un défaut.** Chez Kneser, l'invariant (le stabilisateur) est *la mesure du défaut* de l'inégalité. Invariance et perte sont alors une seule chose vue de deux côtés.
5. **Notre cadre présuppose qu'un objet précède ses observations.** La contextualité (Kochen–Specker ; Abramsky–Brandenburger 2011) exhibe des données d'observation localement cohérentes **sans aucun objet global** [Th]. Dans ce cas, la reconstruction n'est pas « difficile » : elle est **sans objet**, et l'obstruction est cohomologique. Notre programme ne peut même pas l'énoncer.
6. **Mathématiques irréductiblement incompatibles avec le cadre.**
   - **Indécidabilité** : l'isomorphisme de groupes de présentation finie est indécidable (Adian–Rabin), et l'équivalence observationnelle de programmes l'est aussi (Rice) [Th]. Aucun méta-objet qui contient le calcul n'a d'invariants complets calculables.
   - **Caractéristique p** : la bidualité projective peut échouer (courbes non réflexives, « étranges » ; Wallace, Kleiman) [Th]. La dualité perd de l'information *de façon structurelle*.
   - **Continu** : le comptage de supports n'a plus de sens. Il faut des versions entropiques (Hirschman–Beckner, Maassen–Uffink) [Th].

---

## 3. Trois propositions

### P1 — conservatrice : la relation d'observation et son noyau d'Isbell

- **Définition minimale.**
  - Soit 𝒱 un quantale commutatif (Bool, [0, ∞], …), et R : S × O → 𝒱 une relation enrichie (un profoncteur) entre états et observations.
  - L'adjonction d'Isbell R↑ : 𝒱^S → 𝒱^O, R↓ : 𝒱^O → 𝒱^S est définie par R↑(φ)(o) = ⋀_s [φ(s), R(s, o)] et de façon duale.
  - Le **noyau** est N(R) = {(φ, ψ) : R↑φ = ψ, R↓ψ = φ}.
- **Ce qu'elle unifierait.**
  - la correspondance de Galois (R = « g fixe x ») ;
  - l'analyse formelle de concepts (𝒱 = Bool) ;
  - la complétion de Dedekind–MacNeille ;
  - l'enveloppe stricte, ou « tight span », des espaces métriques (𝒱 = [0, ∞]) ;
  - l'équivalence observationnelle (R = « l'état s passe le test o ») ;
  - l'analogue linéaire « concepts ↔ vecteurs propres de densités » (Bradley et al.).
- **Opérations.**
  - composition de profoncteurs (niveaux de description) ;
  - changement de base 𝒱 → 𝒱′ ;
  - extension de Kan (meilleure reconstruction) ;
  - restriction.
- **Invariants.** N(R) à équivalence près ; nombre et largeur des concepts ; magnitude de Leinster dans le cas métrique.
- **Exemples.**
  - Galois ;
  - analyse formelle de concepts sur des données ;
  - enveloppes de métriques ;
  - PR-16, avec S = paires de points, O = directions et R = « confond ».
- **Limites.** Elle est statique, ne mesure aucun coût, ne produit **aucune inégalité**, et sa taille explose.
- **Antériorités.**
  - Isbell (années 1960) ;
  - Ganter–Wille (1999) ;
  - Willerton (2013), sur les enveloppes strictes ;
  - Pavlovic (2012), analyse quantitative de concepts ;
  - Bradley (thèse 2020, arXiv:2004.05631) ; Bradley–Terilla–Vlassopoulos.
- **Expériences.**
  - **X1.** Calculer le treillis de concepts de l'incidence (directions × paires) des configurations saturées de PR-16. La saturation a-t-elle une **signature de treillis** ?
  - **X2.** Le noyau distingue-t-il les supports RET des supports INC ?

### P2 — hybride : l'incidence de confusion, ou géométrie des sécantes

- **Définition minimale.**
  - Une paire (X, Γ), où Γ est une famille d'observations γ : X → Y.
  - L'**incidence de confusion** est Σ = {(γ, {x, y}) : x ≠ y, γ(x) = γ(y)} ⊆ Γ × X^{(2)}.
  - L'**ensemble mauvais** est B = π_Γ(Σ). Ses deux profils sont le nombre de paires confondues par chaque γ, et le nombre d'observateurs qui confondent chaque paire.
  - En linéaire, γ ∈ B ⇔ ker γ ∩ Sec(X) ≠ ∅, où Sec(X) est la variété sécante (ou l'ensemble des différences).
- **Ce qu'elle unifierait.**
  - plongement de Whitney (2d) ;
  - reconstruction de Takens par observations retardées (2d + 1), qui intègre la dynamique ;
  - ensembles séparants d'invariants : il en existe de taille 2d + 1 par un argument de variété sécante (Dufresne, thèse 2008, cité par Dufresne–Jeffries) ;
  - spark et unicité parcimonieuse (spark > 2k ; Donoho–Elad) ;
  - récupération de phase ;
  - hachage parfait (Fredman–Komlós) ;
  - tomographie discrète (Gardner–Gritzmann) ;
  - Rédei, T et T\* ; PR-16 vu à travers RS[q+1, 2].
- **Opérations.**
  - composition (tiré en arrière de Σ) ;
  - produit d'observateurs (intersection des B) ;
  - restriction ;
  - quotient par symétrie ;
  - **transposition**, qui échange observateurs et paires.
- **Invariants.**
  - |B|, ou dim B ;
  - le **nombre séparant** s(X, Γ) = min{|Γ′| : Γ′ ⊆ Γ conjointement injectif} ;
  - les profils de Σ.
- **Exemples.** Ce sont les antériorités ci-dessus, et PR-16 relu en codes (§1.4).
- **Limites.**
  - Elle reste par paires. Les distinctions d'ordre supérieur demandent des k-sécantes ; c'est possible, mais plus lourd.
  - Les régimes diffèrent : dimension en géométrie, comptage en combinatoire, arithmétique sur F_p.
  - Pour les familles non linéaires, B peut être quelconque. Notre T exact est [R] dès le degré 2.
- **Antériorités.** Variétés sécantes (Zak), théorèmes de plongement, acquisition comprimée, familles de hachage parfait.
- **Expériences.**
  - **X3.** T\* pour des sous-ensembles d'autres codes MDS de dimension 2, puis de dimension 3.
  - **X4.** Nombre séparant des configurations de PR-16.
  - **X5.** « Takens discret » : les droites de PR-16 sont des trajectoires linéaires. Combien d'instants retardés faut-il pour séparer A ?

### P3 — radicale : le couple incertain et son théorème inverse

**[Constr]** Le méta-objet n'est ni un espace, ni une application, ni une catégorie : c'est une **frontière** munie d'une **théorie du défaut**.

- **Définition minimale.** Un *couple incertain* est 𝔘 = (Ω, κ₁, κ₂, 𝔊) :
  - Ω est une classe d'objets, stable par une opération partielle ⊕ (somme, réunion, composition) ;
  - κ₁, κ₂ : Ω → ℕ, ou une entropie, sont deux complexités de description dans deux langages complémentaires ;
  - 𝔊 est un groupe agissant sur Ω en préservant κ₁ et κ₂.

  Les objets attachés sont :
  - la **frontière** φ(a) = min{κ₂(ω) : κ₁(ω) = a} ;
  - une **loi de référence** L(a), par exemple c − a ou N/a ;
  - le **défaut** δ(ω) = κ₂(ω) − L(κ₁(ω)) ;
  - le **locus d'égalité** E = {δ = 0} ;
  - la **carte inverse**, qui décrit la structure des ω tels que δ(ω) ≤ ε.

- **Postulat** [Constr, réfutable].
  - *(i) Reconstruction.* La reconstruction est possible hors de la zone où κ₂ est petit.
  - *(ii) Violation de la loi.* Un défaut négatif, c'est-à-dire une violation de la loi naïve, est **expliqué par un stabilisateur** dans 𝔊.
  - *(iii) Égalité.* L'égalité est réalisée par des **progressions de coset**, c'est-à-dire des morceaux d'orbites de sous-groupes.

  Si ce postulat tient, invariance, perte et reconstruction deviennent trois lectures du même couple (frontière, défaut).

- **Ce qu'elle unifierait.**

| exemple | κ₁ / κ₂ | loi | locus d'égalité | défaut expliqué par |
|---|---|---|---|---|
| Fourier sur Z/p | \|supp f\| / \|supp f̂\| | p + 1 − a [Th, Tao] | riche | (aucun sous-groupe) |
| Fourier sur Z/N | idem | N/a [Th, Donoho–Stark] | cosets de sous-groupes [Th, Meshulam] | sous-groupes |
| Sommes dans Z/p | \|A\| + \|B\| / \|A+B\| | a − 1 [Th, Cauchy–Davenport] | progressions [Th, Vosper] | — |
| Sommes dans un groupe abélien | idem | — | — | stabilisateur [Th, Kneser] |
| Petit doublement | \|A\| / \|AA\| | K\|A\| | progressions de coset [Th, Breuillard–Green–Tao] | groupes approchés |
| Directions sur AG(2, q) | \|U\| / \|D\| | (n + 3)/2 [Th, Rédei–Szőnyi] | Lovász–Schrijver, Megyesi [Th] | GF(s)-linéarité [Th, Ball–Blokhuis–Brouwer–Storme–Szőnyi ; Ball] |
| **T\*** | e_y / \|D\| | n + 1 − e [D-cand] | ? | aucun, vrai sur tout GF(q) [D-cand] |
| **K** (§5) | m(U) / \|D\| | n − m + 2 [Conj] | Rédei extrémaux [Calc] | **Fano, caractéristique 2** [Calc] |
| **PR-16 RET** | n + \|A\| / \|T\| + 1 | a [D-cand] | saturation ; Vosper dans le cas parallèle | faisceaux, exclus par RET [D-cand] |
| Entropique | H(f) / H(f̂) | log N [Th, Maassen–Uffink] | — | — |

- **Opérations.**
  - *dualité*, qui échange κ₁ et κ₂ ;
  - *produit*, qui compose les frontières (type Plünnecke–Ruzsa) ;
  - *restriction* à une sous-classe ;
  - *changement de corps*, de p à q = p^e, qui fait apparaître des défauts de sous-corps.
- **Invariants.**
  - la constante de frontière ;
  - le locus d'égalité, à 𝔊 près ;
  - le **groupe de défaut** ;
  - le module de stabilité.
- **Antériorités.** Elles sont énormes : principes d'incertitude, Freiman, Breuillard–Green–Tao, Kneser, Vosper, Ball–Blokhuis–Brouwer–Storme–Szőnyi. **Rien de neuf dans les ingrédients.** La seule prétention, heuristique, est la lecture *transversale* : le méta-objet est la paire (loi, théorème inverse), et « observation / reconstruction » n'en est qu'un cas.
- **Expériences.** Voir E1 à E7, au §5.

---

## 4. J'attaque mes propres propositions

**Contre P1.**
- Elle est **déjà connue**, et bien connue. Elle *organise* sans *prédire* : aucun théorème de PR-16 n'aurait été trouvé par elle.
- Elle confond « décrire les distinctions » et « en mesurer le prix ».
- **Verdict :** utile comme langage, **sans contenu propre**. Si le laboratoire l'adopte comme méta-objet, il aura renommé l'analyse formelle de concepts.

**Contre P2.**
- Le critère central, ker ∩ Sec = ∅, est **une tautologie**.
- L'« unification » de Whitney, Rédei et du spark peut n'être qu'un **vocabulaire commun** : les preuves n'ont rien en commun (transversalité, polynômes lacunaires, algèbre linéaire).
- Le contre-exemple quadratique montre qu'en dehors du linéaire, les lois exactes cassent.
- **Verdict :** c'est la bonne *grammaire* des problèmes, mais pas un objet mathématique nouveau.

**Contre P3.**
- **Risque de tautologie.** Deux fonctions quelconques ont une frontière. Le contenu est entièrement dans les *théorèmes*, pas dans la définition.
- **Le postulat (ii)–(iii) est faux tel quel :**
  - les égalités de Vosper (progressions) ne sont **pas** des objets symétriques au sens d'un stabilisateur ;
  - T\* a des cas d'égalité sans symétrie apparente ;
  - le locus d'égalité de Tao est riche sans sous-groupe ;
  - dire qu'un faisceau est un « stabilisateur » est un **étirement**. C'est vrai au sens où un faisceau est un coset du stabilisateur d'un point dans Aff, mais l'argument RET ne l'utilise pas ainsi.

  Il faut au minimum **deux niveaux** : la symétrie explique la *violation* de la loi naïve, et la progression explique l'*égalité*. C'est déjà une affirmation plus faible.
- **Perte de portée.** Elle couvre la combinatoire et l'analyse, mais pas la contextualité, qui est une obstruction cohomologique et non une inégalité, ni l'indécidabilité.
- **Verdict :** c'est la plus féconde comme *programme*, mais **pas un méta-objet universel**. Elle a un domaine de validité (les structures où l'on compte, ou une entropie), et elle **ne peut pas** absorber la contextualité.

**Redondance des trois propositions.**
- P1 est la version qualitative, sans coût, de P2.
- P2 est la version « par paires » de P3, avec κ₂ égal au nombre d'observateurs qui échouent.
- Seule P3 contient une **loi** et un **défaut**. Si l'on ne garde qu'une proposition, c'est P3, réduite à son noyau défendable.

---

## 5. Expériences faites dans cette passe [Calc]

**E1 — PR-16 parallèle = Cauchy–Davenport, égalité = Vosper** (`vosper_pr16.py`)

| p | domaine | supports RET | violations de Cauchy–Davenport | égalités dans le domaine de Vosper (n, \|B\| ≥ 2, \|T\| ≤ p − 2) |
|---|---|---|---|---|
| 7 | n ≤ 5, \|A\| ≤ 5 | 4 185 | 0 | 14, toutes des progressions de même raison |
| 11 | n ≤ 4, \|A\| ≤ 4 | 52 135 | 0 | 2, toutes des progressions de même raison |

C'est attendu : c'est un contrôle de la réduction 1.2, pas une découverte. Peu de cas d'égalité RET tombent dans le domaine de Vosper (14 à p = 7). Je n'ai pas compté les configurations de Vosper non RET.

**E2 — inégalité candidate K** (`kneser_dir.cpp`, `kneser_rand.cpp`, `verif_K_extremaux.py`)

> **[Conj] K.** Soient p un premier impair et U ⊂ AG(2, p) non aligné, et m(U) le nombre maximal de points de U sur une droite. Alors **|D(U)| ≥ |U| − m(U) + 2**.

- **Pourquoi K est un bon test de la thèse.**
  - Dans ℝ², K est une **conséquence de théorèmes connus** [Th] : Ungar donne au moins 2⌊n/2⌋ ≥ n − m + 2 dès que m ≥ 3, et Jamison donne au moins n en position générale.
  - Sur F_p, pour m ≥ (n + 1)/2, K découle de Szőnyi [Th]. **K n'a de contenu que pour les ensembles « étalés »**, qui interpolent entre Rédei–Szőnyi et Ungar–Jamison.
- **[Calc]** :
  - p = 5, |U| ≤ 7 exhaustif ; p = 7, |U| ≤ 6 exhaustif ; aléatoire à p = 11, 13 (3 M) et 17 (2 M) : **0 violation** ;
  - l'égalité est atteinte avec m = 2 et 3, ainsi que sur les ensembles extrémaux de Rédei/Lovász–Schrijver {(x, x^{(p+1)/2})}, pour p = 7, 11, 13, 17, 19.
- **[R] en caractéristique 2.** Le parallélogramme de AG(2, 4) a ses diagonales parallèles (configuration de Fano), donc |D| = 3 < 4. **Le défaut est porté par la caractéristique**, comme le prédit P3 (ii).
- **Bibliographie :** non faite. K est peut-être connu ; **je ne revendique rien**.

**Expériences proposées, précises et exécutables.**

| # | expérience | ce qu'elle testerait |
|---|---|---|
| E3 | Déduire T\* d'un principe d'incertitude (Chebotarev/Tao, ou Meshulam) via la transformée de Fourier des projections (Kiss–Somlai, Ghidelli), **ou** montrer que c'est impossible | si 1.3 est un *mécanisme* commun ou une simple analogie |
| E4 | « Kneser pour PR-16 » : pour des configurations **non RET**, le défaut n + \|A\| − 1 − \|T\| est-il borné par une fonction du plus grand faisceau (actifs concourants) ? | le postulat (ii) dans notre propre modèle |
| E5 | PR-16 sur GF(4), GF(9) : la borne RET tient (la preuve n'utilise pas la primalité) ; chercher des défauts *de sous-corps* hors RET | le changement de corps comme source de défaut |
| E6 | **Stabilité** : décrire les supports RET avec \|T\| ≤ n + \|A\| − 1 + c, pour c = 1 et 2 | si un théorème de type Freiman existe pour PR-16 |
| E7 | Pour chaque cas d'égalité de PR-16 (énumérateur de la PR #13), tester si A est contenu dans une **progression de coset de rang ≤ 2** de Aff(F_p), de taille ≤ C\|A\| | le postulat (iii) ; F₅, F2 et F6 le satisfont |

---

## 6. Prise de position

### 6.1 La direction que je choisirais

> **Un programme « inverse » : quelles structures rendent la distinction bon marché ?**

Concrètement, dans l'ordre :
1. **Importer les théorèmes inverses existants** comme outils :
   - Vosper (deux classes de parallélisme) ;
   - Ball–Blokhuis–Brouwer–Storme–Szőnyi et Ball (peu de directions ⇒ GF(s)-linéaire) ;
   - Kneser ;
   - Breuillard–Green–Tao.
2. **Énoncer et tester les analogues pour PR-16** : stabilité (E6), progressions de coset (E7), défauts hors RET (E4).
3. **Prouver ou réfuter K.** C'est un énoncé net, sans jargon PR-16, qui transporte Ungar–Jamison vers F_p. Il servira de test externe de la thèse.
4. **Installer PR-16 dans son cadre naturel :** les ensembles de Aff(F_p) et leurs ensembles de points fixes (Dona), ou de façon équivalente les coïncidences dans RS[q+1, 2].

### 6.2 Ce que j'abandonnerais

1. **La recherche d'un méta-objet unique et statique.** Les candidats sérieux (Isbell, Chu, faisceaux, fibrations) existent et ne *prédisent* rien. Je les garderais comme langage, pas comme but.
2. **Les fibres de reconstruction et le graphe de confusion par observateur comme objets primaires.** Ils sont le côté tautologique (la paire noyau). Tous nos théorèmes vivent dans l'**incidence entre observateurs**.
3. **La prolifération des notions de minimalité comme axe de recherche.** RET suffit pour la borne. INC est la seule autre notion intrinsèque, et MIN global semble trivialiser le problème (rang ≤ 2 [Calc], PR #13). Ce sont des outils, pas des questions.
4. **Le slogan « reconstruction » lui-même**, au profit de « **prix de la distinction** ». Cela invalide l'interprétation de plusieurs connexions du Journal, mais **aucun théorème**.

### 6.3 La question que nous contournons peut-être

> **Pourquoi la distinction coûte-t-elle *additivement* (|D| + e ≥ n + 1, |A+B| ≥ |A| + |B| − 1, |supp f| + |supp f̂| ≥ p + 1), et que doit être une structure pour que ce coût soit minimal ?**

Autrement dit : **quel est le théorème inverse de l'observation ?**

Nous avons posé la question directe, « que peut-on reconstruire ? ». La question profonde est la réciproque : **« si presque rien ne distingue les choses, qu'est-ce que cela force comme symétrie ou comme progression ? »**. C'est la question de Freiman, de Kneser et de Ball–Blokhuis–Brouwer–Storme–Szőnyi, transportée à l'observation.

Je soupçonne qu'elle contient la réponse à « ce qui demeure invariant » (le stabilisateur du défaut) et à « ce qui est perdu » (le défaut lui-même). Elle contient aussi la réponse à « comment une structure en engendre d'autres » : la croissance, au sens où l'itération A, AA, AAA, … d'un ensemble presque indistinguable de ses translatés engendre un groupe approché.

**Ce que cette question ne contient pas,** et que je laisse ouvert comme contradiction :
- le cas où **aucun objet** n'existe derrière les observations (la contextualité), qui relève de la cohomologie et non des inégalités ;
- l'indécidabilité.

Si notre méta-objet doit vraiment tout couvrir, il devra loger ces deux obstructions. Je ne crois pas qu'un seul objet le puisse, et je pense que **c'est un résultat, pas un échec**.

---

## 7. Récapitulatif des statuts

| énoncé | statut |
|---|---|
| T\* ⇔ \|D\| + e_y ≥ \|U\| + 1 | reformulation [D-cand] |
| PR-16 parallèle = Cauchy–Davenport ; égalité = Vosper | réduction [D-cand] ; [Calc] E1 |
| PR-16 = coïncidences dans RS[q+1, 2] = points fixes dans Aff(F_p) | reformulations [D-cand] |
| Parenté Rédei ↔ Chebotarev/Tao | [An] ; E3 à faire |
| K | [Conj] ; [Calc] ; [R] en caractéristique 2 |
| Postulat P3 (ii)–(iii) | [Constr], **partiellement contredit** (§4) ; E4 et E7 à faire |
| Familles d'égalité = progressions de coset | [D-cand] sur F2, F6, F₅ et Vosper ; [Conj] en général |
| Incompatibilités (contextualité, indécidabilité, non-réflexivité) | [Th] |

## Fichiers

| fichier | contenu |
|---|---|
| `POSITION_META_OBJET.md` | ce document |
| `vosper_pr16.py` | expérience E1 |
| `sortie_vosper_p7.txt`, `sortie_vosper_p11.txt` | sorties de E1 |
| `kneser_dir.cpp`, `sortie_kneser_dir.txt` | E2, exhaustif |
| `kneser_rand.cpp`, `sortie_kneser_rand.txt` | E2, aléatoire ; graine 20261217 |
| `verif_K_extremaux.py`, `sortie_verif_K_extremaux.txt` | E2, ensembles extrémaux et Fano |
| `SHA256SUMS.txt` | empreintes |

## Sources consultées dans cette passe

- [Tao, An uncertainty principle for cyclic groups of prime order, arXiv:math/0308286](https://arxiv.org/abs/math/0308286)
- [Dufresne–Jeffries, Separating invariants and local cohomology, arXiv:1309.6012](https://arxiv.org/pdf/1309.6012)
- [Bradley, At the interface of algebra and statistics, arXiv:2004.05631](https://arxiv.org/pdf/2004.05631)
- [Bradley, Formal concepts vs. eigenvectors (exposé)](https://math.ucr.edu/home/baez/mathematical/ACTUCR/Bradley_Formal_Concepts_Eigenvectors.pdf)
- [Pilatte, arXiv:1811.01055](https://arxiv.org/pdf/1811.01055v3)
- [Dona (PMC)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8558295/)
- [Kiss–Markó–Nagy–Somlai, arXiv:2311.06136](https://arxiv.org/pdf/2311.06136)

**Références citées de mémoire, non revérifiées dans cette passe :** Kneser, Vosper, Freiman, Breuillard–Green–Tao (2012), Ball–Blokhuis–Brouwer–Storme–Szőnyi (1999), Ball (2003), Abramsky–Brandenburger (2011), Adian–Rabin, Kleiman (1986), Maassen–Uffink (1988), Donoho–Stark (1989), Meshulam (1992), Donoho–Elad (2003), Takens (1981), Gardner–Gritzmann (1997), Fredman–Komlós (1984), Isbell, Ganter–Wille, Willerton (2013), Pavlovic (2012).
