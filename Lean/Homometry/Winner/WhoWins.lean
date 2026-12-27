/-
Which of two twins has the larger sum? A rule for the twins `P + Q` and `P - Q`.
Lead author: Olivier CEDRATI. AI co-contributor: Claude (Anthropic).

`V x y z = (x - y) * (y - z) * (z - x)`: up to sign, the product of the three distances.
* `key`: two groups of three values of `V` have the same sum and the same product.
* `three`: an inequality for two triples of numbers with the same sum and the same product.
* `who_wins`: the theorem for two finite sets of real numbers that lean to the same side.
* `who_wins_pow`: the case of `|V| ^ s`, for every real `s ≥ 1`.
-/
import Homometry.SevenTriples.ThreeBody
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.Analysis.Convex.Jensen

namespace WhoWins
open ThreeBody

/-- What we ask from a function: even, convex, and `x * f' x` convex for `x > 0`. -/
structure Good (f g : ℝ → ℝ) : Prop where
  even : ∀ x, f (-x) = f x
  conv : ConvexOn ℝ Set.univ f
  deriv : ∀ x, 0 < x → HasDerivAt f (g x) x
  conv' : ConvexOn ℝ (Set.Ioi 0) (fun x => x * g x)

variable {f g : ℝ → ℝ}

/-! ## Three numbers -/

lemma slope_nonneg (h : Good f g) {x : ℝ} (hx : 0 ≤ x) : 0 ≤ leftSlope f x ∨ x = 0 := by
  rcases hx.eq_or_lt with h0 | h0
  · exact Or.inr h0.symm
  · left
    have := tangent h.conv x (-x)
    rw [h.even] at this
    by_contra hh
    push Not at hh
    nlinarith

lemma mono (h : Good f g) {x y : ℝ} (hx : 0 ≤ x) (hxy : x ≤ y) : f x ≤ f y := by
  rcases slope_nonneg h hx with h1 | h1
  · have := tangent h.conv x y
    nlinarith [mul_nonneg h1 (sub_nonneg.mpr hxy)]
  · subst h1
    have h2 := tangent h.conv 0 y
    have h3 := tangent h.conv 0 (-y)
    rw [h.even] at h3
    linarith

