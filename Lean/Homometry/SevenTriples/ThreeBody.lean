/-
Which of the two twins of the family with seven triples has the lower three-body energy?
Lead author: Olivier CEDRATI. AI co-contributor: Claude (Anthropic).

Sets of integers are given by increasing lists. For a triple with gaps `a` and `b`,
`p = a * b * (a + b)` is the product of its three distances.
* `prod_triples`: the product of the `p` over all triples depends only on the distances.
* `unmatched_prod`: so it is the same for the unmatched triples of two sets with the same distances.
* `convex_le`, `convex_lt`: for every `h` convex on the line, the sum of `h (log p)` is at least as
  large for `B m` as for `A m` (strictly larger if `h` is strictly convex).
* `power_ne`: for every `s ≠ 0`, the sum of `p ^ s` is strictly larger for `B m`.
* `energy_lt`: with the formula of Axilrod and Teller, `B m` has the lower energy, for every step.
* `two_two`: `B m` is the twin with the unmatched triple `(2, 2)`.
-/
import Homometry.SevenTriples.SeptTriplets
import Mathlib.Analysis.Convex.Slope
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace ThreeBody
open SeptTriplets

/-- Product of the three distances of a triple, from its two gaps. -/
def P : Sym2 ℤ → ℤ := Sym2.lift ⟨fun a b => a * b * (a + b), fun a b => by ring⟩

@[simp] lemma P_mk (a b : ℤ) : P s(a, b) = a * b * (a + b) := rfl

/-! ## The product depends only on the distances -/

lemma pairs_from (x : ℤ) (l : List ℤ) :
    ((l.sublistsLen 2).map (fun t => P (type (x :: t)))).prod
      = ((l.sublistsLen 2).map ecart).prod * (l.map (fun y => y - x)).prod ^ (l.length - 1) := by
  induction l with
  | nil => simp
  | cons a l ih =>
    have h1 : (l.map (fun y => P (type [x, a, y]))).prod
        = (l.map (fun y => y - a)).prod * (l.map (fun y => y - x)).prod * (a - x) ^ l.length := by
      clear ih
      induction l with
      | nil => simp
      | cons y l ih =>
        rw [List.map_cons, List.prod_cons, ih]
        simp only [List.map_cons, List.prod_cons, type, P_mk, List.length_cons]
        ring
    rw [List.sublistsLen_succ_cons, List.map_append, List.map_append, List.prod_append,
      List.prod_append, ih]
    simp only [List.sublistsLen_one, List.map_map, Function.comp_def, List.map_reverse,
      List.prod_reverse]
    rw [h1]
    simp only [ecart, List.map_cons, List.prod_cons, List.length_cons, Nat.add_sub_cancel]
    rcases l with _ | ⟨b, l⟩
    · simp
    · simp only [List.length_cons, Nat.add_sub_cancel]
      generalize ((List.sublistsLen 2 (b :: l)).map ecart).prod = p
      generalize ((b :: l).map (fun y => y - x)).prod = q
      generalize ((b :: l).map (fun y => y - a)).prod = r
      simp only [mul_pow]
      ring

/-- The product of the numbers `p` over all triples is a power of the product of the distances. -/
theorem prod_triples (l : List ℤ) :
    ((triplets l).map P).prod = (distances l).prod ^ (l.length - 2) := by
  simp only [triplets, distances, Multiset.map_coe, Multiset.prod_coe, List.map_map]
  induction l with
  | nil => simp
  | cons x l ih =>
    have := pairs_from x l
    rw [List.sublistsLen_succ_cons, List.map_append, List.prod_append, ih,
      List.sublistsLen_succ_cons, List.map_append, List.prod_append]
    simp only [List.map_map, Function.comp_def, List.sublistsLen_one, ecart, List.length_cons,
      List.map_reverse, List.prod_reverse] at this ⊢
    rw [this]
    rcases l with _ | ⟨b, _ | ⟨c, l⟩⟩
    · simp
    · simp
    · simp only [List.length_cons, Nat.add_sub_cancel]
      rw [show l.length + 1 + 1 + 1 - 2 = l.length + 1 by omega,
        show l.length + 1 + 1 - 2 = l.length by omega]
      ring

