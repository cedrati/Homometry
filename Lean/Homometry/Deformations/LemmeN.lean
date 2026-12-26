import Mathlib.Algebra.BigOperators.Group.Multiset.Basic
import Mathlib.Algebra.Ring.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! # Lemme N, assemblage : multiplicité effective au plus deux.
`C` = formes communes, `X`, `Y` = formes résiduelles d'une classe (éléments d'un anneau commutatif où 2 est inversible).
La borne `X.card ≤ 2` est une HYPOTHÈSE : elle est fausse en général. -/

namespace CedratiMaths.Homometry.LemmeN
variable {R : Type*} [CommRing R]

/-- Récurrence à deux variables : la différence d'ordre q est multiple de celle d'ordre 2. -/
theorem pair_dvd (half : R) (hh : 2 * half = 1) (x y u w : R) (hs : x + y = u + w) :
    ∀ q : ℕ, (x ^ 2 + y ^ 2 - (u ^ 2 + w ^ 2)) ∣ (x ^ q + y ^ q - (u ^ q + w ^ q))
  | 0 => ⟨0, by ring⟩
  | 1 => ⟨0, by linear_combination hs⟩
  | q + 2 => by
      obtain ⟨a, ha⟩ := pair_dvd half hh x y u w hs q
      obtain ⟨b, hb⟩ := pair_dvd half hh x y u w hs (q + 1)
      refine ⟨(x + y) * b - x * y * a + half * (u ^ q + w ^ q), ?_⟩
      have key : x ^ (q+2) + y ^ (q+2) - (u ^ (q+2) + w ^ (q+2)) =
          (x + y) * (x ^ (q+1) + y ^ (q+1) - (u ^ (q+1) + w ^ (q+1)))
          - x * y * (x ^ q + y ^ q - (u ^ q + w ^ q))
          + (u * w - x * y) * (u ^ q + w ^ q) := by
        linear_combination (u ^ (q+1) + w ^ (q+1)) * hs
      have h2 : u * w - x * y = half * (x ^ 2 + y ^ 2 - (u ^ 2 + w ^ 2)) := by
        linear_combination (x * y - u * w) * hh - half * (x + y + u + w) * hs
      rw [key, ha, hb, h2]; ring

/-- **Lemme N** pour une classe : si au plus deux formes restent après simplification,
toutes les sommes de puissances sont dans l'idéal engendré par la quadrique de la classe. -/
theorem lemmeN (half : R) (hh : 2 * half = 1) (C X Y : Multiset R)
    (hcard : (C + X).card = (C + Y).card) (hsum : (C + X).sum = (C + Y).sum)
    (hX : X.card ≤ 2) (q : ℕ) :
    (((C + X).map (· ^ 2)).sum - ((C + Y).map (· ^ 2)).sum) ∣
      (((C + X).map (· ^ q)).sum - ((C + Y).map (· ^ q)).sum) := by
  have hc : X.card = Y.card := by simpa using hcard
  have hs : X.sum = Y.sum := by simpa using hsum
  have red : ∀ n : ℕ, ((C + X).map (· ^ n)).sum - ((C + Y).map (· ^ n)).sum =
      (X.map (· ^ n)).sum - (Y.map (· ^ n)).sum := by intro n; simp
  rw [red 2, red q]
  have h : X.card = 0 ∨ X.card = 1 ∨ X.card = 2 := by omega
  rcases h with h | h | h
  · have hy : Y.card = 0 := by omega
    rw [Multiset.card_eq_zero] at h hy; subst h; subst hy; simp
  · obtain ⟨a, rfl⟩ := Multiset.card_eq_one.mp h
    obtain ⟨b, rfl⟩ := Multiset.card_eq_one.mp (hc ▸ h)
    have : a = b := by simpa using hs
    subst this; simp
  · obtain ⟨x, y, rfl⟩ := Multiset.card_eq_two.mp h
    obtain ⟨u, w, rfl⟩ := Multiset.card_eq_two.mp (hc ▸ h)
    have hs' : x + y = u + w := by simpa using hs
    simpa using pair_dvd half hh x y u w hs' q

end CedratiMaths.Homometry.LemmeN
#print axioms CedratiMaths.Homometry.LemmeN.lemmeN
