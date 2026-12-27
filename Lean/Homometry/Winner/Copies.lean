/-
One winner for all powers: a finite test, and the same test on several copies.
Lead author: Olivier CEDRATI. AI co-contributor: Claude (Anthropic).

* `sum_exp_le`: two finite lists of real numbers with the same sum. If the partial sums of the first
  one, in decreasing order, never exceed those of the second one, then `∑ exp (s x) ≤ ∑ exp (s y)`
  for every real `s`. This is the inequality of Karamata.
* `test`: the same for positive integers, with products: the partial products are compared exactly.
* `copies`: if the test succeeds for the products of `N` terms, the same side wins for every power.
* `example_wins`: a pair of twins where the test needs 2 copies.
-/
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Algebra.BigOperators.Module
import Mathlib.Algebra.BigOperators.Ring.Multiset
import Mathlib.Data.List.Sort

namespace Copies
open Finset Real

/-- Abel summation: decreasing weights and partial sums `≥ 0`, with total 0. -/
lemma abel {n : ℕ} {c d : ℕ → ℝ} (hc : ∀ i, i + 1 < n → c (i + 1) ≤ c i)
    (hd : ∀ k, k ≤ n → 0 ≤ ∑ i ∈ range k, d i) (h0 : ∑ i ∈ range n, d i = 0) :
    0 ≤ ∑ i ∈ range n, c i * d i := by
  have h := Finset.sum_range_by_parts c d n
  simp only [smul_eq_mul] at h
  rw [h, h0, mul_zero, zero_sub, ← sum_neg_distrib]
  refine sum_nonneg fun i hi => ?_
  have hi' := Finset.mem_range.mp hi
  have h1 := hc i (by omega)
  have h2 := hd (i + 1) (by omega)
  nlinarith

/-- Inequality of Karamata for `exp (s x)`. The second list needs no order. -/
theorem sum_exp_le {n : ℕ} {x y : ℕ → ℝ} (hx : ∀ i, i + 1 < n → x (i + 1) ≤ x i)
    (hle : ∀ k, k ≤ n → ∑ i ∈ range k, x i ≤ ∑ i ∈ range k, y i)
    (h0 : ∑ i ∈ range n, x i = ∑ i ∈ range n, y i) (s : ℝ) :
    ∑ i ∈ range n, exp (s * x i) ≤ ∑ i ∈ range n, exp (s * y i) := by
  have key : 0 ≤ ∑ i ∈ range n, (s * exp (s * x i)) * (y i - x i) := by
    refine abel (fun i hi => ?_) (fun k hk => ?_) ?_
    · rcases le_total 0 s with h | h
      · exact mul_le_mul_of_nonneg_left (exp_le_exp.mpr (mul_le_mul_of_nonneg_left (hx i hi) h)) h
      · exact mul_le_mul_of_nonpos_left (exp_le_exp.mpr (mul_le_mul_of_nonpos_left (hx i hi) h)) h
    · rw [sum_sub_distrib]; linarith [hle k hk]
    · rw [sum_sub_distrib, h0, sub_self]
  have : ∀ i, (s * exp (s * x i)) * (y i - x i) ≤ exp (s * y i) - exp (s * x i) := by
    intro i
    have h1 := add_one_le_exp (s * y i - s * x i)
    have h2 := exp_pos (s * x i)
    have h3 : exp (s * y i) = exp (s * x i) * exp (s * y i - s * x i) := by
      rw [← exp_add]; congr 1; ring
    rw [h3]; nlinarith
  have := sum_le_sum fun i (_ : i ∈ range n) => this i
  rw [sum_sub_distrib] at this
  linarith

/-- Compares the partial products of two lists, and asks for the same total product. -/
def partials : ℕ → ℕ → List ℕ → List ℕ → Bool
  | p, q, [], [] => p == q
  | p, q, a :: l, b :: m => Nat.ble (p * a) (q * b) && partials (p * a) (q * b) l m
  | _, _, _, _ => false

