/-
Théorème : chaque figure A de la famille à sept triplets n'a qu'un seul jumeau, B, pour toute taille n ≥ 10.
Tout ensemble fini d'entiers de même taille et de mêmes distances que A est une copie de A ou de B, à translation
et miroir près.
Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeur IA : Claude (Anthropic).
-/
import Homometry.Scale.Echelle2
import Mathlib.Algebra.Polynomial.SpecificDegree
import Mathlib.Data.Int.Interval
import Mathlib.RingTheory.Localization.Ideal
import Mathlib.RingTheory.Polynomial.UniqueFactorization

namespace UnJumeau
set_option linter.unusedSimpArgs false
set_option linter.deprecated false
open LaurentPolynomial Echelle
open Trois (co co_T)
local notation "τ" => LaurentPolynomial.T
abbrev L := LaurentPolynomial ℤ

def A (n : ℤ) : Finset ℤ := {0, 1} ∪ Finset.Icc 3 (n - 4) ∪ {n - 1, n, n + 1, n + 5}
def B (n : ℤ) : Finset ℤ := {0} ∪ Finset.Icc 3 (n - 4) ∪ {n - 2, n - 1, n, n + 4, n + 5}

/-- la tuile signée, son miroir, le bloc double, et ses bords -/
noncomputable def P : L := 1 - τ 2 + τ 3
noncomputable def P' : L := 1 - τ 1 + τ 3
noncomputable def Q (n : ℤ) : L := pol (Finset.Icc 0 (n - 4)) + τ n + τ (n + 1) + τ (n + 2)
noncomputable def N (n : ℤ) : L := 1 - τ (n - 3) + τ n - τ (n + 3)

theorem bloc (a : ℤ) (k : ℕ) : (1 - τ 1 : L) * pol (Finset.Icc a (a + k - 1)) = τ a - τ (a + k) := by
  induction k with
  | zero => simp [pol]
  | succ k ih =>
    have e : Finset.Icc a (a + (k + 1 : ℕ) - 1) = insert (a + k) (Finset.Icc a (a + k - 1)) := by
      ext x; simp only [Finset.mem_Icc, Finset.mem_insert]; push_cast; omega
    have ni : (a + k : ℤ) ∉ Finset.Icc a (a + k - 1) := by simp only [Finset.mem_Icc]; omega
    have f : pol (Finset.Icc a (a + (k + 1 : ℕ) - 1)) = τ (a + k) + pol (Finset.Icc a (a + k - 1)) := by
      rw [e, pol, Finset.sum_insert ni]; rfl
    have g : (τ (a + (k + 1 : ℕ)) : L) = τ 1 * τ (a + k) := by rw [← T_add]; congr 1; push_cast; ring
    rw [f, g, mul_add, ih]; ring

theorem bloc' {a b : ℤ} (h : a ≤ b + 1) : (1 - τ 1 : L) * pol (Finset.Icc a b) = τ a - τ (b + 1) := by
  obtain ⟨k, hk⟩ := Int.eq_ofNat_of_zero_le (show 0 ≤ b + 1 - a by omega)
  have := bloc a k
  rwa [show a + (k : ℤ) - 1 = b by omega, show a + (k : ℤ) = b + 1 by omega] at this

theorem D0 : (1 - τ 1 : L) ≠ 0 := by
  intro h; have := congrArg (co 0) h
  rw [← T_zero, map_sub, co_T, co_T] at this; simp at this

theorem DQ {n : ℤ} (hn : 10 ≤ n) : (1 - τ 1 : L) * Q n = N n := by
  have h := bloc' (a := 0) (b := n - 4) (by omega)
  rw [show n - 4 + 1 = n - 3 by ring, T_zero] at h
  have e1 : (τ (n + 1) : L) = τ 1 * τ n := by rw [← T_add, add_comm]
  have e2 : (τ (n + 2) : L) = τ 1 * τ (n + 1) := by rw [← T_add]; congr 1; ring
  have e3 : (τ (n + 3) : L) = τ 1 * τ (n + 2) := by rw [← T_add]; congr 1; ring
  rw [Q, N, e3]; linear_combination h + e1 + e2

theorem polA {n : ℤ} (hn : 10 ≤ n) : pol (A n) =
    1 + τ 1 + pol (Finset.Icc 3 (n - 4)) + (τ (n - 1) + τ n + τ (n + 1) + τ (n + 5)) := by
  have d1 : Disjoint ({0, 1} ∪ Finset.Icc 3 (n - 4)) ({n - 1, n, n + 1, n + 5} : Finset ℤ) := by
    rw [Finset.disjoint_left]; intro a; simp only [Finset.mem_union, Finset.mem_insert, Finset.mem_singleton, Finset.mem_Icc]; omega
  have d2 : Disjoint ({0, 1} : Finset ℤ) (Finset.Icc 3 (n - 4)) := by
    rw [Finset.disjoint_left]; intro a; simp only [Finset.mem_insert, Finset.mem_singleton, Finset.mem_Icc]; omega
  rw [pol, A, Finset.sum_union d1, Finset.sum_union d2, Finset.sum_pair (by omega),
    Finset.sum_insert (by simp only [Finset.mem_insert, Finset.mem_singleton]; omega), Finset.sum_insert (by simp), Finset.sum_pair (by omega), T_zero, pol]
  ring

