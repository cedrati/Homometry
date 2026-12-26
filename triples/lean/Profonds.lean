/-
Deep twins: the same block at given positions, or at the mirror positions, transmits every wave in the same way.
Lead author: Olivier CEDRATI. AI co-contributor: Claude (Anthropic).
-/
import Mathlib.Data.Matrix.Mul
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace DeepTwins
variable {K : Type*} [Field K]

/-- A stack: `none` is the block, `some (a, d)` is a stretch of the host medium, of any thickness. In the basis of the
two waves that travel in the host (forward, backward), the host is diagonal and the block is any matrix `!![p, q; r, s]`. -/
def layer (p q r s : K) : Option (K × K) → Matrix (Fin 2) (Fin 2) K
  | none => !![p, q; r, s]
  | some (a, d) => !![a, 0; 0, d]

def stack (p q r s : K) (u : List (Option (K × K))) : Matrix (Fin 2) (Fin 2) K := (u.map (layer p q r s)).prod

variable (p q r s : K)

theorem stack_append (u v) : stack p q r s (u ++ v) = stack p q r s u * stack p q r s v := by simp [stack]
theorem stack_cons (x u) : stack p q r s (x :: u) = layer p q r s x * stack p q r s u := by simp [stack]
theorem stack_single (x) : stack p q r s [x] = layer p q r s x := by simp [stack]

/-- The four entries of a stack and of its mirror arrangement, up to the factors `q` and `r`. -/
theorem mirror (u) : r * stack p q r s u 0 0 = r * stack p q r s u.reverse 0 0 ∧
    q * stack p q r s u 1 1 = q * stack p q r s u.reverse 1 1 ∧
    r * stack p q r s u 0 1 = q * stack p q r s u.reverse 1 0 ∧
    q * stack p q r s u 1 0 = r * stack p q r s u.reverse 0 1 := by
  induction u with
  | nil => simp [stack]
  | cons x u ih =>
    obtain ⟨h1, h2, h3, h4⟩ := ih
    rw [List.reverse_cons, stack_append, stack_cons, stack_single]
    rcases x with _ | ⟨a, d⟩ <;> simp only [layer, Matrix.mul_apply, Fin.sum_univ_two, Matrix.of_apply, Matrix.cons_val',
      Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_fin_one] <;> refine ⟨?_, ?_, ?_, ?_⟩
    · linear_combination p * h1 + r * h4
    · linear_combination s * h2 + q * h3
    · linear_combination p * h3 + r * h2
    · linear_combination q * h1 + s * h4
    · linear_combination a * h1
    · linear_combination d * h2
    · linear_combination a * h3
    · linear_combination d * h4

theorem low (u) : stack p q 0 s u 1 0 = 0 ∧ stack p q 0 s u 0 0 = (u.map fun x => layer p q 0 s x 0 0).prod := by
  induction u with
  | nil => simp [stack]
  | cons x u ih =>
    obtain ⟨h1, h2⟩ := ih
    rw [stack_cons]
    rcases x with _ | ⟨a, d⟩ <;> simp [layer, Matrix.mul_apply, Fin.sum_univ_two, h1, h2]

/-- **Deep twins.** The first entry, whose inverse is the transmitted wave (with its phase), is the same for a stack and
for the stack with the same blocks, not turned over, at the mirror positions. It holds with absorption too. -/
theorem same_transmission (u) : stack p q r s u 0 0 = stack p q r s u.reverse 0 0 := by
  by_cases h : r = 0
  · subst h; rw [(low p q s u).2, (low p q s u.reverse).2, List.map_reverse, List.prod_reverse]
  · exact mul_left_cancel₀ h (mirror p q r s u).1

/-- The two reflections, seen from the two sides, are exchanged: their product is the same. -/
theorem same_product (h : r ≠ 0) (k : q ≠ 0) (u) : stack p q r s u 0 1 * stack p q r s u 1 0 =
    stack p q r s u.reverse 0 1 * stack p q r s u.reverse 1 0 := by
  obtain ⟨-, -, h3, h4⟩ := mirror p q r s u
  apply mul_left_cancel₀ (mul_ne_zero h k)
  linear_combination q * stack p q r s u 1 0 * h3 + q * stack p q r s u.reverse 1 0 * h4

/-- **Faces.** When all layers take the same time to cross, a layer of the second medium is `E * Z * E`, where `Z` is the
host layer and `E` is one face, with `E * E = 1`. So the block of the theorem can be any cluster of faces, and two faces
at distance 0 cancel. -/
theorem face_sq (h : p * p + q * r = 1) : !![p, q; r, -p] * !![p, q; r, -p] = (1 : Matrix (Fin 2) (Fin 2) K) := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two]
  · exact h
  · ring
  · ring
  · linear_combination h
end DeepTwins
#print axioms DeepTwins.same_transmission
#print axioms DeepTwins.same_product
#print axioms DeepTwins.face_sq
