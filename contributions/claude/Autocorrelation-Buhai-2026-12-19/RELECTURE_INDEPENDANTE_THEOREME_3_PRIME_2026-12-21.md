# Relecture indépendante ciblée du Théorème 3′ — 21 décembre 2026

Statut : audit mathématique de cohérence, non-formalisé Lean.  
Périmètre : `FORMALISATION_SUITE_2.md` §1, `FORMALISATION_SUITE_3_RESEAU_ET_RELECTURE.md` §§1–3, `FORMALISATION_SUITE_4_EXCEPTIONS_H.md` §§1–3, et définitions de `FORMALISATION_DEFORMATION_FACTORIELLE.md` §1.

## 1. Résultat de la relecture

Aucune nouvelle obstruction algébrique n'a été trouvée dans la chaîne du Théorème 3′, sous réserve que les hypothèses (H0), (H1), (H2), la définition de la factorisation universelle et le choix d'un appariement réalisé soient bien ceux indiqués dans le dossier. Le statut reste **[D-cand]** : cette relecture est un contrôle indépendant de cohérence, pas une preuve formalisée ni une certification de chaque lemme externe.

## 2. Contrôle du Théorème 2(c)

La preuve par préimages de la suite 2, §1, est le bon argument. On travaille dans E, et non dans Im Θ. Pour chaque appariement signé σ, Θ⁻¹(ker Mσ) est un sous-espace de E. Les hyperplans de collision sont propres car le point initial appartient à E et leurs deux valeurs initiales sont distinctes. La couverture finie de E implique qu'au moins un des sous-espaces préimages est E. On obtient Im Θ ⊂ ker Mσ₀. Aucune hypothèse dim ker Θ=1 n'est requise pour cet argument.

Condition de vigilance : Σ doit bien être l'ensemble fini exhaustif de tous les appariements signés compatibles avec la définition de l'homométrie. Le dossier donne 21!·2²¹ possibilités pour k=7 ; ce nombre est fini et l'énumération théorique est exhaustive.

## 3. Contrôle de l'anneau de Laurent et de la factorisation universelle

Avec Λ=⟨ℓ₁,…,ℓ_k,m₁,…,m_k⟩_Z⊂V*, le groupe Λ est libre de rang fini. Les formes coordonnées séparent V, donc Λ⊗Q=V*. Pour v∈V∩Z^{2k}, l'évaluation λ↦λ(v) est entière sur tous les générateurs, et définit bien la spécialisation Z[Λ]→Z[x^{±1}].

Les relations de différences fournies par les lignes de Mσ donnent l'égalité d'autocorrélation universelle P_U P_U^∨=P_V P_V^∨. Dans l'anneau de Laurent sur un groupe libre de rang fini, l'anneau est factoriel et ses unités sont exactement les ±monômes. Sous gcd(F_U,F′)=1, les divisibilités F_U|F′∨ et F′|F_U∨ suivent d'Euclide ; en combinant les deux, le quotient est une unité. Cette étape est algébriquement cohérente.

Point de vigilance de présentation : distinguer systématiquement la variable universelle dans Z[Λ] des exposants entiers après spécialisation. La notation π_v(F_U) doit désigner l'image du polynôme de groupe, pas une substitution non définie.

## 4. Contrôle de la construction E et de Θ

Pour w∈V, on définit φ_s=s(w) et ψ_t=t(w). Dans chaque groupe de F_U G_U, l'exposant universel s+t est constant ; (H2) empêche que deux groupes distincts deviennent un seul groupe de l'instance. Le même raisonnement s'applique à F_U^∨G_U.

Dans le produit réfléchi, la réflexion étiquetée remplace −s(w)+t(w) par s_min(w)+s_max(w)−s(w)+t(w), soit l'ajout d'une constante indépendante du couple. Le décalage entre l'exposant universel μ−s+t et l'exposant réfléchi étiqueté est donc constant :
\[
\delta(w)=\mu(w)-s_{\min}(w)-s_{\max}(w).
\]
Ainsi la construction satisfait les contraintes de E, et les coordonnées de Θ sont w−δ(w)τ_B. Il en résulte V⊂ImΘ+⟨τ_B⟩. L'inclusion inverse provient du Théorème 2(c), et les translations sont dans V.

Par la définition intrinsèque d_fact=dim(ImΘ+⟨τ_A,τ_B⟩)−2, on obtient bien d_fact=r−2 lorsque l'égalité des espaces est établie. Il n'y a pas de contradiction avec le fait que τ_A+τ_B∈ImΘ : la définition retire les deux directions triviales dans l'espace engendré, pas deux dimensions supplémentaires indépendantes.

## 5. Contrôle du graphe universel de F₁ — complément

Le calcul symbolique exact des produits donne :
\[
TS=y^6+y^5z+y^3+yz+y+z+1,
\]
\[
T^\#S=y^6+y^5z+y^5+y^4z+y^3+z+1.
\]
Les groupes de coefficient total 1 utilisés dans le fichier `AUDIT_CONNEXITE_GRAPHE_F1_2026-12-21.md` sont exacts. Après réétiquetage r↦3−r du support de T# vers celui de T, les neuf arêtes listées forment un arbre couvrant des dix sommets. Sous l'hypothèse (H2), aucune fusion avec un groupe distinct ne détruit ces arêtes.

Ce résultat reste un complément structurel ; il n'est pas nécessaire à la preuve du Théorème 2(c) par préimages.

## 6. Réserves qui empêchent de promouvoir le statut

1. **Portée des hypothèses (H).** Il faut conserver dans tout énoncé de corollaire que les spécialisations satisfont (H1) et (H2), et que la factorisation spécialisée F_v est un choix admissible pour la définition actuelle de D_fact. La suite 4 affirme que F_v=T(x^u) est admissible partout sur F₁, sous ses résultats sur les exceptions et l'irréductibilité.
2. **Lemme d'irréductibilité de T(x^u).** L'argument Capelli dépend de l'identification du groupe des unités de l'ordre maximal du corps cubique de discriminant −23 et de la vérification que l'unité donnée engendre ce groupe modulo torsion. La fiche LMFDB seule est une source de données, pas une preuve autonome de cette structure. Il faut conserver le statut [D]+[Lit] et ne pas le présenter comme Lean-certifié.
3. **Rosenblatt–Seymour.** La transposition de l'argument de factorisation à Z[Λ] est justifiée par la factorialité de cet anneau, mais l'égalité des autocorrélations et les conventions de réciprocité doivent rester écrites explicitement pour prévenir les erreurs de monôme/unité.
4. **Généralité.** Le résultat est conditionnel à la compatibilité universelle et à (H). Il ne démontre ni C2′ globalement, ni la maîtrise des éclatements non réciproques hors du cas F₁.

## 7. Conclusion de statut

- Théorème 2(c), preuve par préimages : **[D]**, preuve corrigée cohérente.
- Théorème 3′ sous (H), avec Λ=⟨ℓ,m⟩ : **[D-cand]**, chaîne algébrique cohérente à ce stade.
- Corollaire D_fact=d_app sur F₁ : **[D-cand]**, dépend du Théorème 3′ et de l'admissibilité de F_v.
- Aucun passage à `LEAN_CERTIFIE` : aucune formalisation Lean nouvelle n'a été produite ou compilée dans cette passe.
