import Mathlib.Tactic.Positivity

/-!
# Cancellation des signatures résiduelles

Les signatures communes sont représentées par le multiensemble C. Après
annulation, X et Y sont les résidus. Cette couche abstraite formalise
l'égalité de leurs cardinaux et de leurs sommes, puis exclut le cas singleton.
Elle ne prétend pas encore formaliser la construction concrète des signatures
à partir de Phi ; cette instanciation est un théorème séparé.
-/

namespace CedratiMaths.Homometry.MultisetCancellation

variable {α : Type*} [DecidableEq α] [AddCancelCommMonoid α]

/-- Annuler le même multiensemble C des deux côtés conserve le cardinal. -/
theorem residual_card_eq (c x y : Multiset α)
    (hcard : (c + x).card = (c + y).card) : x.card = y.card := by
  have h : c.card + x.card = c.card + y.card := by
    simpa only [Multiset.card_add] using hcard
  exact Nat.add_left_cancel h

/-- Annuler le même multiensemble C conserve la somme. -/
theorem residual_sum_eq (c x y : Multiset α)
    (hsum : (c + x).sum = (c + y).sum) : x.sum = y.sum := by
  have h : c.sum + x.sum = c.sum + y.sum := by
    simpa only [Multiset.sum_add] using hsum
  exact add_left_cancel h

/-- Deux résidus disjoints de cardinal un ne peuvent pas avoir la même somme. -/
theorem singleton_residual_impossible (x y : Multiset α)
    (hdisj : ∀ a, a ∈ x → a ∉ y)
    (hx : x.card = 1) (hy : y.card = 1)
    (hsum : x.sum = y.sum) : False := by
  obtain ⟨a, ha⟩ := Multiset.card_eq_one.mp hx
  obtain ⟨b, hb⟩ := Multiset.card_eq_one.mp hy
  rw [ha, hb] at hsum
  have hab : a = b := by simpa using hsum
  have hxa : a ∈ x := by rw [ha]; simp
  have hnot : a ∉ y := hdisj a hxa
  rw [hb] at hnot
  subst b
  exact hnot (by simp)

/-- Effective residual cardinality at most two is necessarily zero or two. -/
def EffectiveCardZeroOrTwoStatement : Prop :=
  ∀ (c x y : Multiset α),
    (∀ a, a ∈ x → a ∉ y) →
    (c + x).card = (c + y).card →
    (c + x).sum = (c + y).sum →
    x.card ≤ 2 →
    x.card = 0 ∨ x.card = 2

