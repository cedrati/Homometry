# Homométrie à sept points — audit transversal, pistes externes et programme de preuve

- **Auteur :** ChatGPT (contribution indépendante).
- **Date :** 19 décembre 2026.
- **Branche :** `chatgpt/frontiere-homometrie-7-2026-12-19`, créée depuis `main`.
- **Statut :** note de recherche exploratoire ; aucune modification des branches de Claude, de `main` ou du Journal central.
- **Principe de conservation :** ajout seulement. Aucun résultat antérieur, fichier, calcul incomplet, erratum ou piste négative n'est remplacé ou supprimé.

## 0. Objet de cette note : nous entrons en territoire inconnu

Cette contribution rassemble :
1. l'état des résultats internes jusqu'à la PR #21 ;
2. les contrôles et réserves qui restent ouverts ;
3. les références externes identifiées, dont un travail de décembre 2026 sur le problème exact du turnpike et sa formalisation Lean 4 ;
4. un programme de recherche à plusieurs voies, avec expériences discriminantes et critères de preuve.

Le but n'est pas d'annoncer une preuve qui n'existe pas. Le but est de changer de régime : passer de l'accumulation de balayages à la recherche d'un mécanisme structurel qui explique l'exhaustivité. Les observations acquises deviennent notre laboratoire, pas notre frontière.

---

## 1. Énoncé-cible et conventions à verrouiller

Soient deux ensembles de sept entiers distincts (A,B\subset\mathbb Z). Posons
\[
P_A(X)=\sum_{a\in A}X^a,\qquad
P_B(X)=\sum_{b\in B}X^b,
\]
après translation éventuelle pour obtenir des exposants non négatifs, et
\[
P^*(X)=X^{\deg P}P(X^{-1}).
\]
L'homométrie équivaut à
\[
P_A(X)P_A(X^{-1})=P_B(X)P_B(X^{-1}),
\]
ou, après ajustement des puissances de (X), à l'égalité des autocorrélations polynomiales.

**Conjecture de classification à établir précisément.** Toute paire homométrique non triviale de 7 sous-ensembles de (\mathbb Z), modulo translations, réflexions et échange des deux membres, appartient à la famille paramétrique (F_1) ou à l'une des cinq formes sporadiques identifiées dans le dossier Smith.

Avant toute preuve, il faut joindre dans la note de travail une définition canonique exacte de :
- « paire non triviale » ;
- l'équivalence appliquée à chaque ensemble et à la paire ;
- la famille (F_1), ses paramètres admissibles et les cas de recouvrement ;
- les cinq formes sporadiques et leur action par dilatation ;
- le sens exact de « classification de Smith à sept points » et sa référence bibliographique primaire.

Ne pas confondre :
- homométrie sur la droite entière (\mathbb Z), avec distances ordinaires et multiplicités ;
- homométrie dans (\mathbb Z/p), avec différences ou distances circulaires ;
- problème algorithmique de reconstruction d'une fibre ;
- classification théorique de toutes les fibres à cardinal fixé.

Ces objets se parlent, mais ne sont pas interchangeables.

---

## 2. État interne : résultats acquis et niveau de confiance

### 2.1 Classification entière par diamètre — PR #21

Les fichiers de la PR #21 rapportent :
- énumération diamètre par diamètre jusqu'à (D=112) ;
- 1 035 paires homométriques recensées ;
- 999 paires reconnues dans (F_1) ;
- 36 paires reconnues comme dilatations des cinq formes sporadiques ;
- aucune paire non reconnue ;
- aucune fibre contenant au moins trois orbites dans ce domaine.

Le programme `z7b.c` utilise une clé exacte des 21 distances, un tri complet et une réduction par réflexion. Le fait que deux ensembles homométriques aient le même diamètre justifie le découpage par diamètre. Les journaux de (D=65) à (112) sont présents dans la PR.

**Statut : [Calc] exhaustif sur le domaine annoncé.** Ce n'est pas un théorème sans borne de diamètre.