theorem polB {n : ℤ} (hn : 10 ≤ n) : pol (B n) =
    1 + pol (Finset.Icc 3 (n - 4)) + (τ (n - 2) + τ (n - 1) + τ n + τ (n + 4) + τ (n + 5)) := by
  have d1 : Disjoint ({0} ∪ Finset.Icc 3 (n - 4)) ({n - 2, n - 1, n, n + 4, n + 5} : Finset ℤ) := by
    rw [Finset.disjoint_left]; intro a; simp only [Finset.mem_union, Finset.mem_insert, Finset.mem_singleton, Finset.mem_Icc]; omega
  have d2 : Disjoint ({0} : Finset ℤ) (Finset.Icc 3 (n - 4)) := by
    rw [Finset.disjoint_left]; intro a; simp only [Finset.mem_singleton, Finset.mem_Icc]; omega
  rw [pol, B, Finset.sum_union d1, Finset.sum_union d2, Finset.sum_singleton,
    Finset.sum_insert (by simp only [Finset.mem_insert, Finset.mem_singleton]; omega),
    Finset.sum_insert (by simp only [Finset.mem_insert, Finset.mem_singleton]; omega),
    Finset.sum_insert (by simp), Finset.sum_pair (by omega), T_zero, pol]
  ring

/-- Étape 1 : `A = P·Q` et `B = P'·Q`. -/
theorem A_PQ {n : ℤ} (hn : 10 ≤ n) : pol (A n) = P * Q n := by
  apply mul_left_cancel₀ D0
  have h := bloc' (a := 3) (b := n - 4) (by omega)
  rw [show n - 4 + 1 = n - 3 by ring] at h
  rw [polA hn, show (1 - τ 1 : L) * (P * Q n) = P * ((1 - τ 1) * Q n) by ring, DQ hn]
  have h' : (1 - τ 1 : L) * pol (Finset.Icc 3 (n - 4)) = τ 3 - τ (n - 3) := h
  simp only [P, N]
  have : (1 - τ 1 : L) * (1 + τ 1 + pol (Finset.Icc 3 (n - 4)) + (τ (n - 1) + τ n + τ (n + 1) + τ (n + 5)))
    = (1 - τ 1) * (1 + τ 1) + (τ 3 - τ (n - 3)) + (1 - τ 1) * (τ (n - 1) + τ n + τ (n + 1) + τ (n + 5)) := by
    rw [← h']; ring
  have t : (τ 1 : L) ^ 2 = τ 2 := by rw [T_pow]; rfl
  rw [this]; ring_nf; simp only [← T_add, mul_assoc]; ring_nf; rw [t]; ring

theorem B_PQ {n : ℤ} (hn : 10 ≤ n) : pol (B n) = P' * Q n := by
  apply mul_left_cancel₀ D0
  have h := bloc' (a := 3) (b := n - 4) (by omega)
  rw [show n - 4 + 1 = n - 3 by ring] at h
  rw [polB hn, show (1 - τ 1 : L) * (P' * Q n) = P' * ((1 - τ 1) * Q n) by ring, DQ hn]
  have h' : (1 - τ 1 : L) * pol (Finset.Icc 3 (n - 4)) = τ 3 - τ (n - 3) := h
  simp only [P', N]
  have : (1 - τ 1 : L) * (1 + pol (Finset.Icc 3 (n - 4)) + (τ (n - 2) + τ (n - 1) + τ n + τ (n + 4) + τ (n + 5)))
    = (1 - τ 1) + (τ 3 - τ (n - 3)) + (1 - τ 1) * (τ (n - 2) + τ (n - 1) + τ n + τ (n + 4) + τ (n + 5)) := by
    rw [← h']; ring
  rw [this]; ring_nf; simp only [← T_add, ← T_pow, mul_assoc]; ring_nf

/-- Étape 2 : `P` est premier. -/
theorem P_prime : Prime P := by
  open Polynomial in
  have m : (X ^ 3 - X ^ 2 + 1 : ℤ[X]).Monic := by monicity!
  have dg : (X ^ 3 - X ^ 2 + 1 : ℤ[X]).natDegree = 3 := by compute_degree!
  have ir : Irreducible (X ^ 3 - X ^ 2 + 1 : ℤ[X]) := by
    rw [m.irreducible_iff_roots_eq_zero_of_degree_le_three (by omega) (by omega), Multiset.eq_zero_iff_forall_notMem]
    intro x hx
    have := (mem_roots'.1 hx).2
    simp only [IsRoot, eval_add, eval_sub, eval_pow, eval_X, eval_one] at this
    have hu : x * (x - x ^ 2) = 1 := by linear_combination -this
    rcases Int.isUnit_iff.1 (IsUnit.of_mul_eq_one _ hu) with h | h <;> rw [h] at this <;> norm_num at this
  have pr := ir.prime
  have e : (Polynomial.toLaurent (X ^ 3 - X ^ 2 + 1 : ℤ[X]) : L) = P := by
    simp [P]; ring
  have I := (Ideal.span_singleton_prime pr.ne_zero).2 pr
  have dj : Disjoint ((Submonoid.powers (X : ℤ[X]) : Submonoid ℤ[X]) : Set ℤ[X]) (Ideal.span {(X ^ 3 - X ^ 2 + 1 : ℤ[X])} : Set ℤ[X]) := by
    rw [Set.disjoint_left]
    rintro _ ⟨k, rfl⟩ hk
    have h1 : (X ^ 3 - X ^ 2 + 1 : ℤ[X]) ∣ X := pr.dvd_of_dvd_pow (Ideal.mem_span_singleton.1 hk)
    have := natDegree_le_of_dvd h1 X_ne_zero
    rw [dg, natDegree_X] at this; omega
  have J := IsLocalization.isPrime_of_isPrime_disjoint (Submonoid.powers (X : ℤ[X])) L _ I dj
  rw [Ideal.map_span, Set.image_singleton] at J
  have e' : algebraMap ℤ[X] L (X ^ 3 - X ^ 2 + 1) = P := e
  rw [e'] at J
  have P0 : P ≠ 0 := by
    rw [← e]; intro h; exact pr.ne_zero (Polynomial.toLaurent_injective (by rw [h, map_zero]))
  exact (Ideal.span_singleton_prime P0).1 J

/-- somme des coefficients -/
noncomputable def aug : L →+* ℤ := eval₂ (RingHom.id ℤ) (1 : ℤˣ)
theorem aug_T (k : ℤ) : aug (τ k) = 1 := by simp [aug]

theorem ecrire (v : L) : v = ∑ i ∈ v.coeff.support, co i v • τ i := by
  apply ext_co; intro k
  rw [map_sum]
  simp only [map_zsmul, co_T, smul_eq_mul, mul_ite, mul_one, mul_zero, Finset.sum_ite_eq]
  split_ifs with h
  · rfl
  · exact Finsupp.notMem_support_iff.1 h

theorem aug_eq (v : L) : aug v = ∑ i ∈ v.coeff.support, co i v := by
  conv_lhs => rw [ecrire v]
  simp only [map_sum, map_zsmul, aug_T, smul_eq_mul, mul_one]

theorem carres (v : L) : co 0 (v * invert v) = ∑ i ∈ v.coeff.support, co i v ^ 2 := by
  conv_lhs => rw [ecrire v]
  simp only [map_sum, map_zsmul, invert_T, Finset.sum_mul_sum, smul_mul_smul_comm, ← T_add, co_T, smul_eq_mul]
  refine Finset.sum_congr rfl fun i hi => ?_
  rw [Finset.sum_eq_single i]
  · simp [sq]
  · intro j _ hj; rw [if_neg (by omega), mul_zero]
  · exact fun h => (h hi).elim

/-- Carrés de somme 4 et somme nulle : deux points `+` et deux points `-`. -/
theorem quatre_points (v : L) (h4 : co 0 (v * invert v) = 4) (h0 : aug v = 0) :
    ∃ a b c d : ℤ, a < b ∧ c < d ∧ v = τ a + τ b - τ c - τ d := by
  rw [carres] at h4; rw [aug_eq] at h0
  have nz : ∀ i ∈ v.coeff.support, co i v ≠ 0 := fun i hi => Finsupp.mem_support_iff.1 hi
  have ec := ecrire v
  set s := v.coeff.support
  have un : ∀ i ∈ s, co i v = 1 ∨ co i v = -1 := by
    intro i hi
    have e4 := Finset.add_sum_erase s (fun i => co i v ^ 2) hi
    have e0 := Finset.add_sum_erase s (fun i => co i v) hi
    simp only [h4, h0] at e4 e0
    have hn := nz i hi
    by_cases em : s.erase i = ∅
    · rw [em, Finset.sum_empty] at e0; omega
    · obtain ⟨j, hj⟩ := Finset.nonempty_iff_ne_empty.2 em
      have p1 : 0 < co j v ^ 2 := by have := nz j (Finset.mem_of_mem_erase hj); positivity
      have p2 := Finset.single_le_sum (f := fun i => co i v ^ 2) (fun i _ => sq_nonneg _) hj
      have p3 : co i v ^ 2 < 4 := by omega
      have : co i v < 2 := by nlinarith
      have : -2 < co i v := by nlinarith
      omega
  let U := s.filter (fun i => co i v = 1)
  let W := s.filter (fun i => ¬ co i v = 1)
  have hU : ∀ i ∈ U, co i v = 1 := fun i hi => (Finset.mem_filter.1 hi).2
  have hW : ∀ i ∈ W, co i v = -1 := fun i hi =>
    (un i (Finset.mem_filter.1 hi).1).resolve_left (Finset.mem_filter.1 hi).2
  have c4 : (U.card : ℤ) + W.card = 4 := by
    rw [← h4, ← Finset.sum_filter_add_sum_filter_not s (fun i => co i v = 1)]
    change _ = ∑ i ∈ U, _ + ∑ i ∈ W, _
    rw [Finset.sum_congr rfl fun i hi => show co i v ^ 2 = 1 by rw [hU i hi]; rfl, Finset.sum_congr (s₁ := W) rfl fun i hi => show co i v ^ 2 = 1 by rw [hW i hi]; rfl]
    simp
  have c0 : (U.card : ℤ) - W.card = 0 := by
    rw [← h0, ← Finset.sum_filter_add_sum_filter_not s (fun i => co i v = 1)]
    change _ = ∑ i ∈ U, _ + ∑ i ∈ W, _
    rw [Finset.sum_congr rfl hU, Finset.sum_congr rfl hW]
    simp [sub_eq_add_neg]
  have ev : v = ∑ i ∈ U, τ i - ∑ i ∈ W, τ i := by
    rw [ec, ← Finset.sum_filter_add_sum_filter_not s (fun i => co i v = 1)]
    change ∑ i ∈ U, _ + ∑ i ∈ W, _ = _
    rw [Finset.sum_congr rfl fun i hi => show co i v • (τ i : L) = τ i by rw [hU i hi, one_smul], Finset.sum_congr (s₁ := W) rfl fun i hi => show co i v • (τ i : L) = -τ i by rw [hW i hi, neg_one_smul]]
    simp [sub_eq_add_neg]
  have two : ∀ S : Finset ℤ, S.card = 2 → ∃ a b, a < b ∧ (∑ i ∈ S, τ i : L) = τ a + τ b := by
    intro S hS
    obtain ⟨a, b, hab, rfl⟩ := Finset.card_eq_two.1 hS
    rcases lt_or_gt_of_ne hab with h | h
    · exact ⟨a, b, h, Finset.sum_pair hab⟩
    · exact ⟨b, a, h, by rw [Finset.sum_pair hab, add_comm]⟩
  obtain ⟨a, b, hab, e1⟩ := two U (by omega)
  obtain ⟨c, d, hcd, e2⟩ := two W (by omega)
  exact ⟨a, b, c, d, hab, hcd, by rw [ev, e1, e2]; ring⟩

theorem auto4 (a b c d e : ℤ) :
    co e ((τ a + τ b - τ c - τ d) * invert (τ a + τ b - τ c - τ d)) =
      ((if e = a - a then 1 else 0) + (if e = b - b then 1 else 0) + (if e = c - c then 1 else 0) + (if e = d - d then 1 else 0)
      + (if e = a - b then 1 else 0) + (if e = b - a then 1 else 0) + (if e = c - d then 1 else 0) + (if e = d - c then 1 else 0))
      - ((if e = a - c then 1 else 0) + (if e = c - a then 1 else 0) + (if e = a - d then 1 else 0) + (if e = d - a then 1 else 0)
      + (if e = b - c then 1 else 0) + (if e = c - b then 1 else 0) + (if e = b - d then 1 else 0) + (if e = d - b then 1 else 0)) := by
  have : ((τ a + τ b - τ c - τ d) * invert (τ a + τ b - τ c - τ d) : L) =
      (τ (a - a) + τ (b - b) + τ (c - c) + τ (d - d) + τ (a - b) + τ (b - a) + τ (c - d) + τ (d - c))
      - (τ (a - c) + τ (c - a) + τ (a - d) + τ (d - a) + τ (b - c) + τ (c - b) + τ (b - d) + τ (d - b)) := by
    simp only [map_add, map_sub, invert_T, sub_eq_add_neg a, sub_eq_add_neg b, sub_eq_add_neg c, sub_eq_add_neg d, T_add]; ring
  rw [this]; simp only [map_add, map_sub, co_T]

theorem hnn (p : Prop) [Decidable p] : (0 : ℤ) ≤ if p then 1 else 0 := by split_ifs <;> simp
/-- coefficient d'indice `e` de l'autocorrélation de quatre points signés -/
def r (a b c d e : ℤ) : ℤ :=
      ((if e = a - a then 1 else 0) + (if e = b - b then 1 else 0) + (if e = c - c then 1 else 0) + (if e = d - d then 1 else 0)
      + (if e = a - b then 1 else 0) + (if e = b - a then 1 else 0) + (if e = c - d then 1 else 0) + (if e = d - c then 1 else 0))
      - ((if e = a - c then 1 else 0) + (if e = c - a then 1 else 0) + (if e = a - d then 1 else 0) + (if e = d - a then 1 else 0)
      + (if e = b - c then 1 else 0) + (if e = c - b then 1 else 0) + (if e = b - d then 1 else 0) + (if e = d - b then 1 else 0))

theorem combi {n a b c d : ℤ} (hn : 10 ≤ n) (hab : a < b) (hcd : c < d)
    (rn : r a b c d n = r 0 n (n - 3) (n + 3) n) (r6 : r a b c d 6 = r 0 n (n - 3) (n + 3) 6)
    (r3 : r a b c d 3 = r 0 n (n - 3) (n + 3) 3) (rm : r a b c d (n + 3) = r 0 n (n - 3) (n + 3) (n + 3)) :
    (b - a = n ∧ d - c = 6 ∧ a - c = 3) ∨ (b - a = n ∧ d - c = 6 ∧ a - c = 3 - n)
      ∨ (d - c = n ∧ b - a = 6 ∧ a - c = -3) ∨ (d - c = n ∧ b - a = 6 ∧ a - c = n - 3) := by
  have v1 : r 0 n (n - 3) (n + 3) n = 1 := by unfold r; simp (disch := omega) only [if_pos, if_neg]; norm_num
  have v2 : r 0 n (n - 3) (n + 3) 6 = 1 := by unfold r; simp (disch := omega) only [if_pos, if_neg]; norm_num
  have v3 : r 0 n (n - 3) (n + 3) 3 = -2 := by unfold r; simp (disch := omega) only [if_pos, if_neg]; norm_num
  have v4 : r 0 n (n - 3) (n + 3) (n + 3) = -1 := by unfold r; simp (disch := omega) only [if_pos, if_neg]; norm_num
  rw [v1] at rn; rw [v2] at r6; rw [v3] at r3; rw [v4] at rm
  clear v1 v2 v3 v4
  -- une valeur positive vient d'une paire de même signe
  have plus : ∀ e, 0 < e → r a b c d e = 1 → b - a = e ∨ d - c = e := by
    clear rn r6 r3 rm
    intro e he h
    by_contra hc
    rw [not_or] at hc
    obtain ⟨c1, c2⟩ := hc
    unfold r at h
    rw [if_neg (show ¬ e = a - a by omega), if_neg (show ¬ e = b - b by omega), if_neg (show ¬ e = c - c by omega),
      if_neg (show ¬ e = d - d by omega), if_neg (show ¬ e = a - b by omega), if_neg (show ¬ e = b - a by omega),
      if_neg (show ¬ e = c - d by omega), if_neg (show ¬ e = d - c by omega)] at h
    have := hnn (e = a - c); have := hnn (e = c - a); have := hnn (e = a - d); have := hnn (e = d - a)
    have := hnn (e = b - c); have := hnn (e = c - b); have := hnn (e = b - d); have := hnn (e = d - b)
    linarith
  have k1 := plus n (by omega) rn
  have k2 := plus 6 (by omega) r6
  have k3 : n + 3 = a - c ∨ n + 3 = c - a ∨ n + 3 = a - d ∨ n + 3 = d - a ∨ n + 3 = b - c ∨ n + 3 = c - b ∨
      n + 3 = b - d ∨ n + 3 = d - b := by
    clear rn r6 r3 k1 k2 plus
    by_contra hc
    simp only [not_or] at hc
    obtain ⟨c1, c2, c3, c4, c5, c6, c7, c8⟩ := hc
    unfold r at rm
    rw [if_neg c1, if_neg c2, if_neg c3, if_neg c4, if_neg c5, if_neg c6, if_neg c7, if_neg c8] at rm
    generalize n + 3 = e at rm
    have := hnn (e = a - a); have := hnn (e = b - b); have := hnn (e = c - c); have := hnn (e = d - d)
    have := hnn (e = a - b); have := hnn (e = b - a); have := hnn (e = c - d); have := hnn (e = d - c)
    linarith
  have k : (b - a = n ∧ d - c = 6) ∨ (d - c = n ∧ b - a = 6) := by clear rn r6 r3 rm plus k3; omega
  clear rn r6 rm plus k1 k2
  by_contra hc
  unfold r at r3
  rcases k3 with k3 | k3 | k3 | k3 | k3 | k3 | k3 | k3 <;> rcases k with ⟨k, k'⟩ | ⟨k, k'⟩ <;>
    first
    | (clear r3; omega)
    | (exfalso; simp (disch := (clear r3 hc; omega)) only [if_neg] at r3; norm_num at r3; done)
    | (simp (disch := (clear r3 hc; omega)) only [if_neg] at r3
       clear hc; split_ifs at r3 <;> first | (clear r3; omega) | omega)

set_option maxHeartbeats 4000000 in
/-- Étape 3 : les quatre points de `N` n'ont que leur position d'origine ou son miroir. -/
theorem quatre {n : ℤ} (hn : 10 ≤ n) (v : L) (h : v * invert v = N n * invert (N n)) (h0 : aug v = 0) :
    ∃ k, v = τ k * N n ∨ v = -(τ k * N n) ∨ v = τ k * invert (N n) ∨ v = -(τ k * invert (N n)) := by
  have eN : N n = τ 0 + τ n - τ (n - 3) - τ (n + 3) := by rw [N, T_zero]; ring
  rw [eN] at h ⊢
  have h4 : co 0 (v * invert v) = 4 := by
    rw [h, auto4]; simp (disch := omega) only [if_pos, if_neg]; rfl
  obtain ⟨a, b, c, d, hab, hcd, rfl⟩ := quatre_points v h4 h0
  have F := fun e => congrArg (co e) h
  simp only [auto4] at F
  have fin := combi hn hab hcd (F n) (F 6) (F 3) (F (n + 3))
  clear F h h4 h0 eN
  rcases fin with ⟨h1, h2, h3⟩ | ⟨h1, h2, h3⟩ | ⟨h1, h2, h3⟩ | ⟨h1, h2, h3⟩
  · obtain rfl : b = c + (n + 3) := by omega
    obtain rfl : d = c + 6 := by omega
    obtain rfl : a = c + 3 := by omega
    refine ⟨c + (n + 3), Or.inr (Or.inr (Or.inl ?_))⟩
    simp only [map_add, map_sub, invert_T, mul_add, mul_sub, ← T_add]; ring_nf
  · obtain rfl : b = a + n := by omega
    obtain rfl : d = a + (n + 3) := by omega
    obtain rfl : c = a + (n - 3) := by omega
    refine ⟨a, Or.inl ?_⟩
    simp only [mul_add, mul_sub, ← T_add]; ring_nf
  · obtain rfl : b = a + 6 := by omega
    obtain rfl : d = a + (n + 3) := by omega
    obtain rfl : c = a + 3 := by omega
    refine ⟨a + (n + 3), Or.inr (Or.inr (Or.inr ?_))⟩
    simp only [map_add, map_sub, invert_T, mul_add, mul_sub, ← T_add]; ring_nf
  · obtain rfl : b = c + (n + 3) := by omega
    obtain rfl : d = c + n := by omega
    obtain rfl : a = c + (n - 3) := by omega
    refine ⟨c, Or.inr (Or.inl ?_)⟩
    simp only [mul_add, mul_sub, ← T_add]; ring_nf

theorem aug_D : aug (1 - τ 1) = 0 := by rw [map_sub, map_one, aug_T, sub_self]
theorem inv_D : invert (1 - τ 1 : L) = -(τ (-1) * (1 - τ 1)) := by
  rw [map_sub, map_one, invert_T, mul_sub, ← T_add, neg_add_cancel, T_zero]; ring

/-- Le bloc double `Q` n'a pas de jumeau, même parmi les polynômes à coefficients entiers. -/
theorem Q_seul {n : ℤ} (hn : 10 ≤ n) (w : L) (h : w * invert w = Q n * invert (Q n)) :
    ∃ k, w = τ k * Q n ∨ w = -(τ k * Q n) ∨ w = τ k * invert (Q n) ∨ w = -(τ k * invert (Q n)) := by
  have h1 : ((1 - τ 1) * w) * invert ((1 - τ 1) * w) = N n * invert (N n) := by
    rw [← DQ hn, map_mul, map_mul]; linear_combination (1 - τ 1) * invert (1 - τ 1 : L) * h
  obtain ⟨k, e | e | e | e⟩ := quatre hn _ h1 (by rw [map_mul, aug_D, zero_mul])
  · exact ⟨k, Or.inl (mul_left_cancel₀ D0 (by rw [e, ← DQ hn]; ring))⟩
  · exact ⟨k, Or.inr (Or.inl (mul_left_cancel₀ D0 (by rw [e, ← DQ hn]; ring)))⟩
  · refine ⟨k + -1, Or.inr (Or.inr (Or.inr (mul_left_cancel₀ D0 ?_)))⟩
    rw [e, ← DQ hn, map_mul, inv_D, T_add]; ring
  · refine ⟨k + -1, Or.inr (Or.inr (Or.inl (mul_left_cancel₀ D0 ?_)))⟩
    rw [e, ← DQ hn, map_mul, inv_D, T_add]; ring

theorem lop_inv (X : Finset ℤ) : lop X = invert (pol X) := by simp [lop, pol, map_sum]
theorem aug_pol (X : Finset ℤ) : aug (pol X) = X.card := by simp [pol, map_sum, aug_T]
theorem aug_lop (X : Finset ℤ) : aug (lop X) = X.card := by simp [lop, map_sum, aug_T]
theorem inv_P : invert P = τ (-3) * P' := by
  simp only [P, P', map_add, map_sub, map_one, invert_T, mul_add, mul_sub, ← T_add, mul_one]
  rw [show (-3 + 1 : ℤ) = -2 by norm_num, show (-3 + 3 : ℤ) = 0 by norm_num, T_zero]; ring
theorem inv_P' : P = τ 3 * invert P' := by
  have := congrArg invert inv_P
  rw [map_mul, invert_T, neg_neg] at this
  rw [← this]; exact (involutive_invert P).symm

theorem sans_signe {C X : Finset ℤ} (hC : 0 < C.card) (k : ℤ) (Y : L) (hY : aug Y = X.card) :
    pol C ≠ -(τ k * Y) := by
  intro h; have := congrArg aug h
  rw [map_neg, map_mul, aug_T, hY, aug_pol] at this; omega

theorem mem_ind (X : Finset ℤ) (x : ℤ) : x ∈ X ↔ ind X x = 1 := by unfold ind; split_ifs <;> simp_all

theorem copie {C X : Finset ℤ} {k : ℤ} (h : pol C = τ k * pol X) : ∀ x, x ∈ C ↔ x - k ∈ X := by
  intro x
  have := congrArg (co x) h
  rw [co_pol, pol, Finset.mul_sum, map_sum] at this
  simp only [← T_add, co_T] at this
  have q : ind C x = ind X (x - k) := by
    rw [this, ind, ← Finset.sum_ite_eq X (x - k) (fun _ => (1 : ℤ))]
    refine Finset.sum_congr rfl fun a _ => ?_
    split_ifs <;> first | rfl | omega
  rw [mem_ind, mem_ind, q]
theorem copie_miroir {C X : Finset ℤ} {k : ℤ} (h : pol C = τ k * lop X) : ∀ x, x ∈ C ↔ k - x ∈ X := by
  intro x
  have := congrArg (co x) h
  rw [co_pol, co_lop] at this
  rw [mem_ind, mem_ind, this]

/-- Version polynomiale. -/
theorem un_jumeau_pol {n : ℤ} (hn : 10 ≤ n) (C : Finset ℤ) (h : pol C * lop C = pol (A n) * lop (A n)) (hC : 0 < C.card) :
    ∃ k, pol C = τ k * pol (A n) ∨ pol C = τ k * lop (A n) ∨ pol C = τ k * pol (B n) ∨ pol C = τ k * lop (B n) := by
  have hA : lop (A n) = invert P * invert (Q n) := by rw [lop_inv, A_PQ hn, map_mul]
  have hB : lop (B n) = invert P' * invert (Q n) := by rw [lop_inv, B_PQ hn, map_mul]
  have P0 := P_prime.ne_zero
  have P0' : invert P ≠ 0 := by simpa using P0
  have key : ∀ X : L, X * invert X = pol (A n) * lop (A n) → P ∣ X → ∃ k,
      X = τ k * pol (A n) ∨ X = -(τ k * pol (A n)) ∨ X = τ k * lop (B n) ∨ X = -(τ k * lop (B n)) := by
    rintro X hX ⟨w, rfl⟩
    have : w * invert w = Q n * invert (Q n) := by
      apply mul_left_cancel₀ (mul_ne_zero P0 P0')
      rw [hA, A_PQ hn, map_mul] at hX; linear_combination hX
    obtain ⟨k, e | e | e | e⟩ := Q_seul hn w this
    · exact ⟨k, Or.inl (by rw [e, A_PQ hn]; ring)⟩
    · exact ⟨k, Or.inr (Or.inl (by rw [e, A_PQ hn]; ring))⟩
    · exact ⟨k + 3, Or.inr (Or.inr (Or.inl (by rw [e, hB, T_add]; linear_combination τ k * invert (Q n) * inv_P')))⟩
    · exact ⟨k + 3, Or.inr (Or.inr (Or.inr (by rw [e, hB, T_add]; linear_combination -τ k * invert (Q n) * inv_P')))⟩
  have ii : ∀ X : L, invert (invert X) = X := fun X => involutive_invert X
  have dv : P ∣ pol C * lop C := by rw [h, A_PQ hn, mul_assoc]; exact dvd_mul_right _ _
  rcases P_prime.dvd_or_dvd dv with d | d
  · obtain ⟨k, e | e | e | e⟩ := key _ (by rw [← lop_inv, h]) d
    · exact ⟨k, Or.inl e⟩
    · exact (sans_signe hC k _ (aug_pol _) e).elim
    · exact ⟨k, Or.inr (Or.inr (Or.inr e))⟩
    · exact (sans_signe hC k _ (aug_lop _) e).elim
  · obtain ⟨k, e | e | e | e⟩ := key _ (by rw [lop_inv, ii, mul_comm, ← lop_inv, h]) d <;>
      (have e := congrArg invert e
       simp only [lop_inv, ii, map_neg, map_mul, invert_T] at e
       try rw [← lop_inv] at e)
    · exact ⟨-k, Or.inr (Or.inl e)⟩
    · exact (sans_signe hC _ _ (aug_lop _) e).elim
    · exact ⟨-k, Or.inr (Or.inr (Or.inl e))⟩
    · exact (sans_signe hC _ _ (aug_pol _) e).elim

/-- **Un seul jumeau.** Pour `n ≥ 10`, un ensemble fini d'entiers de même taille et de mêmes distances que `A n` est
une translatée de `A n`, une translatée de son miroir, une translatée de `B n`, ou une translatée de son miroir. -/
theorem un_seul_jumeau {n : ℤ} (hn : 10 ≤ n) (C : Finset ℤ) (hc : C.card = (A n).card)
    (hd : Trois.distances C = Trois.distances (A n)) :
    ∃ k, (∀ x, x ∈ C ↔ x - k ∈ A n) ∨ (∀ x, x ∈ C ↔ k - x ∈ A n) ∨
         (∀ x, x ∈ C ↔ x - k ∈ B n) ∨ (∀ x, x ∈ C ↔ k - x ∈ B n) := by
  have hom : pol C * lop C = pol (A n) * lop (A n) := by
    rw [pol_sort, lop_sort, pol_sort, lop_sort]; exact Trois.autoc_dist hd (by simpa using hc)
  have pos : 0 < C.card := by
    rw [hc]; exact Finset.card_pos.2 ⟨0, by simp [A]⟩
  obtain ⟨k, e | e | e | e⟩ := un_jumeau_pol hn C hom pos
  · exact ⟨k, Or.inl (copie e)⟩
  · exact ⟨k, Or.inr (Or.inl (copie_miroir e))⟩
  · exact ⟨k, Or.inr (Or.inr (Or.inl (copie e)))⟩
  · exact ⟨k, Or.inr (Or.inr (Or.inr (copie_miroir e)))⟩

/-- `B` est bien un jumeau de `A` (même autocorrélation) … -/
theorem B_jumeau {n : ℤ} (hn : 10 ≤ n) : pol (B n) * lop (B n) = pol (A n) * lop (A n) := by
  have h : P' * invert P' = P * invert P := by
    have t : (τ 3 * τ (-3) : L) = 1 := by rw [← T_add]; simp
    rw [inv_P]; linear_combination -(τ (-3) * P') * inv_P' - P' * invert P' * t
  rw [lop_inv, lop_inv, B_PQ hn, A_PQ hn, map_mul, map_mul]; linear_combination Q n * invert (Q n) * h

/-- … et n'est pas une copie de `A`. -/
theorem B_different {n : ℤ} (hn : 10 ≤ n) :
    ¬ ∃ k, (∀ x, x ∈ B n ↔ x - k ∈ A n) ∨ (∀ x, x ∈ B n ↔ k - x ∈ A n) := by
  have mA : ∀ x, x ∈ A n ↔ (x = 0 ∨ x = 1 ∨ (3 ≤ x ∧ x ≤ n - 4) ∨ x = n - 1 ∨ x = n ∨ x = n + 1 ∨ x = n + 5) := by
    intro x; simp only [A, Finset.mem_union, Finset.mem_insert, Finset.mem_singleton, Finset.mem_Icc]; omega
  have mB : ∀ x, x ∈ B n ↔ (x = 0 ∨ (3 ≤ x ∧ x ≤ n - 4) ∨ x = n - 2 ∨ x = n - 1 ∨ x = n ∨ x = n + 4 ∨ x = n + 5) := by
    intro x; simp only [B, Finset.mem_union, Finset.mem_insert, Finset.mem_singleton, Finset.mem_Icc]; omega
  rintro ⟨k, h | h⟩ <;> simp only [mA, mB] at h
  · have a := h 0; have b := h (n + 5); have c := h k; have d := h (k + n + 5); have e := h (k + 1); omega
  · have a := h 0; have b := h (n + 5); have c := h k; have d := h (k - n - 5); have e := h 3; omega

end UnJumeau
#print axioms UnJumeau.un_seul_jumeau
#print axioms UnJumeau.B_jumeau
#print axioms UnJumeau.B_different
