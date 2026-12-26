import Mathlib.Tactic.Ring

/-!
# Newton two-pair divisibility core

This file formalizes the algebraic core of Lemme N. It does not formalize the
combinatorial passage from a class with effective multiplicity at most two
to the four residual forms; that reduction remains a separate obligation.
-/

namespace CedratiMaths.Homometry.Newton

variable {R : Type*} [CommRing R]

/-- The q-th power sum of a pair. -/
def pairPowerSum (a b : R) (q : Nat) : R := a ^ q + b ^ q

/-- Difference of the q-th power sums of two pairs. -/
def powerDifference (x y u w : R) (q : Nat) : R :=
  pairPowerSum x y q - pairPowerSum u w q

/-- Newton's two-variable recurrence for a pair of elements. -/
lemma pairPowerSum_newton (a b : R) (q : Nat) :
    pairPowerSum a b (q + 2) =
      (a + b) * pairPowerSum a b (q + 1) - a * b * pairPowerSum a b q := by
  simp only [pairPowerSum, pow_add, pow_one, pow_two]
  ring

/-- Exact divisibility statement underlying the two-residual-form case of Lemme N.

If two pairs have the same first power sum and 2 is invertible (expressed by
the supplied half), then every higher power-sum difference is a multiple of
the quadratic difference. This is the algebraic core only; the combinatorial
identification of the residual pairs is not included here.
-/
def LemmaNCoreStatement : Prop :=
  ∀ (R : Type*) [CommRing R] (half : R), 2 * half = 1 →
    ∀ (x y u w : R), x + y = u + w → ∀ q : Nat,
      ∃ c : R,
        powerDifference x y u w q =
          powerDifference x y u w 2 * c

theorem lemmaN_core : LemmaNCoreStatement := by
  intro R inst half hhalf x y u w hsum q
  let d : Nat → R := powerDifference x y u w

  have hD2 : d 2 = 2 * (u * w - x * y) := by
    dsimp [d, powerDifference, pairPowerSum]
    have hw : w = x + y - u := by
      calc
        w = (u + w) - u := by ring
        _ = (x + y) - u := by rw [← hsum]
    rw [hw]
    ring

  have hfactor : u * w - x * y = d 2 * half := by
    rw [hD2]
    calc
      u * w - x * y = 1 * (u * w - x * y) := by ring
      _ = (2 * half) * (u * w - x * y) := by rw [hhalf]
      _ = 2 * (u * w - x * y) * half := by ring

  have hrec (n : Nat) :
      d (n + 2) =
        (x + y) * d (n + 1) - x * y * d n
          + d 2 * (half * pairPowerSum u w n) := by
    change pairPowerSum x y (n + 2) - pairPowerSum u w (n + 2) =
      (x + y) * (pairPowerSum x y (n + 1) - pairPowerSum u w (n + 1))
        - x * y * (pairPowerSum x y n - pairPowerSum u w n)
        + (pairPowerSum x y 2 - pairPowerSum u w 2)
          * (half * pairPowerSum u w n)
    rw [pairPowerSum_newton x y n, pairPowerSum_newton u w n]
    rw [← hsum]
    calc
      (x + y) * pairPowerSum x y (n + 1) - x * y * pairPowerSum x y n
          - ((x + y) * pairPowerSum u w (n + 1) - u * w * pairPowerSum u w n)
        =
        (x + y) * (pairPowerSum x y (n + 1) - pairPowerSum u w (n + 1))
          - x * y * (pairPowerSum x y n - pairPowerSum u w n)
          + (u * w - x * y) * pairPowerSum u w n := by ring
      _ =
        (x + y) * (pairPowerSum x y (n + 1) - pairPowerSum u w (n + 1))
          - x * y * (pairPowerSum x y n - pairPowerSum u w n)
          + d 2 * (half * pairPowerSum u w n) := by
            rw [hfactor]
            ring

  induction q using Nat.twoStepInduction with
  | zero =>
      refine ⟨0, ?_⟩
      dsimp [d, powerDifference, pairPowerSum]
      simp
  | one =>
      refine ⟨0, ?_⟩
      change d 1 = d 2 * 0
      simp [d, powerDifference, pairPowerSum, hsum]
  | more n ih0 ih1 =>
      obtain ⟨c0, hc0⟩ := ih0
      obtain ⟨c1, hc1⟩ := ih1
      change d n = d 2 * c0 at hc0
      change d (n + 1) = d 2 * c1 at hc1
      refine ⟨(x + y) * c1 - x * y * c0 + half * pairPowerSum u w n, ?_⟩
      change d (n + 2) =
        d 2 * ((x + y) * c1 - x * y * c0 + half * pairPowerSum u w n)
      rw [hrec n, hc1, hc0]
      ring

end CedratiMaths.Homometry.Newton