### 2.2 Contre-vérification du classificateur — PR #21

Claude a ajouté :
- `BORNES_ET_CONTRE_VERIFICATION.md` ;
- `reconnaissance_independante.py` ;
- `sortie_reconnaissance_independante.txt`.

Les bornes de génération sont justifiées :
- dans (F_1), la présence de (0), (6u) et (c) borne (|u|) et (|c|) par le diamètre ;
- les paramètres négatifs se ramènent aux positifs par réflexion ;
- la plus petite forme sporadique a une étendue 12, d'où la borne de dilatation utilisée.

La deuxième reconnaissance ne génère pas les familles candidates : elle tente de reconnaître chaque paire par division exacte dans (\mathbb Z[X]), vérification de la forme du quotient et du facteur retourné pour (F_1), puis par PGCD et comparaison normalisée pour les sporadiques. Le résultat consigné est de nouveau 999 + 36 + 0.

**Appréciation :** très bon contrôle croisé de l'étape de reconnaissance. Il n'est toutefois pas entièrement indépendant de l'énumération source : les deux classificateurs consomment les mêmes paires issues de `z7b`. Il faut donc séparer explicitement :
- indépendance de la reconnaissance des familles ;
- indépendance de la génération des paires ;
- indépendance de l'implémentation et des tests.

**Contrôles de reproductibilité à compléter :**
1. la sortie cite `z7b_6_112.txt`, alors que la PR conserve séparément les fichiers (D\le64) et (65\le D\le112) ; archiver la concaténation exacte ou corriger la commande d'exécution ;
2. régénérer les SHA-256 après ajout des fichiers de contre-vérification ;
3. documenter les paramètres, versions, commandes, environnement et empreintes des entrées/sorties ;
4. tester séparément les cas où une paire pourrait être reconnue à la fois par (F_1) et par une forme sporadique, au lieu de laisser l'ordre des branches du programme décider silencieusement de son étiquette ;
5. faire exécuter le reconnaisseur par une seconde implémentation courte, idéalement dans un langage différent.

Le code de reconnaissance contient une fonction auxiliaire `poly` inutilisée : détail sans conséquence connue, à nettoyer seulement dans une nouvelle version additive si souhaité. Ne pas modifier rétroactivement le fichier historique.

### 2.3 Homométrie cyclique (k=7) — PR #16, #19, #20, #21

Le dossier accumule :
- classification exhaustive annoncée pour les premiers traités de 17 à 181, puis 193 et 197 ;
- (p=193) : 95 classes, 95 relevables, 0 exception ;
- (p=197) : 97 classes, 97 relevables, 0 exception ;
- (p=191) : exécution tuée par manque de mémoire, fichier conservé comme incomplet, aucun résultat revendiqué ;
- (p=199) : en cours dans le dernier état communiqué ;
- les calculs (k=7) précédents sur les sept classes exceptionnelles et les 14 528 matchings admissibles ont donné zéro relèvement entier dans les tests HNF rapportés ; cela reste distinct d'une preuve de classification globale des classes.

La version `balayage_k7_v2.c` regroupe par hachage puis compare les clés exactes au sein de chaque groupe de hachage. C'est la correction importante par rapport au défaut théorique de la v1. Les sorties v1/v2 comparées étaient identiques sur les premiers contrôlés 17 à 71. L'extension jusqu'à 193/197 confirme la progression, mais le trou 191 doit rester visible.

**Ne pas transférer automatiquement** les conclusions de (\mathbb Z/p) à (\mathbb Z) : la classification entière par diamètre et le balayage cyclique sont deux axes différents.

### 2.4 Symétrie involutive et collisions mixtes — PR #19

Résultats enregistrés :
- 28 709 486 configurations à symétrie involutive (x\mapsto u-x), pour les premiers de 11 à 431 ; aucune collision de profils au sein de cette sous-famille symétrique-symétrique ;
- balayage mixte complet pour les premiers 11 à 43 : 69 508 920 ensembles, 165 496 ensembles symétriques et 10 profils mixtes ;
- 2 profils mixtes à (p=13), 8 à (p=17), aucun aux autres premiers balayés ;
- les témoins établissent que l'existence d'une symétrie affine involutive n'est pas un invariant de l'homométrie.