/-- Weak majorization, for three numbers. -/
lemma weak (h : Good f g) {a b c a' b' c' : ℝ} (hc : 0 ≤ c) (hcb : c ≤ b) (hba : b ≤ a)
    (hc' : 0 ≤ c') (h1 : a ≤ a') (h2 : a + b ≤ a' + b') (h3 : a + b + c ≤ a' + b' + c') :
    f a + f b + f c ≤ f a' + f b' + f c' := by
  have m1 := leftSlope_mono h.conv hba
  have m2 := leftSlope_mono h.conv hcb
  have ta := tangent h.conv a a'
  have tb := tangent h.conv b b'
  rcases slope_nonneg h hc with h0 | h0
  · have tc := tangent h.conv c c'
    nlinarith [mul_nonneg (sub_nonneg.mpr m1) (sub_nonneg.mpr h1),
      mul_nonneg (sub_nonneg.mpr m2) (sub_nonneg.mpr h2), mul_nonneg h0 (sub_nonneg.mpr h3)]
  · subst h0
    have tc : f 0 ≤ f c' := mono h le_rfl hc'
    rcases slope_nonneg h hcb with h0 | h0
    · nlinarith [mul_nonneg (sub_nonneg.mpr m1) (sub_nonneg.mpr h1),
        mul_nonneg h0 (sub_nonneg.mpr h2)]
    · subst h0
      have := mono h hba h1
      have tb' : f 0 ≤ f b' := by
        rcases le_total 0 b' with hb | hb
        · exact mono h le_rfl hb
        · rw [← h.even b']; exact mono h le_rfl (by linarith)
      linarith

/-- If `x * H' x` is convex and `H` vanishes at `r1 < r2 < r3`, the signs in between are known. -/
lemma signs {H H' : ℝ → ℝ} (hd : ∀ x, 0 < x → HasDerivAt H (H' x) x)
    (hc : ConvexOn ℝ (Set.Ioi 0) (fun x => x * H' x)) {r1 r2 r3 : ℝ} (h0 : 0 < r1) (h12 : r1 < r2)
    (h23 : r2 < r3) (e1 : H r1 = 0) (e2 : H r2 = 0) (e3 : H r3 = 0) :
    (∀ m, r1 ≤ m → m ≤ r2 → 0 ≤ H m) ∧ (∀ m, r2 ≤ m → m ≤ r3 → H m ≤ 0) := by
  have mvt : ∀ a b, 0 < a → a < b → ∃ c, a < c ∧ c < b ∧ H' c * (b - a) = H b - H a := by
    intro a b ha hab
    obtain ⟨c, hc, he⟩ := exists_hasDerivAt_eq_slope H H' hab
      (fun x hx => (hd x (ha.trans_le hx.1)).continuousAt.continuousWithinAt)
      (fun x hx => hd x (ha.trans hx.1))
    exact ⟨c, hc.1, hc.2, by rw [he]; field_simp [(sub_pos.mpr hab).ne']⟩
  -- a convex function cannot be positive between two points where it is `≤ 0`
  have cvx : ∀ a b c, 0 < a → a < b → b < c → H' a ≤ 0 → H' c ≤ 0 → H' b ≤ 0 := by
    intro a b c ha hab hbc h1 h2
    have := hc.le_max_of_mem_Icc (x := a) (y := c) (z := b) ha (ha.trans (hab.trans hbc))
      ⟨hab.le, hbc.le⟩
    have hb : 0 < b := ha.trans hab
    have h3 : a * H' a ≤ 0 := mul_nonpos_of_nonneg_of_nonpos ha.le h1
    have h4 : c * H' c ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (hb.trans hbc).le h2
    have h5 : b * H' b ≤ 0 := this.trans (max_le h3 h4)
    by_contra hh
    push Not at hh
    linarith [mul_pos hb hh]
  constructor
  · intro m h1 h2
    by_contra hm
    push Not at hm
    have l1 : r1 < m := lt_of_le_of_ne h1 (by rintro rfl; linarith)
    have l2 : m < r2 := lt_of_le_of_ne h2 (by rintro rfl; linarith)
    obtain ⟨c1, a1, b1, s1⟩ := mvt r1 m h0 l1
    obtain ⟨c2, a2, b2, s2⟩ := mvt m r2 (h0.trans l1) l2
    obtain ⟨c3, a3, b3, s3⟩ := mvt r2 r3 (h0.trans h12) h23
    have q1 : H' c1 ≤ 0 := by
      by_contra hh; push Not at hh
      linarith [mul_pos hh (sub_pos.mpr l1)]
    have q3 : H' c3 ≤ 0 := by
      by_contra hh; push Not at hh
      linarith [mul_pos hh (sub_pos.mpr h23)]
    have q2 := cvx c1 c2 c3 (by linarith) (by linarith) (by linarith) q1 q3
    linarith [mul_nonneg (neg_nonneg.mpr q2) (sub_pos.mpr l2).le]
  · intro m h1 h2
    by_contra hm
    push Not at hm
    have l1 : r2 < m := lt_of_le_of_ne h1 (by rintro rfl; linarith)
    have l2 : m < r3 := lt_of_le_of_ne h2 (by rintro rfl; linarith)
    obtain ⟨c1, a1, b1, s1⟩ := mvt r1 r2 h0 h12
    obtain ⟨c2, a2, b2, s2⟩ := mvt r2 m (h0.trans h12) l1
    obtain ⟨c3, a3, b3, s3⟩ := mvt m r3 (by linarith) l2
    have q1 : H' c1 ≤ 0 := by
      by_contra hh; push Not at hh
      linarith [mul_pos hh (sub_pos.mpr h12)]
    have q3 : H' c3 ≤ 0 := by
      by_contra hh; push Not at hh
      linarith [mul_pos hh (sub_pos.mpr l2)]
    have q2 := cvx c1 c2 c3 (by linarith) (by linarith) (by linarith) q1 q3
    linarith [mul_nonneg (neg_nonneg.mpr q2) (sub_pos.mpr l1).le]

open Real in
/-- Two sorted triples of positive numbers, with the same sum and the same product. -/
lemma positive (h : Good f g) {x1 x2 x3 y1 y2 y3 : ℝ} (hx3 : 0 < x3) (o1 : x3 ≤ y3) (o2 : y3 ≤ y2)
    (o3 : y2 ≤ x2) (o4 : x2 ≤ x1) (o5 : x1 ≤ y1) (hs : x1 + x2 + x3 = y1 + y2 + y3)
    (hp : x1 * x2 * x3 = y1 * y2 * y3) : f x1 + f x2 + f x3 ≤ f y1 + f y2 + f y3 := by
  rcases (o1.trans (o2.trans o3)).eq_or_lt with e | h32
  · have a1 : y3 = x3 := by linarith
    have a2 : y2 = x2 := by linarith
    have a3 : y1 = x1 := by linarith
    rw [a1, a2, a3]
  rcases (o4.trans o5).eq_or_lt with e | h21
  · have a1 : x1 = x2 := by linarith
    have a3 : y1 = x1 := by linarith
    have a2 : y2 = x2 := by
      have hq : y3 * y2 = x3 * x2 := by
        have : x1 * (y3 * y2) = x1 * (x3 * x2) := by rw [a3] at hp; linarith
        exact mul_left_cancel₀ (by linarith : x1 ≠ 0) this
      nlinarith
    have a4 : y3 = x3 := by linarith
    rw [a4, a2, a3]
  have p2 : 0 < x2 := hx3.trans h32
  have p1 : 0 < y1 := p2.trans h21
  -- slopes of the logarithm
  have sl : (log y1 - log x2) / (y1 - x2) < (log x2 - log x3) / (x2 - x3) :=
    strictConcaveOn_log_Ioi.slope_anti_adjacent hx3 p1 h32 h21
  set u := (log x2 - log x3) / (x2 - x3) with hu
  set v := (log y1 - log x2) / (y1 - x2) with hv
  set a := (f x2 - f x3) / (x2 - x3) with ha
  set b := (f y1 - f x2) / (y1 - x2) with hb
  set γ := (a - b) / (u - v) with hγ
  set β := a - γ * u with hβ
  have huv : u - v ≠ 0 := (sub_pos.mpr sl).ne'
  have hd1 : x2 - x3 ≠ 0 := (sub_pos.mpr h32).ne'
  have hd2 : y1 - x2 ≠ 0 := (sub_pos.mpr h21).ne'
  have ea : f x2 - f x3 = a * (x2 - x3) := by rw [ha]; field_simp
  have eb : f y1 - f x2 = b * (y1 - x2) := by rw [hb]; field_simp
  have eu : log x2 - log x3 = u * (x2 - x3) := by rw [hu]; field_simp
  have ev : log y1 - log x2 = v * (y1 - x2) := by rw [hv]; field_simp
  have eγ : γ * (u - v) = a - b := by rw [hγ]; field_simp
  clear_value β γ a b u v
  let H : ℝ → ℝ := fun x => f x - f x2 - β * (x - x2) - γ * (log x - log x2)
  let H' : ℝ → ℝ := fun x => g x - β - γ * x⁻¹
  have hH : ∀ x, 0 < x → HasDerivAt H (H' x) x := by
    intro x hx
    have h1 := ((h.deriv x hx).sub_const (f x2)).sub (((hasDerivAt_id x).sub_const x2).const_mul β)
    have h2 := h1.sub (((hasDerivAt_log hx.ne').sub_const (log x2)).const_mul γ)
    exact h2.congr_deriv (by simp [H'])
  have hC : ConvexOn ℝ (Set.Ioi 0) (fun x => x * H' x) := by
    refine ⟨convex_Ioi 0, fun x hx y hy s t hs ht hst => ?_⟩
    have := h.conv'.2 hx hy hs ht hst
    simp only [smul_eq_mul] at this ⊢
    have hx' : (0:ℝ) < x := hx
    have hy' : (0:ℝ) < y := hy
    have hz : 0 < s * x + t * y := by
      rcases hs.eq_or_lt with h0 | h0
      · have : t = 1 := by linarith
        rw [← h0, this]; linarith
      · nlinarith [mul_pos h0 hx', mul_nonneg ht hy'.le]
    have r : ∀ w : ℝ, 0 < w → w * H' w = w * g w - β * w - γ := by
      intro w hw; simp only [H']; field_simp
    rw [r _ hz, r _ hx', r _ hy']
    have : t = 1 - s := by linarith
    subst this
    linarith
  have z3 : H x3 = 0 := by
    simp only [H]; rw [hβ]
    linear_combination -ea + γ * eu
  have z2 : H x2 = 0 := by simp [H]
  have z1 : H y1 = 0 := by
    simp only [H]; rw [hβ]
    linear_combination eb - γ * ev + (y1 - x2) * eγ
  obtain ⟨S1, S2⟩ := signs hH hC hx3 h32 h21 z3 z2 z1
  have k3 := S1 y3 o1 (o2.trans o3)
  have k2 := S1 y2 (o1.trans o2) o3
  have k1 := S2 x1 o4 o5
  have q3 : 0 < y3 := hx3.trans_le o1
  have q2 : 0 < y2 := q3.trans_le o2
  have hl : log x1 + log x2 + log x3 = log y1 + log y2 + log y3 := by
    have := congrArg log hp
    rwa [log_mul (by have := p2.trans_le o4; positivity) hx3.ne', log_mul (p2.trans_le o4).ne' p2.ne',
      log_mul (by positivity) q3.ne', log_mul p1.ne' q2.ne'] at this
  have g1 : γ * (log x1 + log x2 + log x3) = γ * (log y1 + log y2 + log y3) := by rw [hl]
  have g2 : β * (x1 + x2 + x3) = β * (y1 + y2 + y3) := by rw [hs]
  simp only [H] at k1 k2 k3 z1 z3
  linarith

lemma sort3 (f : ℝ → ℝ) (x y z : ℝ) : ∃ a b c, b ≤ a ∧ c ≤ b ∧ a + b + c = x + y + z ∧
    a * b + b * c + c * a = x * y + y * z + z * x ∧ a * b * c = x * y * z ∧
    f a + f b + f c = f x + f y + f z := by
  rcases le_total x y with h1 | h1 <;> rcases le_total y z with h2 | h2 <;>
    rcases le_total x z with h3 | h3
  · exact ⟨z, y, x, h2, h1, by ring, by ring, by ring, by ring⟩
  · exact ⟨z, y, x, h2, h1, by ring, by ring, by ring, by ring⟩
  · exact ⟨y, z, x, h2, h3, by ring, by ring, by ring, by ring⟩
  · exact ⟨y, x, z, h1, h3, by ring, by ring, by ring, by ring⟩
  · exact ⟨z, x, y, h3, h1, by ring, by ring, by ring, by ring⟩
  · exact ⟨x, z, y, h3, h2, by ring, by ring, by ring, by ring⟩
  · exact ⟨x, y, z, h1, h2, by ring, by ring, by ring, by ring⟩
  · exact ⟨x, y, z, h1, h2, by ring, by ring, by ring, by ring⟩

/-- Sum `≥ 0`, product `≤ 0`: two numbers `≥ 0` and one `≤ 0`. -/
lemma form1 (h : Good f g) {x y z : ℝ} (hs : 0 ≤ x + y + z) (hp : x * y * z ≤ 0) :
    ∃ a b c, 0 ≤ b ∧ b ≤ a ∧ 0 ≤ c ∧ a + b - c = x + y + z ∧
      a * b - c * (a + b) = x * y + y * z + z * x ∧ a * b * c = -(x * y * z) ∧
      f a + f b + f c = f x + f y + f z := by
  obtain ⟨a, b, c, o1, o2, e1, e2, e3, e4⟩ := sort3 f x y z
  rcases le_or_gt c 0 with hc | hc
  · rcases le_or_gt 0 b with hb | hb
    · exact ⟨a, b, -c, hb, o1, by linarith, by linarith, by linarith, by linarith,
        by rw [h.even]; exact e4⟩
    · have ha : 0 < a := by linarith
      have : 0 < a * b * c := by
        rw [mul_assoc]; exact mul_pos ha (mul_pos_of_neg_of_neg hb (by linarith))
      linarith
  · have hb : 0 < b := by linarith
    have ha : 0 < a := by linarith
    have : 0 < a * b * c := by positivity
    linarith

/-- Sum `≥ 0`, product `> 0`: three positive numbers, or one positive and two negative. -/
lemma form2 (h : Good f g) {x y z : ℝ} (hs : 0 ≤ x + y + z) (hp : 0 < x * y * z) :
    (∃ a b c, 0 < c ∧ c ≤ b ∧ b ≤ a ∧ a + b + c = x + y + z ∧
      a * b + b * c + c * a = x * y + y * z + z * x ∧ a * b * c = x * y * z ∧
      f a + f b + f c = f x + f y + f z) ∨
    (∃ p b c, 0 < c ∧ c ≤ b ∧ p - b - c = x + y + z ∧
      b * c - p * (b + c) = x * y + y * z + z * x ∧ p * b * c = x * y * z ∧
      f p + f b + f c = f x + f y + f z) := by
  obtain ⟨a, b, c, o1, o2, e1, e2, e3, e4⟩ := sort3 f x y z
  rcases lt_trichotomy c 0 with hc | hc | hc
  · right
    have hb : b < 0 := by
      by_contra hb
      push Not at hb
      have : 0 ≤ a * b := mul_nonneg (by linarith) hb
      nlinarith [mul_nonneg this (neg_pos.mpr hc).le]
    exact ⟨a, -c, -b, by linarith, by linarith, by linarith, by linarith, by linarith,
      by rw [h.even, h.even]; linarith⟩
  · rw [hc, mul_zero] at e3; linarith
  · exact Or.inl ⟨a, b, c, hc, o2, o1, e1, e2, e3, e4⟩

lemma case1 (h : Good f g) {a b c a' b' c' : ℝ} (hb : 0 ≤ b) (hba : b ≤ a) (hc : 0 ≤ c)
    (hb' : 0 ≤ b') (hba' : b' ≤ a') (hc' : 0 ≤ c') (hS : 0 ≤ a + b - c)
    (hs : a + b - c = a' + b' - c') (hp : a * b * c = a' * b' * c')
    (hK : a' * b' - c' * (a' + b') ≤ a * b - c * (a + b)) :
    f a + f b + f c ≤ f a' + f b' + f c' := by
  have ha : 0 ≤ a := hb.trans hba
  have ha' : 0 ≤ a' := hb'.trans hba'
  set K := (a * b - c * (a + b)) - (a' * b' - c' * (a' + b')) with hKd
  have K0 : 0 ≤ K := by rw [hKd]; linarith
  have h1 : c ≤ c' := by
    by_contra hh
    push Not at hh
    have e : (c' + a) * (c' + b) * (c - c') = -(K * c') := by
      have : a' = a + b - c - b' + c' := by linarith
      rw [hKd]; subst this; linear_combination hp
    have p1 : 0 < c := by linarith
    have p2 : 0 < a := by nlinarith
    have q1 : 0 < c' + a := by linarith
    have q2 : 0 ≤ c' + b := by linarith
    have q3 : 0 ≤ (c' + a) * (c' + b) * (c - c') :=
      mul_nonneg (mul_nonneg q1.le q2) (sub_pos.mpr hh).le
    have q4 : 0 ≤ K * c' := mul_nonneg K0 hc'
    have q5 : (c' + a) * (c' + b) * (c - c') = 0 := by linarith
    have q6 : c' + b = 0 := by
      rcases mul_eq_zero.mp q5 with h' | h'
      · rcases mul_eq_zero.mp h' with h'' | h''
        · linarith
        · exact h''
      · linarith
    have z1 : c' = 0 := by linarith
    have z2 : b = 0 := by linarith
    rw [z1, z2] at hK
    nlinarith [mul_nonneg ha' hb', mul_pos p1 p2]
  have h2 : a ≤ a' := by
    by_contra hh
    push Not at hh
    have e : (a - a') * (a - b') * (a + c') = -(K * a) := by
      have : c' = a' + b' - (a + b - c) := by linarith
      rw [hKd]; subst this; linear_combination -hp
    have p : 0 < (a - a') * (a - b') * (a + c') := by
      have : 0 < a - b' := by linarith
      have : 0 < a - a' := by linarith
      have : 0 < a + c' := by linarith
      positivity
    linarith [mul_nonneg K0 ha]
  rcases le_total c b with o | o
  · exact weak h hc o hba hc' h2 (by linarith) (by linarith)
  · rcases le_total c a with o' | o'
    · have := weak h (a := a) (b := c) (c := b) (a' := a') (b' := c') (c' := b') hb o o' hb' h2
        (by linarith) (by linarith)
      linarith
    · have := weak h (a := c) (b := a) (c := b) (a' := c') (b' := a') (c' := b') hb hba o' hb' h1
        (by linarith) (by linarith)
      linarith

lemma case2 (h : Good f g) {p b c p' b' c' : ℝ} (hc : 0 < c) (hcb : c ≤ b) (hc' : 0 < c')
    (hcb' : c' ≤ b') (hS : 0 ≤ p - b - c) (hs : p - b - c = p' - b' - c')
    (hp : p * b * c = p' * b' * c') (hK : b' * c' - p' * (b' + c') ≤ b * c - p * (b + c)) :
    f p + f b + f c ≤ f p' + f b' + f c' := by
  have hb : 0 < b := by linarith
  have hb' : 0 < b' := by linarith
  have p0 : 0 < p := by linarith
  set K := (b * c - p * (b + c)) - (b' * c' - p' * (b' + c')) with hKd
  have K0 : 0 ≤ K := by rw [hKd]; linarith
  have h1 : p ≤ p' := by
    by_contra hh
    push Not at hh
    have e : (p - p') * (p + b') * (p + c') = -(K * p) := by
      have : p' = p - b - c + b' + c' := by linarith
      rw [hKd]; subst this; linear_combination hp
    have : 0 < (p - p') * (p + b') * (p + c') := by
      have : 0 < p - p' := by linarith
      positivity
    linarith [mul_nonneg K0 p0.le]
  have h2 : b' * c' ≤ b * c := by
    by_contra hh
    push Not at hh
    have : p * (b * c) < p' * (b' * c') := by
      calc p * (b * c) < p * (b' * c') := mul_lt_mul_of_pos_left hh p0
        _ ≤ p' * (b' * c') := mul_le_mul_of_nonneg_right h1 (by positivity)
    nlinarith
  have h3 : b ≤ b' := by
    by_contra hh
    push Not at hh
    have : c < c' := by linarith
    nlinarith [mul_pos (sub_pos.mpr hh) (sub_pos.mpr this),
      mul_nonneg hc.le (by linarith : 0 ≤ b' + c' - b - c),
      mul_pos (sub_pos.mpr hh) hc', mul_pos (sub_pos.mpr this) hb']
  exact weak h hc.le hcb (by linarith) hc'.le h1 (by linarith) (by linarith)

lemma case3 (h : Good f g) {x1 x2 x3 y1 y2 y3 : ℝ} (hx3 : 0 < x3) (ox : x3 ≤ x2) (ox' : x2 ≤ x1)
    (hy3 : 0 < y3) (oy : y3 ≤ y2) (oy' : y2 ≤ y1) (hs : x1 + x2 + x3 = y1 + y2 + y3)
    (hp : x1 * x2 * x3 = y1 * y2 * y3)
    (hK : y1 * y2 + y2 * y3 + y3 * y1 ≤ x1 * x2 + x2 * x3 + x3 * x1) :
    f x1 + f x2 + f x3 ≤ f y1 + f y2 + f y3 := by
  set K := (x1 * x2 + x2 * x3 + x3 * x1) - (y1 * y2 + y2 * y3 + y3 * y1) with hKd
  have K0 : 0 ≤ K := by rw [hKd]; linarith
  have px2 : 0 < x2 := by linarith
  have px1 : 0 < x1 := by linarith
  have py2 : 0 < y2 := by linarith
  have py1 : 0 < y1 := by linarith
  have h1 : x1 ≤ y1 := by
    by_contra hh
    push Not at hh
    have e : (x1 - y1) * (x1 - y2) * (x1 - y3) = -(K * x1) := by
      have : y1 = x1 + x2 + x3 - y2 - y3 := by linarith
      rw [hKd]; subst this; linear_combination hp
    have : 0 < (x1 - y1) * (x1 - y2) * (x1 - y3) := by
      have : 0 < x1 - y1 := by linarith
      have : 0 < x1 - y2 := by linarith
      have : 0 < x1 - y3 := by linarith
      positivity
    linarith [mul_nonneg K0 px1.le]
  -- for `t = y2, y3`: `x3 ≤ t ≤ x2`, or `x1 ≤ t`
  have loc : ∀ t, 0 < t → (t - x1) * (t - x2) * (t - x3) = K * t → x3 ≤ t ∧ (t ≤ x2 ∨ x1 ≤ t) := by
    intro t ht e
    have q : 0 ≤ (t - x1) * (t - x2) * (t - x3) := by rw [e]; positivity
    constructor
    · by_contra hh
      push Not at hh
      have a1 : 0 < x1 - t := by linarith
      have a2 : 0 < x2 - t := by linarith
      have a3 : 0 < x3 - t := by linarith
      have := mul_pos (mul_pos a1 a2) a3
      nlinarith
    · by_contra hh
      push Not at hh
      have a1 : 0 < x1 - t := by linarith
      have a2 : 0 < t - x2 := by linarith
      have a3 : 0 < t - x3 := by linarith
      have := mul_pos (mul_pos a1 a2) a3
      nlinarith
  have e2 : (y2 - x1) * (y2 - x2) * (y2 - x3) = K * y2 := by
    have : y1 = x1 + x2 + x3 - y2 - y3 := by linarith
    rw [hKd]; subst this; linear_combination -hp
  have e3 : (y3 - x1) * (y3 - x2) * (y3 - x3) = K * y3 := by
    have : y1 = x1 + x2 + x3 - y2 - y3 := by linarith
    rw [hKd]; subst this; linear_combination -hp
  obtain ⟨-, l2⟩ := loc y2 py2 e2
  obtain ⟨l3, -⟩ := loc y3 hy3 e3
  have h2 : y2 ≤ x2 := by
    rcases l2 with l2 | l2
    · exact l2
    · linarith
  exact positive h hx3 l3 oy h2 ox' h1 hs hp

/-- The inequality when the sum is `≥ 0`. -/
lemma three_nonneg (h : Good f g) {x1 x2 x3 y1 y2 y3 : ℝ} (hS : 0 ≤ x1 + x2 + x3)
    (hs : x1 + x2 + x3 = y1 + y2 + y3) (hp : x1 * x2 * x3 = y1 * y2 * y3)
    (hK : y1 * y2 + y2 * y3 + y3 * y1 ≤ x1 * x2 + x2 * x3 + x3 * x1) :
    f x1 + f x2 + f x3 ≤ f y1 + f y2 + f y3 := by
  rcases le_or_gt (x1 * x2 * x3) 0 with hP | hP
  · obtain ⟨a, b, c, i1, i2, i3, j1, j2, j3, j4⟩ := form1 h hS hP
    obtain ⟨a', b', c', i1', i2', i3', j1', j2', j3', j4'⟩ := form1 h (hs ▸ hS) (hp ▸ hP)
    have := case1 h i1 i2 i3 i1' i2' i3' (by linarith) (by linarith) (by linarith) (by linarith)
    linarith
  · rcases form2 h hS hP with ⟨a, b, c, i1, i2, i3, j1, j2, j3, j4⟩ | ⟨p, b, c, i1, i2, j1, j2, j3, j4⟩ <;>
    rcases form2 h (hs ▸ hS) (hp ▸ hP) with
      ⟨a', b', c', i1', i2', i3', j1', j2', j3', j4'⟩ | ⟨p', b', c', i1', i2', j1', j2', j3', j4'⟩
    · have := case3 h i1 i2 i3 i1' i2' i3' (by linarith) (by linarith) (by linarith)
      linarith
    · have := weak h (a := a) (b := b) (c := c) (a' := p') (b' := b') (c' := c') i1.le i2 i3 i1'.le
        (by linarith) (by linarith) (by linarith)
      linarith
    · have hb : 0 < b := by linarith
      have hb' : 0 < b' := by linarith
      have ha' : 0 < a' := by linarith
      have : 0 < a' * b' + b' * c' + c' * a' := by positivity
      have hp0 : b + c ≤ p := by linarith
      nlinarith [mul_pos hb i1, mul_nonneg (by linarith : 0 ≤ p - b - c) (by linarith : 0 ≤ b + c)]
    · have := case2 h (p := p) (p' := p') i1 i2 i1' i2' (by linarith) (by linarith) (by linarith) (by linarith)
      linarith

/-- **Three numbers with the same sum and the same product.** -/
theorem three (h : Good f g) {x1 x2 x3 y1 y2 y3 : ℝ}
    (hs : x1 + x2 + x3 = y1 + y2 + y3) (hp : x1 * x2 * x3 = y1 * y2 * y3)
    (hK : y1 * y2 + y2 * y3 + y3 * y1 ≤ x1 * x2 + x2 * x3 + x3 * x1) :
    f x1 + f x2 + f x3 ≤ f y1 + f y2 + f y3 := by
  rcases le_total 0 (x1 + x2 + x3) with hS | hS
  · exact three_nonneg h hS hs hp hK
  · have := three_nonneg h (x1 := -x1) (x2 := -x2) (x3 := -x3) (y1 := -y1) (y2 := -y2) (y3 := -y3)
      (by linarith) (by linarith) (by linarith) (by linarith)
    simpa only [h.even] using this

/-! ## The key identity -/

/-- Up to sign, the product of the three distances between `x`, `y` and `z`. -/
def V (x y z : ℝ) : ℝ := (x - y) * (y - z) * (z - x)

/-- Positive if the middle point is closer to the left one, whatever the order of the points. -/
def L (x y z : ℝ) : ℝ := (2 * x - y - z) * (2 * y - z - x) * (2 * z - x - y)

/-- One orientation: the even permutations for the sums, the odd ones for the differences. -/
lemma key (h : Good f g) {a b c u v w : ℝ} (hL : 0 ≤ L a b c * L u v w) :
    f (V (a+u) (b+v) (c+w)) + f (V (a+v) (b+w) (c+u)) + f (V (a+w) (b+u) (c+v))
      ≤ f (V (a-v) (b-u) (c-w)) + f (V (a-u) (b-w) (c-v)) + f (V (a-w) (b-v) (c-u)) := by
  refine three h (by unfold V; ring) (by unfold V; ring) ?_
  rw [← sub_nonneg]
  refine hL.trans_eq ?_
  unfold V L; ring

/-- The six permutations together. -/
noncomputable def ker (f : ℝ → ℝ) (a b c u v w : ℝ) : ℝ :=
  (f (V (a+u) (b+v) (c+w)) + f (V (a+v) (b+w) (c+u)) + f (V (a+w) (b+u) (c+v))
    + f (V (a+v) (b+u) (c+w)) + f (V (a+u) (b+w) (c+v)) + f (V (a+w) (b+v) (c+u)))
  - (f (V (a-u) (b-v) (c-w)) + f (V (a-v) (b-w) (c-u)) + f (V (a-w) (b-u) (c-v))
    + f (V (a-v) (b-u) (c-w)) + f (V (a-u) (b-w) (c-v)) + f (V (a-w) (b-v) (c-u)))

lemma ker_nonpos (h : Good f g) {a b c u v w : ℝ} (hL : 0 ≤ L a b c * L u v w) :
    ker f a b c u v w ≤ 0 := by
  have h1 := key h hL
  have h2 := key h (a := a) (b := b) (c := c) (u := v) (v := u) (w := w)
    (by rwa [show L v u w = L u v w by unfold L; ring])
  unfold ker
  linarith

lemma V_shift (a b c u v w t : ℝ) : V (a - (t - u)) (b - (t - v)) (c - (t - w))
    = V (a + u) (b + v) (c + w) := by unfold V; ring
lemma V_shift' (a b c u v w t : ℝ) : V (a + (t - u)) (b + (t - v)) (c + (t - w))
    = V (a - u) (b - v) (c - w) := by unfold V; ring
lemma V_flip (a b c u v w t : ℝ) : V (t - a - u) (t - b - v) (t - c - w)
    = -V (a + u) (b + v) (c + w) := by unfold V; ring
lemma V_flip' (a b c u v w t : ℝ) : V (t - a + u) (t - b + v) (t - c + w)
    = -V (a - u) (b - v) (c - w) := by unfold V; ring

lemma ker_right (a b c u v w t : ℝ) :
    ker f a b c (t - u) (t - v) (t - w) = -ker f a b c u v w := by
  unfold ker; simp only [V_shift, V_shift']; ring

lemma ker_left (h : Good f g) (a b c u v w t : ℝ) :
    ker f (t - a) (t - b) (t - c) u v w = -ker f a b c u v w := by
  unfold ker; simp only [V_flip, V_flip', h.even]; ring

/-! ## Sums over sets -/

open Finset

/-- If `G ≤ 0` at three different points, and the terms with two equal points cancel by pairs. -/
lemma cancel (S : Finset ℝ) (G : ℝ → ℝ → ℝ → ℝ)
    (h0 : ∀ a ∈ S, ∀ b ∈ S, ∀ c ∈ S, a ≠ b → b ≠ c → c ≠ a → G a b c ≤ 0)
    (h1 : ∀ a c, G a a c = -G c c a) (h2 : ∀ a b, G a b b = -G b a a)
    (h3 : ∀ a b, G a b a = -G b a b) : ∑ a ∈ S, ∑ b ∈ S, ∑ c ∈ S, G a b c ≤ 0 := by
  have hz : ∀ a, G a a a = 0 := fun a => by linarith [h1 a a]
  have anti : ∀ H : ℝ → ℝ → ℝ, (∀ a b, H a b = -H b a) → ∑ a ∈ S, ∑ b ∈ S, H a b = 0 := by
    intro H hH
    have e : ∑ a ∈ S, ∑ b ∈ S, H a b = -∑ a ∈ S, ∑ b ∈ S, H a b := by
      conv_lhs => rw [sum_comm]
      rw [← sum_neg_distrib]
      refine sum_congr rfl fun a _ => ?_
      rw [← sum_neg_distrib]
      exact sum_congr rfl fun b _ => hH b a
    linarith
  have key : ∀ a ∈ S, ∀ b ∈ S, ∀ c ∈ S, G a b c ≤ (if a = b then G a a c else 0)
      + (if b = c then G a b b else 0) + (if a = c then G a b a else 0) := by
    intro a ha b hb c hc
    by_cases e1 : a = b
    · subst e1
      by_cases e2 : a = c
      · subst e2; simp [hz]
      · simp [e2]
    · by_cases e2 : b = c
      · subst e2; simp [e1]
      · by_cases e3 : a = c
        · subst e3; simp [e1, e2]
        · simpa [e1, e2, e3] using h0 a ha b hb c hc e1 e2 (Ne.symm e3)
  have t1 : ∑ a ∈ S, ∑ b ∈ S, ∑ c ∈ S, (if a = b then G a a c else 0) = 0 := by
    refine Eq.trans ?_ (anti (fun a c => G a a c) h1)
    refine sum_congr rfl fun a ha => ?_
    rw [sum_comm]
    refine sum_congr rfl fun c _ => ?_
    rw [sum_ite_eq]; simp [ha]
  have t2 : ∑ a ∈ S, ∑ b ∈ S, ∑ c ∈ S, (if b = c then G a b b else 0) = 0 := by
    refine Eq.trans ?_ (anti (fun a b => G a b b) h2)
    refine sum_congr rfl fun a _ => sum_congr rfl fun b hb => ?_
    rw [sum_ite_eq]; simp [hb]
  have t3 : ∑ a ∈ S, ∑ b ∈ S, ∑ c ∈ S, (if a = c then G a b a else 0) = 0 := by
    refine Eq.trans ?_ (anti (fun a b => G a b a) h3)
    refine sum_congr rfl fun a ha => sum_congr rfl fun b _ => ?_
    rw [sum_ite_eq]; simp [ha]
  calc ∑ a ∈ S, ∑ b ∈ S, ∑ c ∈ S, G a b c
      ≤ ∑ a ∈ S, ∑ b ∈ S, ∑ c ∈ S, ((if a = b then G a a c else 0)
        + (if b = c then G a b b else 0) + (if a = c then G a b a else 0)) :=
        sum_le_sum fun a ha => sum_le_sum fun b hb => sum_le_sum fun c hc => key a ha b hb c hc
    _ = 0 := by simp only [sum_add_distrib, t1, t2, t3, add_zero]

/-- A set leans to the left: the middle point of three is closer to the left one. -/
def Left (S : Finset ℝ) : Prop := ∀ x ∈ S, ∀ y ∈ S, ∀ z ∈ S, x < y → y < z → y - x ≤ z - y
/-- A set leans to the right. -/
def Right (S : Finset ℝ) : Prop := ∀ x ∈ S, ∀ y ∈ S, ∀ z ∈ S, x < y → y < z → z - y ≤ y - x

lemma L_swap (x y z : ℝ) : L y x z = L x y z := by unfold L; ring
lemma L_rot (x y z : ℝ) : L y z x = L x y z := by unfold L; ring

lemma sorted_ind {S : Finset ℝ} {R : ℝ → ℝ → ℝ → Prop} (sw : ∀ x y z, R x y z → R y x z)
    (ro : ∀ x y z, R x y z → R y z x)
    (h : ∀ x ∈ S, ∀ y ∈ S, ∀ z ∈ S, x < y → y < z → R x y z) :
    ∀ x ∈ S, ∀ y ∈ S, ∀ z ∈ S, x ≠ y → y ≠ z → z ≠ x → R x y z := by
  intro x hx y hy z hz n1 n2 n3
  rcases lt_or_gt_of_ne n1 with a | a <;> rcases lt_or_gt_of_ne n2 with b | b <;>
    rcases lt_or_gt_of_ne n3 with c | c
  · linarith
  · exact h x hx y hy z hz a b
  · exact ro _ _ _ (h z hz x hx y hy c a)
  · exact sw _ _ _ (ro _ _ _ (ro _ _ _ (h x hx z hz y hy c b)))
  · exact ro _ _ _ (ro _ _ _ (h y hy z hz x hx b c))
  · exact sw _ _ _ (h y hy x hx z hz a c)
  · exact ro _ _ _ (ro _ _ _ (sw _ _ _ (h z hz y hy x hx b a)))
  · linarith

lemma L_left {S : Finset ℝ} (h : Left S) :
    ∀ x ∈ S, ∀ y ∈ S, ∀ z ∈ S, x ≠ y → y ≠ z → z ≠ x → 0 ≤ L x y z := by
  refine sorted_ind (R := fun x y z => 0 ≤ L x y z) (fun x y z t => by rwa [L_swap])
    (fun x y z t => by rwa [L_rot]) fun x hx y hy z hz a b => ?_
  have := h x hx y hy z hz a b
  unfold L
  exact mul_nonneg (mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)) (by linarith)

lemma L_right {S : Finset ℝ} (h : Right S) :
    ∀ x ∈ S, ∀ y ∈ S, ∀ z ∈ S, x ≠ y → y ≠ z → z ≠ x → L x y z ≤ 0 := by
  refine sorted_ind (R := fun x y z => L x y z ≤ 0) (fun x y z t => by rwa [L_swap])
    (fun x y z t => by rwa [L_rot]) fun x hx y hy z hz a b => ?_
  have := h x hx y hy z hz a b
  unfold L
  exact mul_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonpos_of_nonneg (by linarith) (by linarith))
    (by linarith)

/-- Sum over three points of `P` and three points of `Q`. -/
def six (F : ℝ → ℝ → ℝ → ℝ → ℝ → ℝ → ℝ) (P Q : Finset ℝ) : ℝ :=
  ∑ a ∈ P, ∑ b ∈ P, ∑ c ∈ P, ∑ u ∈ Q, ∑ v ∈ Q, ∑ w ∈ Q, F a b c u v w

lemma rot_sum (S : Finset ℝ) (F : ℝ → ℝ → ℝ → ℝ) :
    ∑ u ∈ S, ∑ v ∈ S, ∑ w ∈ S, F v w u = ∑ u ∈ S, ∑ v ∈ S, ∑ w ∈ S, F u v w := by
  rw [sum_comm]
  exact sum_congr rfl fun v _ => sum_comm

lemma swap_sum (S : Finset ℝ) (F : ℝ → ℝ → ℝ → ℝ) :
    ∑ u ∈ S, ∑ v ∈ S, ∑ w ∈ S, F v u w = ∑ u ∈ S, ∑ v ∈ S, ∑ w ∈ S, F u v w := sum_comm

lemma perms (S : Finset ℝ) (F : ℝ → ℝ → ℝ → ℝ) :
    ∑ u ∈ S, ∑ v ∈ S, ∑ w ∈ S,
      (F u v w + F v w u + F w u v + F v u w + F u w v + F w v u)
      = 6 * ∑ u ∈ S, ∑ v ∈ S, ∑ w ∈ S, F u v w := by
  have r1 := rot_sum S F
  have r2 : ∑ u ∈ S, ∑ v ∈ S, ∑ w ∈ S, F w u v = ∑ u ∈ S, ∑ v ∈ S, ∑ w ∈ S, F u v w :=
    (rot_sum S (fun x y z => F y z x)).trans r1
  have r3 := swap_sum S F
  have r4 : ∑ u ∈ S, ∑ v ∈ S, ∑ w ∈ S, F u w v = ∑ u ∈ S, ∑ v ∈ S, ∑ w ∈ S, F u v w :=
    (swap_sum S (fun x y z => F y z x)).trans r1
  have r5 : ∑ u ∈ S, ∑ v ∈ S, ∑ w ∈ S, F w v u = ∑ u ∈ S, ∑ v ∈ S, ∑ w ∈ S, F u v w :=
    (swap_sum S (fun x y z => F z x y)).trans r2
  simp only [sum_add_distrib, r1, r2, r3, r4, r5]
  ring

lemma six_ker (P Q : Finset ℝ) :
    six (ker f) P Q = 6 * (six (fun a b c u v w => f (V (a+u) (b+v) (c+w))) P Q
      - six (fun a b c u v w => f (V (a-u) (b-v) (c-w))) P Q) := by
  unfold six
  simp only [← sum_sub_distrib, mul_sum]
  refine sum_congr rfl fun a _ => sum_congr rfl fun b _ => sum_congr rfl fun c _ => ?_
  have := perms Q (fun u v w => f (V (a+u) (b+v) (c+w)) - f (V (a-u) (b-v) (c-w)))
  simp only [mul_sum] at this
  rw [← this]
  refine sum_congr rfl fun u _ => sum_congr rfl fun v _ => sum_congr rfl fun w _ => ?_
  unfold ker; ring

/-- The theorem, counted over ordered triples of pairs. -/
theorem who_wins_pairs (h : Good f g) {P Q : Finset ℝ}
    (hPQ : (Left P ∧ Left Q) ∨ (Right P ∧ Right Q)) :
    six (fun a b c u v w => f (V (a+u) (b+v) (c+w))) P Q
      ≤ six (fun a b c u v w => f (V (a-u) (b-v) (c-w))) P Q := by
  have hL : ∀ a ∈ P, ∀ b ∈ P, ∀ c ∈ P, a ≠ b → b ≠ c → c ≠ a → ∀ u ∈ Q, ∀ v ∈ Q, ∀ w ∈ Q,
      u ≠ v → v ≠ w → w ≠ u → 0 ≤ L a b c * L u v w := by
    intro a ha b hb c hc n1 n2 n3 u hu v hv w hw m1 m2 m3
    rcases hPQ with ⟨p, q⟩ | ⟨p, q⟩
    · exact mul_nonneg (L_left p a ha b hb c hc n1 n2 n3) (L_left q u hu v hv w hw m1 m2 m3)
    · exact mul_nonneg_of_nonpos_of_nonpos (L_right p a ha b hb c hc n1 n2 n3)
        (L_right q u hu v hv w hw m1 m2 m3)
  have fl' : ∀ x y z x' y' z' t, x' = t - x → y' = t - y → z' = t - z →
      ∑ u ∈ Q, ∑ v ∈ Q, ∑ w ∈ Q, ker f x y z u v w
        = -∑ u ∈ Q, ∑ v ∈ Q, ∑ w ∈ Q, ker f x' y' z' u v w := by
    intro x y z x' y' z' t e1 e2 e3
    subst e1 e2 e3
    simp only [ker_left h, sum_neg_distrib, neg_neg]
  have fr : ∀ a b c x y z x' y' z' t, x' = t - x → y' = t - y → z' = t - z →
      ker f a b c x y z = -ker f a b c x' y' z' := by
    intro a b c x y z x' y' z' t e1 e2 e3
    subst e1 e2 e3
    rw [ker_right, neg_neg]
  have main : six (ker f) P Q ≤ 0 := by
    refine cancel P (fun a b c => ∑ u ∈ Q, ∑ v ∈ Q, ∑ w ∈ Q, ker f a b c u v w) ?_
      (fun a c => fl' _ _ _ _ _ _ (a + c) (by ring) (by ring) (by ring))
      (fun a b => fl' _ _ _ _ _ _ (a + b) (by ring) (by ring) (by ring))
      (fun a b => fl' _ _ _ _ _ _ (a + b) (by ring) (by ring) (by ring))
    intro a ha b hb c hc n1 n2 n3
    exact cancel Q (fun u v w => ker f a b c u v w)
      (fun u hu v hv w hw m1 m2 m3 =>
        ker_nonpos h (hL a ha b hb c hc n1 n2 n3 u hu v hv w hw m1 m2 m3))
      (fun x y => fr _ _ _ _ _ _ _ _ _ (x + y) (by ring) (by ring) (by ring))
      (fun x y => fr _ _ _ _ _ _ _ _ _ (x + y) (by ring) (by ring) (by ring))
      (fun x y => fr _ _ _ _ _ _ _ _ _ (x + y) (by ring) (by ring) (by ring))
  rw [six_ker] at main
  linarith

/-- Sum of `f V` over the ordered triples of a set. -/
def total (f : ℝ → ℝ) (A : Finset ℝ) : ℝ := ∑ x ∈ A, ∑ y ∈ A, ∑ z ∈ A, f (V x y z)

lemma total_image {P Q : Finset ℝ} (m : ℝ → ℝ → ℝ)
    (hi : Set.InjOn (fun t : ℝ × ℝ => m t.1 t.2) (P ×ˢ Q : Finset (ℝ × ℝ))) :
    total f ((P ×ˢ Q).image fun t => m t.1 t.2)
      = six (fun a b c u v w => f (V (m a u) (m b v) (m c w))) P Q := by
  have e : ∀ F : ℝ → ℝ, ∑ x ∈ (P ×ˢ Q).image (fun t => m t.1 t.2), F x
      = ∑ a ∈ P, ∑ u ∈ Q, F (m a u) := by
    intro F; rw [sum_image hi, sum_product]
  unfold total six
  simp only [e]
  refine sum_congr rfl fun a _ => ?_
  rw [sum_comm]
  refine sum_congr rfl fun b _ => ?_
  calc ∑ u ∈ Q, ∑ v ∈ Q, ∑ c ∈ P, ∑ w ∈ Q, f (V (m a u) (m b v) (m c w))
      = ∑ u ∈ Q, ∑ c ∈ P, ∑ v ∈ Q, ∑ w ∈ Q, f (V (m a u) (m b v) (m c w)) :=
        sum_congr rfl fun u _ => sum_comm
    _ = _ := sum_comm

/-- **Theorem.** Let `P` and `Q` lean to the same side. If all sums are different and all
differences are different, the set of sums has the smaller total. -/
theorem who_wins (h : Good f g) {P Q : Finset ℝ}
    (hPQ : (Left P ∧ Left Q) ∨ (Right P ∧ Right Q))
    (hA : Set.InjOn (fun t : ℝ × ℝ => t.1 + t.2) (P ×ˢ Q : Finset (ℝ × ℝ)))
    (hB : Set.InjOn (fun t : ℝ × ℝ => t.1 - t.2) (P ×ˢ Q : Finset (ℝ × ℝ))) :
    total f ((P ×ˢ Q).image fun t => t.1 + t.2) ≤ total f ((P ×ˢ Q).image fun t => t.1 - t.2) := by
  rw [total_image (fun a u => a + u) hA, total_image (fun a u => a - u) hB]
  exact who_wins_pairs h hPQ

/-! ## Powers -/

lemma good_pow {s : ℝ} (hs : 1 ≤ s) : Good (fun x => |x| ^ s) (fun x => s * x ^ (s - 1)) where
  even x := by simp
  conv := by
    refine ⟨convex_univ, fun x _ y _ a b ha hb hab => ?_⟩
    have h1 := (convexOn_rpow hs).2 (Set.mem_Ici.mpr (abs_nonneg x)) (Set.mem_Ici.mpr (abs_nonneg y))
      ha hb hab
    simp only [smul_eq_mul] at h1 ⊢
    refine le_trans (Real.rpow_le_rpow (abs_nonneg _) ?_ (by linarith)) h1
    calc |a * x + b * y| ≤ |a * x| + |b * y| := abs_add_le _ _
      _ = a * |x| + b * |y| := by rw [abs_mul, abs_mul, abs_of_nonneg ha, abs_of_nonneg hb]
  deriv x hx := by
    refine (Real.hasDerivAt_rpow_const (Or.inr hs)).congr_of_eventuallyEq ?_
    filter_upwards [lt_mem_nhds hx] with y hy
    rw [abs_of_pos hy]
  conv' := by
    have h1 : ConvexOn ℝ (Set.Ioi (0:ℝ)) (fun x => s * x ^ s) := by
      have := ((convexOn_rpow hs).subset Set.Ioi_subset_Ici_self (convex_Ioi 0)).smul
        (by linarith : 0 ≤ s)
      simpa [smul_eq_mul] using this
    refine h1.congr fun x hx => ?_
    have hx' : (0:ℝ) < x := hx
    show s * x ^ s = x * (s * x ^ (s - 1))
    rw [Real.rpow_sub_one hx'.ne']; field_simp

/-- **The case of powers:** for every real `s ≥ 1`. -/
theorem who_wins_pow {s : ℝ} (hs : 1 ≤ s) {P Q : Finset ℝ}
    (hPQ : (Left P ∧ Left Q) ∨ (Right P ∧ Right Q))
    (hA : Set.InjOn (fun t : ℝ × ℝ => t.1 + t.2) (P ×ˢ Q : Finset (ℝ × ℝ)))
    (hB : Set.InjOn (fun t : ℝ × ℝ => t.1 - t.2) (P ×ˢ Q : Finset (ℝ × ℝ))) :
    total (fun v => |v| ^ s) ((P ×ˢ Q).image fun t => t.1 + t.2)
      ≤ total (fun v => |v| ^ s) ((P ×ˢ Q).image fun t => t.1 - t.2) :=
  who_wins (good_pow hs) hPQ hA hB

end WhoWins

#print axioms WhoWins.key
#print axioms WhoWins.three
#print axioms WhoWins.who_wins_pairs
#print axioms WhoWins.who_wins
#print axioms WhoWins.who_wins_pow
