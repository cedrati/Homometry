/-
With a bell, no twin wins at every width.
Lead author: Olivier CEDRATI. AI co-contributor: Claude (Anthropic).

* `balance`: two lists of positive numbers with the same length and the same product. If the sums
  of `f (a * t)` stay on the same side of the sums of `f (b * t)` for all `t > 0`, they are equal.
* `exp_both_signs`, `bell_both_signs`: for `exp (-(t * a))` and `exp (-(t * a) ^ 2)`, two different
  lists each win somewhere.
* `group_prod`: in any metric space, the product over all groups of `k` points depends only on the
  distances.
* `twins_exp`, `twins_bell`: the theorem for two finite sets with the same distances.
-/
import Mathlib.Analysis.SpecialFunctions.FrullaniIntegral
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Data.Finset.Powerset
import Mathlib.Topology.MetricSpace.Basic

namespace NoWinner
open Real Set Filter MeasureTheory Topology Finset

/-! ## Two lists with the same length and the same product -/

/-- If one side never loses, there is no difference at all. -/
theorem balance {n : ℕ} {a b : Fin n → ℝ} (ha : ∀ i, 0 < a i) (hb : ∀ i, 0 < b i)
    (hp : ∏ i, a i = ∏ i, b i) {f : ℝ → ℝ} {l r : ℝ} (hf : Continuous f)
    (hl : Tendsto f (𝓝[>] 0) (𝓝 l)) (hr : Tendsto f atTop (𝓝 r))
    (h : ∀ t, 0 < t → ∑ i, f (b i * t) ≤ ∑ i, f (a i * t)) :
    ∀ t, 0 < t → ∑ i, f (a i * t) = ∑ i, f (b i * t) := by
  by_contra hne
  push Not at hne
  obtain ⟨t0, ht0, hne⟩ := hne
  set D : ℝ → ℝ := fun t => ∑ i, (f (a i * t) - f (b i * t)) with hD
  have hDc : Continuous D := by fun_prop
  have hD0 : ∀ t, 0 < t → 0 ≤ D t := by
    intro t ht; simp only [hD, sum_sub_distrib]; linarith [h t ht]
  have hDt : 0 < D t0 := by
    refine lt_of_le_of_ne (hD0 t0 ht0) fun e => hne ?_
    simp only [hD, sum_sub_distrib] at e; linarith
  -- the integral of `D t / t` tends to 0
  have hlim : Tendsto (fun p : ℝ × ℝ => ∫ x in p.1..p.2, x⁻¹ * D x) ((𝓝[>] 0) ×ˢ atTop) (𝓝 0) := by
    have h1 : Tendsto (fun p : ℝ × ℝ => ∑ i, ∫ x in p.1..p.2, x⁻¹ • (f (a i * x) - f (b i * x)))
        ((𝓝[>] 0) ×ˢ atTop) (𝓝 (∑ i, log (b i / a i) • (l - r))) :=
      tendsto_finsetSum _ fun i _ => Frullani.tendsto_intervalIntegral
        (hf.locallyIntegrable.locallyIntegrableOn _) (ha i) (hb i) hl hr
    have h2 : ∑ i, log (b i / a i) • (l - r) = 0 := by
      rw [← Finset.sum_smul, ← Real.log_prod (fun i _ => (div_pos (hb i) (ha i)).ne'),
        Finset.prod_div_distrib, hp, div_self (prod_pos fun i _ => hb i).ne', Real.log_one, zero_smul]
    rw [h2] at h1
    refine h1.congr' ?_
    filter_upwards [prod_mem_prod self_mem_nhdsWithin (Ioi_mem_atTop (0:ℝ))] with p hp'
    have p1 : 0 < p.1 := hp'.1
    have p2 : 0 < p.2 := hp'.2
    rw [← intervalIntegral.integral_finsetSum]
    · refine intervalIntegral.integral_congr fun x _ => ?_
      simp only [hD, mul_sum, smul_eq_mul]
    · intro i _
      have c1 : ContinuousOn (fun x : ℝ => x⁻¹) (uIcc p.1 p.2) :=
        continuousOn_inv₀.mono fun x hx => ((lt_min p1 p2).trans_le hx.1).ne'
      have c2 : Continuous fun x : ℝ => f (a i * x) - f (b i * x) := by fun_prop
      exact (c1.smul c2.continuousOn).intervalIntegrable
  -- but it is at least the integral over a small interval around `t0`
  set u := t0 / 2 with hu
  set v := t0 * 2 with hv
  have hu0 : 0 < u := by positivity
  have huv : u < v := by rw [hu, hv]; linarith
  have cont : ∀ p q : ℝ, 0 < p → 0 < q → ContinuousOn (fun x => x⁻¹ * D x) (uIcc p q) := by
    intro p q h1 h2
    refine ContinuousOn.mul (continuousOn_inv₀.mono fun x hx => ?_) hDc.continuousOn
    exact ((lt_min h1 h2).trans_le hx.1).ne'
  have hc : 0 < ∫ x in u..v, x⁻¹ * D x := by
    refine intervalIntegral.integral_pos huv ?_ ?_ ⟨t0, ?_, ?_⟩
    · have := cont u v hu0 (hu0.trans huv); rwa [uIcc_of_le huv.le] at this
    · intro x hx
      have : 0 < x := hu0.trans hx.1
      exact mul_nonneg (inv_pos.mpr this).le (hD0 x this)
    · constructor <;> [rw [hu]; rw [hv]] <;> linarith
    · exact mul_pos (inv_pos.mpr ht0) hDt
  have hev : ∀ᶠ p : ℝ × ℝ in (𝓝[>] 0) ×ˢ atTop,
      (∫ x in u..v, x⁻¹ * D x) ≤ ∫ x in p.1..p.2, x⁻¹ * D x := by
    have s1 : Ioo 0 u ∈ 𝓝[>] (0:ℝ) := Ioo_mem_nhdsGT hu0
    filter_upwards [prod_mem_prod s1 (Ioi_mem_atTop v)] with p hp'
    have p1 : 0 < p.1 := hp'.1.1
    have p2 : p.1 < u := hp'.1.2
    have p3 : v < p.2 := hp'.2
    refine intervalIntegral.integral_mono_interval p2.le huv.le p3.le ?_ ?_
    · refine (ae_restrict_iff' measurableSet_Ioc).mpr (Eventually.of_forall fun x hx => ?_)
      have : 0 < x := p1.trans hx.1
      exact mul_nonneg (inv_pos.mpr this).le (hD0 x this)
    · exact (cont _ _ p1 (by linarith)).intervalIntegrable
  exact absurd (ge_of_tendsto hlim hev) (not_le.mpr hc)

/-! ## Exponentials and bells -/

/-- Two multisets with the same sums of `exp (-(t * a))` for all `t > 0` are equal. -/
lemma eq_of_exp {A B : Multiset ℝ} (hc : A.card = B.card)
    (h : ∀ t, 0 < t → (A.map fun a => exp (-(a * t))).sum = (B.map fun a => exp (-(a * t))).sum) :
    A = B := by
  classical
  -- the characters `k ↦ exp (-a) ^ k` are linearly independent
  let χ : ℝ → (Multiplicative ℕ →* ℝ) := fun a => powersHom ℝ (exp (-a))
  have hχ : Function.Injective χ := by
    intro x y hxy
    have := DFunLike.congr_fun hxy (Multiplicative.ofAdd 1)
    simp only [χ, powersHom_apply, toAdd_ofAdd, pow_one] at this
    linarith [exp_injective this]
  have li := (linearIndependent_monoidHom (Multiplicative ℕ) ℝ).comp χ hχ
  rw [linearIndependent_iff'] at li
  have count_sum : ∀ (C : Multiset ℝ) (s : Finset ℝ), C.toFinset ⊆ s → ∀ g : ℝ → ℝ,
      (C.map g).sum = ∑ x ∈ s, (C.count x : ℝ) * g x := by
    intro C s hs g
    rw [Finset.sum_multiset_map_count]
    simp only [nsmul_eq_mul]
    refine sum_subset hs fun x _ hx => ?_
    rw [Multiset.count_eq_zero.mpr (fun hh => hx (Multiset.mem_toFinset.mpr hh))]; simp
  set s := A.toFinset ∪ B.toFinset
  have key := li s (fun x => (A.count x : ℝ) - B.count x) (by
    funext k
    have e : ∀ x : ℝ, χ x k = exp (-(x * (k.toAdd : ℝ))) := by
      intro x
      simp only [χ, powersHom_apply, ← Real.exp_natCast_mul]
      congr 1; ring
    simp only [Finset.sum_apply, Pi.smul_apply, Function.comp, smul_eq_mul, Pi.zero_apply, e,
      sub_mul, sum_sub_distrib]
    rw [← count_sum A s subset_union_left (fun x => exp (-(x * (k.toAdd : ℝ)))),
      ← count_sum B s subset_union_right (fun x => exp (-(x * (k.toAdd : ℝ)))), sub_eq_zero]
    rcases Nat.eq_zero_or_pos k.toAdd with h0 | h0
    · simp [h0, hc]
    · exact h _ (by exact_mod_cast h0))
  ext x
  by_cases hx : x ∈ s
  · have := key x hx
    exact_mod_cast sub_eq_zero.mp this
  · rw [Finset.mem_union, not_or, Multiset.mem_toFinset, Multiset.mem_toFinset] at hx
    rw [Multiset.count_eq_zero.mpr hx.1, Multiset.count_eq_zero.mpr hx.2]

lemma exists_fin (A : Multiset ℝ) {n : ℕ} (hn : A.card = n) :
    ∃ a : Fin n → ℝ, ∀ {β : Type} (g : ℝ → β), A.map g = Finset.univ.val.map fun i => g (a i) := by
  subst hn
  refine ⟨fun i => A.toList.get (i.cast (by simp)), fun g => ?_⟩
  conv_lhs => rw [← A.coe_toList]
  have : (Finset.univ.val.map fun i : Fin A.card => A.toList.get (i.cast (by simp)))
      = (A.toList : Multiset ℝ) := by
    rw [Fin.univ_val_map]
    congr 1
    refine List.ext_get (by simp) fun k h1 h2 => by simp
  rw [← this, Multiset.map_map]; rfl

/-- The general form, for multisets: one side strictly wins somewhere. -/
lemma wins {A B : Multiset ℝ} (hA : ∀ x ∈ A, 0 < x) (hB : ∀ x ∈ B, 0 < x) (hc : A.card = B.card)
    (hp : A.prod = B.prod) {f : ℝ → ℝ} {l r : ℝ} (hf : Continuous f)
    (hl : Tendsto f (𝓝[>] 0) (𝓝 l)) (hr : Tendsto f atTop (𝓝 r))
    (hne : ∃ t, 0 < t ∧ (A.map fun a => f (a * t)).sum ≠ (B.map fun a => f (a * t)).sum) :
    ∃ t, 0 < t ∧ (A.map fun a => f (a * t)).sum < (B.map fun a => f (a * t)).sum := by
  by_contra hh
  push Not at hh
  obtain ⟨a, ha⟩ := exists_fin A rfl
  obtain ⟨b, hb⟩ := exists_fin B hc.symm
  have ma : ∀ i, a i ∈ A := fun i => by
    rw [← Multiset.map_id A, ha id]; exact Multiset.mem_map_of_mem _ (Finset.mem_univ i)
  have mb : ∀ i, b i ∈ B := fun i => by
    rw [← Multiset.map_id B, hb id]; exact Multiset.mem_map_of_mem _ (Finset.mem_univ i)
  have pp : ∏ i, a i = ∏ i, b i := by
    have e1 := ha id
    have e2 := hb id
    rw [Multiset.map_id] at e1 e2
    rw [e1, e2] at hp; exact hp
  obtain ⟨t, ht, hne⟩ := hne
  refine hne ?_
  have := balance (fun i => hA _ (ma i)) (fun i => hB _ (mb i)) pp hf hl hr
    (fun t ht => by have := hh t ht; rw [ha, hb] at this; exact this) t ht
  rw [ha, hb]; exact this

lemma tendsto_exp_neg : Tendsto (fun x : ℝ => exp (-x)) atTop (𝓝 0) :=
  tendsto_exp_atBot.comp tendsto_neg_atTop_atBot

/-- **Two different lists of positive numbers with the same length and the same product:** each of
them wins somewhere, for the function `exp (-(a * t))`. -/
theorem exp_both_signs {A B : Multiset ℝ} (hA : ∀ x ∈ A, 0 < x) (hB : ∀ x ∈ B, 0 < x)
    (hc : A.card = B.card) (hp : A.prod = B.prod) (hne : A ≠ B) :
    (∃ t, 0 < t ∧ (A.map fun a => exp (-(a * t))).sum < (B.map fun a => exp (-(a * t))).sum) ∧
    (∃ t, 0 < t ∧ (B.map fun a => exp (-(a * t))).sum < (A.map fun a => exp (-(a * t))).sum) := by
  have hc0 : Continuous fun x : ℝ => exp (-x) := by fun_prop
  have hl : Tendsto (fun x : ℝ => exp (-x)) (𝓝[>] 0) (𝓝 (exp (-0))) :=
    (hc0.tendsto 0).mono_left nhdsWithin_le_nhds
  have hx : ∃ t, 0 < t ∧ (A.map fun a => exp (-(a * t))).sum ≠ (B.map fun a => exp (-(a * t))).sum := by
    by_contra hh
    push Not at hh
    exact hne (eq_of_exp hc hh)
  refine ⟨wins hA hB hc hp hc0 hl tendsto_exp_neg hx, wins hB hA hc.symm hp.symm hc0 hl
    tendsto_exp_neg ?_⟩
  obtain ⟨t, ht, h⟩ := hx
  exact ⟨t, ht, h.symm⟩

/-- The same for the bell `exp (-(a * t) ^ 2)`. -/
theorem bell_both_signs {A B : Multiset ℝ} (hA : ∀ x ∈ A, 0 < x) (hB : ∀ x ∈ B, 0 < x)
    (hc : A.card = B.card) (hp : A.prod = B.prod) (hne : A ≠ B) :
    (∃ t, 0 < t ∧ (A.map fun a => exp (-(a * t) ^ 2)).sum < (B.map fun a => exp (-(a * t) ^ 2)).sum) ∧
    (∃ t, 0 < t ∧ (B.map fun a => exp (-(a * t) ^ 2)).sum < (A.map fun a => exp (-(a * t) ^ 2)).sum) := by
  -- apply the previous theorem to the squares
  have pos : ∀ {C : Multiset ℝ}, (∀ x ∈ C, 0 < x) → ∀ x ∈ C.map (· ^ 2), 0 < x := by
    intro C hC x hx
    obtain ⟨y, hy, rfl⟩ := Multiset.mem_map.mp hx
    exact pow_pos (hC y hy) 2
  have back : ∀ {C : Multiset ℝ}, (∀ x ∈ C, 0 < x) → (C.map (· ^ 2)).map Real.sqrt = C := by
    intro C hC
    rw [Multiset.map_map]
    conv_rhs => rw [← Multiset.map_id C]
    exact Multiset.map_congr rfl fun x hx => Real.sqrt_sq (hC x hx).le
  have hp' : (A.map (· ^ 2)).prod = (B.map (· ^ 2)).prod := by
    rw [Multiset.prod_map_pow, Multiset.prod_map_pow, Multiset.map_id', Multiset.map_id', hp]
  obtain ⟨⟨t, ht, h1⟩, ⟨t', ht', h2⟩⟩ := exp_both_signs (pos hA) (pos hB) (by simp [hc]) hp'
    (fun e => hne (by rw [← back hA, ← back hB, e]))
  have conv : ∀ (C : Multiset ℝ) (t : ℝ), 0 < t →
      ((C.map (· ^ 2)).map fun a => exp (-(a * t))).sum
        = (C.map fun a => exp (-(a * Real.sqrt t) ^ 2)).sum := by
    intro C t ht
    rw [Multiset.map_map]
    congr 1
    refine Multiset.map_congr rfl fun x _ => ?_
    simp only [Function.comp, mul_pow, Real.sq_sqrt ht.le]
  rw [conv _ _ ht, conv _ _ ht] at h1
  rw [conv _ _ ht', conv _ _ ht'] at h2
  exact ⟨⟨_, Real.sqrt_pos.mpr ht, h1⟩, ⟨_, Real.sqrt_pos.mpr ht', h2⟩⟩

/-! ## Groups of points -/

section groups
variable {X : Type*} [MetricSpace X] [DecidableEq X]

/-- Product of the distances inside a group of points. Each pair appears twice in `offDiag`, hence
the square root. -/
noncomputable def gprod (T : Finset X) : ℝ := Real.sqrt (∏ e ∈ T.offDiag, dist e.1 e.2)

/-- The distances of a finite set, each pair counted twice. -/
noncomputable def dists (S : Finset X) : Multiset ℝ := S.offDiag.val.map fun e => dist e.1 e.2

/-- The numbers `gprod` for all groups of `k` points. -/
noncomputable def groups (k : ℕ) (S : Finset X) : Multiset ℝ := (S.powersetCard k).val.map gprod

omit [DecidableEq X] in
lemma offDiag_pos (T : Finset X) : 0 < ∏ e ∈ T.offDiag, dist e.1 e.2 :=
  prod_pos fun _ he => dist_pos.mpr (Finset.mem_offDiag.mp he).2.2

omit [DecidableEq X] in
lemma gprod_pos (T : Finset X) : 0 < gprod T := Real.sqrt_pos.mpr (offDiag_pos T)

omit [DecidableEq X] in
lemma groups_pos (k : ℕ) (S : Finset X) : ∀ x ∈ groups k S, 0 < x := by
  intro x hx
  obtain ⟨T, -, rfl⟩ := Multiset.mem_map.mp hx
  exact gprod_pos T

/-- Each pair lies in the same number of groups. -/
theorem group_prod {k : ℕ} (hk : 2 ≤ k) (S : Finset X) :
    (groups k S).prod = Real.sqrt ((dists S).prod ^ (S.card - 2).choose (k - 2)) := by
  have h1 : ∏ T ∈ S.powersetCard k, ∏ e ∈ T.offDiag, dist e.1 e.2
      = ∏ e ∈ S.offDiag, dist e.1 e.2 ^ (S.card - 2).choose (k - 2) := by
    rw [prod_comm' (t' := S.offDiag)
      (s' := fun e => (S.powersetCard k).filter (({e.1, e.2} : Finset X) ⊆ ·))]
    · refine prod_congr rfl fun e he => ?_
      obtain ⟨m1, m2, m3⟩ := Finset.mem_offDiag.mp he
      rw [prod_const, card_filter_powersetCard_subset _ _ _ (by
        intro x hx; simp only [Finset.mem_insert, Finset.mem_singleton] at hx
        rcases hx with rfl | rfl <;> assumption) (by rw [card_pair m3]; exact hk), card_pair m3]
    · intro T e
      simp only [Finset.mem_offDiag, mem_filter, mem_powersetCard, Finset.insert_subset_iff,
        Finset.singleton_subset_iff]
      constructor
      · rintro ⟨⟨h1, h2⟩, h3, h4, h5⟩
        exact ⟨⟨⟨h1, h2⟩, h3, h4⟩, h1 h3, h1 h4, h5⟩
      · rintro ⟨⟨h1, h3, h4⟩, -, -, h5⟩
        exact ⟨h1, h3, h4, h5⟩
  have h2 : (groups k S).prod = ∏ T ∈ S.powersetCard k, gprod T := rfl
  have h3 : (dists S).prod = ∏ e ∈ S.offDiag, dist e.1 e.2 := rfl
  rw [h2, h3, ← Finset.prod_pow, ← h1]
  unfold gprod
  rw [Real.sqrt_eq_rpow, ← Real.finsetProd_rpow _ _ fun T _ => (offDiag_pos T).le]
  exact prod_congr rfl fun T _ => Real.sqrt_eq_rpow _

variable {Y : Type*} [MetricSpace Y] [DecidableEq Y]

/-- **Theorem.** Two finite sets with the same size and the same distances, in any two metric
spaces, and groups of `k ≥ 2` points. If the lists of products differ, each set wins somewhere for
`exp (-(p * t))`. -/
theorem twins_exp {k : ℕ} (hk : 2 ≤ k) {S : Finset X} {S' : Finset Y} (hn : S.card = S'.card)
    (hd : dists S = dists S') (hne : groups k S ≠ groups k S') :
    (∃ t, 0 < t ∧ ((groups k S).map fun p => exp (-(p * t))).sum
        < ((groups k S').map fun p => exp (-(p * t))).sum) ∧
    (∃ t, 0 < t ∧ ((groups k S').map fun p => exp (-(p * t))).sum
        < ((groups k S).map fun p => exp (-(p * t))).sum) :=
  exp_both_signs (groups_pos k S) (groups_pos k S') (by simp [groups, hn])
    (by rw [group_prod hk, group_prod hk, hd, hn]) hne

/-- **Theorem**, for the bell `exp (-(p * t) ^ 2)`. -/
theorem twins_bell {k : ℕ} (hk : 2 ≤ k) {S : Finset X} {S' : Finset Y} (hn : S.card = S'.card)
    (hd : dists S = dists S') (hne : groups k S ≠ groups k S') :
    (∃ t, 0 < t ∧ ((groups k S).map fun p => exp (-(p * t) ^ 2)).sum
        < ((groups k S').map fun p => exp (-(p * t) ^ 2)).sum) ∧
    (∃ t, 0 < t ∧ ((groups k S').map fun p => exp (-(p * t) ^ 2)).sum
        < ((groups k S).map fun p => exp (-(p * t) ^ 2)).sum) :=
  bell_both_signs (groups_pos k S) (groups_pos k S') (by simp [groups, hn])
    (by rw [group_prod hk, group_prod hk, hd, hn]) hne

end groups
end NoWinner

#print axioms NoWinner.balance
#print axioms NoWinner.exp_both_signs
#print axioms NoWinner.bell_both_signs
#print axioms NoWinner.group_prod
#print axioms NoWinner.twins_exp
#print axioms NoWinner.twins_bell