theorem effective_card_zero_or_two :
    EffectiveCardZeroOrTwoStatement (α := α) := by
  intro c x y hdisj hcard hsum hsmall
  have hxy : x.card = y.card := residual_card_eq c x y hcard
  have hsum' : x.sum = y.sum := residual_sum_eq c x y hsum
  by_cases hzero : x.card = 0
  · exact Or.inl hzero
  · have hnotone : x.card ≠ 1 := by
      intro hone
      have hyone : y.card = 1 := by omega
      exact (singleton_residual_impossible x y hdisj hone hyone hsum').elim
    right
    omega

/-- Integer-specialized statement used by the generated claim audit. -/
def EffectiveCardZeroOrTwoIntStatement : Prop :=
  EffectiveCardZeroOrTwoStatement (α := ℤ)


/-!
## Canonical maximal common part

For two multisets, their intersection is the pointwise minimum of
multiplicities. The two residuals are the multiset differences. This gives
the canonical decomposition after cancelling every common occurrence.
-/

/-- The maximal common multiset, taking the minimum multiplicity of each
element on the two sides. -/
def maximalCommonPart (a b : Multiset α) : Multiset α := a ∩ b

/-- Left residual after cancelling the maximal common part. -/
def leftResidual (a b : Multiset α) : Multiset α := a - b

/-- Right residual after cancelling the maximal common part. -/
def rightResidual (a b : Multiset α) : Multiset α := b - a

/-- The canonical common part is contained in the left multiset. -/
theorem maximalCommonPart_le_left (a b : Multiset α) :
    maximalCommonPart a b ≤ a := by
  exact Multiset.inter_le_left

/-- The canonical common part is contained in the right multiset. -/
theorem maximalCommonPart_le_right (a b : Multiset α) :
    maximalCommonPart a b ≤ b := by
  exact Multiset.inter_le_right

/-- Every multiset contained in both sides is contained in their canonical
maximal common part. This is maximality with multiplicities, not merely
equality of supports. -/
theorem le_maximalCommonPart {a b d : Multiset α}
    (hda : d ≤ a) (hdb : d ≤ b) :
    d ≤ maximalCommonPart a b := by
  exact Multiset.le_inter hda hdb

/-- Left multiset decomposes as maximal common part plus left residual. -/
theorem maximalCommonPart_add_leftResidual (a b : Multiset α) :
    maximalCommonPart a b + leftResidual a b = a := by
  dsimp [maximalCommonPart, leftResidual]
  calc
    a ∩ b + (a - b) = (a - b) + a ∩ b := by ac_rfl
    _ = a := Multiset.sub_add_inter a b

/-- Right multiset decomposes as maximal common part plus right residual. -/
theorem maximalCommonPart_add_rightResidual (a b : Multiset α) :
    maximalCommonPart a b + rightResidual a b = b := by
  dsimp [maximalCommonPart, rightResidual]
  calc
    a ∩ b + (b - a) = (b - a) + b ∩ a := by
      rw [Multiset.inter_comm]
      ac_rfl
    _ = b := Multiset.sub_add_inter b a

/-- The two residual supports are disjoint after maximal cancellation. -/
theorem residuals_disjoint (a b : Multiset α) :
    ∀ x, x ∈ leftResidual a b → x ∉ rightResidual a b := by
  intro x hleft hright
  have hleftCount : 0 < Multiset.count x (a - b) :=
    Multiset.count_pos.mpr hleft
  have hrightCount : 0 < Multiset.count x (b - a) :=
    Multiset.count_pos.mpr hright
  rw [Multiset.count_sub] at hleftCount hrightCount
  omega

/-- Equal original cardinalities imply equal cardinalities of the canonical
maximal-cancellation residuals. -/
theorem maximalResidual_card_eq (a b : Multiset α)
    (hab : a.card = b.card) :
    (leftResidual a b).card = (rightResidual a b).card := by
  apply residual_card_eq (maximalCommonPart a b)
  calc
    (maximalCommonPart a b + leftResidual a b).card = a.card :=
      congrArg Multiset.card (maximalCommonPart_add_leftResidual a b)
    _ = b.card := hab
    _ = (maximalCommonPart a b + rightResidual a b).card :=
      (congrArg Multiset.card (maximalCommonPart_add_rightResidual a b)).symm

/-- Equal total sums survive maximal common cancellation. -/
theorem maximalResidual_sum_eq (a b : Multiset α)
    (hab : a.sum = b.sum) :
    (leftResidual a b).sum = (rightResidual a b).sum := by
  apply residual_sum_eq (maximalCommonPart a b)
  calc
    (maximalCommonPart a b + leftResidual a b).sum = a.sum :=
      congrArg Multiset.sum (maximalCommonPart_add_leftResidual a b)
    _ = b.sum := hab
    _ = (maximalCommonPart a b + rightResidual a b).sum :=
      (congrArg Multiset.sum (maximalCommonPart_add_rightResidual a b)).symm

/-- The effective residual multiplicity, defined after cancelling all common
occurrences with their full multiplicities. -/
def effectiveResidualMultiplicity (a b : Multiset α) : Nat :=
  (leftResidual a b).card

/-- Under equal original cardinalities, either residual side has the same
effective multiplicity. -/
theorem effectiveResidualMultiplicity_eq_right (a b : Multiset α)
    (hab : a.card = b.card) :
    effectiveResidualMultiplicity a b = (rightResidual a b).card := by
  exact maximalResidual_card_eq a b hab

end CedratiMaths.Homometry.MultisetCancellation
