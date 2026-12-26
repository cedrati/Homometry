/-
La famille des sept triplets est un pavage par {0, 1, 5} avec un trou.
Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeur IA : Claude (Anthropic).
-/
import Mathlib.Algebra.Polynomial.Basic
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace Brique
open Finset Polynomial

/-- Les deux ensembles de la famille, de taille n = k + 10. -/
def A (k : ℕ) : Finset ℕ := {0, 1} ∪ Ico 3 (k + 7) ∪ {k + 9, k + 10, k + 11, k + 15}
def B (k : ℕ) : Finset ℕ := {0} ∪ Ico 3 (k + 7) ∪ {k + 8, k + 9, k + 10, k + 14, k + 15}

noncomputable def pol (S : Finset ℕ) : ℤ[X] := ∑ a ∈ S, X ^ a

theorem bloc (k : ℕ) : (1 - X : ℤ[X]) * ∑ a ∈ Ico 3 (k + 7), X ^ a = X ^ 3 - X ^ (k + 7) := by
  induction k with
  | zero => simp [Finset.sum_Ico_eq_sum_range, Finset.sum_range_succ]; ring
  | succ k ih => rw [show k + 1 + 7 = (k + 7) + 1 by ring, Finset.sum_Ico_succ_top (by omega), mul_add, ih]; ring

theorem polA (k : ℕ) : pol (A k) = 1 + X + ∑ a ∈ Ico 3 (k + 7), X ^ a + (X ^ (k + 9) + X ^ (k + 10) + X ^ (k + 11) + X ^ (k + 15)) := by
  have d1 : Disjoint ({0, 1} ∪ Ico 3 (k + 7)) ({k + 9, k + 10, k + 11, k + 15} : Finset ℕ) := by
    rw [disjoint_left]; intro a; simp only [mem_union, mem_insert, mem_singleton, mem_Ico]; omega
  have d2 : Disjoint ({0, 1} : Finset ℕ) (Ico 3 (k + 7)) := by
    rw [disjoint_left]; intro a; simp only [mem_insert, mem_singleton, mem_Ico]; omega
  rw [pol, A, sum_union d1, sum_union d2, sum_pair (by omega), sum_insert (by simp), sum_insert (by simp), sum_pair (by omega)]
  ring

theorem polB (k : ℕ) : pol (B k) = 1 + ∑ a ∈ Ico 3 (k + 7), X ^ a + (X ^ (k + 8) + X ^ (k + 9) + X ^ (k + 10) + X ^ (k + 14) + X ^ (k + 15)) := by
  have d1 : Disjoint ({0} ∪ Ico 3 (k + 7)) ({k + 8, k + 9, k + 10, k + 14, k + 15} : Finset ℕ) := by
    rw [disjoint_left]; intro a; simp only [mem_union, mem_insert, mem_singleton, mem_Ico]; omega
  have d2 : Disjoint ({0} : Finset ℕ) (Ico 3 (k + 7)) := by
    rw [disjoint_left]; intro a; simp only [mem_singleton, mem_Ico]; omega
  rw [pol, B, sum_union d1, sum_union d2, sum_singleton, sum_insert (by simp), sum_insert (by simp), sum_insert (by simp), sum_pair (by omega)]
  ring

/-- **Pavage avec un trou.** `(1 - y³) A = (1 + y + y⁵)(1 - yⁿ⁻³ + yⁿ - yⁿ⁺³)` : la brique {0, 1, 5} aux places
0, 3, 6, …, sauf n - 3. Pour `B`, la même chose avec la brique miroir {0, 4, 5}. Ici n = k + 10. -/
theorem pavage (k : ℕ) :
    (1 - X ^ 3) * pol (A k) = (1 + X + X ^ 5) * (1 - X ^ (k + 7) + X ^ (k + 10) - X ^ (k + 13)) ∧
    (1 - X ^ 3) * pol (B k) = (1 + X ^ 4 + X ^ 5) * (1 - X ^ (k + 7) + X ^ (k + 10) - X ^ (k + 13)) := by
  have h := bloc k
  constructor
  · rw [polA]; linear_combination (1 + X + X ^ 2) * h
  · rw [polB]; linear_combination (1 + X + X ^ 2) * h
end Brique
#print axioms Brique.pavage