/-- The first list is positive and in decreasing order. -/
def decreasing : List ℕ → Bool
  | [] => true
  | [a] => Nat.blt 0 a
  | a :: b :: l => Nat.ble b a && decreasing (b :: l)

lemma decreasing_pos : ∀ {l : List ℕ}, decreasing l = true → ∀ a ∈ l, 0 < a
  | [], _, a, h => by simp at h
  | [b], h, a, ha => by
      simp only [decreasing, Nat.blt_eq] at h; simp only [List.mem_singleton] at ha; omega
  | b :: c :: l, h, a, ha => by
      simp only [decreasing, Bool.and_eq_true, Nat.ble_eq] at h
      have ih := decreasing_pos h.2
      rcases List.mem_cons.mp ha with rfl | h'
      · have := ih c (by simp); omega
      · exact ih a h'

/-- The sum of the powers of a multiset of positive integers. -/
noncomputable def power (s : ℝ) (A : Multiset ℕ) : ℝ := (A.map fun a : ℕ => (a : ℝ) ^ s).sum

/-- The weighted form, by induction on the lists, with the partial products as state. -/
lemma run (s : ℝ) : ∀ (l m : List ℕ) (p q : ℕ), 0 < p → p ≤ q → decreasing l = true →
    (∀ b ∈ m, 0 < b) → partials p q l m = true → ∀ c : ℝ, (∀ a ∈ l, s * (a : ℝ) ^ s ≤ c) →
    (l.map fun a : ℕ => (a : ℝ) ^ s).sum ≤
      (m.map fun a : ℕ => (a : ℝ) ^ s).sum + c * (log q - log p)
  | [], [], p, q, _, _, _, _, h, c, _ => by
      simp only [partials, beq_iff_eq] at h; simp [h]
  | [], b :: m, p, q, _, _, _, _, h, c, _ => by simp [partials] at h
  | a :: l, [], p, q, _, _, _, _, h, c, _ => by simp [partials] at h
  | a :: l, b :: m, p, q, hp, hpq, hd, hm, h, c, hc => by
      simp only [partials, Bool.and_eq_true, Nat.ble_eq] at h
      have ha : 0 < a := decreasing_pos hd a (by simp)
      have hb : 0 < b := hm b (by simp)
      have ha' : (0:ℝ) < a := by exact_mod_cast ha
      have hb' : (0:ℝ) < b := by exact_mod_cast hb
      have hp' : (0:ℝ) < p := by exact_mod_cast hp
      have hq' : (0:ℝ) < q := by exact_mod_cast hp.trans_le hpq
      have hd' : decreasing l = true := by
        cases l with
        | nil => rfl
        | cons e l => simp only [decreasing, Bool.and_eq_true] at hd; exact hd.2
      have hmax : ∀ e ∈ l, s * (e : ℝ) ^ s ≤ s * (a : ℝ) ^ s := by
        have hle : ∀ {l : List ℕ} {a : ℕ}, decreasing (a :: l) = true → ∀ e ∈ l, e ≤ a := by
          intro l
          induction l with
          | nil => intro a _ e he; simp at he
          | cons f l ih =>
            intro a h e he
            simp only [decreasing, Bool.and_eq_true, Nat.ble_eq] at h
            rcases List.mem_cons.mp he with rfl | h'
            · exact h.1
            · exact (ih h.2 e h').trans h.1
        intro e he
        have h1 : (e : ℝ) ≤ a := by exact_mod_cast hle hd e he
        have h2 : (0:ℝ) < e := by exact_mod_cast decreasing_pos hd' e he
        rcases le_total 0 s with hs | hs
        · exact mul_le_mul_of_nonneg_left (rpow_le_rpow h2.le h1 hs) hs
        · exact mul_le_mul_of_nonpos_left (rpow_le_rpow_of_nonpos h2 h1 hs) hs
      have ih := run s l m (p * a) (q * b) (Nat.mul_pos hp ha) h.1 hd'
        (fun e he => hm e (by simp [he])) h.2 _ hmax
      push_cast at ih
      rw [log_mul hq'.ne' hb'.ne', log_mul hp'.ne' ha'.ne'] at ih
      have t : s * (a : ℝ) ^ s * (log b - log a) ≤ (b : ℝ) ^ s - (a : ℝ) ^ s := by
        have h1 := add_one_le_exp (s * (log b - log a))
        have h2 := rpow_pos_of_pos ha' s
        have h3 : (b : ℝ) ^ s = (a : ℝ) ^ s * exp (s * (log b - log a)) := by
          rw [rpow_def_of_pos hb', rpow_def_of_pos ha', ← exp_add]; congr 1; ring
        rw [h3]; nlinarith
      have g : (0:ℝ) ≤ log q - log p := sub_nonneg.mpr (log_le_log hp' (by exact_mod_cast hpq))
      have u := mul_le_mul_of_nonneg_right (hc a (by simp)) g
      simp only [List.map_cons, List.sum_cons]
      linarith

/-- **The test.** Exact comparison of partial products gives the same winner for every power. -/
theorem test {l m : List ℕ} (hl : decreasing l = true) (hm : ∀ b ∈ m, 0 < b)
    (h : partials 1 1 l m = true) (s : ℝ) : power s l ≤ power s m := by
  have := run s l m 1 1 one_pos le_rfl hl hm h
    (∑ a ∈ l.toFinset, |s * (a : ℝ) ^ s|) (fun a ha => (le_abs_self _).trans
      (single_le_sum (f := fun a : ℕ => |s * (a : ℝ) ^ s|) (fun _ _ => abs_nonneg _)
        (List.mem_toFinset.mpr ha)))
  simpa [power] using this

/-- All products of `N` terms, one from each copy of the list. -/
def prods (A : Multiset ℕ) : ℕ → Multiset ℕ
  | 0 => {1}
  | N + 1 => (prods A N ×ˢ A).map fun x => x.1 * x.2

lemma power_mul (s : ℝ) (A B : Multiset ℕ) :
    power s ((A ×ˢ B).map fun x => x.1 * x.2) = power s A * power s B := by
  unfold power
  rw [Multiset.map_map, ← Multiset.sum_map_mul_right]
  induction A using Multiset.induction_on with
  | empty => simp
  | cons a A ih =>
    simp only [Multiset.cons_product, Multiset.map_add, Multiset.sum_add, Multiset.map_cons,
      Multiset.sum_cons, ih, Multiset.map_map]
    congr 1
    rw [← Multiset.sum_map_mul_left]
    refine congrArg _ (Multiset.map_congr rfl fun b _ => ?_)
    simp [mul_rpow]

lemma power_prods (s : ℝ) (A : Multiset ℕ) : ∀ N, power s (prods A N) = power s A ^ N
  | 0 => by simp [prods, power]
  | N + 1 => by rw [prods, power_mul, power_prods s A N, pow_succ]

lemma power_nonneg (s : ℝ) (A : Multiset ℕ) : 0 ≤ power s A := by
  refine Multiset.sum_nonneg fun x hx => ?_
  obtain ⟨a, -, rfl⟩ := Multiset.mem_map.mp hx
  positivity

/-- **Copies.** If the test succeeds for the products of `N` terms, then the second list has the
larger sum of powers, for every real power. -/
theorem copies {A B : Multiset ℕ} {N : ℕ} (hN : N ≠ 0) {l m : List ℕ} (hA : prods A N = l)
    (hB : prods B N = m) (hl : decreasing l = true) (hm : ∀ b ∈ m, 0 < b)
    (h : partials 1 1 l m = true) (s : ℝ) : power s A ≤ power s B := by
  have := test hl hm h s
  rw [← hA, ← hB, power_prods, power_prods] at this
  exact le_of_pow_le_pow_left₀ hN (power_nonneg s B) this

/-! ## A pair of twins where the test needs two copies -/

/-- The same products, as a list. -/
def prodsL (A : List ℕ) : ℕ → List ℕ
  | 0 => [1]
  | N + 1 => (prodsL A N).flatMap fun x => A.map fun y => x * y

lemma prods_coe (A : List ℕ) : ∀ N, prods (A : Multiset ℕ) N = (prodsL A N : Multiset ℕ)
  | 0 => rfl
  | N + 1 => by
      rw [prods, prods_coe A N, Multiset.coe_product, Multiset.map_coe, prodsL]
      congr 1
      simp [SProd.sprod, List.product, List.map_flatMap, List.map_map, Function.comp_def]

/-- The test for `N` copies, as a computation. -/
def check (A B : List ℕ) (N : ℕ) : Bool :=
  let l := (prodsL A N).insertionSort (fun a b => b ≤ a)
  let m := (prodsL B N).insertionSort (fun a b => b ≤ a)
  decreasing l && decreasing m && partials 1 1 l m

theorem check_wins {A B : List ℕ} {N : ℕ} (hN : N ≠ 0) (h : check A B N = true) (s : ℝ) :
    power s A ≤ power s B := by
  simp only [check, Bool.and_eq_true] at h
  refine copies hN ?_ ?_ h.1.1 (decreasing_pos h.1.2) h.2 s
  · rw [prods_coe]; exact Multiset.coe_eq_coe.mpr (List.perm_insertionSort _ _).symm
  · rw [prods_coe]; exact Multiset.coe_eq_coe.mpr (List.perm_insertionSort _ _).symm

/-- Distances of an increasing list of points. -/
def distances : List ℕ → List ℕ
  | [] => []
  | a :: l => l.map (· - a) ++ distances l

/-- For each group of three points, the product of the three distances. -/
def triples : List ℕ → List ℕ
  | [] => []
  | a :: l => pairs a l ++ triples l
where
  pairs (a : ℕ) : List ℕ → List ℕ
    | [] => []
    | b :: l => l.map (fun c => (b - a) * (c - b) * (c - a)) ++ pairs a l

def X : List ℕ := [0, 2, 3, 5, 9, 10, 15]
def Y : List ℕ := [0, 2, 5, 6, 7, 12, 15]
/-- The products of `X` that are not in `Y`, and the converse. -/
def restX : List ℕ := (triples X).diff (triples Y)
def restY : List ℕ := (triples Y).diff (triples X)
def common : List ℕ := (triples X).diff restX

theorem twins : (distances X).Perm (distances Y) := by decide +kernel

/-- One copy is not enough, in either order. -/
theorem one_copy_fails : check restX restY 1 = false ∧ check restY restX 1 = false := by
  decide +kernel

/-- **Example.** `Y` has the larger sum for every real power. -/
theorem example_wins (s : ℝ) : power s (triples X) ≤ power s (triples Y) := by
  have hX : (triples X : Multiset ℕ) = (common : Multiset ℕ) + (restX : Multiset ℕ) := by
    rw [Multiset.coe_add]; exact Multiset.coe_eq_coe.mpr (by decide +kernel)
  have hY : (triples Y : Multiset ℕ) = (common : Multiset ℕ) + (restY : Multiset ℕ) := by
    rw [Multiset.coe_add]; exact Multiset.coe_eq_coe.mpr (by decide +kernel)
  have h := check_wins (N := 2) two_ne_zero (A := restX) (B := restY) (by decide +kernel) s
  rw [hX, hY]
  simp only [power, Multiset.map_add, Multiset.sum_add] at h ⊢
  linarith

end Copies
#print axioms Copies.sum_exp_le
#print axioms Copies.test
#print axioms Copies.copies
#print axioms Copies.check_wins
#print axioms Copies.twins
#print axioms Copies.one_copy_fails
#print axioms Copies.example_wins