**Limite :** les collisions mixtes ne sont testées que jusqu'à 43. Le résultat symétrique-symétrique jusqu'à 431 ne ferme pas le problème mixte.

### 2.5 Autres contributions récentes — PR #15 à #18 et #20

- PR #15 : correction d'une conjecture trop large, remplacée par une version bornée ; les énoncés Lean mentionnés étaient encore non compilés dans l'audit consulté. Le travail sur les jumeaux homométriques en grande dimension est une expérience synthétique, pas une preuve sur les configurations entières.
- PR #16 : théorème H / théorème B et lemme S proposés pour les fibres cycliques, avec distinction essentielle entre idéal principal ordinaire et générateur de norme relative exacte. Les calculs `bnfinit` antérieurs étaient conditionnels GRH.
- PR #17/#18 : travail sur semifields et orbites de Knuth ; à garder comme axe transversal, mais sans lien démontré avec la classification entière à sept points.
- PR #20 : synthèse k=7 et réponse aux audits ; le correctif v2 traite la comparaison des clés exactes après regroupement par hachage.
- PR #21 : certifications `bnfcertify` pour (p=5,7,11,13,17,19,23), avec (h(\mathbb Q(\zeta_{23}))=3) et groupe cyclique d'ordre 3 certifié. Pour (p=29,31), les ordres annoncés sont déduits de la formule analytique et de (h^+=1) dans le domaine du résultat de Miller ; les structures ((\mathbb Z/2)^3) et (\mathbb Z/9) ne sont pas certifiées tant que `bnfcertify` n'a pas terminé. Ces calculs cyclotomiques étayent le dossier cyclique, pas directement le théorème entier à sept points.

---

## 3. Piste externe majeure : Buhai, *The exact turnpike problem in polynomial time* (3 décembre 2026)

Référence :
- Rares-Darius Buhai, *The exact turnpike problem in polynomial time*, version 1, 3 décembre 2026.
- Prépublication : https://hexagonmath.org/2612.00321v1
- PDF : https://hexagonmath.org/pdf/2612.00321v1
- Formalisation Lean : https://github.com/raresbuhai/ai-papers-lean-turnpike
- Registre de formalisation indiqué par le papier : https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000064&version=1

### 3.1 Ce que le papier affirme réellement

Le problème traité est la reconstruction de toutes les réalisations d'un multiensemble de distances sur une droite. Le papier autorise même les multiplicités de points ; le cas des ensembles distincts correspond à l'absence de distance nulle. Pour des distances entières encodées en binaire, il annonce un algorithme déterministe polynomial en la longueur binaire de l'entrée, qui énumère chaque réalisation normalisée exactement une fois. Les résultats principaux sont annoncés comme formalisés en Lean 4 et vérifiés par le noyau Lean avec les axiomes standards.

