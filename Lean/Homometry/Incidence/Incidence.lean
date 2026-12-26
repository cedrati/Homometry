import Mathlib.RingTheory.Polynomial.Resultant.Basic

/-!
# Incidence matrices of finite subsets

First Lean milestone for the modular-incidence project.
This file deliberately formalizes the definitions and elementary entry lemmas
before attempting the Bier basis and the multi-level diagonalization theorem.
-/

noncomputable section

namespace IncidenceFormalization

/-- The type of all `k`-element subsets of `Fin m`. -/
abbrev Layer (m k : ℕ) := {S : Finset (Fin m) // S.card = k}

/-- The integer incidence coefficient of a column subset `S` in a row subset `Q`. -/
def incidenceEntry {m q s : ℕ}
    (Q : Layer m q) (S : Layer m s) : ℤ :=
  if S.1 ⊆ Q.1 then 1 else 0

/-- The inclusion matrix from `s`-subsets to `q`-subsets. -/
def W (m q s : ℕ) : Matrix (Layer m q) (Layer m s) ℤ :=
  fun Q S => incidenceEntry Q S

@[simp]
theorem W_apply (m q s : ℕ) (Q : Layer m q) (S : Layer m s) :
    W m q s Q S = if S.1 ⊆ Q.1 then 1 else 0 := rfl

/-- An incidence entry is one exactly when the column subset is included
in the row subset. -/
theorem W_apply_eq_one_iff (m q s : ℕ)
    (Q : Layer m q) (S : Layer m s) :
    W m q s Q S = 1 ↔ S.1 ⊆ Q.1 := by
  simp [W, incidenceEntry]

/-- An incidence entry is zero exactly when inclusion fails. -/
theorem W_apply_eq_zero_iff (m q s : ℕ)
    (Q : Layer m q) (S : Layer m s) :
    W m q s Q S = 0 ↔ ¬ S.1 ⊆ Q.1 := by
  simp [W, incidenceEntry]

/-- The incidence matrix has only zero-one entries. -/
theorem W_apply_mem_zero_one (m q s : ℕ)
    (Q : Layer m q) (S : Layer m s) :
    W m q s Q S = 0 ∨ W m q s Q S = 1 := by
  by_cases h : S.1 ⊆ Q.1
  · right
    simp [W, incidenceEntry, h]
  · left
    simp [W, incidenceEntry, h]

/-- A column indexed by `S` can be nonzero in row `Q` only if `S ⊆ Q`. -/
theorem W_apply_ne_zero_iff (m q s : ℕ)
    (Q : Layer m q) (S : Layer m s) :
    W m q s Q S ≠ 0 ↔ S.1 ⊆ Q.1 := by
  simp [W, incidenceEntry]

/-- The Bier vector associated with a subset `A`: its coordinate at `S`
is one precisely when `A ⊆ S`. -/
def bierVector (m k : ℕ) (A : Finset (Fin m)) :
    Layer m k → ℤ :=
  fun S => if A ⊆ S.1 then 1 else 0

@[simp]
theorem bierVector_apply (m k : ℕ) (A : Finset (Fin m))
    (S : Layer m k) :
    bierVector m k A S = if A ⊆ S.1 then 1 else 0 := rfl

/-- The support of a Bier vector consists exactly of the `k`-subsets
containing its indexing set. -/
theorem bierVector_ne_zero_iff (m k : ℕ) (A : Finset (Fin m))
    (S : Layer m k) :
    bierVector m k A S ≠ 0 ↔ A ⊆ S.1 := by
  simp [bierVector]

end IncidenceFormalization