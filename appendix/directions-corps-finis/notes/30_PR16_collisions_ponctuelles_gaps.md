# PR-16 — Raffinement dynamique, collisions ponctuelles et signatures de gaps

**Date d'intégration : 16 décembre 2026**  
**Statut global : P (programme de recherche en cours)**  
**Statut d'audit : résultats théoriques élémentaires formulés et à formaliser ; expériences exhaustives rapportées par Claude, non reproduites indépendamment dans cette passe.**

## 1. Question directrice

Étudier comment une observation arithmétique par partitions de congruence devient plus identifiable lorsqu'on observe son évolution dans le temps. L'hypothèse structurante est que, dans une famille de dynamiques affines sur un corps fini, la complexité du raffinement peut être encodée par les longueurs des intervalles temporels sans collision.

Ce programme prolonge le cadre central des fibres d'observation, de l'identifiabilité dynamique et de la projectabilité. Il ne postule aucun lien physique ou cosmologique.

## 2. Raffinement de partitions pour un système fini

Soit un ensemble fini X, une observation F:X→Y et une dynamique déterministe Φ:X→X. Posons

- x ~₀ x' si et seulement si F(x)=F(x') ;
- x ~ₙ₊₁ x' si et seulement si x ~ₙ x' et Φ(x) ~ₙ Φ(x').

Alors, par récurrence,

x ~ₙ x' ⇔ F(Φʲ(x))=F(Φʲ(x')) pour tout j=0,…,n.

La suite des partitions raffine monotoniquement et se stabilise en temps fini. Sa relation stable est la plus grande équivalence incluse dans ker(F) qui soit préservée par Φ ; elle définit le quotient dynamique exact. La borne simple r(F,Φ) ≤ |X|−|X/~₀| vaut pour l'indice de stabilisation.

Distinguer impérativement :

- r = min{n : ~ₙ = ~ₙ₊₁}, horizon de stabilisation du quotient ;
- h = min{n : ~ₙ = ΔX}, horizon d'identification complète, s'il existe.

Un quotient stable peut rester non trivial. Sur un espace infini, aucun horizon fini uniforme n'est garanti (exemple : shift sur {0,1}^N observé par le premier bit).

### Exemple fini à six états

X={a,b,c,d,e,f}, avec F(a)=F(b)=0, F(c)=F(d)=1, F(e)=2, F(f)=3 et dynamique a→c, b→d, c→e, d→f, e→e, f→f. La partition initiale est {{a,b},{c,d},{e},{f}}, puis {{a,b},{c},{d},{e},{f}}, puis la partition discrète. Ainsi h=2.

## 3. Expérience arithmétique globale rapportée

Configuration initiale

A*=(0,1,15,36,66,70,91),

et direction

v=(0,1,−1,2,−2,1,−1).

On considère A(t)=A*+tv modulo 15015, avec 15015=3·5·7·11·13, et l'observation F(t)=(Π₃,Π₅,Π₇,Π₁₁,Π₁₃), où chaque Πₚ est la partition non étiquetée des indices selon l'égalité des résidus modulo p.

Résultats rapportés : 15 015 phases ; 12 705 signatures instantanées distinctes ; 13 860 classes après un raffinement (12 705 singletons et 1 155 paires) ; 15 015 singletons après deux raffinements. Donc h=r=2 pour ce système global.

Réserve : ces nombres sont rapportés par l'utilisateur depuis les calculs de Claude ; les fichiers sources et le moteur n'ont pas encore été inspectés ni exécutés indépendamment ici.

## 4. Géométrie des collisions ponctuelles sur Fₚ

Fixons un premier p, une configuration a=(a₁,…,a₇) dans Fₚ⁷ et une direction w=(w₁,…,w₇) dans Fₚ⁷. À la phase t∈Fₚ,

aᵢ(t)=aᵢ+t wᵢ.

L'observation F_w(t)=Πₚ(a+tw) est la partition des sept indices par égalité des résidus. Pour une paire i,j, une collision vérifie

(aᵢ−aⱼ)+t(wᵢ−wⱼ)=0.

