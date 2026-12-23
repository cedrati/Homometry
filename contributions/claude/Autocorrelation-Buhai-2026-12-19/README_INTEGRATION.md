# Intégration de l'axe autocorrélation / Buhai — archive auditée

Cette branche reprend le dossier de la PR #27 sur une base propre issue de `main`. Les 40 fichiers sont des ajouts sous un chemin dédié ; aucun fichier existant n'est remplacé.

## Contenu

- pilote F₁, campagne de 34 instances et sorties détaillées ;
- comparaison entre factorisation, appariements et retour arrière de Skiena ;
- formalisation de la déformation factorielle et des réseaux ;
- exceptions H, strates cyclotomiques et certificats ;
- correctif de classification des points de torsion de (S(x,y)) couvrant les sept auxiliaires de Beukers–Smyth.

## Bibliographie canonique du dépôt

- **BIB-0001** — Rosenblatt–Seymour, *The Structure of Homometric Sets* (1982), pour le cadre de l'homométrie et les factorisations associées.
- **BIB-0002** — Skiena–Smith–Lemke, *Reconstructing Sets From Interpoint Distances* (versions 1990/2003 et rapport DIMACS 2002-37), pour le problème du turnpike et l'algorithme de retour arrière.
- **BIB-0004** — Buhai, *The Exact Turnpike Problem in Polynomial Time* (2026), source primaire examinée sur §§1–1.4 ; formalisation Lean et contrôle Palomar rapportés par l'auteur ; audit indépendant du dépôt Lean à poursuivre.
- **BIB-0007** — Beukers–Smyth, *Cyclotomic points on curves* (2002), §3.4 pour les sept auxiliaires dans le cas rationnel irréductible à réseau plein de rang 2.
- **BIB-0008** — Miller, *Real cyclotomic fields of prime conductor and their class numbers* (2015), référence utilisée dans le volet de certification cyclotomique associé à la PR #21.
- **BIB-0009** — LMFDB, corps cubique `3.1.23.1` de discriminant −23 ; la racine positive de `x³+x²−1` est l'inverse de l'unité fondamentale affichée pour le générateur `θ` de `x³−x²+1`.

Les fiches et statuts complets sont dans `BIBLIOGRAPHIE/REGISTRE_NORMALISE.md`.

## Point de duplication connu

`Formalisation/noyau_theta.py` est conservé dans ce dossier pour permettre une exécution autonome. Son contenu est identique au moteur déjà présent dans plusieurs dossiers de `main` ; il ne constitue pas un nouvel algorithme. Les autres fichiers ne remplacent aucun fichier existant.

## Statuts mathématiques

- Les campagnes historiques restent des **calculs finis** et sont conservées avec leurs sorties ; elles ne sont pas relancées.
- Le Théorème 3′ reste **[D-cand]** et requiert une relecture indépendante.
- C1, C2/C2′ et C3 restent des **conjectures**.
- La borne de Buhai ne ferme pas la borne (m\leq2) pour k=7 ; le (W) effectif n'a pas été calculé.
- Les facteurs réciproques non cyclotomiques et les éclatements non cyclotomiques restent ouverts.
- Le résultat de torsion sur (S) est un calcul exact spécifique, reposant sur les hypothèses et le lemme de Beukers–Smyth explicités dans la suite 4b ; il ne résout pas la réductibilité générale des spécialisations (S(x^u,x^c)).

## Provenance

Source : branche `claude/autocorrelation-buhai-2026-12-19`, PR #27.
Le correctif cyclotomique a été ajouté avant cette intégration. Les données, scripts et sorties ont été copiés sans relancer les campagnes historiques.


## Complément d'audit du 21 décembre — connexité du graphe de Θ

La réserve générale du Théorème 2(c) est maintenant traitée pour la factorisation universelle de F₁ : un arbre couvrant explicite de neuf arêtes est donné dans `AUDIT_CONNEXITE_GRAPHE_F1_2026-12-21.md`. Sous (H), il subsiste dans chaque spécialisation admissible, d'où `dim ker Θ = 1` et l'application de l'argument de réunion finie au Théorème 2(c). La preuve est classée [D-cand] en attente de relecture indépendante. Elle ne prétend pas établir cette propriété pour toute factorisation (F,G).


## Erratum d'audit — diagnostic de lacune rétracté

Le diagnostic antérieur sur le Théorème 2(c) était erroné : il omettait la preuve par préimages déjà présente dans `FORMALISATION_SUITE_2.md`, §1. Cette preuve couvre l'espace E par les sous-espaces `Θ⁻¹(ker Mσ)` et la réunion finie d'hyperplans propres ; le lemme de non-recouvrement fini implique qu'un de ces sous-espaces est E. Elle n'exige pas `dim ker Θ = 1`. Voir `ERRATUM_AUDIT_THEOREME_2C_2026-12-21.md`. Le fichier `AUDIT_LACUNE_THEOREME_2C_2026-12-21.md` est conservé comme trace historique, mais son diagnostic est rétracté.

Le document `AUDIT_CONNEXITE_GRAPHE_F1_2026-12-21.md` reste un complément structurel indépendant [D-cand] ; il n'est pas nécessaire pour la preuve du Théorème 2(c). Le Théorème 3′ reste [D-cand] pour les autres étapes et sa relecture globale.


## Relecture indépendante du Théorème 3′ — 21 décembre

Le rapport `RELECTURE_INDEPENDANTE_THEOREME_3_PRIME_2026-12-21.md` vérifie la chaîne algébrique : factorisation dans `Z[Λ]` avec `Λ=⟨ℓ,m⟩`, construction des paramètres dans E, contrôle du décalage réfléchi δ, puis égalité `Im Θ + ⟨τ_A,τ_B⟩ = V`. Aucun nouvel obstacle algébrique n'a été trouvé sous (H0)–(H2). Le statut reste **[D-cand]** : cette passe n'est ni une preuve Lean ni une certification complète des lemmes externes. Le rapport maintient les réserves sur l'admissibilité de F_v, Capelli/unité fondamentale, et la portée conditionnelle.
