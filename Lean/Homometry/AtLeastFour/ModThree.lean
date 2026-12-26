/-
Triples with two gaps congruent modulo 3, for two finite sets of integers with the same distances.
Lead author: Olivier CEDRATI. AI co-contributor: Claude (Anthropic).

For a finite set `A` of integers, `T A` is the number of triples `i < j < k` of `A` whose two gaps
`j - i` and `k - j` are congruent modulo 3. If `A` and `B` have the same distances (counted with multiplicity), and `n` points:
  (i)   6 divides T A - T B;
  (ii)  if 9 does not divide n, then 18 divides T A - T B;
  (iii) if 3 does not divide n, then 54 divides T A - T B.
Corollary (`nine_divides`): with fewer than 18 unmatched triples and T A ≠ T B, the number of points is a multiple of 9.

The proof only counts points by residue modulo 3. Parts (i) and (iii) use the number of points and the
number of distances divisible by 3. Part (ii) does not follow from these two numbers
(see `two_equalities_not_enough`); it also uses the sum of the squares of the distances.
No factorization of polynomials is used.
-/
import Homometry.AtLeastFour.Quatre
import Mathlib.Data.ZMod.Basic

namespace ModThree
open Trois

/-! ### 1. Lemmas on integers -/

/-- Same sum and same sum of squares: the products are equal modulo 4. -/
theorem prod_mod_four {r0 r1 r2 s0 s1 s2 : ℤ} (h1 : r0 + r1 + r2 = s0 + s1 + s2)
    (h2 : r0 ^ 2 + r1 ^ 2 + r2 ^ 2 = s0 ^ 2 + s1 ^ 2 + s2 ^ 2) :
    (4 : ℤ) ∣ r0 * r1 * r2 - s0 * s1 * s2 := by
  have key : ∀ a b c x : ZMod 4, x * (a + b + c - x) = a * b + a * c + b * c → a * b * c = 0 := by decide
  -- translate everything by `r0`
  have e : (r1 - r0) * ((s0 - r0) + (s1 - r0) + (s2 - r0) - (r1 - r0))
      = (s0 - r0) * (s1 - r0) + (s0 - r0) * (s2 - r0) + (s1 - r0) * (s2 - r0) := by
    obtain rfl : r2 = s0 + s1 + s2 - r0 - r1 := by linarith
    linarith
  have d : r0 * r1 * r2 - s0 * s1 * s2 = -((s0 - r0) * (s1 - r0) * (s2 - r0)) := by
    obtain rfl : r2 = s0 + s1 + s2 - r0 - r1 := by linarith
    linear_combination r0 * e
  have k := key ((s0 - r0 : ℤ) : ZMod 4) ((s1 - r0 : ℤ) : ZMod 4) ((s2 - r0 : ℤ) : ZMod 4) ((r1 - r0 : ℤ) : ZMod 4)
    (by exact_mod_cast congrArg (Int.cast : ℤ → ZMod 4) e)
  rw [d, dvd_neg]
  exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ 4).1 (by exact_mod_cast k)

set_option maxRecDepth 100000 in
theorem key_nine : ∀ a b c : ZMod 9, a * b * c = 0 ∨ 3 * (a + b + c) = 0 ∨
    ∀ x : ZMod 9, x * (a + b + c - x) ≠ a * b + a * c + b * c := by decide

