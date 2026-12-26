/-
Loops: two blocks with the same trace and the same determinant can be exchanged everywhere in a word.
One matrix, S = U + V - t, turns each block into the other.
Lead author: Olivier CEDRATI. AI co-contributor: Claude (Anthropic).
-/
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FinCases

namespace Loops

open Matrix

variable {R : Type*} [CommRing R]

/-- The product of a word: `true` stands for `U`, `false` for `V`. -/
def word (U V : Matrix (Fin 2) (Fin 2) R) : List Bool → Matrix (Fin 2) (Fin 2) R
  | [] => 1
  | true :: w => U * word U V w
  | false :: w => V * word U V w

/-- `S = U + V - t`, where `t` is the common trace. -/
def swap (U V : Matrix (Fin 2) (Fin 2) R) : Matrix (Fin 2) (Fin 2) R :=
  U + V - (U 0 0 + U 1 1) • (1 : Matrix (Fin 2) (Fin 2) R)

theorem swap_comm (U V : Matrix (Fin 2) (Fin 2) R)
    (ht : U 0 0 + U 1 1 = V 0 0 + V 1 1) : swap U V = swap V U := by
  simp [swap, ht, add_comm]

/-- `U S = S V`. -/
theorem step (U V : Matrix (Fin 2) (Fin 2) R)
    (ht : U 0 0 + U 1 1 = V 0 0 + V 1 1)
    (hd : U 0 0 * U 1 1 - U 0 1 * U 1 0 = V 0 0 * V 1 1 - V 0 1 * V 1 0) :
    U * swap U V = swap U V * V := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [swap, Matrix.mul_apply, Fin.sum_univ_two]
  · linear_combination V 0 0 * ht - hd
  · linear_combination V 0 1 * ht
  · linear_combination V 1 0 * ht
  · linear_combination V 1 1 * ht - hd

/-- The exchange, for every word: `W(U,V) S = S W(V,U)`. -/
theorem exchange (U V : Matrix (Fin 2) (Fin 2) R)
    (ht : U 0 0 + U 1 1 = V 0 0 + V 1 1)
    (hd : U 0 0 * U 1 1 - U 0 1 * U 1 0 = V 0 0 * V 1 1 - V 0 1 * V 1 0) (w : List Bool) :
    word U V w * swap U V = swap U V * word V U w := by
  induction w with
  | nil => simp [word]
  | cons b w ih =>
    cases b
    · have h := step V U ht.symm hd.symm
      rw [← swap_comm U V ht] at h
      simp only [word]
      rw [Matrix.mul_assoc, ih, ← Matrix.mul_assoc, h, Matrix.mul_assoc]
    · simp only [word]
      rw [Matrix.mul_assoc, ih, ← Matrix.mul_assoc, step U V ht hd, Matrix.mul_assoc]

/-- So the two loops have the same trace, as soon as `S` is invertible. -/
theorem same_trace (U V T : Matrix (Fin 2) (Fin 2) R)
    (ht : U 0 0 + U 1 1 = V 0 0 + V 1 1)
    (hd : U 0 0 * U 1 1 - U 0 1 * U 1 0 = V 0 0 * V 1 1 - V 0 1 * V 1 0)
    (hT : swap U V * T = 1) (w : List Bool) :
    (word U V w).trace = (word V U w).trace := by
  have hT' : T * swap U V = 1 := mul_eq_one_comm.mp hT
  calc (word U V w).trace = (word U V w * (swap U V * T)).trace := by rw [hT, Matrix.mul_one]
    _ = (swap U V * (word V U w * T)).trace := by
      rw [← Matrix.mul_assoc, exchange U V ht hd, Matrix.mul_assoc]
    _ = (word V U w).trace := by
      rw [Matrix.trace_mul_comm, Matrix.mul_assoc, hT', Matrix.mul_one]

#print axioms exchange
#print axioms same_trace

end Loops