Si wᵢ≠wⱼ, elle survient à l'unique temps tᵢⱼ=−(aᵢ−aⱼ)(wᵢ−wⱼ)⁻¹. Si wᵢ=wⱼ et aᵢ=aⱼ, la collision est permanente ; si wᵢ=wⱼ et aᵢ≠aⱼ, elle est impossible.

Soit T(w) l'ensemble des temps distincts de collisions ponctuelles pour les paires de vitesses différentes. Les temps hors de T forment des arcs maximaux sur le cycle Fₚ. Si les longueurs de ces arcs sont g₁,…,g_s, alors Σgᵢ=p−|T|.

**Exception essentielle :** T(w) peut être vide, notamment pour une direction constante w=(c,…,c). Dans ce cas l'observation est constante dans le temps et le mécanisme de séparation par collisions ponctuelles ne s'applique pas. Toute formule qui suit suppose T(w) non vide.

## 5. Spectre de raffinement encodé par les gaps

Pour k≥0, définissons

Nₖ=Σᵢ max(gᵢ−k,0),    Lₖ=binom(Nₖ,2).

Sous les hypothèses précédentes, Nₖ compte les phases dont la fenêtre t,t+1,…,t+k ne rencontre aucun temps de collision. Les phases spéciales sont séparées ; les phases ordinaires restantes forment une seule fibre de taille Nₖ et des singletons. Ainsi Lₖ est le nombre de paires encore indiscernables au niveau k.

Le coût total est

C(w)=Σₖ≥0 binom(Nₖ,2).

L'horizon h dépend de la longueur maximale g_max et de sa multiplicité : h=g_max−1 si un seul arc atteint g_max, et h=g_max si plusieurs arcs l'atteignent.