/-- Same sum, not a multiple of 3, and same sum of squares: the products are equal modulo 9. -/
theorem prod_mod_nine {r0 r1 r2 s0 s1 s2 : ℤ} (h1 : r0 + r1 + r2 = s0 + s1 + s2)
    (h2 : r0 ^ 2 + r1 ^ 2 + r2 ^ 2 = s0 ^ 2 + s1 ^ 2 + s2 ^ 2) (h3 : ¬ (3 : ℤ) ∣ r0 + r1 + r2) :
    (9 : ℤ) ∣ r0 * r1 * r2 - s0 * s1 * s2 := by
  have e : (r1 - r0) * ((s0 - r0) + (s1 - r0) + (s2 - r0) - (r1 - r0))
      = (s0 - r0) * (s1 - r0) + (s0 - r0) * (s2 - r0) + (s1 - r0) * (s2 - r0) := by
    obtain rfl : r2 = s0 + s1 + s2 - r0 - r1 := by linarith
    linarith
  have d : r0 * r1 * r2 - s0 * s1 * s2 = -((s0 - r0) * (s1 - r0) * (s2 - r0)) := by
    obtain rfl : r2 = s0 + s1 + s2 - r0 - r1 := by linarith
    linear_combination r0 * e
  rcases key_nine ((s0 - r0 : ℤ) : ZMod 9) ((s1 - r0 : ℤ) : ZMod 9) ((s2 - r0 : ℤ) : ZMod 9) with k | k | k
  · rw [d, dvd_neg]
    exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ 9).1 (by exact_mod_cast k)
  · exfalso
    have := (ZMod.intCast_zmod_eq_zero_iff_dvd (3 * ((s0 - r0) + (s1 - r0) + (s2 - r0))) 9).1 (by exact_mod_cast k)
    omega
  · exact absurd (by exact_mod_cast congrArg (Int.cast : ℤ → ZMod 9) e) (k ((r1 - r0 : ℤ) : ZMod 9))

