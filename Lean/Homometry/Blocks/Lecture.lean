import Mathlib.Data.Finset.Card
import Mathlib.Data.Int.Interval
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.Ring.Rat

/-!
# Lecture directe d'un bord
Auteur principal et responsable scientifique : Olivier CEDRATI.
Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).
-/
namespace Lecture
open Finset

/-- Nombre de paires de `S` à distance `d`. -/
def D (S : Finset ℤ) (d : ℤ) : ℕ := (S.filter (fun x => x + d ∈ S)).card

/-- Si `S ⊆ [0, N]` contient `0, …, j`, alors la présence de `N - j` se lit dans deux distances.
Aucune hypothèse sur le milieu. -/
theorem lecture {S : Finset ℤ} {N j : ℤ} (h0 : ∀ x ∈ S, 0 ≤ x ∧ x ≤ N) (hj : 0 ≤ j)
    (hp : ∀ x, 0 ≤ x → x ≤ j → x ∈ S) :
    D S (N - j) = D S (N - j + 1) + if N - j ∈ S then 1 else 0 := by
  have e : (S.filter (fun x => x + (N - j) ∈ S)) =
      (S.filter (fun x => x + (N - j + 1) ∈ S)).image (· + 1) ∪
        (if N - j ∈ S then {0} else ∅) := by
    ext x
    simp only [mem_union, mem_filter, mem_image]
    constructor
    · rintro ⟨hx, h⟩
      have h1 := h0 x hx
      have h2 := h0 _ h
      by_cases hz : x = 0
      · subst hz
        rw [zero_add] at h
        right; simp [h]
      · left
        have e1 : x - 1 + (N - j + 1) = x + (N - j) := by ring
        have e2 : x - 1 + 1 = x := by ring
        have e3 : x - 1 ∈ S := hp _ (by omega) (by omega)
        exact ⟨x - 1, ⟨e3, e1 ▸ h⟩, e2⟩
    · rintro (⟨y, ⟨hy, h⟩, rfl⟩ | h)
      · have h1 := h0 y hy
        have h2 := h0 _ h
        have e1 : y + (N - j + 1) = y + 1 + (N - j) := by ring
        have e3 : y + 1 ∈ S := hp _ (by omega) (by omega)
        exact ⟨e3, e1 ▸ h⟩
      · split_ifs at h with hN
        · rw [mem_singleton] at h; subst h
          exact ⟨hp 0 le_rfl hj, (zero_add (N - j)).symm ▸ hN⟩
        · simp at h
  unfold D
  rw [e, card_union_of_disjoint, card_image_of_injective _ (add_left_injective 1)]
  · split_ifs <;> simp
  · rw [disjoint_left]
    intro x hx hx'
    obtain ⟨y, hy, rfl⟩ := mem_image.mp hx
    have := h0 y (mem_filter.mp hy).1
    split_ifs at hx' with hN
    · rw [mem_singleton] at hx'; omega
    · simp at hx'

/-- **Tolérance au bruit** : si chaque distance mesurée est fausse de moins de `1/4`,
la lecture par seuil est exacte. -/
theorem tolerance {S : Finset ℤ} {N j : ℤ} (h0 : ∀ x ∈ S, 0 ≤ x ∧ x ≤ N) (hj : 0 ≤ j)
    (hp : ∀ x, 0 ≤ x → x ≤ j → x ∈ S) (m : ℤ → ℚ)
    (hm : ∀ d, |m d - D S d| < 1 / 4) :
    N - j ∈ S ↔ 1 / 2 < m (N - j) - m (N - j + 1) := by
  have h := lecture h0 hj hp
  have h1 := abs_lt.mp (hm (N - j))
  have h2 := abs_lt.mp (hm (N - j + 1))
  by_cases hN : N - j ∈ S
  · rw [if_pos hN] at h
    have h' : (D S (N - j) : ℚ) = D S (N - j + 1) + 1 := by exact_mod_cast h
    exact ⟨fun _ => by linarith [h1.1, h2.2], fun _ => hN⟩
  · rw [if_neg hN, add_zero] at h
    have h' : (D S (N - j) : ℚ) = D S (N - j + 1) := by exact_mod_cast h
    exact ⟨fun c => absurd c hN, fun c => by linarith [h1.2, h2.1]⟩
end Lecture
#print axioms Lecture.lecture
#print axioms Lecture.tolerance