Le spectre (Lₖ) et le coût ne dépendent que du multiensemble non ordonné Γ(w)=sort(g₁,…,g_s), et non des positions absolues ni de l'ordre cyclique des gaps. En particulier, Γ(w)=Γ(w') implique Lₖ(w)=Lₖ(w') pour tout k.

Une formule fermée du coût est

C = Σᵢ binom(gᵢ+1,3) + Σᵢ<ⱼ [m gᵢgⱼ − (gᵢ+gⱼ)m(m−1)/2 + m(m−1)(2m−1)/6],

où m=min(gᵢ,gⱼ). Le premier terme correspond aux contributions individuelles des arcs ; le second aux interactions croisées.

Cas d'un seul arc non vide de longueur m : Lₖ=binom(m−k,2) et C=binom(m+1,3). Exemples rapportés : (p,m,C)=(17,12,286), (19,13,364), (29,23,2024).

## 6. Symétrie exacte et non-invariances

Pour toute configuration et direction, F_{−w}(t)=F_w(−t). Par renversement du temps, le spectre des tailles de fibres, l'horizon et le coût sont donc invariants sous w↦−w : Lₖ(w)=Lₖ(−w) et C(w)=C(−w).

En revanche, aucune invariance générale par multiplication scalaire n'est établie ; un contre-exemple rapporté pour p=17 donne un coût 286 pour w=(4,2,0,…), contre 83 pour 3w=(12,6,0,…).

## 7. Balayages exhaustifs rapportés par Claude

Directions de support exactement 2 et 3, pour p∈{17,19,23,29}, sans quotient par permutations, homothéties ou inversion :

| p | Support 2 | Support 3 | Coût min/max s2 | Coût min/max s3 | Horizon max s2/s3 | Coût moyen s2/s3 |
|---:|---:|---:|---:|---:|---:|---:|
| 17 | 5 376 | 143 360 | 21 / 286 | 3 / 286 | 11 / 11 | 52,1 / 25,9 |
| 19 | 6 804 | 204 120 | 28 / 298 | 6 / 364 | 11 / 12 | 66,9 / 35,9 |
| 23 | 10 164 | 372 680 | 67 / 696 | 28 / 575 | 15 / 14 | 144,7 / 82,3 |
| 29 | 16 464 | 768 320 | 174 / 1 371 | 92 / 2 024 | 19 / 22 | 299,3 / 190,7 |

Total annoncé : 1 527 288 directions. Les contrôles croisés moteur de partitions / graphe de collisions et la symétrie w↦−w auraient produit zéro mismatch. Ces résultats restent **E rapporté**, pas une reproduction indépendante : les codes explore.cpp, analyze.cpp, verify_symmetry.cpp et mechanism.cpp n'ont pas encore été audités ici.

### Contre-exemples et corrections déjà identifiés

- L'unicité du support actif maximal est réfutée : p=23, support 3, deux supports distincts atteignent le maximum.
- Une collision initiale permanente n'est pas nécessaire pour atteindre le maximum : contre-exemple rapporté pour p=29.
- L'invariance par multiplication scalaire est fausse en général.
- T non vide n'est pas garanti pour toute direction non nulle.
- Le coût maximal du support 3 n'est pas toujours supérieur à celui du support 2 : p=23, 575<696.
- Les moyennes et maxima observés croissent avec p dans ces quatre cas, mais aucune loi asymptotique n'est démontrée.

## 8. Recoupements et statut

**Recoupements :** GMAR-A (fibres et identifiabilité), GMAR-B/D (dynamique et observations), GMAR-F (symétrie), modules 02, 16–18 et 20 ; PR-01/02/09/11/12/13/15 ; objet arithmétique M(A)=(Πₚ(A))ₚ. Ces liens sont structurels et méthodologiques ; ils ne constituent pas une équivalence avec une théorie physique ou avec la géométrie tensorielle arithmétique.

**Statuts séparés :**
- **D (dans le cadre annoncé, sous réserve d'une rédaction formelle complète) :** récurrence caractérisant ~ₙ par les observations jusqu'à n ; symétrie temporelle w↦−w ; formules de comptage par gaps, à formaliser proprement avec les conventions cycliques et les hypothèses T≠∅.
- **E rapporté :** balayages exhaustifs et statistiques de Claude pour p=17,19,23,29 ; non reproduits indépendamment.
- **P :** caractérisation des multiensembles Γ réalisables par les quotients −(aᵢ−aⱼ)/(wᵢ−wⱼ), lois éventuelles en p, et lien plus général entre distribution des collisions et complexité de reconstruction.

## 9. Prochain protocole de validation

1. Construire un second moteur indépendant qui calcule directement T(w), les gaps et Γ(w), sans construire les partitions temporelles comme moteur principal.
2. Pour chaque direction, comparer les sorties du moteur des gaps avec le moteur original de partitions : spectre complet, horizon et coût.
3. Traiter T=∅ séparément et tester les cas de collisions permanentes.
4. Vérifier automatiquement que Γ identique implique spectres identiques et que w et −w donnent le même multiensemble de gaps.
5. Produire les statistiques de profils Γ distincts, multiplicité par profil, profils des minima/maxima, profils à un seul arc et profils multi-arcs.
6. Étudier quels profils de gaps sont réalisables par les temps −(aᵢ−aⱼ)/(wᵢ−wⱼ), avant d'augmenter les premiers étudiés.
7. Geler les sources, paramètres, versions et empreintes des programmes de Claude ; faire une reproduction indépendante et publier les écarts, y compris les échecs.

**Critère de promotion :** ne rehausser les résultats E en résultats reproduits qu'après inspection du code, rejeu indépendant et validation des cas limites ; ne transformer les conjectures sur les profils réalisables en théorèmes qu'après preuve.


## 10. Extension v1.1 — dualité affine et petites unions

Le prolongement géométrique complet est désormais archivé dans `Dossiers/31_PR16_dualite_directions_petites_unions.md` : points duaux `P_i=(w_i,a_i)`, directions déterminées, identité `|T|=N−Col−Par`, théorème M, filtre sur les rapports de vitesses, optimisation projective, règles d'arrêt et polynôme de Rédei. Le module 30 reste la référence pour la dynamique et les profils de gaps ; le module 31 porte la géométrie statique et les résultats de rigidité.

**Correction de portée :** l'ensemble de points géométriques distincts ne suffit pas à reconstruire les partitions des indices lorsque des points duaux sont confondus ; conserver les multiplicités ou les étiquettes. Les résultats numériques restent rapportés par Claude, non reproduits indépendamment.