/-- Two lists with the same size and the same distances have the same product. -/
theorem prod_eq {l l' : List ℤ} (hn : l.length = l'.length) (hd : distances l = distances l') :
    ((triplets l).map P).prod = ((triplets l').map P).prod := by
  rw [prod_triples, prod_triples, hn, hd]

lemma P_triple_pos {l : List ℤ} (hl : l.Pairwise (· < ·)) : ∀ t ∈ triplets l, 0 < P t := by
  intro t ht
  simp only [triplets, Multiset.mem_coe, List.mem_map, List.mem_sublistsLen] at ht
  obtain ⟨u, ⟨hu, hlen⟩, rfl⟩ := ht
  obtain ⟨a, b, c, rfl⟩ := List.length_eq_three.mp hlen
  have h := hl.sublist hu
  simp only [List.pairwise_cons, List.mem_cons, List.not_mem_nil, or_false, forall_eq_or_imp,
    forall_eq] at h
  have h1 : 0 < b - a := by linarith [h.1.1]
  have h2 : 0 < c - b := by linarith [h.2.1]
  simp only [type, P_mk]
  positivity

/-- **Lemma.** For two sets with the same size and the same distances, the product of the numbers
`p` over the unmatched triples is the same on both sides. -/
theorem unmatched_prod {l l' : List ℤ} (hl : l.Pairwise (· < ·)) (hn : l.length = l'.length)
    (hd : distances l = distances l') :
    ((triplets l - triplets l').map P).prod = ((triplets l' - triplets l).map P).prod := by
  have e1 : triplets l - triplets l' + triplets l ∩ triplets l' = triplets l :=
    Multiset.sub_add_inter _ _
  have e2 : triplets l' - triplets l + triplets l ∩ triplets l' = triplets l' := by
    rw [Multiset.inter_comm]; exact Multiset.sub_add_inter _ _
  have h := prod_eq hn hd
  have f1 := congrArg (fun M => (M.map P).prod) e1
  have f2 := congrArg (fun M => (M.map P).prod) e2
  simp only [Multiset.map_add, Multiset.prod_add] at f1 f2
  rw [← f1, ← f2] at h
  refine mul_right_cancel₀ ?_ h
  refine (Multiset.prod_ne_zero ?_)
  intro h0
  obtain ⟨t, ht, h0⟩ := Multiset.mem_map.mp h0
  exact (P_triple_pos hl t (Multiset.mem_inter.mp ht).1).ne' h0

/-! ## Karamata's inequality for seven numbers -/

/-- The largest slope from the left. -/
noncomputable def leftSlope (h : ℝ → ℝ) (x : ℝ) : ℝ :=
  sSup ((fun z => (h x - h z) / (x - z)) '' Set.Iio x)

lemma tangent {h : ℝ → ℝ} (hc : ConvexOn ℝ Set.univ h) (x y : ℝ) :
    h x + leftSlope h x * (y - x) ≤ h y := by
  have key : ∀ z < x, ∀ w > x, (h x - h z) / (x - z) ≤ (h w - h x) / (w - x) :=
    fun z hz w hw => hc.slope_mono_adjacent (Set.mem_univ z) (Set.mem_univ w) hz hw
  rcases lt_trichotomy y x with hy | rfl | hy
  · have hb : BddAbove ((fun z => (h x - h z) / (x - z)) '' Set.Iio x) := by
      refine ⟨(h (x+1) - h x) / (x + 1 - x), ?_⟩
      rintro _ ⟨z, hz, rfl⟩
      exact key z hz (x+1) (by simp)
    have := le_csSup hb ⟨y, hy, rfl⟩
    have h2 : (h x - h y) / (x - y) ≤ leftSlope h x := this
    rw [div_le_iff₀ (by linarith)] at h2
    linarith
  · simp
  · have h2 : leftSlope h x ≤ (h y - h x) / (y - x) := by
      refine csSup_le (Set.Nonempty.image _ ⟨x - 1, by simp⟩) ?_
      rintro _ ⟨z, hz, rfl⟩
      exact key z hz y hy
    rw [le_div_iff₀ (by linarith)] at h2
    linarith

lemma leftSlope_mono {h : ℝ → ℝ} (hc : ConvexOn ℝ Set.univ h) {x y : ℝ} (hxy : x ≤ y) :
    leftSlope h x ≤ leftSlope h y := by
  rcases hxy.eq_or_lt with rfl | hlt
  · rfl
  · have h1 := tangent hc x y
    have h2 := tangent hc y x
    by_contra hh
    push Not at hh
    nlinarith [mul_pos (sub_pos.mpr hh) (sub_pos.mpr hlt)]

lemma tangent_lt {h : ℝ → ℝ} (hc : StrictConvexOn ℝ Set.univ h) {x y : ℝ} (hxy : x ≠ y) :
    h x + leftSlope h x * (y - x) < h y := by
  have h1 := tangent hc.convexOn x ((1/2 : ℝ) * x + (1/2 : ℝ) * y)
  have h2 := hc.2 (Set.mem_univ x) (Set.mem_univ y) hxy
    (show (0:ℝ) < 1/2 by norm_num) (show (0:ℝ) < 1/2 by norm_num) (by norm_num)
  simp only [smul_eq_mul] at h2
  nlinarith

/-- Abel summation: the slopes grow, and the partial sums of `b` stay below those of `a`. -/
lemma slopes {d1 d2 d3 d4 d5 d6 d7 a1 a2 a3 a4 a5 a6 a7 b1 b2 b3 b4 b5 b6 b7 : ℝ}
    (h1 : d1 ≤ d2) (h2 : d2 ≤ d3) (h3 : d3 ≤ d4) (h4 : d4 ≤ d5) (h5 : d5 ≤ d6) (h6 : d6 ≤ d7)
    (s1 : b1 ≤ a1) (s2 : b1+b2 ≤ a1+a2) (s3 : b1+b2+b3 ≤ a1+a2+a3)
    (s4 : b1+b2+b3+b4 ≤ a1+a2+a3+a4) (s5 : b1+b2+b3+b4+b5 ≤ a1+a2+a3+a4+a5)
    (s6 : b1+b2+b3+b4+b5+b6 ≤ a1+a2+a3+a4+a5+a6)
    (s7 : b1+b2+b3+b4+b5+b6+b7 = a1+a2+a3+a4+a5+a6+a7) :
    0 ≤ d1*(b1-a1)+d2*(b2-a2)+d3*(b3-a3)+d4*(b4-a4)+d5*(b5-a5)+d6*(b6-a6)+d7*(b7-a7) := by
  have e7 : b7 - a7 = (a1+a2+a3+a4+a5+a6) - (b1+b2+b3+b4+b5+b6) := by linarith
  rw [e7]
  have t1 := mul_nonneg (sub_nonneg.mpr h1) (sub_nonneg.mpr s1)
  have t2 := mul_nonneg (sub_nonneg.mpr h2) (sub_nonneg.mpr s2)
  have t3 := mul_nonneg (sub_nonneg.mpr h3) (sub_nonneg.mpr s3)
  have t4 := mul_nonneg (sub_nonneg.mpr h4) (sub_nonneg.mpr s4)
  have t5 := mul_nonneg (sub_nonneg.mpr h5) (sub_nonneg.mpr s5)
  have t6 := mul_nonneg (sub_nonneg.mpr h6) (sub_nonneg.mpr s6)
  linarith

/-! ## The seven numbers of each twin -/

/-- Hypotheses on the fourteen numbers: `a` sorted, partial products of `b` below, same product. -/
structure Maj (a1 a2 a3 a4 a5 a6 a7 b1 b2 b3 b4 b5 b6 b7 : ℝ) : Prop where
  pa : 0 < a1
  pb : 0 < b1 ∧ 0 < b2 ∧ 0 < b3 ∧ 0 < b4 ∧ 0 < b5 ∧ 0 < b6 ∧ 0 < b7
  o1 : a1 ≤ a2
  o2 : a2 ≤ a3
  o3 : a3 ≤ a4
  o4 : a4 ≤ a5
  o5 : a5 ≤ a6
  o6 : a6 ≤ a7
  s1 : b1 < a1
  s2 : b1*b2 ≤ a1*a2
  s3 : b1*b2*b3 ≤ a1*a2*a3
  s4 : b1*b2*b3*b4 ≤ a1*a2*a3*a4
  s5 : b1*b2*b3*b4*b5 ≤ a1*a2*a3*a4*a5
  s6 : b1*b2*b3*b4*b5*b6 ≤ a1*a2*a3*a4*a5*a6
  s7 : b1*b2*b3*b4*b5*b6*b7 = a1*a2*a3*a4*a5*a6*a7

open Real in
lemma Maj.logs {a1 a2 a3 a4 a5 a6 a7 b1 b2 b3 b4 b5 b6 b7 : ℝ}
    (M : Maj a1 a2 a3 a4 a5 a6 a7 b1 b2 b3 b4 b5 b6 b7) {h : ℝ → ℝ}
    (hc : ConvexOn ℝ Set.univ h) :
    0 ≤ leftSlope h (log a1)*(log b1-log a1)+leftSlope h (log a2)*(log b2-log a2)+leftSlope h (log a3)*(log b3-log a3)
      +leftSlope h (log a4)*(log b4-log a4)+leftSlope h (log a5)*(log b5-log a5)+leftSlope h (log a6)*(log b6-log a6)
      +leftSlope h (log a7)*(log b7-log a7) := by
  obtain ⟨p1, ⟨q1, q2, q3, q4, q5, q6, q7⟩, o1, o2, o3, o4, o5, o6, s1, s2, s3, s4, s5, s6, s7⟩ := M
  have p2 := p1.trans_le o1
  have p3 := p2.trans_le o2
  have p4 := p3.trans_le o3
  have p5 := p4.trans_le o4
  have p6 := p5.trans_le o5
  have p7 := p6.trans_le o6
  have L1 := log_le_log q1 s1.le
  have L2 := log_le_log (by positivity) s2
  have L3 := log_le_log (by positivity) s3
  have L4 := log_le_log (by positivity) s4
  have L5 := log_le_log (by positivity) s5
  have L6 := log_le_log (by positivity) s6
  have L7 := congrArg log s7
  simp only [log_mul, ne_eq, mul_eq_zero, q1.ne', q2.ne', q3.ne', q4.ne', q5.ne', q6.ne', q7.ne',
    p1.ne', p2.ne', p3.ne', p4.ne', p5.ne', p6.ne', p7.ne', or_self, not_false_eq_true]
    at L2 L3 L4 L5 L6 L7
  exact slopes (leftSlope_mono hc (log_le_log p1 o1)) (leftSlope_mono hc (log_le_log p2 o2))
    (leftSlope_mono hc (log_le_log p3 o3)) (leftSlope_mono hc (log_le_log p4 o4)) (leftSlope_mono hc (log_le_log p5 o5))
    (leftSlope_mono hc (log_le_log p6 o6)) L1 L2 L3 L4 L5 L6 L7

open Real in
lemma Maj.le {a1 a2 a3 a4 a5 a6 a7 b1 b2 b3 b4 b5 b6 b7 : ℝ}
    (M : Maj a1 a2 a3 a4 a5 a6 a7 b1 b2 b3 b4 b5 b6 b7) {h : ℝ → ℝ}
    (hc : ConvexOn ℝ Set.univ h) :
    h (log a1)+h (log a2)+h (log a3)+h (log a4)+h (log a5)+h (log a6)+h (log a7)
      ≤ h (log b1)+h (log b2)+h (log b3)+h (log b4)+h (log b5)+h (log b6)+h (log b7) := by
  have := M.logs hc
  linarith [tangent hc (log a1) (log b1), tangent hc (log a2) (log b2),
    tangent hc (log a3) (log b3), tangent hc (log a4) (log b4), tangent hc (log a5) (log b5),
    tangent hc (log a6) (log b6), tangent hc (log a7) (log b7)]

open Real in
lemma Maj.lt {a1 a2 a3 a4 a5 a6 a7 b1 b2 b3 b4 b5 b6 b7 : ℝ}
    (M : Maj a1 a2 a3 a4 a5 a6 a7 b1 b2 b3 b4 b5 b6 b7) {h : ℝ → ℝ}
    (hc : StrictConvexOn ℝ Set.univ h) :
    h (log a1)+h (log a2)+h (log a3)+h (log a4)+h (log a5)+h (log a6)+h (log a7)
      < h (log b1)+h (log b2)+h (log b3)+h (log b4)+h (log b5)+h (log b6)+h (log b7) := by
  have := M.logs hc.convexOn
  have hc' := hc.convexOn
  linarith [tangent_lt hc (log_lt_log M.pb.1 M.s1).ne', tangent hc' (log a2) (log b2),
    tangent hc' (log a3) (log b3), tangent hc' (log a4) (log b4), tangent hc' (log a5) (log b5),
    tangent hc' (log a6) (log b6), tangent hc' (log a7) (log b7)]

/-- Long chains: the order is the one of the list. -/
lemma maj_long (x : ℝ) (hx : 12 ≤ x) :
    Maj 56 56 (2*(x+2)*(x+4)) (2*(x+8)*(x+10)) (4*(x+1)*(x+5)) (4*(x+4)*(x+8)) (4*(x+7)*(x+11))
      16 128 ((x+4)*(x+5)) ((x+7)*(x+8)) (7*(x+1)*(x+8)) (7*(x+4)*(x+11)) (8*(x+2)*(x+10)) := by
  obtain ⟨y, hy, rfl⟩ : ∃ y : ℝ, 0 ≤ y ∧ x = y + 12 := ⟨x - 12, by linarith, by ring⟩
  refine ⟨by norm_num, ⟨by norm_num, by norm_num, by positivity, by positivity, by positivity,
    by positivity, by positivity⟩, le_refl _, ?_, ?_, ?_, ?_, ?_, by norm_num, by norm_num,
    ?_, ?_, ?_, ?_, by ring⟩ <;> rw [← sub_nonneg] <;> ring_nf <;> positivity

/-- Short chains: two numbers of the list change places. -/
lemma maj_short (x : ℝ) (hx : 4 ≤ x) (hx' : x ≤ 11) :
    Maj 56 56 (2*(x+2)*(x+4)) (4*(x+1)*(x+5)) (2*(x+8)*(x+10)) (4*(x+4)*(x+8)) (4*(x+7)*(x+11))
      16 128 ((x+4)*(x+5)) ((x+7)*(x+8)) (7*(x+1)*(x+8)) (7*(x+4)*(x+11)) (8*(x+2)*(x+10)) := by
  obtain ⟨y, hy, rfl⟩ : ∃ y : ℝ, 0 ≤ y ∧ x = y + 4 := ⟨x - 4, by linarith, by ring⟩
  refine ⟨by norm_num, ⟨by norm_num, by norm_num, by positivity, by positivity, by positivity,
    by positivity, by positivity⟩, le_refl _, ?_, ?_, ?_, ?_, ?_, by norm_num, by norm_num,
    ?_, ?_, ?_, ?_, by ring⟩
  on_goal 3 => nlinarith
  all_goals rw [← sub_nonneg]; ring_nf; positivity

/-! ## The two twins -/

lemma sums (F : Sym2 ℤ → ℝ) (m : ℕ) :
    ((triplets (A m)).map F).sum + ((LB m).map F).sum
      = ((triplets (B m)).map F).sum + ((LA m).map F).sum := by
  have := congrArg (fun M => (M.map F).sum) (triplets_eq m)
  simpa only [Multiset.map_add, Multiset.sum_add] using this

/-- **Theorem.** For every convex `h`, the sum of `h (log p)` over the triples is at least as large
for `B m` as for `A m`. Both sets have `m + 6` points and the same distances. -/
theorem convex_le (m : ℕ) (hm : 4 ≤ m) {h : ℝ → ℝ} (hc : ConvexOn ℝ Set.univ h) :
    ((triplets (A m)).map (fun t => h (Real.log (P t)))).sum
      ≤ ((triplets (B m)).map (fun t => h (Real.log (P t)))).sum := by
  have e := sums (fun t => h (Real.log (P t))) m
  simp only [LA, LB, Multiset.insert_eq_cons, Multiset.map_cons, Multiset.map_singleton,
    Multiset.sum_cons, Multiset.sum_singleton, P_mk] at e
  push_cast at e
  have hx : (4:ℝ) ≤ m := by exact_mod_cast hm
  rcases le_or_gt 12 m with h12 | h12
  · have := (maj_long m (by exact_mod_cast h12)).le hc
    ring_nf at e this
    linarith
  · have := (maj_short m hx (by exact_mod_cast Nat.le_of_lt_succ h12)).le hc
    ring_nf at e this
    linarith

/-- The strict form. -/
theorem convex_lt (m : ℕ) (hm : 4 ≤ m) {h : ℝ → ℝ} (hc : StrictConvexOn ℝ Set.univ h) :
    ((triplets (A m)).map (fun t => h (Real.log (P t)))).sum
      < ((triplets (B m)).map (fun t => h (Real.log (P t)))).sum := by
  have e := sums (fun t => h (Real.log (P t))) m
  simp only [LA, LB, Multiset.insert_eq_cons, Multiset.map_cons, Multiset.map_singleton,
    Multiset.sum_cons, Multiset.sum_singleton, P_mk] at e
  push_cast at e
  have hx : (4:ℝ) ≤ m := by exact_mod_cast hm
  rcases le_or_gt 12 m with h12 | h12
  · have := (maj_long m (by exact_mod_cast h12)).lt hc
    ring_nf at e this
    linarith
  · have := (maj_short m hx (by exact_mod_cast Nat.le_of_lt_succ h12)).lt hc
    ring_nf at e this
    linarith

lemma P_pos (m : ℕ) (hm : 4 ≤ m) : ∀ t ∈ LA m + LB m, 0 < P t := by
  have : (4:ℤ) ≤ m := by exact_mod_cast hm
  intro t ht
  simp only [LA, LB, Multiset.insert_eq_cons, Multiset.mem_add, Multiset.mem_cons,
    Multiset.mem_singleton] at ht
  rcases ht with (rfl|rfl|rfl|rfl|rfl|rfl|rfl)|(rfl|rfl|rfl|rfl|rfl|rfl|rfl) <;>
    simp only [P_mk] <;> positivity

/-- **Theorem.** For every `s > 0`, the sum of `1 / p ^ s` over the triples is strictly larger
for `B m`. With `s = 3`, multiplying by `-2 * C` gives the energy of Axilrod and Teller for aligned
atoms, so `B m` has the lower energy: see `energy_lt`. -/
theorem power_lt (m : ℕ) (hm : 4 ≤ m) {s : ℝ} (hs : 0 < s) :
    ((triplets (A m)).map (fun t => ((P t : ℝ) ^ (-s)))).sum
      < ((triplets (B m)).map (fun t => ((P t : ℝ) ^ (-s)))).sum := by
  have hc : StrictConvexOn ℝ Set.univ (fun u : ℝ => Real.exp (u * (-s))) := by
    refine ⟨convex_univ, fun x _ y _ hxy a b ha hb hab => ?_⟩
    have := strictConvexOn_exp.2 (Set.mem_univ (x * (-s))) (Set.mem_univ (y * (-s)))
      (fun h => hxy (mul_right_cancel₀ (neg_ne_zero.mpr hs.ne') h)) ha hb hab
    simp only [smul_eq_mul] at this ⊢
    rwa [show (a * x + b * y) * (-s) = a * (x * (-s)) + b * (y * (-s)) by ring]
  have h1 := convex_lt m hm hc
  have e1 := sums (fun t => Real.exp (Real.log (P t) * (-s))) m
  have e2 := sums (fun t => (P t : ℝ) ^ (-s)) m
  have pw : ∀ t ∈ LA m + LB m, (P t : ℝ) ^ (-s) = Real.exp (Real.log (P t) * (-s)) :=
    fun t ht => Real.rpow_def_of_pos (by exact_mod_cast P_pos m hm t ht) _
  rw [Multiset.map_congr rfl (fun t ht => pw t (Multiset.mem_add.mpr (Or.inl ht))),
    Multiset.map_congr (s := LB m) rfl
      (fun t ht => pw t (Multiset.mem_add.mpr (Or.inr ht)))] at e2
  linarith

/-- The two twins have the same product, for every size. -/
theorem family_prod (m : ℕ) (hm : 4 ≤ m) :
    ((triplets (A m)).map P).prod = ((triplets (B m)).map P).prod := by
  obtain ⟨ha, hb, -, -, hd, -, -⟩ := sept_triplets m hm
  exact prod_eq (ha.trans hb.symm) hd

/-! ## Every power except 0, and the physical energy -/

lemma sorted_iff (l : List ℤ) : l.Pairwise (· < ·) ↔ ∀ d ∈ distances l, 0 < d := by
  induction l with
  | nil => simp [distances]
  | cons a l ih =>
    simp only [distances, Multiset.mem_coe, List.sublistsLen_succ_cons, List.map_append,
      List.mem_append, List.sublistsLen_one, List.map_map, List.map_reverse, List.mem_reverse,
      List.mem_map, Function.comp_def, ecart] at ih ⊢
    rw [List.pairwise_cons, ih]
    constructor
    · rintro ⟨h1, h2⟩ d (h | ⟨y, hy, rfl⟩)
      · exact h2 d h
      · linarith [h1 y hy]
    · intro h
      exact ⟨fun y hy => by linarith [h (y - a) (Or.inr ⟨y, hy, rfl⟩)], fun d hd => h d (Or.inl hd)⟩

/-- If a list is increasing, a list with the same distances is increasing too. -/
theorem sorted_of_distances {l l' : List ℤ} (hl : l.Pairwise (· < ·))
    (hd : distances l = distances l') : l'.Pairwise (· < ·) := by
  rw [sorted_iff] at hl ⊢; rwa [← hd]

/-- Every power except 0: `p ^ s` for `s ≠ 0` (so also `s = 2`, the sum of note 30). -/
theorem power_ne (m : ℕ) (hm : 4 ≤ m) {s : ℝ} (hs : s ≠ 0) :
    ((triplets (A m)).map (fun t => ((P t : ℝ) ^ s))).sum
      < ((triplets (B m)).map (fun t => ((P t : ℝ) ^ s))).sum := by
  have hc : StrictConvexOn ℝ Set.univ (fun u : ℝ => Real.exp (u * s)) := by
    refine ⟨convex_univ, fun x _ y _ hxy a b ha hb hab => ?_⟩
    have := strictConvexOn_exp.2 (Set.mem_univ (x * s)) (Set.mem_univ (y * s))
      (fun h => hxy (mul_right_cancel₀ hs h)) ha hb hab
    simp only [smul_eq_mul] at this ⊢
    rwa [show (a * x + b * y) * s = a * (x * s) + b * (y * s) by ring]
  have h1 := convex_lt m hm hc
  obtain ⟨-, -, sA, sB, -⟩ := sept_triplets m hm
  have pw : ∀ l : List ℤ, l.Pairwise (· < ·) →
      (triplets l).map (fun t => (P t : ℝ) ^ s)
        = (triplets l).map (fun t => Real.exp (Real.log (P t) * s)) := fun l hl =>
    Multiset.map_congr rfl
      (fun t ht => Real.rpow_def_of_pos (by exact_mod_cast P_triple_pos hl t ht) _)
  rw [pw _ sA, pw _ sB]
  exact h1

/-- Axilrod-Teller energy of three atoms with mutual distances `x`, `y`, `z`. The cosines are
given by the law of cosines. -/
noncomputable def axilrodTeller (C x y z : ℝ) : ℝ :=
  C * (1 + 3 * ((x^2 + y^2 - z^2) / (2*x*y)) * ((x^2 + z^2 - y^2) / (2*x*z))
    * ((y^2 + z^2 - x^2) / (2*y*z))) / (x*y*z)^3

lemma axilrodTeller_aligned (C : ℝ) {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    axilrodTeller C x y (x + y) = -2 * C / (x * y * (x + y))^3 := by
  have := add_pos hx hy
  unfold axilrodTeller; field_simp; ring

/-- Energy of a triple of points of the line, with a step `δ`. -/
noncomputable def triE (C δ : ℝ) : List ℤ → ℝ
  | [a, b, c] => axilrodTeller C (δ * |(b:ℝ) - a|) (δ * |(c:ℝ) - b|) (δ * |(c:ℝ) - a|)
  | _ => 0

/-- Three-body energy of atoms placed at `δ * x`, for `x` in the list. -/
noncomputable def energy (C δ : ℝ) (l : List ℤ) : ℝ := ((l.sublistsLen 3).map (triE C δ)).sum

theorem energy_eq (C : ℝ) {δ : ℝ} (hδ : 0 < δ) {l : List ℤ} (hl : l.Pairwise (· < ·)) :
    energy C δ l = (-2 * C / δ^9) * ((triplets l).map (fun t => (P t : ℝ) ^ (-(3:ℝ)))).sum := by
  simp only [energy, triplets, Multiset.map_coe, Multiset.sum_coe, List.map_map]
  rw [← List.sum_map_mul_left]
  congr 1
  refine List.map_congr_left (fun u hu => ?_)
  obtain ⟨hs, hlen⟩ := List.mem_sublistsLen.mp hu
  obtain ⟨a, b, c, rfl⟩ := List.length_eq_three.mp hlen
  have h := hl.sublist hs
  simp only [List.pairwise_cons, List.mem_cons, List.not_mem_nil, or_false, forall_eq_or_imp,
    forall_eq] at h
  have h1 : (0:ℝ) < b - a := sub_pos.mpr (by exact_mod_cast h.1.1)
  have h2 : (0:ℝ) < c - b := sub_pos.mpr (by exact_mod_cast h.2.1)
  have h3 : (0:ℝ) < c - a := by linarith
  have e : (δ * ((c:ℝ) - a)) = δ * (b - a) + δ * (c - b) := by ring
  simp only [triE, Function.comp, type, P_mk, abs_of_pos h1, abs_of_pos h2, abs_of_pos h3]
  rw [e, axilrodTeller_aligned C (mul_pos hδ h1) (mul_pos hδ h2)]
  push_cast
  rw [Real.rpow_neg (by positivity), show (3:ℝ) = ((3:ℕ):ℝ) by norm_num, Real.rpow_natCast]
  have h4 : (0:ℝ) < (b - a) + (c - b) := by linarith
  field_simp

/-- `B m` has the lower three-body energy, for every step and every `C > 0`. -/
theorem energy_lt (m : ℕ) (hm : 4 ≤ m) {C δ : ℝ} (hC : 0 < C) (hδ : 0 < δ) :
    energy C δ (B m) < energy C δ (A m) := by
  obtain ⟨-, -, sA, sB, -⟩ := sept_triplets m hm
  rw [energy_eq C hδ sA, energy_eq C hδ sB]
  have h := power_lt m hm (s := 3) (by norm_num)
  have : -2 * C / δ^9 < 0 := div_neg_of_neg_of_pos (by linarith) (by positivity)
  exact mul_lt_mul_of_neg_left h this

/-- The unmatched triple `(2,2)` is on the side of `B`. -/
theorem two_two (m : ℕ) (hm : 4 ≤ m) :
    s(2, 2) ∈ triplets (B m) - triplets (A m) ∧ s(2, 2) ∉ triplets (A m) - triplets (B m) := by
  have hB : s(2, 2) ∈ LB m := by simp [LB]
  have hA : s(2, 2) ∉ LA m := fun h => disjoints m hm _ h hB
  have e := congrArg (Multiset.count s(2, 2)) (triplets_eq m)
  simp only [Multiset.count_add, Multiset.count_eq_zero.mpr hA] at e
  have := Multiset.count_pos.mpr hB
  constructor
  · rw [← Multiset.count_pos, Multiset.count_sub]; omega
  · rw [← Multiset.count_pos, Multiset.count_sub]; omega
end ThreeBody

#print axioms ThreeBody.unmatched_prod
#print axioms ThreeBody.sorted_of_distances
#print axioms ThreeBody.convex_le
#print axioms ThreeBody.convex_lt
#print axioms ThreeBody.power_ne
#print axioms ThreeBody.energy_lt
#print axioms ThreeBody.two_two