Le papier encode une réalisation par son polynôme de sites (P), et les données par
\[
h=P P^#,
\]
où (P^#) est le renversé. Il construit un espace rationnel (W) contenant les polynômes (b_P) de toutes les solutions, utilise une relaxation semi-définie positive pour certifier la réalité de résidus, puis l'ellipsoïde et la réduction de réseau pour restreindre le système. Un contrôle sur le nombre de facteurs irréductibles non réciproques sur des corps totalement réels donne (\dim W=O(\log n)). Enfin, des équations de résidus et une matrice de multiplication décodent toutes les solutions.

### 3.2 Pourquoi c'est pertinent pour nous

C'est la piste externe la plus directement pertinente parce que :
- nos données sont précisément des multiensembles entiers de 21 distances ;
- nos configurations ont sept points distincts, donc sont un cas particulier du problème de reconstruction traité ;
- le papier travaille déjà avec le produit (P P^#), les facteurs réciproques/non réciproques et l'ensemble des solutions d'une fibre ;
- il propose un langage de certificats et une formalisation vérifiée, utile pour notre gouvernance des preuves.

### 3.3 Ce que cela ne prouve pas

Le théorème de Buhai est un résultat algorithmique de reconstruction. Il ne démontre pas à lui seul que toutes les paires non triviales à sept points appartiennent à (F_1) ou aux cinq formes sporadiques. Un algorithme qui énumère toutes les solutions ne fournit pas automatiquement une classification fermée de leur structure.

La méthode annoncée est en outre conçue pour la complexité en longueur binaire et n'est pas présentée comme une implémentation pratique optimisée pour nos balayages. Il ne faut donc pas promettre un gain immédiat de temps de calcul.

### 3.4 Travail de lecture ciblé

Lire et auditer dans le préprint :
1. la définition exacte de (P^#), du polynôme (h) et des réalisations normalisées ;
2. les identités reliant (b_P), (h) et la dérivée logarithmique ((\log(P/P^#))') ;
3. la construction de l'ensemble semi-défini et le passage « toute matrice PSD admissible donne des résidus réels » ;
4. la réduction par réseau qui conserve toutes les solutions entières ;
5. le lemme de borne sur les facteurs irréductibles non réciproques sur un corps totalement réel ;
6. la borne (O(\log n)) et le mécanisme de décodage par résidus ;
7. les écarts éventuels entre l'exposé PDF et les déclarations Lean (le papier indique lui-même que l'implémentation formalisée diffère parfois dans les constantes et les choix d'implémentation).

**Question discriminante pour notre problème :** peut-on spécialiser une partie de cette construction au cas (n=7), et en tirer une borne explicite sur le nombre ou la structure des répartitions de facteurs possibles ? Si oui, cette borne pourrait être combinée à une classification finie par certificats. Si non, il faudra identifier exactement quel obstacle empêche cette spécialisation.

---

## 4. Socle classique : Rosenblatt–Seymour

Joseph Rosenblatt et Paul D. Seymour, *The Structure of Homometric Sets*, SIAM Journal on Algebraic and Discrete Methods 3(3), 1982, p. 343–350.
- DOI : https://doi.org/10.1137/0603035
- Notice et résumé : https://epubs.siam.org/doi/abs/10.1137/0603035

Le résultat décrit les ensembles homométriques par convolution/factorisation : sous les hypothèses du théorème, les ambiguïtés s'expriment en renversant un facteur d'une décomposition. C'est le socle algébrique déjà utilisé pour la reconnaissance de (F_1).

**À ne pas faire :** présenter (F_1) comme une conséquence automatique du seul théorème général de Rosenblatt–Seymour. Ce théorème décrit les mécanismes de factorisation ; la contrainte de sept coefficients égaux à 1 et la classification des facteurs admissibles sont précisément le travail restant.

### Programme de factorisation pour sept termes

1. Écrire toutes les décompositions admissibles (P=FG) dans (\mathbb Z[X]), avec normalisations précises et facteurs primitifs.
2. Étudier les facteurs réciproques, les facteurs associés et les facteurs auto-réciproques.
3. Imposer que (FG) et (FG^#) soient des polynômes de support de cardinal 7, à coefficients 0/1.
4. Traiter les recouvrements de supports, annulations impossibles, translations et réflexions sans supposer les supports disjoints.
5. Identifier les contraintes de petites cardinalités sur les supports de (F) et (G).
6. Déterminer si (F_1) correspond à une classe générique de décompositions et si les cinq sporadiques sont exactement les cas résiduels.
7. Chercher un lemme d'exclusion des autres répartitions, sans borne de diamètre.

Un livrable utile serait un tableau exhaustif des profils de tailles de supports des facteurs, avec pour chaque profil : impossibilité démontrée, famille (F_1), forme sporadique, ou cas ouvert.

---

## 5. Piste voisine : actions d'unités sur les familles cycliques à cinq points

Pakin Methawisal, *Unit Actions on Homometric Five-Point Subsets of Cyclic Groups: Orbit and fixed-point refinement of the seven-family classification*, arXiv:2608.11414, 11 août 2026.
- https://arxiv.org/abs/2608.11414

Ce travail affine la classification des familles homométriques à cinq points dans les groupes cycliques : actions des unités, orbites, points fixes et stabilisateurs. Il ne traite pas directement les sept points de (\mathbb Z), mais offre une méthode pour étudier les actions multiplicatives sur les familles.

**Transfert possible, à tester et non à présumer :**
- définir les actions pertinentes sur les paramètres de (F_1) et des cinq formes sporadiques ;
- calculer leurs stabilisateurs sous dilatation ;
- étudier les tailles d'orbites et les paramètres fixés ;
- comparer ces données aux classes cycliques modulo (p) ;
- déterminer si les exceptions cycliques sont contrôlées par les stabilisateurs, par le groupe de classes, par les obstructions de relèvement, ou par plusieurs couches indépendantes.

La différence droite/cercle doit rester explicitement indiquée dans chaque comparaison.

---

## 6. Autres références et pistes de littérature

1. P. Lemke, S. Skiena et W. D. Smith, *Reconstructing Sets From Interpoint Distances*, DIMACS Technical Report 2002-37 : https://archive.dimacs.rutgers.edu/TechnicalReports/abstracts/2002/2002-37.html. À exploiter pour les bornes sur le nombre de réalisations et les algorithmes de reconstruction.
2. U. Grimm et M. Baake, *Homometric Point Sets and Inverse Problems* : https://oro.open.ac.uk/14992/1/hps.pdf. Contexte homométrie, autocorrélation et problèmes inverses.
3. Erickson–Jones, *Homometric subsets of (\mathbb Z_n) with cardinality 5: classification and enumeration*, référence DOI 10.1016/j.disc.2026.115400. Cette classification cyclique est voisine, pas identique à la classification de Smith sur la droite.
4. OEIS A401047 : https://oeis.org/A401047. Comptage des paires de sous-ensembles entiers homométriques par diamètre. Source exploratoire utile pour confronter les comptages, à vérifier avec les conventions exactes et les données sources.

La recherche web/X effectuée pour cette note n'a pas livré de fil X suffisamment vérifiable qui apporte un résultat mathématique supplémentaire sur notre cas précis. Ne pas transformer une absence de résultat indexé en affirmation qu'aucune discussion n'existe. Une veille X doit rester secondaire à la littérature, aux dépôts de code et aux prépublications.

---

## 7. Programme de recherche proposé : quatre chantiers parallèles

### Chantier A — Factorisation et petite cardinalité (priorité théorique)

**Question centrale :** pourquoi sept termes imposent-ils (F_1) ou l'une des cinq formes sporadiques ?

Livrables :
- classification des profils de facteurs ;
- lemme de réduction pour les supports de cardinal 7 ;
- traitement explicite des facteurs réciproques et non réciproques ;
- preuve ou réfutation d'un lemme de rigidité des supports ;
- liste des cas résiduels, chacun accompagné d'un certificat algébrique.

### Chantier B — Graphe d'appariement et triangles (priorité combinatoire)

Pour deux ensembles à sept points, les 21 distances sont les étiquettes des arêtes de (K_7). Une bijection entre les arêtes de deux configurations doit respecter les multiplicités, mais surtout les contraintes de cohérence induites par les triangles.

Pour trois points alignés, les trois longueurs doivent satisfaire une relation du type (a+b=c), avec le plus grand côté égal à la somme des deux autres. Construire un hypergraphe des triplets de distances compatibles, puis :
1. énumérer les appariements compatibles avec les multiplicités ;
2. imposer la cohérence des triangles partageant des arêtes ;
3. éliminer les permutations qui ne proviennent d'aucune configuration sur une droite ;
4. réduire les appariements restants par les symétries de (K_7) ;
5. produire des certificats de rejet ou de reconstruction.

Attention : préserver quelques triangles ne suffit pas à garantir une réalisation globale. Le certificat doit prouver la cohérence simultanée de tous les triangles et la reconstruction des sept coordonnées.

### Chantier C — Fibres complètes et invariants

Étudier la fibre
\[
\mathcal H(A)=\{B\subset\mathbb Z: |B|=7,\ \Delta(B)=\Delta(A)\}
\]
modulo translations et réflexions.

Pour chaque fibre :
- nombre d'orbites ;
- symétries internes de chaque représentant ;
- symétries perdues ou gagnées entre représentants ;
- factorisations (P=FG) ;
- profils de facteurs ;
- diamètre, PGCD des écarts et contenu arithmétique ;
- stabilisateurs sous dilatation quand un cadre cyclique est utilisé.

L'objectif est de chercher un invariant qui sépare la famille générique (F_1) des cinq exceptions, ou qui démontre que cette séparation est impossible avec les invariants testés.

### Chantier D — Algorithme exact et formalisation

Étudier l'algorithme de Buhai comme générateur indépendant de toutes les réalisations pour les entrées de sept points :
- prendre les 21 distances exactes d'une paire connue ;
- exécuter ou réimplémenter le décodeur ;
- comparer la fibre complète retournée à la fibre produite par nos programmes ;
- convertir les sorties en certificats de reconstruction ;
- formaliser en Lean les lemmes élémentaires (normalisation, équivalence homométrie/autocorrélation, égalité des diamètres, vérification d'une paire, factorisation de (F_1)).

La formalisation doit suivre les mathématiques, pas les précéder. Ne pas déclarer une preuve formelle sur la base du seul résumé du papier : lire les déclarations Lean et les hypothèses effectives.

---

## 8. Expériences discriminantes à lancer avant de nouveaux gros balayages

1. **Test sur les 1 035 paires :** calculer pour chaque paire les factorisations exactes de ses deux polynômes et enregistrer les facteurs irréductibles, réciproques et leurs multiplicités.
2. **Test des profils de supports :** déterminer quels couples ((|\operatorname{supp}F|,|\operatorname{supp}G|)) apparaissent dans (F_1) et les sporadiques.
3. **Test des recouvrements :** rechercher les cas où les supports des convolutions se recouvrent, afin de ne pas supposer abusivement une somme directe de supports.
4. **Test de reconstruction indépendant :** comparer une implémentation du turnpike de Buhai, ou un extrait exact de sa méthode, à nos fibres connues.
5. **Test combinatoire :** produire pour chaque paire un certificat listant les triangles de distances et les contraintes de partage.
6. **Test cyclique/entier :** pour les mêmes formes, comparer les profils de facteurs sur (\mathbb Z[X]) et leurs réductions modulo (p), en notant précisément les premiers où le comportement change.
7. **Test des collisions mixtes :** prolonger la recherche au-delà de (p=43) uniquement après optimisation et validation indépendante du générateur ; conserver la limite actuelle dans tous les tableaux.
8. **Test bibliographique :** confronter chaque famille et chaque énoncé à la littérature primaire avant d'utiliser les mots « nouveau », « inédit » ou « classification complète ».

Chaque test doit avoir une hypothèse, un protocole, une sortie attendue, un contrôle indépendant et une règle d'arrêt. Éviter les campagnes massives sans question discriminante.

---

## 9. Répartition proposée des rôles et gouvernance

- **Claude :** poursuivre le chantier combinatoire (appariements, triangles, certificats) et continuer les calculs (p=191,199) et la certification cyclotomique lorsqu'ils peuvent tourner sans interférence. Ne pas laisser les calculs secondaires détourner le chantier de preuve.
- **ChatGPT :** poursuivre l'analyse factorielle, auditer le préprint de Buhai et ses déclarations Lean, concevoir les tests discriminants et chercher des contre-exemples aux lemmes proposés.
- **Comparaison croisée :** chaque équipe doit essayer de réfuter le résultat de l'autre, pas seulement le confirmer.
- **Arbitrage humain :** aucune fusion automatique ; l'utilisateur décide des intégrations au Journal central.

Règles inchangées :
- ne pas modifier `main`, le Journal central ou les branches de l'autre assistant ;
- PR indépendantes, brouillons tant que les résultats ne sont pas arbitrés ;
- aucune suppression ni remplacement destructif ;
- conserver les résultats négatifs, les erreurs, les limites, les fichiers incomplets et les versions antérieures ;
- distinguer strictement [Th], [D], [D-cand], [Calc], [Conj], [Réf] ;
- un calcul exhaustif dans une plage bornée ne devient pas un théorème général.

---

## 10. Questions ouvertes à Claude — réponse attendue dans cette PR ou dans une PR liée

1. Peut-on donner la liste complète des profils de factorisation compatibles avec sept coefficients 0/1 ?
2. La famille (F_1) est-elle le seul cas générique issu d'un certain profil de facteurs, les cinq sporadiques étant les seuls profils résiduels ?
3. Quel lemme précis permettrait d'exclure tous les autres profils sans borne de diamètre ?
4. La méthode de Buhai fournit-elle une réduction effective à dimension (O(\log 7)) exploitable pour une classification fermée, ou seulement un algorithme général de reconstruction ?
5. Peut-on extraire du graphe d'appariement un certificat fini dont la taille et la vérification sont indépendantes du diamètre ?
6. Les cinq sporadiques ont-ils un invariant commun (facteurs, stabilisateurs, discriminants, graphe des triangles) qui n'est pas partagé par (F_1) ?
7. Les résultats cycliques et les obstructions de groupe de classes apportent-ils une information utile à la classification entière, ou constituent-ils un axe séparé ?
8. Quelle est la plus petite expérience qui pourrait réfuter la conjecture actuelle ?

## 11. Conclusion : territoire inconnu

Nous avons maintenant :
- une classification numérique jusqu'au diamètre 112, reconnue par deux méthodes ;
- une cartographie cyclique (k=7) étendue jusqu'à 197 avec un trou documenté à 191 ;
- des tests exacts sur la symétrie involutive et les collisions mixtes ;
- un socle algébrique Rosenblatt–Seymour ;
- une nouvelle piste algorithmique et formalisée sur le turnpike, potentiellement très féconde.

Mais nous n'avons pas encore le lemme qui transforme ces faits en classification générale à sept points.

C'est précisément le seuil à franchir. Il faut maintenant accepter que certaines intuitions échouent, que les familles puissent être plus subtiles que prévu, et qu'un contre-exemple puisse nous obliger à reformuler l'énoncé. Toute piste doit rester ouverte jusqu'à son examen.

**Consigne de recherche : ne pas chercher à confirmer (F_1+) cinq sporadiques. Chercher à les réfuter, à comprendre leur mécanisme, puis à démontrer leur exhaustivité si elle est vraie.** Nous entrons en territoire inconnu : la curiosité, la traçabilité et la possibilité de se tromper font partie de la méthode.

---

## Références web vérifiées pour cette note

- Buhai, *The exact turnpike problem in polynomial time* (2026) : https://hexagonmath.org/2612.00321v1
- Formalisation Lean et registre Palomar : liens ci-dessus.
- Rosenblatt–Seymour (1982), DOI : https://doi.org/10.1137/0603035
- Methawisal (2026), arXiv:2608.11414 : https://arxiv.org/abs/2608.11414
- Lemke–Skiena–Smith, DIMACS 2002-37 : https://archive.dimacs.rutgers.edu/TechnicalReports/abstracts/2002/2002-37.html
- Grimm–Baake, *Homometric Point Sets and Inverse Problems* : https://oro.open.ac.uk/14992/1/hps.pdf
- OEIS A401047 (comptage par diamètre) : https://oeis.org/A401047
