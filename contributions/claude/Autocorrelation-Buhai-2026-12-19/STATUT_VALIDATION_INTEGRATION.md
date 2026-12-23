# Statut de validation de l'intégration

- 40 fichiers source repris depuis la PR #27, plus 3 documents d'intégration et d'audit.
- Aucun fichier Lean n'est ajouté ou modifié.
- Aucune campagne historique n'a été relancée.
- Le script `torsion_S.py` et sa sortie ont fait l'objet d'une contre-vérification algébrique ciblée dans Python 3.13.5 / SymPy 1.14.0 : les sept résultants, les deux irréductibilités modulaires modulo 3, et le contrôle exact des couples d'ordres ont été reproduits. Cette vérification ne reconstitue pas les 34 instances ni les campagnes d'éclatement.
- Le dossier contient des conjectures et des preuves candidates explicitement conservées comme telles.
- La CI générale du dépôt relancerait des campagnes lourdes sans rapport avec ce diff documentaire ; elle est volontairement sautée via [skip ci]. Ce saut n'est pas un succès de CI ni une validation Lean.

- Références externes reliées au registre canonique : BIB-0001, BIB-0002, BIB-0004, BIB-0007 et BIB-0008.


## Nouvelle réserve mathématique — Théorème 2(c)

Une relecture indépendante a identifié une lacune dans la preuve générale du Théorème 2(c) : l'argument de réunion finie ne démontre pas que les images des hyperplans de collision par Θ sont propres dans Im Θ. La conclusion est valide sous l'hypothèse suffisante dim ker Θ = 1 ; celle-ci est observée dans les 39 instances calculées, mais n'est pas encore démontrée pour toutes les spécialisations de F₁ sous (H). Voir `AUDIT_LACUNE_THEOREME_2C_2026-12-21.md`.

En conséquence, le Théorème 3′ et le corollaire universel D_fact = d_app restent [D-cand] avec une lacune identifiée. La PR ne doit pas être présentée comme une preuve abstraite achevée. Les calculs exacts finis ne sont pas invalidés.


## Complément d'audit — connexité de la factorisation universelle F₁

Un complément de preuve explicite est ajouté dans `AUDIT_CONNEXITE_GRAPHE_F1_2026-12-21.md`. Pour `T(y)=1-y²+y³` et `S(y,z)=(1+y)(1+y²)+z(1+y+y²)`, neuf arêtes provenant de groupes de coefficient total 1 dans `T·S` ou `T#·S` forment un arbre couvrant sur les dix sommets du graphe biparti. Sous (H1)–(H2), la spécialisation ne fusionne pas les groupes distincts : l'arbre subsiste. Le Théorème 2(a) donne alors `dim ker Θ = 1` pour toute spécialisation admissible de F₁ sous (H).

Cette preuve candidate ferme la lacune identifiée pour la factorisation universelle de F₁, sous (H), mais ne généralise pas la connexité à une factorisation arbitraire (F,G). Statut : [D-cand], relecture indépendante de l'énumération des groupes et des indices requise. Aucun calcul historique n'a été relancé.


## Erratum d'audit — diagnostic de lacune rétracté

Le diagnostic antérieur sur le Théorème 2(c) était erroné : il omettait la preuve par préimages déjà présente dans `FORMALISATION_SUITE_2.md`, §1. Cette preuve couvre l'espace E par les sous-espaces `Θ⁻¹(ker Mσ)` et la réunion finie d'hyperplans propres ; le lemme de non-recouvrement fini implique qu'un de ces sous-espaces est E. Elle n'exige pas `dim ker Θ = 1`. Voir `ERRATUM_AUDIT_THEOREME_2C_2026-12-21.md`. Le fichier `AUDIT_LACUNE_THEOREME_2C_2026-12-21.md` est conservé comme trace historique, mais son diagnostic est rétracté.

Le document `AUDIT_CONNEXITE_GRAPHE_F1_2026-12-21.md` reste un complément structurel indépendant [D-cand] ; il n'est pas nécessaire pour la preuve du Théorème 2(c). Le Théorème 3′ reste [D-cand] pour les autres étapes et sa relecture globale.


## Relecture indépendante du Théorème 3′ — 21 décembre

Le rapport `RELECTURE_INDEPENDANTE_THEOREME_3_PRIME_2026-12-21.md` vérifie la chaîne algébrique : factorisation dans `Z[Λ]` avec `Λ=⟨ℓ,m⟩`, construction des paramètres dans E, contrôle du décalage réfléchi δ, puis égalité `Im Θ + ⟨τ_A,τ_B⟩ = V`. Aucun nouvel obstacle algébrique n'a été trouvé sous (H0)–(H2). Le statut reste **[D-cand]** : cette passe n'est ni une preuve Lean ni une certification complète des lemmes externes. Le rapport maintient les réserves sur l'admissibilité de F_v, Capelli/unité fondamentale, et la portée conditionnelle.
