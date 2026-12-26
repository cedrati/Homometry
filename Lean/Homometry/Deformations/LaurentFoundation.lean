import Mathlib.Tactic.Positivity

/-!
# Fondations du réseau de Laurent pour le Théorème 3'

Cette couche formalise uniquement les opérations sur les exposants du réseau.
Elle ne formalise pas encore l'anneau de groupe, sa factorialité, ni le lemme
de factorisation universelle. Ces obligations restent explicitement séparées.

Le réseau est un groupe abélien additif `Λ`. Une spécialisation entière est
un morphisme additif `v : Λ →+ ℤ`, conformément à la définition de
`π_v(λ)=λ(v)` dans le dossier mathématique.
-/

namespace CedratiMaths.Homometry.LaurentFoundation

variable {Λ : Type*} [AddCommGroup Λ]

/-- Spécialisation d'un exposant universel vers son exposant entier. -/
def specializeExponent (v : Λ →+ ℤ) (μ : Λ) : ℤ := v μ

/-- La spécialisation conserve l'exposant nul. -/
@[simp] theorem specialize_zero (v : Λ →+ ℤ) :
    specializeExponent v 0 = 0 := by
  simp [specializeExponent]

/-- La spécialisation conserve l'addition des exposants. -/
@[simp] theorem specialize_add (v : Λ →+ ℤ) (μ ν : Λ) :
    specializeExponent v (μ + ν) =
      specializeExponent v μ + specializeExponent v ν := by
  simp [specializeExponent]

/-- La spécialisation conserve l'opposé, donc l'involution de réflexion. -/
@[simp] theorem specialize_neg (v : Λ →+ ℤ) (μ : Λ) :
    specializeExponent v (-μ) = -specializeExponent v μ := by
  simp [specializeExponent]

/-- La spécialisation conserve les différences d'exposants. -/
@[simp] theorem specialize_sub (v : Λ →+ ℤ) (μ ν : Λ) :
    specializeExponent v (μ - ν) =
      specializeExponent v μ - specializeExponent v ν := by
  simp [specializeExponent]

/-- Injectivité de la spécialisation sur un support : formulation de (H1)
pour un ensemble donné d'exposants. -/
def InjectiveOnSupport (v : Λ →+ ℤ) (S : Set Λ) : Prop :=
  Set.InjOn (specializeExponent v) S

/-- Sous (H1), une égalité après spécialisation entre deux exposants du
support provient déjà de leur égalité universelle. -/
theorem eq_of_specialize_eq
    (v : Λ →+ ℤ) (S : Set Λ)
    (hS : InjectiveOnSupport v S)
    {μ ν : Λ} (hμ : μ ∈ S) (hν : ν ∈ S)
    (h : specializeExponent v μ = specializeExponent v ν) :
    μ = ν := by
  exact hS hμ hν h

/-- Deux supports peuvent être contrôlés séparément, comme l'exige (H1)
pour supp(F_U) et supp(G_U). -/
structure SupportInjectivity (v : Λ →+ ℤ)
    (supportF supportG : Set Λ) : Prop where
  factor_support : InjectiveOnSupport v supportF
  cofactor_support : InjectiveOnSupport v supportG

/-- Valeur universelle d'un groupe de produits : somme des deux exposants. -/
def productExponent (μ ν : Λ) : Λ := μ + ν

/-- Une spécialisation respecte l'exposant universel de chaque produit. -/
@[simp] theorem specialize_productExponent
    (v : Λ →+ ℤ) (μ ν : Λ) :
    specializeExponent v (productExponent μ ν) =
      specializeExponent v μ + specializeExponent v ν := by
  exact specialize_add v μ ν

/-- Version explicite de la condition « pas de fusion » pour une famille
finie de groupes de produits : deux valeurs universelles distinctes restent
distinctes après spécialisation. -/
def NoProductGroupFusion (v : Λ →+ ℤ) (groupValues : Finset Λ) : Prop :=
  ∀ ⦃a b : Λ⦄, a ∈ groupValues → b ∈ groupValues →
    specializeExponent v a = specializeExponent v b → a = b

/-- La condition de non-fusion interdit toute identification de deux groupes
distincts de la famille considérée. -/
theorem product_groups_remain_distinct
    (v : Λ →+ ℤ) (groupValues : Finset Λ)
    (h : NoProductGroupFusion v groupValues)
    {a b : Λ} (ha : a ∈ groupValues) (hb : b ∈ groupValues)
    (hne : a ≠ b) :
    specializeExponent v a ≠ specializeExponent v b := by
  intro heq
  have hab : a = b := h ha hb heq
  exact hne hab

end CedratiMaths.Homometry.LaurentFoundation