/-- The case where the number of points is a multiple of 3 but not of 9. Here `u, u'` are the sums of the
points and `v, v'` the sums of their squares. The last equality is the extra input: the sum of the
squares of the distances. -/
theorem prod_mod_three {r0 r1 r2 s0 s1 s2 u v u' v' : ℤ} (h1 : r0 + r1 + r2 = s0 + s1 + s2)
    (h2 : r0 ^ 2 + r1 ^ 2 + r2 ^ 2 = s0 ^ 2 + s1 ^ 2 + s2 ^ 2)
    (h3 : (3 : ℤ) ∣ r0 + r1 + r2) (h9 : ¬ (9 : ℤ) ∣ r0 + r1 + r2)
    (hu : (3 : ℤ) ∣ u - (r1 + 2 * r2)) (hv : (3 : ℤ) ∣ v - (r1 + r2))
    (hu' : (3 : ℤ) ∣ u' - (s1 + 2 * s2)) (hv' : (3 : ℤ) ∣ v' - (s1 + s2))
    (hm : (r0 + r1 + r2) * v - u ^ 2 = (s0 + s1 + s2) * v' - u' ^ 2) :
    (3 : ℤ) ∣ r0 * r1 * r2 - s0 * s1 * s2 := by
  have h3' := h3
  rw [h1] at h3'
  -- three numbers with sum 0 modulo 3 are all equal or all different modulo 3
  have split : ∀ a b c : ZMod 3, a + b + c = 0 →
      (a = b ∧ a = c) ∨ (a * b * c = 0 ∧ a ^ 2 + b ^ 2 + c ^ 2 = 2) := by decide
  have eq0 : ∀ a b c : ZMod 3, a = b → a = c → a ^ 2 + b ^ 2 + c ^ 2 ≠ 2 := by decide
  have q := congrArg (Int.cast : ℤ → ZMod 3) h2
  push_cast at q
  have a1 := (ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).2 h3
  have a2 := (ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).2 h3'
  push_cast at a1 a2
  apply (ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).1
  push_cast
  rcases split _ _ _ a1 with ⟨e1, e2⟩ | ⟨e1, e2⟩ <;> rcases split _ _ _ a2 with ⟨f1, f2⟩ | ⟨f1, f2⟩
  · have m1 := (ZMod.intCast_eq_intCast_iff_dvd_sub _ _ 3).1 e1
    have m2 := (ZMod.intCast_eq_intCast_iff_dvd_sub _ _ 3).1 e2
    have m3 := (ZMod.intCast_eq_intCast_iff_dvd_sub _ _ 3).1 f1
    have m4 := (ZMod.intCast_eq_intCast_iff_dvd_sub _ _ 3).1 f2
    push_cast at m1 m2 m3 m4
    obtain ⟨x, rfl⟩ : (3 : ℤ) ∣ u := by omega
    obtain ⟨y, rfl⟩ : (3 : ℤ) ∣ u' := by omega
    rw [← h1] at hm
    obtain ⟨m, hm'⟩ := h3
    rw [hm'] at hm h9
    have h5 : (3 : ℤ) ∣ m * (v - v') := ⟨x ^ 2 - y ^ 2, by linarith⟩
    have h6 : (3 : ℤ) ∣ v - v' := by
      have zero3 : ∀ a b : ZMod 3, a * b = 0 → a = 0 ∨ b = 0 := by decide
      have h := (ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).2 h5
      rw [Int.cast_mul] at h
      rcases zero3 _ _ h with h | h
      · have := (ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).1 h
        omega
      · exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ 3).1 h
    have h7 : ((r0 : ℤ) : ZMod 3) = ((s0 : ℤ) : ZMod 3) :=
      (ZMod.intCast_eq_intCast_iff_dvd_sub _ _ 3).2 (by push_cast; omega)
    rw [← e1, ← e2, ← f1, ← f2, h7, sub_self]
  · exact absurd (q.trans f2) (eq0 _ _ _ e1 e2)
  · exact absurd (q.symm.trans e2) (eq0 _ _ _ f1 f2)
  · rw [e1, f1, sub_self]

/-- `6` times the number of triples, from the numbers of points in the three residue classes. -/
def six (r0 r1 r2 : ℤ) : ℤ :=
  r0 * (r0 - 1) * (r0 - 2) + r1 * (r1 - 1) * (r1 - 2) + r2 * (r2 - 1) * (r2 - 2) + 6 * (r0 * r1 * r2)

theorem six_sub {r0 r1 r2 s0 s1 s2 : ℤ} (h1 : r0 + r1 + r2 = s0 + s1 + s2)
    (h2 : r0 ^ 2 + r1 ^ 2 + r2 ^ 2 = s0 ^ 2 + s1 ^ 2 + s2 ^ 2) :
    six r0 r1 r2 - six s0 s1 s2 = 9 * (r0 * r1 * r2 - s0 * s1 * s2) := by
  obtain rfl : r2 = s0 + s1 + s2 - r0 - r1 := by linarith
  unfold six
  apply mul_left_cancel₀ (two_ne_zero : (2 : ℤ) ≠ 0)
  linear_combination (3 * (s0 + s1 + s2) - 6) * h2

/-- Part (ii) needs more than the two equalities: with `n = 6`, the residue counts
`(0,3,3)` and `(1,1,4)` give the difference 6. -/
theorem two_equalities_not_enough : ∃ r0 r1 r2 s0 s1 s2 : ℤ,
    r0 + r1 + r2 = s0 + s1 + s2 ∧ r0 ^ 2 + r1 ^ 2 + r2 ^ 2 = s0 ^ 2 + s1 ^ 2 + s2 ^ 2 ∧
    0 ≤ r0 ∧ 0 ≤ r1 ∧ 0 ≤ r2 ∧ 0 ≤ s0 ∧ 0 ≤ s1 ∧ 0 ≤ s2 ∧
    ¬ (9 : ℤ) ∣ r0 + r1 + r2 ∧ ¬ (6 * 18 : ℤ) ∣ six r0 r1 r2 - six s0 s1 s2 :=
  ⟨0, 3, 3, 1, 1, 4, by unfold six; norm_num⟩

/-! ### 2. Counting by residues, on lists -/

/-- number of points in the residue class `k` modulo 3 -/
def R (k : ℤ) (l : List ℤ) : ℤ := (l.map fun a => if a % 3 = k then (1 : ℤ) else 0).sum
/-- 1 if the two gaps of `a, b, c` are congruent modulo 3, and 0 if not -/
def g (a b c : ℤ) : ℤ := if (3 : ℤ) ∣ (c - b) - (b - a) then 1 else 0
/-- 1 if `b - a` is a multiple of 3, and 0 if not -/
def e3 (a b : ℤ) : ℤ := if (3 : ℤ) ∣ b - a then 1 else 0

theorem R_cons (k x : ℤ) (l : List ℤ) : R k (x :: l) = (if x % 3 = k then 1 else 0) + R k l := rfl
theorem mod3 (x : ℤ) : x % 3 = 0 ∨ x % 3 = 1 ∨ x % 3 = 2 := by omega

theorem sum_g (x y : ℤ) (l : List ℤ) : (l.map (g x y)).sum = R ((2 * y - x) % 3) l := by
  unfold R; congr 1; apply List.map_congr_left; intro a _
  unfold g; congr 1; apply propext; omega
theorem sum_e3 (x : ℤ) (l : List ℤ) : (l.map (e3 x)).sum = R (x % 3) l := by
  unfold R; congr 1; apply List.map_congr_left; intro a _
  unfold e3; congr 1; apply propext; omega

theorem R_sum (l : List ℤ) : R 0 l + R 1 l + R 2 l = l.length := by
  induction l with
  | nil => simp [R]
  | cons x l ih =>
    simp only [R_cons, List.length_cons, Nat.cast_add, Nat.cast_one]
    rcases mod3 x with h | h | h <;> simp only [h] <;> norm_num <;> linarith

theorem pairs_e3 (l : List ℤ) : 2 * ps e3 l = R 0 l ^ 2 + R 1 l ^ 2 + R 2 l ^ 2 - l.length := by
  induction l with
  | nil => simp [R, ps]
  | cons x l ih =>
    simp only [ps, sum_e3, R_cons, List.length_cons, Nat.cast_add, Nat.cast_one, mul_add, ih]
    rcases mod3 x with h | h | h <;> simp only [h] <;> norm_num <;> ring

theorem pairs_g (x : ℤ) (l : List ℤ) : 2 * ps (g x) l =
    if x % 3 = 0 then R 0 l * (R 0 l - 1) + 2 * (R 1 l * R 2 l)
    else if x % 3 = 1 then R 1 l * (R 1 l - 1) + 2 * (R 0 l * R 2 l)
    else R 2 l * (R 2 l - 1) + 2 * (R 0 l * R 1 l) := by
  induction l with
  | nil => simp [R, ps]
  | cons y l ih =>
    simp only [ps, sum_g, R_cons, mul_add, ih]
    rcases mod3 x with h | h | h <;> rcases mod3 y with h' | h' | h'
    · rw [show (2 * y - x) % 3 = 0 by omega]; simp only [h, h']; norm_num; ring
    · rw [show (2 * y - x) % 3 = 2 by omega]; simp only [h, h']; norm_num; ring
    · rw [show (2 * y - x) % 3 = 1 by omega]; simp only [h, h']; norm_num; ring
    · rw [show (2 * y - x) % 3 = 2 by omega]; simp only [h, h']; norm_num; ring
    · rw [show (2 * y - x) % 3 = 1 by omega]; simp only [h, h']; norm_num; ring
    · rw [show (2 * y - x) % 3 = 0 by omega]; simp only [h, h']; norm_num; ring
    · rw [show (2 * y - x) % 3 = 1 by omega]; simp only [h, h']; norm_num; ring
    · rw [show (2 * y - x) % 3 = 0 by omega]; simp only [h, h']; norm_num; ring
    · rw [show (2 * y - x) % 3 = 2 by omega]; simp only [h, h']; norm_num; ring

/-- The count of triples by residues. -/
theorem triples_g (l : List ℤ) : 6 * ts g l = six (R 0 l) (R 1 l) (R 2 l) := by
  induction l with
  | nil => simp [R, ts, six]
  | cons x l ih =>
    have p := pairs_g x l
    have e : 6 * ts g (x :: l) = 3 * (2 * ps (g x) l) + 6 * ts g l := by simp only [ts]; ring
    rw [e, p, ih]
    simp only [R_cons, six]
    rcases mod3 x with h | h | h <;> simp only [h] <;> norm_num <;> ring

/-- The sum of the squares of the distances. -/
theorem pairs_sq (l : List ℤ) : ps (fun a b => (b - a) ^ 2) l
    = l.length * (l.map fun a => a ^ 2).sum - l.sum ^ 2 := by
  have h : ∀ (x : ℤ) (l : List ℤ), (l.map fun b => (b - x) ^ 2).sum
      = (l.map fun a => a ^ 2).sum - 2 * x * l.sum + l.length * x ^ 2 := by
    intro x l
    induction l with
    | nil => simp
    | cons y l ih => simp only [List.map_cons, List.sum_cons, ih, List.length_cons, Nat.cast_add, Nat.cast_one]; ring
  induction l with
  | nil => simp [ps]
  | cons x l ih =>
    simp only [ps, h, ih, List.map_cons, List.sum_cons, List.length_cons, Nat.cast_add, Nat.cast_one]; ring

theorem sum_mod (l : List ℤ) : (3 : ℤ) ∣ l.sum - (R 1 l + 2 * R 2 l) := by
  induction l with
  | nil => simp [R]
  | cons x l ih =>
    simp only [R_cons, List.sum_cons]
    rcases mod3 x with h | h | h <;> simp only [h] <;> norm_num <;> omega
theorem sq_mod (l : List ℤ) : (3 : ℤ) ∣ (l.map fun a => a ^ 2).sum - (R 1 l + R 2 l) := by
  induction l with
  | nil => simp [R]
  | cons x l ih =>
    simp only [R_cons, List.sum_cons, List.map_cons]
    have hx : x ^ 2 % 3 = (x % 3) ^ 2 % 3 := by simp [pow_two, Int.mul_emod]
    rcases mod3 x with h | h | h <;> rw [h] at hx <;> simp only [h] <;> norm_num at hx ⊢ <;> omega

/-- A sum over pairs that depends only on the distance is the same for the same distances. -/
theorem ps_dist (f : ℤ → ℤ) (l : List ℤ) : ps (fun a b => f (b - a)) l = ((distL l).map f).sum := by
  let φ : Multiset ℤ →+ ℤ :=
    { toFun := fun s => (s.map f).sum, map_zero' := by simp, map_add' := by intro s t; simp }
  change _ = φ (distL l)
  rw [distL, ps_hom]; congr 1; funext a b
  change _ = (({b - a} : Multiset ℤ).map f).sum
  simp

/-- The theorem on lists. -/
theorem main_list {A B : List ℤ} (hn : A.length = B.length) (hd : distL A = distL B) :
    (6 : ℤ) ∣ ts g A - ts g B ∧ (¬ 9 ∣ A.length → (18 : ℤ) ∣ ts g A - ts g B) ∧
    (¬ 3 ∣ A.length → (54 : ℤ) ∣ ts g A - ts g B) := by
  have p : ps e3 A = ps e3 B := by
    have h := ps_dist (fun d => if (3 : ℤ) ∣ d then 1 else 0)
    exact (h A).trans ((congrArg (fun s => (Multiset.map _ s).sum) hd).trans (h B).symm)
  have m := (ps_dist (fun d => d ^ 2) A).trans ((congrArg (fun s => (Multiset.map _ s).sum) hd).trans
    (ps_dist (fun d => d ^ 2) B).symm)
  rw [pairs_sq, pairs_sq, ← R_sum A, ← R_sum B] at m
  have nA := R_sum A
  have nB := R_sum B
  have h1 : R 0 A + R 1 A + R 2 A = R 0 B + R 1 B + R 2 B := by rw [nA, nB, hn]
  have h2 : R 0 A ^ 2 + R 1 A ^ 2 + R 2 A ^ 2 = R 0 B ^ 2 + R 1 B ^ 2 + R 2 B ^ 2 := by
    have a := pairs_e3 A
    have b := pairs_e3 B
    rw [p, hn] at a; linarith
  have h6 := six_sub h1 h2
  rw [← triples_g, ← triples_g] at h6
  have d4 := prod_mod_four h1 h2
  have d9 := prod_mod_nine h1 h2
  have d3 := fun x y => prod_mod_three h1 h2 x y (sum_mod A) (sq_mod A) (sum_mod B) (sq_mod B) m
  rw [nA] at d9 d3
  generalize R 0 A * R 1 A * R 2 A - R 0 B * R 1 B * R 2 B = D at *
  refine ⟨by omega, fun h => ?_, fun h => ?_⟩
  · by_cases h' : 3 ∣ A.length
    · have := d3 (by omega) (by omega); omega
    · have := d9 (by omega); omega
  · have := d9 (by omega); omega

/-! ### 3. Finite sets -/

/-- Number of triples `i < j < k` of `A` with `j - i ≡ k - j` modulo 3. -/
def T (A : Finset ℤ) : ℕ :=
  ((A ×ˢ A ×ˢ A).filter fun t => t.1 < t.2.1 ∧ t.2.1 < t.2.2 ∧ t.2.1 - t.1 ≡ t.2.2 - t.2.1 [ZMOD 3]).card

/-- Number of pairs `i < j` of `A` with `j - i = d`. -/
def N (A : Finset ℤ) (d : ℤ) : ℕ := ((A ×ˢ A).filter fun t => t.1 < t.2 ∧ t.2 - t.1 = d).card

theorem sum_ps (K : ℤ → ℤ → ℤ) {l : List ℤ} (hl : l.Pairwise (· < ·)) :
    (l.map fun a => (l.map fun b => if a < b then K a b else 0).sum).sum = ps K l := by
  induction l with
  | nil => simp [ps]
  | cons x l ih =>
    obtain ⟨h1, h2⟩ := List.pairwise_cons.1 hl
    simp only [List.map_cons, List.sum_cons, ps, lt_irrefl, ite_false, zero_add]
    rw [← ih h2]
    congr 1
    · congr 1; apply List.map_congr_left; intro b hb; rw [ite_eq_left (h1 b hb)]
    · congr 1; apply List.map_congr_left; intro a ha; rw [ite_eq_right (not_lt.2 (h1 a ha).le), zero_add]

theorem sum_ts (G : ℤ → ℤ → ℤ → ℤ) {l : List ℤ} (hl : l.Pairwise (· < ·)) :
    (l.map fun a => (l.map fun b => (l.map fun c => if a < b ∧ b < c then G a b c else 0).sum).sum).sum
      = ts G l := by
  induction l with
  | nil => simp [ts]
  | cons x l ih =>
    obtain ⟨h1, h2⟩ := List.pairwise_cons.1 hl
    have z : ∀ a ∈ l, ¬ a < x := fun a ha => not_lt.2 (h1 a ha).le
    have z0 : ∀ (L : List ℤ), (L.map fun _ => (0 : ℤ)).sum = 0 := by intro L; simp
    simp only [List.map_cons, List.sum_cons, ts, lt_irrefl, false_and, ite_false, zero_add, z0]
    rw [← ih h2, ← sum_ps (G x) h2]
    congr 1
    · congr 1; apply List.map_congr_left; intro b hb
      rw [ite_eq_right (fun h => z b hb h.2), zero_add]
      congr 1; apply List.map_congr_left; intro c _
      simp only [h1 b hb, true_and]
    · congr 1; apply List.map_congr_left; intro a ha
      have e : (l.map fun c => if a < x ∧ x < c then G a x c else 0).sum = 0 :=
        (congrArg List.sum (List.map_congr_left fun c _ => ite_eq_right fun h => z a ha h.1)).trans (z0 l)
      rw [e, ite_eq_right (fun h => z a ha h.1), zero_add, zero_add]
      congr 1; apply List.map_congr_left; intro b hb
      rw [ite_eq_right (fun h => z b hb h.2), zero_add]

theorem sum_sort (A : Finset ℤ) (f : ℤ → ℤ) : ∑ a ∈ A, f a = ((A.sort (· ≤ ·)).map f).sum := by
  conv_lhs => rw [← Finset.sort_toFinset A (· ≤ ·)]
  exact List.sum_toFinset f (Finset.sort_nodup A _)

theorem sorted (A : Finset ℤ) : (A.sort (· ≤ ·)).Pairwise (· < ·) := (Finset.sortedLT_sort A).pairwise

theorem T_eq (A : Finset ℤ) : (T A : ℤ) = ts g (A.sort (· ≤ ·)) := by
  rw [← sum_ts g (sorted A), T, Finset.card_filter]
  push_cast
  rw [Finset.sum_product]
  simp only [Finset.sum_product, sum_sort]
  congr 1; apply List.map_congr_left; intro a _
  congr 1; apply List.map_congr_left; intro b _
  congr 1; apply List.map_congr_left; intro c _
  simp only [g, Int.modEq_iff_dvd]
  split_ifs <;> first | rfl | (exfalso; tauto)

/-- The same number, read on the multiset `triplets A` of the project (smaller gap first). -/
theorem T_eq_triplets (A : Finset ℤ) : T A = (triplets A).countP fun t => (3 : ℤ) ∣ t.2 - t.1 := by
  let φ : Multiset (ℤ × ℤ) →+ ℤ :=
    { toFun := fun s => (s.countP fun t => (3 : ℤ) ∣ t.2 - t.1 : ℕ), map_zero' := by simp,
      map_add' := by intro s t; simp }
  have h : (T A : ℤ) = φ (triplets A) := by
    rw [T_eq, triplets, tripL, ts_hom]; congr 1; funext a b c
    change _ = ((Multiset.countP _ ({nrm a b c} : Multiset (ℤ × ℤ)) : ℕ) : ℤ)
    rw [← Multiset.cons_zero, Multiset.countP_cons, Multiset.countP_zero]
    have k : (3 : ℤ) ∣ (nrm a b c).2 - (nrm a b c).1 ↔ (3 : ℤ) ∣ (c - b) - (b - a) := by
      simp only [nrm]
      rcases le_total (b - a) (c - b) with h | h
      · rw [min_eq_left h, max_eq_right h]
      · rw [min_eq_right h, max_eq_left h]; omega
    unfold g
    split_ifs <;> first | rfl | (exfalso; tauto)
  exact Nat.cast_injective (R := ℤ) h

/-- `distances A` is the usual multiset of distances. -/
theorem count_distances (A : Finset ℤ) (d : ℤ) : (distances A).count d = N A d := by
  have h : ((distances A).count d : ℤ) = N A d := by
    let φ : Multiset ℤ →+ ℤ :=
      { toFun := fun s => (s.count d : ℕ), map_zero' := by simp, map_add' := by intro s t; simp }
    change φ (distL _) = _
    rw [distL, ps_hom, ← sum_ps _ (sorted A), N, Finset.card_filter]
    push_cast
    rw [Finset.sum_product]
    simp only [sum_sort]
    congr 1; apply List.map_congr_left; intro a _
    congr 1; apply List.map_congr_left; intro b _
    change (if a < b then ((Multiset.count d ({b - a} : Multiset ℤ) : ℕ) : ℤ) else 0) = _
    rw [Multiset.count_singleton]
    split_ifs <;> first | rfl | (exfalso; omega)
  exact_mod_cast h

/-- **Theorem.** Two finite sets of integers with the same number of points and the same distances. -/
theorem mod_three (A B : Finset ℤ) (hn : A.card = B.card) (hd : distances A = distances B) :
    (6 : ℤ) ∣ (T A : ℤ) - T B ∧ (¬ 9 ∣ A.card → (18 : ℤ) ∣ (T A : ℤ) - T B) ∧
    (¬ 3 ∣ A.card → (54 : ℤ) ∣ (T A : ℤ) - T B) := by
  have := main_list (A := A.sort (· ≤ ·)) (B := B.sort (· ≤ ·)) (by simpa using hn) hd
  rw [T_eq, T_eq]
  simpa only [Finset.length_sort] using this

/-- The same distances give the same number of points, except for sets with at most one point. -/
theorem card_of_distances {A B : Finset ℤ} (hd : distances A = distances B) :
    A.card = B.card ∨ (A.card ≤ 1 ∧ B.card ≤ 1) := by
  have h : ∀ l : List ℤ, 2 * ps (fun _ _ => (1 : ℤ)) l = l.length * (l.length - 1) := by
    intro l
    induction l with
    | nil => simp [ps]
    | cons x l ih => simp only [ps, mul_add, ih, List.length_cons]; simp; ring
  have p := (ps_dist (fun _ => 1) (A.sort (· ≤ ·))).trans
    ((congrArg (fun s => (Multiset.map _ s).sum) hd).trans (ps_dist (fun _ => 1) (B.sort (· ≤ ·))).symm)
  have a := h (A.sort (· ≤ ·))
  have b := h (B.sort (· ≤ ·))
  rw [p, b, Finset.length_sort, Finset.length_sort] at a
  have : ((A.card : ℤ) - B.card) * (A.card + B.card - 1) = 0 := by linarith
  rcases mul_eq_zero.1 this with h | h
  · left; omega
  · right; omega

theorem T_small {A : Finset ℤ} (h : A.card ≤ 1) : T A = 0 := by
  rw [T, Finset.card_eq_zero, Finset.filter_eq_empty_iff]
  intro t ht h'
  simp only [Finset.mem_product] at ht
  have := Finset.card_le_one.1 h _ ht.1 _ ht.2.1
  omega

/-- The same theorem with only elementary definitions: for each `d`, the sets `A` and `B` have the same
number of pairs at distance `d`. The equality of the numbers of points is not needed. -/
theorem mod_three' (A B : Finset ℤ) (hd : ∀ d, N A d = N B d) :
    (6 : ℤ) ∣ (T A : ℤ) - T B ∧ (¬ 9 ∣ A.card → (18 : ℤ) ∣ (T A : ℤ) - T B) ∧
    (¬ 3 ∣ A.card → (54 : ℤ) ∣ (T A : ℤ) - T B) := by
  have h : distances A = distances B :=
    Multiset.ext.2 fun d => by rw [count_distances, count_distances, hd]
  rcases card_of_distances h with hn | ⟨a, b⟩
  · exact mod_three A B hn h
  · rw [T_small a, T_small b]; simp

/-- **The nine.** Let two sets have the same size and the same distances. If fewer than 18 triples of `A` are missing
from `B`, and if the two sets do not have the same number of triples whose two gaps agree modulo 3,
then the number of points is a multiple of 9. -/
theorem nine_divides (A B : Finset ℤ) (hn : A.card = B.card)
    (hd : Trois.distances A = Trois.distances B)
    (h1 : (Trois.triplets A - Trois.triplets B).card < 18)
    (h2 : (Trois.triplets B - Trois.triplets A).card < 18)
    (hT : T A ≠ T B) : 9 ∣ A.card := by
  by_contra h9
  have h18 := (mod_three A B hn hd).2.1 h9
  have eA := T_eq_triplets A
  have eB := T_eq_triplets B
  have key : ∀ S U : Multiset (ℤ × ℤ), ∀ p : ℤ × ℤ → Prop, ∀ _ : DecidablePred p,
      S.countP p ≤ U.countP p + (S - U).card := by
    intro S U p _
    calc S.countP p ≤ (U + (S - U)).countP p :=
          Multiset.countP_le_of_le p (by rw [add_comm]; exact le_tsub_add)
      _ = U.countP p + (S - U).countP p := Multiset.countP_add ..
      _ ≤ U.countP p + (S - U).card := Nat.add_le_add_left (Multiset.countP_le_card ..) _
  have a := key (Trois.triplets A) (Trois.triplets B) (fun t => (3 : ℤ) ∣ t.2 - t.1) inferInstance
  have b := key (Trois.triplets B) (Trois.triplets A) (fun t => (3 : ℤ) ∣ t.2 - t.1) inferInstance
  obtain ⟨c, hc⟩ := h18
  omega

end ModThree
#print axioms ModThree.two_equalities_not_enough
#print axioms ModThree.T_eq_triplets
#print axioms ModThree.mod_three
#print axioms ModThree.mod_three'
#print axioms ModThree.nine_divides
#print axioms ModThree.main_list
