/-
Two states see no order, three states can: the law behind the deep twins.
Lead author: Olivier CEDRATI. AI co-contributor: Claude (Anthropic).
-/
import Mathlib.Data.Matrix.Mul
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Arrow
open Matrix
variable {n : Type*} [Fintype n] [DecidableEq n] {K : Type*} [Field K]

/-- `none` is the block, `some z` is free evolution: each state `i` is multiplied by `z i`. -/
def step (X : Matrix n n K) : Option (n → K) → Matrix n n K
  | none => X
  | some z => diagonal z
def run (X : Matrix n n K) (u : List (Option (n → K))) : Matrix n n K := (u.map (step X)).prod

/-- **The law.** If the block is balanced (`d i * X i j = X j i * d j` with weights `d ≠ 0`), a history and the history with
its steps in the opposite order give every state the same amplitude to come back to itself. -/
theorem no_arrow (X : Matrix n n K) (d : n → K) (hd : ∀ i, d i ≠ 0) (h : diagonal d * X = Xᵀ * diagonal d) (u) (i : n) :
    run X u i i = run X u.reverse i i := by
  have key : ∀ u, diagonal d * run X u = (run X u.reverse)ᵀ * diagonal d := by
    intro u
    induction u with
    | nil => simp [run]
    | cons x u ih =>
      have s : diagonal d * step X x = (step X x)ᵀ * diagonal d := by
        rcases x with _ | z
        · exact h
        · simp [step, diagonal_mul_diagonal, mul_comm]
      have a : run X (x :: u) = step X x * run X u := by simp [run]
      have b : run X (x :: u).reverse = run X u.reverse * step X x := by simp [run]
      rw [a, b, transpose_mul, ← Matrix.mul_assoc, s, Matrix.mul_assoc, ih, Matrix.mul_assoc]
  have e := congrFun (congrFun (key u) i) i
  rw [diagonal_mul, mul_diagonal, transpose_apply, mul_comm] at e
  exact mul_right_cancel₀ (hd i) e

/-- With two states, every block whose two exchanges are possible is balanced. -/
theorem two_states (p q r s : K) : diagonal ![r, q] * !![p, q; r, s] = !![p, q; r, s]ᵀ * diagonal ![r, q] := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [diagonal_mul, mul_diagonal, mul_comm]

/-- With three states, a block that turns `0 → 1 → 2 → 0` sees the order of two waits. -/
theorem three_states : run (K := ℚ) !![0, 1, 0; 0, 0, 1; 1, 0, 0] [none, some ![1, 2, 1], none, some ![1, 1, 3], none] 0 0 = 6 ∧
    run (K := ℚ) !![0, 1, 0; 0, 0, 1; 1, 0, 0] [none, some ![1, 1, 3], none, some ![1, 2, 1], none] 0 0 = 1 := by
  decide +kernel

/-- A loop with four steps splits into two triangles. -/
theorem square (X : Matrix (Fin 4) (Fin 4) K) : X 0 1 * X 1 2 * X 2 3 * X 3 0 * (X 0 2 * X 2 0) =
    (X 0 1 * X 1 2 * X 2 0) * (X 0 2 * X 2 3 * X 3 0) := by ring
/-- **Several blocks.** If all the pieces of a history are balanced with the same weights, the pieces in the opposite order
give every state the same amplitude to come back to itself. -/
theorem same_weights (d : n → K) (hd : ∀ i, d i ≠ 0) (l : List (Matrix n n K))
    (h : ∀ X ∈ l, diagonal d * X = Xᵀ * diagonal d) (i : n) : l.prod i i = l.reverse.prod i i := by
  have key : diagonal d * l.prod = (l.reverse.prod)ᵀ * diagonal d := by
    induction l with
    | nil => simp
    | cons X l ih =>
      rw [List.reverse_cons, List.prod_append, List.prod_cons, List.prod_singleton, transpose_mul, ← Matrix.mul_assoc,
        h X (by simp), Matrix.mul_assoc, ih (fun Y hY => h Y (by simp [hY])), Matrix.mul_assoc]
  have e := congrFun (congrFun key i) i
  rw [diagonal_mul, mul_diagonal, transpose_apply, mul_comm] at e
  exact mul_right_cancel₀ (hd i) e
end Arrow
#print axioms Arrow.no_arrow
#print axioms Arrow.two_states
#print axioms Arrow.three_states
#print axioms Arrow.square
#print axioms Arrow.same_weights
