/-
Lead author: Olivier CEDRATI. AI co-contributor: Claude (Anthropic).

For all one-variable Laurent polynomials `b`, `u` over `ℤ`, if `<b> - <b°> = - W * D` in
`ℤ[x^±, y^±, z^±] / (xyz = 1)`, with `<P> = P(x) P(y) P(z)`, `P°(t) = P(1/t)` and
`D = (1 - x)(1 - y)(1 - z)`, then the sum of the absolute values of the coefficients of
`W * (<u> - <u°>)` is a multiple of 24.

The ring is encoded as `AddMonoidAlgebra ℤ (ℤ × ℤ)`: `x`, `y`, `z` have exponents `(1,0)`, `(0,1)`, `(-1,-1)`.
-/
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.MonoidAlgebra.MapDomain
import Mathlib.Algebra.MonoidAlgebra.NoZeroDivisors
import Mathlib.Algebra.Group.UniqueProds.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Int.Interval
import Mathlib.Algebra.CharP.Two
import Mathlib.Tactic.Abel
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace Six
open AddMonoidAlgebra

/-- One-variable Laurent polynomials. -/
abbrev L (R : Type) [CommRing R] := AddMonoidAlgebra R ℤ
/-- Two-variable Laurent polynomials, that is `R[x^±, y^±, z^±] / (xyz = 1)`. -/
abbrev M (R : Type) [CommRing R] := AddMonoidAlgebra R (ℤ × ℤ)

/-! ### Exponent maps -/

/-- exponent of `x^k` -/
def eX : ℤ →+ ℤ × ℤ := AddMonoidHom.mk' (fun k => (k, 0)) (by intro a b; ext <;> simp)
/-- exponent of `y^k` -/
def eY : ℤ →+ ℤ × ℤ := AddMonoidHom.mk' (fun k => (0, k)) (by intro a b; ext <;> simp)
/-- exponent of `z^k` -/
def eZ : ℤ →+ ℤ × ℤ := AddMonoidHom.mk' (fun k => (-k, -k)) (by intro a b; ext <;> simp <;> ring)
/-- `t ↦ 1/t` -/
def eN : ℤ →+ ℤ := AddMonoidHom.mk' (fun k => -k) (by intro a b; ring)
/-- `t ↦ t^2` -/
def eD : ℤ →+ ℤ := AddMonoidHom.mk' (fun k => 2 * k) (by intro a b; ring)
/-- exchange of `x` and `y` -/
def eS : ℤ × ℤ →+ ℤ × ℤ := AddMonoidHom.mk' (fun p => (p.2, p.1)) (by intro a b; ext <;> simp)
/-- `x → y → z → x` -/
def eC : ℤ × ℤ →+ ℤ × ℤ := AddMonoidHom.mk' (fun p => (-p.2, p.1 - p.2)) (by intro a b; ext <;> simp <;> ring)
/-- exchange of `y` and `z` -/
def eT : ℤ × ℤ →+ ℤ × ℤ := AddMonoidHom.mk' (fun p => (p.1 - p.2, -p.2)) (by intro a b; ext <;> simp <;> ring)
/-- `x, y, z` to their inverses -/
def eI : ℤ × ℤ →+ ℤ × ℤ := AddMonoidHom.mk' (fun p => (-p.1, -p.2)) (by intro a b; ext <;> simp <;> ring)
/-- `x = y = s`, `z = s^-2` -/
def eQ : ℤ × ℤ →+ ℤ := AddMonoidHom.mk' (fun p => p.1 + p.2) (by intro a b; simp; ring)

section
variable {R : Type} [CommRing R]

/-- Ring homomorphism induced by an additive map of the exponents. -/
noncomputable abbrev mp {A B : Type} [AddCommMonoid A] [AddCommMonoid B] (e : A →+ B) :
    AddMonoidAlgebra R A →+* AddMonoidAlgebra R B := mapDomainRingHom R e

/-- `P°(t) = P(1/t)` -/
noncomputable def inv (P : L R) : L R := mp eN P
/-- `<P> = P(x) P(y) P(z)` -/
noncomputable def br (P : L R) : M R := mp eX P * mp eY P * mp eZ P

variable (R) in
/-- `D = (1 - x)(1 - y)(1 - z)` -/
noncomputable def D : M R := (1 - single (1, 0) 1) * (1 - single (0, 1) 1) * (1 - single (-1, -1) 1)

/-- Check of the encoding: `x y z = 1`. -/
lemma xyz : (single (1, 0) 1 * single (0, 1) 1 * single (-1, -1) 1 : M R) = 1 := by
  simp only [single_mul_single, Prod.mk_add_mk, mul_one]; norm_num; rfl

lemma mp_single {A B : Type} [AddCommMonoid A] [AddCommMonoid B] (e : A →+ B) (a : A) (c : R) :
    mp e (single a c) = single (e a) c := by simp [mp]

lemma mp_mp {A B C : Type} [AddCommMonoid A] [AddCommMonoid B] [AddCommMonoid C]
    (e : A →+ B) (e' : B →+ C) (f : AddMonoidAlgebra R A) : mp e' (mp e f) = mp (e'.comp e) f := by
  induction f using AddMonoidAlgebra.induction_linear with
  | zero => simp only [map_zero]
  | add f g hf hg => simp only [map_add, hf, hg]
  | single a c => simp only [mp_single, AddMonoidHom.comp_apply]

lemma mp_congr {A B : Type} [AddCommMonoid A] [AddCommMonoid B] {e e' : A →+ B} (h : ∀ a, e a = e' a)
    (f : AddMonoidAlgebra R A) : mp e f = mp e' f := by rw [AddMonoidHom.ext h]

lemma coeff_mp {A B : Type} [AddCommMonoid A] [AddCommMonoid B] (e : A →+ B) (he : Function.Injective e)
    (f : AddMonoidAlgebra R A) (a : A) : (mp e f).coeff (e a) = f.coeff a :=
  Finsupp.mapDomain_apply_of_injective he _ _

lemma eS_inj : Function.Injective eS := by
  rintro ⟨a, b⟩ ⟨c, d⟩ h; simp [eS] at h ⊢; omega
lemma eC_inj : Function.Injective eC := by
  rintro ⟨a, b⟩ ⟨c, d⟩ h; simp [eC] at h ⊢; omega
lemma eT_inj : Function.Injective eT := by
  rintro ⟨a, b⟩ ⟨c, d⟩ h; simp [eT] at h ⊢; omega
lemma eI_inj : Function.Injective eI := by
  rintro ⟨a, b⟩ ⟨c, d⟩ h; simp [eI] at h ⊢; omega
lemma eN_inj : Function.Injective eN := by
  intro a b h; simp [eN] at h ⊢; omega

/-! ### Symmetries of `<P>` and `D` -/

lemma br_S (P : L R) : mp eS (br P) = br P := by
  have h1 : mp eS (mp eX P) = mp eY P := by rw [mp_mp]; exact mp_congr (fun _ => rfl) _
  have h2 : mp eS (mp eY P) = mp eX P := by rw [mp_mp]; exact mp_congr (fun _ => rfl) _
  have h3 : mp eS (mp eZ P) = mp eZ P := by rw [mp_mp]; exact mp_congr (fun _ => rfl) _
  rw [br, map_mul, map_mul, h1, h2, h3]; ring

lemma br_C (P : L R) : mp eC (br P) = br P := by
  have h1 : mp eC (mp eX P) = mp eY P := by
    rw [mp_mp]; exact mp_congr (fun _ => by simp [eC, eX, eY]) _
  have h2 : mp eC (mp eY P) = mp eZ P := by
    rw [mp_mp]; exact mp_congr (fun _ => by simp [eC, eZ, eY]) _
  have h3 : mp eC (mp eZ P) = mp eX P := by
    rw [mp_mp]; exact mp_congr (fun _ => by simp [eC, eX, eZ]) _
  rw [br, map_mul, map_mul, h1, h2, h3]; ring

lemma T_Y (P : L R) : mp eT (mp eY P) = mp eZ P := by
  rw [mp_mp]; exact mp_congr (fun _ => by simp [eT, eZ, eY]) _
lemma T_Z (P : L R) : mp eT (mp eZ P) = mp eY P := by
  rw [mp_mp]; exact mp_congr (fun _ => by simp [eT, eZ, eY]) _
lemma T_X (P : L R) : mp eT (mp eX P) = mp eX P := by
  rw [mp_mp]; exact mp_congr (fun _ => by simp [eT, eX]) _

lemma br_T (P : L R) : mp eT (br P) = br P := by
  rw [br, map_mul, map_mul, T_X, T_Y, T_Z]; ring

lemma br_I (P : L R) : mp eI (br P) = br (inv P) := by
  have h1 : mp eI (mp eX P) = mp eX (inv P) := by
    rw [inv, mp_mp, mp_mp]; exact mp_congr (fun _ => by simp [eI, eX, eN]) _
  have h2 : mp eI (mp eY P) = mp eY (inv P) := by
    rw [inv, mp_mp, mp_mp]; exact mp_congr (fun _ => by simp [eI, eY, eN]) _
  have h3 : mp eI (mp eZ P) = mp eZ (inv P) := by
    rw [inv, mp_mp, mp_mp]; exact mp_congr (fun _ => by simp [eI, eZ, eN]) _
  rw [br, map_mul, map_mul, h1, h2, h3, br]

lemma inv_inv (P : L R) : inv (inv P) = P := by
  rw [inv, inv, mp_mp, mp_congr (e' := AddMonoidHom.id ℤ) (fun _ => by simp [eN])]
  simp [mp]

lemma D_eq : D R = single (-1, 0) 1 - single (1, 0) 1 + (single (0, -1) 1 - single (0, 1) 1)
    + (single (1, 1) 1 - single (-1, -1) 1) := by
  simp only [D, sub_mul, mul_sub, one_mul, mul_one, single_mul_single, Prod.mk_add_mk]
  have h1 : (single (0, 0) 1 : M R) = 1 := rfl
  norm_num [h1]
  abel

lemma D_S : mp eS (D R) = D R := by
  rw [D_eq]; simp only [map_add, map_sub, mp_single]; simp [eS]; abel
lemma D_C : mp eC (D R) = D R := by
  rw [D_eq]; simp only [map_add, map_sub, mp_single]; simp [eC]; abel
lemma D_T : mp eT (D R) = D R := by
  rw [D_eq]; simp only [map_add, map_sub, mp_single]; simp [eT]; abel
lemma D_I : mp eI (D R) = - D R := by
  rw [D_eq]; simp only [map_add, map_sub, mp_single]; simp [eI]; abel

lemma D_ne : D ℤ ≠ 0 := by
  intro h
  have := congrArg (fun f => f.coeff (1, 0)) h
  rw [D_eq] at this
  simp at this

/-! ### The axis map: keep the monomials `x^k` -/

lemma ax_inj : Function.Injective (fun k : ℤ => ((k, 0) : ℤ × ℤ)) := by
  intro a b h; simpa using h

/-- Keep the coefficients of the monomials `x^k`. -/
noncomputable def phi : M R →+ L R := comapDomainAddMonoidHom (fun k : ℤ => ((k, 0) : ℤ × ℤ)) ax_inj

lemma phi_coeff (f : M R) (k : ℤ) : (phi f).coeff k = f.coeff (k, 0) := by simp [phi]

lemma phi_T (f : M R) : phi (mp eT f) = phi f := by
  ext k
  rw [phi_coeff, phi_coeff, ← coeff_mp eT eT_inj f (k, 0)]
  simp [eT]

lemma phi_X (f : M R) (a : L R) : phi (f * mp eX a) = phi f * a := by
  induction a using AddMonoidAlgebra.induction_linear with
  | zero => simp
  | add a b ha hb => rw [map_add, mul_add, map_add, ha, hb, mul_add]
  | single k d =>
    induction f using AddMonoidAlgebra.induction_linear with
    | zero => simp
    | add f g hf hg => rw [add_mul, map_add, hf, hg, map_add, add_mul]
    | single p c =>
      obtain ⟨i, j⟩ := p
      rw [mp_single, single_mul_single]
      by_cases hj : j = 0
      · subst hj
        have e : ∀ (n : ℤ) (c : R), phi (single (n, 0) c) = single n c := by
          intro n c; ext m; simp [phi_coeff, Finsupp.single_apply]
        have : ((i, 0) : ℤ × ℤ) + eX k = (i + k, 0) := by simp [eX]
        rw [this, e, e, single_mul_single]
      · have e : ∀ (n : ℤ) (c : R), phi (single (n, j) c) = 0 := by
          intro n c; ext m; simp [phi_coeff, hj]
        have : ((i, j) : ℤ × ℤ) + eX k = (i + k, j) := by simp [eX]
        rw [this, e, e, zero_mul]

end

/-! ### Reduction modulo 2 -/

/-- Reduction of the coefficients modulo 2. -/
noncomputable def red {A : Type} [AddCommMonoid A] : AddMonoidAlgebra ℤ A →+* AddMonoidAlgebra (ZMod 2) A :=
  mapRingHom A (Int.castRingHom (ZMod 2))

lemma red_coeff {A : Type} [AddCommMonoid A] (f : AddMonoidAlgebra ℤ A) (a : A) :
    (red f).coeff a = ((f.coeff a : ℤ) : ZMod 2) := by simp [red]

lemma red_single {A : Type} [AddCommMonoid A] (a : A) (c : ℤ) :
    red (single a c) = single a (c : ZMod 2) := by simp [red]

lemma red_mp {A B : Type} [AddCommMonoid A] [AddCommMonoid B] (e : A →+ B) (f : AddMonoidAlgebra ℤ A) :
    red (mp e f) = mp e (red f) := by
  induction f using AddMonoidAlgebra.induction_linear with
  | zero => simp only [map_zero]
  | add f g hf hg => simp only [map_add, hf, hg]
  | single a c => simp only [mp_single, red_single]

lemma red_br (P : L ℤ) : red (br P) = br (red P) := by
  simp only [br, map_mul, red_mp]

lemma red_inv (P : L ℤ) : red (inv P) = inv (red P) := red_mp _ _

lemma red_D : red (D ℤ) = D (ZMod 2) := by
  simp only [D, map_mul, map_sub, map_one, red_single, Int.cast_one]

lemma two_zero {A : Type} [AddCommMonoid A] (f : AddMonoidAlgebra (ZMod 2) A) : f + f = 0 := by
  ext a; simp [CharTwo.add_self_eq_zero]

instance : NoZeroDivisors (ZMod 2) := ⟨by decide⟩

lemma sq_c (c : ZMod 2) : c * c = c := by revert c; decide

/-- `phi (t + T t) = 0` modulo 2. -/
lemma phi_pair (t : M (ZMod 2)) : phi (t + mp eT t) = 0 := by
  rw [map_add, phi_T, two_zero]

/-- For `W` fixed by the exchange of `y` and `z`: `phi (W P(y) P(z)) = phi(W) P°`, modulo 2. -/
lemma phi_norm {W : M (ZMod 2)} (hW : mp eT W = W) (a : L (ZMod 2)) :
    phi (W * (mp eY a * mp eZ a)) = phi W * inv a := by
  induction a using AddMonoidAlgebra.induction_linear with
  | zero => simp [inv]
  | add a b ha hb =>
    have e : W * (mp eY (a + b) * mp eZ (a + b)) = W * (mp eY a * mp eZ a) + W * (mp eY b * mp eZ b)
        + (W * (mp eY a * mp eZ b) + mp eT (W * (mp eY a * mp eZ b))) := by
      simp only [map_mul, map_add, hW, T_Y, T_Z]; ring
    rw [e, map_add, map_add, phi_pair, ha, hb, inv, inv, inv, map_add]; ring
  | single k c =>
    have e : (mp eY (single k c) * mp eZ (single k c) : M (ZMod 2)) = mp eX (inv (single k c)) := by
      rw [inv, mp_single, mp_single, mp_single, mp_single, single_mul_single, sq_c]
      congr 1; simp [eX, eY, eZ, eN]
    rw [e, phi_X]

lemma phi_br {W : M (ZMod 2)} (hW : mp eT W = W) (a : L (ZMod 2)) :
    phi (W * br a) = phi W * inv a * a := by
  have : W * br a = W * (mp eY a * mp eZ a) * mp eX a := by rw [br]; ring
  rw [this, phi_X, phi_norm hW]

lemma phi_D {W : M (ZMod 2)} (hW : mp eT W = W) :
    phi (W * D (ZMod 2)) = phi W * (single (-1) 1 - single 1 1) := by
  have e : W * D (ZMod 2) = W * mp eX (single (-1) 1 - single 1 1)
      + (W * (single (0, -1) 1 - single (0, 1) 1) + mp eT (W * (single (0, -1) 1 - single (0, 1) 1))) := by
    rw [D_eq, map_mul, hW]; simp only [map_sub, mp_single]; simp [eT, eX]; ring
  rw [e, map_add, phi_pair, phi_X, add_zero]

lemma phi_W {b : L (ZMod 2)} {W : M (ZMod 2)} (hT : mp eT W = W) (hW : br b - br (inv b) = -(W * D (ZMod 2))) :
    phi W = 0 := by
  have h1 : mp eT (1 : M (ZMod 2)) = 1 := map_one _
  have h2 := phi_br h1 b
  have h3 := phi_br h1 (inv b)
  rw [one_mul] at h2 h3
  have h := congrArg phi hW
  rw [map_sub, h2, h3, map_neg, phi_D hT, inv_inv] at h
  have h0 : phi W * (single (-1) 1 - single 1 1) = 0 := by linear_combination h
  rcases mul_eq_zero.1 h0 with h | h
  · exact h
  · have := congrArg (fun f => f.coeff 1) h
    simp at this

/-! ### The line `x = y = s`, `z = s^-2` -/

section
variable {R : Type} [CommRing R]
/-- `P(t^2)` -/
noncomputable def dbl (P : L R) : L R := mp eD P

lemma Q_br (P : L R) : mp eQ (br P) = P * P * dbl (inv P) := by
  have h1 : mp eQ (mp eX P) = P := by
    rw [mp_mp, mp_congr (e' := AddMonoidHom.id ℤ) (fun _ => by simp [eQ, eX])]; simp [mp]
  have h2 : mp eQ (mp eY P) = P := by
    rw [mp_mp, mp_congr (e' := AddMonoidHom.id ℤ) (fun _ => by simp [eQ, eY])]; simp [mp]
  have h3 : mp eQ (mp eZ P) = dbl (inv P) := by
    rw [dbl, inv, mp_mp, mp_mp]; exact mp_congr (fun _ => by simp [eQ, eZ, eD, eN]; ring) _
  rw [br, map_mul, map_mul, h1, h2, h3]

lemma dbl_inv (P : L R) : inv (dbl P) = dbl (inv P) := by
  rw [dbl, dbl, inv, inv, mp_mp, mp_mp]; exact mp_congr (fun _ => by simp [eD, eN]) _

lemma Q_I (f : M R) : mp eQ (mp eI f) = inv (mp eQ f) := by
  rw [inv, mp_mp, mp_mp]; exact mp_congr (fun _ => by simp [eQ, eI, eN]; ring) _
end

lemma sq_dbl (a : L (ZMod 2)) : a * a = dbl a := by
  induction a using AddMonoidAlgebra.induction_linear with
  | zero => simp [dbl]
  | add a b ha hb =>
    have : (a + b) * (a + b) = a * a + b * b + (a * b + a * b) := by ring
    rw [this, two_zero, ha, hb, dbl, dbl, dbl, map_add, add_zero]
  | single k c =>
    rw [dbl, mp_single, single_mul_single, sq_c]; congr 1; simp [eD]; ring

lemma Q_D_ne : mp eQ (D (ZMod 2)) ≠ 0 := by
  intro h
  rw [D_eq] at h
  simp only [map_add, map_sub, mp_single] at h
  have := congrArg (fun f => f.coeff 2) h
  simp [eQ] at this

lemma Q_W {b : L (ZMod 2)} {W : M (ZMod 2)} (hW : br b - br (inv b) = -(W * D (ZMod 2))) :
    mp eQ W = 0 := by
  have h := congrArg (mp eQ) hW
  rw [map_sub, Q_br, Q_br, map_neg, map_mul, inv_inv, sq_dbl, sq_dbl] at h
  have h0 : mp eQ W * mp eQ (D (ZMod 2)) = 0 := by linear_combination h
  exact (mul_eq_zero.1 h0).resolve_right Q_D_ne

/-- Sum of the coefficients. -/
noncomputable def eps (f : L ℤ) : ℤ := f.coeff.sum fun _ c => c

/-- If `f` is symmetric modulo 2, then `f(1)` and the constant term have the same parity. -/
lemma eps_sym (f : L ℤ) (h : inv (red f) = red f) : (2 : ℤ) ∣ eps f - f.coeff 0 := by
  have hs : ∀ k : ℤ, ((f.coeff (-k) : ℤ) : ZMod 2) = (f.coeff k : ZMod 2) := by
    intro k
    rw [← red_coeff, ← red_coeff, ← coeff_mp eN eN_inj (red f) k]
    change _ = (inv (red f)).coeff _
    rw [h]; rfl
  have e : eps f - f.coeff 0 = ∑ k ∈ (f.coeff.support ∪ f.coeff.support.image (fun k => -k)).erase 0, f.coeff k := by
    have h1 : eps f = ∑ k ∈ insert 0 (f.coeff.support ∪ f.coeff.support.image (fun k => -k)), f.coeff k := by
      refine Finsupp.sum_of_support_subset _ ?_ _ (by simp)
      intro x hx; simp only [Finset.mem_insert, Finset.mem_union]; tauto
    rw [h1, ← Finset.insert_erase_eq_insert, Finset.sum_insert (Finset.notMem_erase _ _)]; ring
  rw [e]
  refine (ZMod.intCast_zmod_eq_zero_iff_dvd _ 2).1 ?_
  push_cast
  refine Finset.sum_involution (fun k _ => -k) ?_ ?_ ?_ ?_
  · intro k _; rw [hs, CharTwo.add_self_eq_zero]
  · intro k hk _; have := Finset.ne_of_mem_erase hk; omega
  · intro k hk
    simp only [Finset.mem_erase, Finset.mem_union, Finset.mem_image] at hk ⊢
    refine ⟨by omega, ?_⟩
    rcases hk.2 with h | ⟨a, h, rfl⟩
    · exact Or.inr ⟨k, h, rfl⟩
    · left; simpa using h
  · intro k _; simp

/-! ### Sums over a hexagon -/

/-- The hexagon `|i|, |j|, |i - j| ≤ N`. -/
def hex (N : ℤ) : Finset (ℤ × ℤ) :=
  (Finset.Icc (-N) N ×ˢ Finset.Icc (-N) N).filter fun p => -N ≤ p.1 - p.2 ∧ p.1 - p.2 ≤ N

lemma mem_hex {N : ℤ} {p : ℤ × ℤ} : p ∈ hex N ↔
    (-N ≤ p.1 ∧ p.1 ≤ N) ∧ (-N ≤ p.2 ∧ p.2 ≤ N) ∧ -N ≤ p.1 - p.2 ∧ p.1 - p.2 ≤ N := by
  simp [hex, and_assoc]

lemma exists_hex (s : Finset (ℤ × ℤ)) : ∃ N : ℤ, 0 ≤ N ∧ s ⊆ hex N := by
  refine ⟨∑ p ∈ s, (|p.1| + |p.2|), Finset.sum_nonneg fun p _ => add_nonneg (abs_nonneg _) (abs_nonneg _), fun p hp => ?_⟩
  have := Finset.single_le_sum (f := fun p : ℤ × ℤ => |p.1| + |p.2|) (fun p _ => add_nonneg (abs_nonneg _) (abs_nonneg _)) hp
  have h1 := abs_le.1 (le_refl |p.1|)
  have h2 := abs_le.1 (le_refl |p.2|)
  rw [mem_hex]; omega

/-- Sum of `k` over the points of the hexagon with property `P`. -/
def su (N : ℤ) (k : ℤ × ℤ → ℤ) (P : ℤ × ℤ → Prop) [DecidablePred P] : ℤ :=
  ∑ p ∈ hex N, if P p then k p else 0

/-- `k` is fixed by the 12 symmetries. -/
structure Inv12 (k : ℤ × ℤ → ℤ) : Prop where
  S : ∀ i j, k (j, i) = k (i, j)
  C : ∀ i j, k (-j, i - j) = k (i, j)
  I : ∀ i j, k (-i, -j) = k (i, j)

lemma su_move {N : ℤ} {k : ℤ × ℤ → ℤ} (e e' : ℤ × ℤ → ℤ × ℤ) (he : ∀ p ∈ hex N, e p ∈ hex N)
    (he' : ∀ p ∈ hex N, e' p ∈ hex N) (l : ∀ p, e' (e p) = p) (r : ∀ p, e (e' p) = p)
    (hk : ∀ p, k (e p) = k p) (P Q : ℤ × ℤ → Prop) [DecidablePred P] [DecidablePred Q]
    (h : ∀ p, P p ↔ Q (e p)) : su N k P = su N k Q := by
  refine Finset.sum_nbij' e e' he he' (fun p _ => l p) (fun p _ => r p) fun p _ => ?_
  rw [hk]; simp only [h]

section
variable {N : ℤ} {k : ℤ × ℤ → ℤ} (hk : Inv12 k) (P Q : ℤ × ℤ → Prop) [DecidablePred P] [DecidablePred Q]
include hk

lemma su_S (h : ∀ i j, P (i, j) ↔ Q (j, i)) : su N k P = su N k Q :=
  su_move (fun p => (p.2, p.1)) (fun p => (p.2, p.1)) (by intro p; simp only [mem_hex]; omega)
    (by intro p; simp only [mem_hex]; omega) (fun _ => rfl) (fun _ => rfl) (fun p => hk.S p.1 p.2) P Q
    (fun p => h p.1 p.2)

lemma su_C (h : ∀ i j, P (i, j) ↔ Q (-j, i - j)) : su N k P = su N k Q :=
  su_move (fun p => (-p.2, p.1 - p.2)) (fun p => (p.2 - p.1, -p.1)) (by intro p; simp only [mem_hex]; omega)
    (by intro p; simp only [mem_hex]; omega) (fun p => by ext <;> simp) (fun p => by ext <;> simp)
    (fun p => hk.C p.1 p.2) P Q (fun p => h p.1 p.2)

lemma su_I (h : ∀ i j, P (i, j) ↔ Q (-i, -j)) : su N k P = su N k Q :=
  su_move (fun p => (-p.1, -p.2)) (fun p => (-p.1, -p.2)) (by intro p; simp only [mem_hex]; omega)
    (by intro p; simp only [mem_hex]; omega) (fun p => by simp) (fun p => by simp)
    (fun p => hk.I p.1 p.2) P Q (fun p => h p.1 p.2)

/-- the reflection which exchanges `x` and `1/z` -/
lemma su_R (h : ∀ i j, P (i, j) ↔ Q (i, i - j)) : su N k P = su N k Q :=
  su_move (fun p => (p.1, p.1 - p.2)) (fun p => (p.1, p.1 - p.2)) (by intro p; simp only [mem_hex]; omega)
    (by intro p; simp only [mem_hex]; omega) (fun p => by simp) (fun p => by simp)
    (fun p => by
      have h1 := hk.C p.2 p.1
      have h2 := hk.S p.1 p.2
      have h3 := hk.I p.1 (p.1 - p.2)
      rw [neg_sub] at h3
      exact h3.symm.trans (h1.trans h2)) P Q (fun p => h p.1 p.2)
end

lemma su_zero {N : ℤ} (hN : 0 ≤ N) (k : ℤ × ℤ → ℤ) : su N k (fun p => p.1 = 0 ∧ p.2 = 0) = k (0, 0) := by
  rw [su, Finset.sum_eq_single (0, 0)]
  · simp
  · rintro ⟨a, b⟩ _ h; rw [ite_eq_right]; simpa using h
  · intro h; exact absurd (by rw [mem_hex]; simp [hN]) h

/-- the half axis `x^k`, `k > 0` -/
abbrev A (N : ℤ) (k : ℤ × ℤ → ℤ) : ℤ := su N k fun p => p.2 = 0 ∧ 0 < p.1
/-- one of the six root half lines -/
abbrev Rt (N : ℤ) (k : ℤ × ℤ → ℤ) : ℤ := su N k fun p => p.1 = 2 * p.2 ∧ 0 < p.2
/-- one open chamber -/
abbrev Ch (N : ℤ) (k : ℤ × ℤ → ℤ) : ℤ := su N k fun p => 0 < p.2 ∧ 2 * p.2 < p.1

/-- Sum over the hexagon, by orbits. -/
lemma sum_orbits {N : ℤ} (hN : 0 ≤ N) {k : ℤ × ℤ → ℤ} (hk : Inv12 k) :
    ∑ p ∈ hex N, k p = k (0, 0) + 6 * A N k + 6 * Rt N k + 12 * Ch N k := by
  have s1 : ∑ p ∈ hex N, k p = su N k (fun p => p.1 = 0 ∧ p.2 = 0) + su N k (fun p => 0 < p.1 ∧ 0 ≤ p.2)
      + su N k (fun p => p.1 ≤ 0 ∧ p.1 < p.2) + su N k (fun p => p.2 < 0 ∧ p.2 ≤ p.1) := by
    simp only [su, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun p _ => ?_
    split_ifs <;> omega
  have s2 : su N k (fun p => 0 < p.1 ∧ 0 ≤ p.2) = su N k (fun p => p.1 ≤ 0 ∧ p.1 < p.2) :=
    su_C hk _ _ (by intro i j; simp only; omega)
  have s3 : su N k (fun p => p.1 ≤ 0 ∧ p.1 < p.2) = su N k (fun p => p.2 < 0 ∧ p.2 ≤ p.1) :=
    su_C hk _ _ (by intro i j; simp only; omega)
  have s4 : su N k (fun p => 0 < p.1 ∧ 0 ≤ p.2) = A N k + su N k (fun p => p.1 = p.2 ∧ 0 < p.1)
      + su N k (fun p => 0 < p.2 ∧ p.2 < p.1) + su N k (fun p => 0 < p.1 ∧ p.1 < p.2) := by
    simp only [A, su, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun p _ => ?_
    split_ifs <;> omega
  have s5 : su N k (fun p => 0 < p.2 ∧ p.2 < p.1) = su N k (fun p => 0 < p.1 ∧ p.1 < p.2) :=
    su_S hk _ _ (by intro i j; simp only)
  have s6 : A N k = su N k (fun p => p.1 = p.2 ∧ 0 < p.1) :=
    su_R hk _ _ (by intro i j; simp only; omega)
  have s7 : su N k (fun p => 0 < p.2 ∧ p.2 < p.1) = Rt N k + Ch N k
      + su N k (fun p => p.2 < p.1 ∧ p.1 < 2 * p.2) := by
    simp only [Rt, Ch, su, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun p _ => ?_
    split_ifs <;> omega
  have s8 : Ch N k = su N k (fun p => p.2 < p.1 ∧ p.1 < 2 * p.2) :=
    su_R hk _ _ (by intro i j; simp only; omega)
  rw [su_zero hN] at s1
  omega

/-- Sum over the line `x^a y^-a`. -/
lemma line_orbits {N : ℤ} (hN : 0 ≤ N) {k : ℤ × ℤ → ℤ} (hk : Inv12 k) :
    su N k (fun p => p.1 + p.2 = 0) = k (0, 0) + 2 * Rt N k := by
  have s1 : su N k (fun p => p.1 + p.2 = 0) = su N k (fun p => p.1 = 0 ∧ p.2 = 0)
      + su N k (fun p => p.1 + p.2 = 0 ∧ 0 < p.1) + su N k (fun p => p.1 + p.2 = 0 ∧ p.1 < 0) := by
    simp only [su, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun p _ => ?_
    split_ifs <;> omega
  have s2 : su N k (fun p => p.1 + p.2 = 0 ∧ 0 < p.1) = su N k (fun p => p.1 + p.2 = 0 ∧ p.1 < 0) :=
    su_S hk _ _ (by intro i j; simp only; omega)
  have s3 : Rt N k = su N k (fun p => p.1 + p.2 = 0 ∧ p.1 < 0) :=
    su_C hk _ _ (by intro i j; simp only; omega)
  rw [su_zero hN] at s1
  omega

lemma su_mod {N : ℤ} (k k' : ℤ × ℤ → ℤ) (P : ℤ × ℤ → Prop) [DecidablePred P] (m : ℤ)
    (h : ∀ p, P p → m ∣ k p - k' p) : m ∣ su N k P - su N k' P := by
  rw [su, su, ← Finset.sum_sub_distrib]
  refine Finset.dvd_sum fun p _ => ?_
  split_ifs with hp
  · exact h p hp
  · simp

lemma su_flip (N : ℤ) (h : ℤ × ℤ → ℤ) (P : ℤ × ℤ → Prop) [DecidablePred P] (hP : ∀ i j, P (i, j) ↔ P (-i, -j)) :
    su N (fun p => h p + h (-p.1, -p.2)) P = 2 * su N h P := by
  have e : su N (fun p => h (-p.1, -p.2)) P = su N h P := by
    refine Finset.sum_nbij' (fun p => (-p.1, -p.2)) (fun p => (-p.1, -p.2)) ?_ ?_ ?_ ?_ ?_
    · intro p; simp only [mem_hex]; omega
    · intro p; simp only [mem_hex]; omega
    · intro p _; simp
    · intro p _; simp
    · intro p _; simp only [hP p.1 p.2]
  rw [two_mul]; nth_rw 2 [← e]
  rw [su, su, su, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun p _ => ?_
  split_ifs <;> simp

/-- The counting step, for a function `h` fixed by `S₃`. -/
lemma count {N : ℤ} (hN : 0 ≤ N) (h : ℤ × ℤ → ℤ) (hS : ∀ i j, h (j, i) = h (i, j))
    (hC : ∀ i j, h (-j, i - j) = h (i, j)) (hax : ∀ i, (2 : ℤ) ∣ h (i, 0))
    (h4 : (4 : ℤ) ∣ (∑ p ∈ hex N, h p) - 3 * su N h (fun p => p.1 + p.2 = 0)) :
    (24 : ℤ) ∣ ∑ p ∈ hex N, |h p - h (-p.1, -p.2)| := by
  set k : ℤ × ℤ → ℤ := fun p => h p + h (-p.1, -p.2) with hkdef
  set g : ℤ × ℤ → ℤ := fun p => |h p - h (-p.1, -p.2)| with hgdef
  have C' : ∀ i j, h (j, -(i - j)) = h (-i, -j) := by
    intro i j; rw [← hC (-i) (-j)]; congr 2 <;> ring
  have hk : Inv12 k := by
    refine ⟨fun i j => ?_, fun i j => ?_, fun i j => ?_⟩ <;> simp only [hkdef, neg_neg]
    · rw [hS i j, hS (-i) (-j)]
    · rw [hC, C']
    · ring
  have hg : Inv12 g := by
    refine ⟨fun i j => ?_, fun i j => ?_, fun i j => ?_⟩ <;> simp only [hgdef, neg_neg]
    · rw [hS i j, hS (-i) (-j)]
    · rw [hC, C']
    · rw [abs_sub_comm]
  have g0 : g (0, 0) = 0 := by simp [hgdef]
  -- at a root point, `(i, j)` and `(-i, -j)` have the same coefficient
  have gR : Rt N g = 0 := by
    refine Finset.sum_eq_zero fun p _ => ?_
    split_ifs with hp
    · obtain ⟨i, j⟩ := p
      simp only at hp
      obtain ⟨rfl, _⟩ := hp
      have : h (-(2 * j), -j) = h (2 * j, j) := by
        have h1 := hC (2 * j) j
        have h2 := hC (-j) j
        have h3 := hS (-j) j
        have h4 := hC (-(2 * j)) (-j)
        have h5 := hC j (-j)
        ring_nf at *
        omega
      simp only [hgdef, this, sub_self, abs_zero]
    · rfl
  have e1 := sum_orbits hN hk
  have e2 := line_orbits hN hk
  have e3 := sum_orbits hN hg
  have f1 : ∑ p ∈ hex N, k p = 2 * ∑ p ∈ hex N, h p := by
    have := su_flip N h (fun _ => True) (fun _ _ => Iff.rfl)
    simpa [su] using this
  have f2 := su_flip N h (fun p => p.1 + p.2 = 0) (by intro i j; simp only; omega)
  have k0 : k (0, 0) = 2 * h (0, 0) := by simp [hkdef]; ring
  have par : ∀ a b : ℤ, 2 ∣ |a - b| - (a + b) := by
    intro a b; rcases abs_cases (a - b) with h | h <;> omega
  have m1 : (4 : ℤ) ∣ A N g - A N k := by
    refine su_mod _ _ _ 4 ?_
    rintro ⟨i, j⟩ ⟨hj, _⟩
    simp only at hj; subst hj
    have a1 := hax i
    have a2 := hax (-i)
    simp only [hgdef, hkdef, neg_zero]
    rcases abs_cases (h (i, 0) - h (-i, 0)) with h | h <;> omega
  have m2 : (2 : ℤ) ∣ Ch N g - Ch N k := su_mod _ _ _ 2 fun p _ => par _ _
  have h0 := hax 0
  change (24 : ℤ) ∣ ∑ p ∈ hex N, g p
  change su N k _ = _ at f2
  rw [e3, g0, gR]
  rw [f1, k0] at e1
  rw [f2, k0] at e2
  omega

/-! ### The theorems -/

section
variable {b : L ℤ} {W : M ℤ} (hW : br b - br (inv b) = -(W * D ℤ))
include hW

lemma W_S : mp eS W = W := by
  have h := congrArg (mp eS) hW
  rw [map_sub, br_S, br_S, hW, map_neg, map_mul, D_S] at h
  exact (mul_right_cancel₀ D_ne (neg_injective h)).symm
lemma W_C : mp eC W = W := by
  have h := congrArg (mp eC) hW
  rw [map_sub, br_C, br_C, hW, map_neg, map_mul, D_C] at h
  exact (mul_right_cancel₀ D_ne (neg_injective h)).symm
lemma W_T : mp eT W = W := by
  have h := congrArg (mp eT) hW
  rw [map_sub, br_T, br_T, hW, map_neg, map_mul, D_T] at h
  exact (mul_right_cancel₀ D_ne (neg_injective h)).symm
lemma W_I : mp eI W = W := by
  have h := congrArg (mp eI) hW
  rw [map_sub, br_I, br_I, inv_inv, ← neg_sub, hW, map_neg, map_mul, D_I] at h
  refine (mul_right_cancel₀ D_ne ?_).symm
  linear_combination h

lemma red_hW : br (red b) - br (inv (red b)) = -(red W * D (ZMod 2)) := by
  have h := congrArg red hW
  rwa [map_sub, red_br, red_br, red_inv, map_neg, map_mul, red_D] at h

lemma phi_red_W : phi (red W) = 0 :=
  phi_W (by rw [← red_mp, W_T hW]) (red_hW hW)

/-- Every coefficient of `W` on the axis (origin included) is even. -/
theorem axis_even (k : ℤ) : 2 ∣ W.coeff (k, 0) := by
  have h := congrArg (fun f => f.coeff k) (phi_red_W hW)
  simp only [phi_coeff, red_coeff] at h
  exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ 2).1 (by simpa using h)

/-- The same for `W <u>`. -/
lemma axis_even_h (u : L ℤ) (k : ℤ) : 2 ∣ (W * br u).coeff (k, 0) := by
  have h1 : phi (red (W * br u)) = 0 := by
    rw [map_mul, red_br, phi_br (by rw [← red_mp, W_T hW]), phi_red_W hW, zero_mul, zero_mul]
  have h := congrArg (fun f => f.coeff k) h1
  simp only [phi_coeff, red_coeff] at h
  exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ 2).1 (by simpa using h)

/-- Step 3: on the line `x = y = s`, the value at 1 and the constant term. -/
lemma line_mod (u : L ℤ) :
    (4 : ℤ) ∣ eps (mp eQ (W * br u)) - 3 * (mp eQ (W * br u)).coeff 0 := by
  have hq : red (mp eQ W) = 0 := by rw [red_mp]; exact Q_W (red_hW hW)
  have hev : ∀ n, (2 : ℤ) ∣ (mp eQ W).coeff n := by
    intro n
    have h := congrArg (fun f => f.coeff n) hq
    simp only [red_coeff] at h
    exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ 2).1 (by simpa using h)
  obtain ⟨w, hw⟩ : ∃ w : L ℤ, mp eQ W = w + w := by
    refine ⟨ofCoeff ((mp eQ W).coeff.mapRange (fun c => c / 2) (by simp)), ?_⟩
    ext n
    have := hev n
    simp only [coeff_add, add_apply, Finsupp.mapRange_apply]
    omega
  have hwi : inv w = w := by
    have h : inv (mp eQ W) = mp eQ W := by rw [← Q_I, W_I hW]
    rw [hw, inv, map_add] at h
    ext n
    have := congrArg (fun f => f.coeff n) h
    simp only [coeff_add, add_apply] at this
    change (mp eN w).coeff n = _
    omega
  set f := w * mp eQ (br u) with hf
  have e : mp eQ (W * br u) = f + f := by rw [map_mul, hw, hf]; ring
  have hsym : inv (red f) = red f := by
    have h1 : inv (red w) = red w := by rw [← red_inv, hwi]
    have h2 : red (mp eQ (br u)) = dbl (red u) * dbl (inv (red u)) := by
      rw [red_mp, red_br, Q_br, sq_dbl]
    have h3 : inv (red f) = inv (red w) * (inv (dbl (red u)) * inv (dbl (inv (red u)))) := by
      rw [hf, map_mul, h2, inv, map_mul, map_mul]; rfl
    rw [h3, h1, dbl_inv, dbl_inv, inv_inv, hf, map_mul, h2]; ring
  have h2 := eps_sym f hsym
  have h3 : eps (f + f) = eps f + eps f :=
    Finsupp.sum_add_index' (fun _ => rfl) (fun _ _ _ => rfl)
  rw [e, h3, coeff_add, add_apply]
  omega

end

lemma eps_Q (f : M ℤ) {N : ℤ} (hf : f.coeff.support ⊆ hex N) : eps (mp eQ f) = ∑ p ∈ hex N, f.coeff p := by
  have : eps (mp eQ f) = f.coeff.sum fun _ c => c :=
    Finsupp.sum_mapDomain_index (fun _ => rfl) (fun _ _ _ => rfl)
  rw [this]
  exact Finsupp.sum_of_support_subset _ hf _ (by simp)

lemma coeff_Q (f : M ℤ) {N : ℤ} (hf : f.coeff.support ⊆ hex N) :
    (mp eQ f).coeff 0 = su N (fun p => f.coeff p) (fun p => p.1 + p.2 = 0) := by
  have : (mp eQ f).coeff = f.coeff.sum fun p c => Finsupp.single (eQ p) c := rfl
  rw [this, Finsupp.sum_apply, Finsupp.sum_of_support_subset _ hf _ (by simp), su]
  refine Finset.sum_congr rfl fun p _ => ?_
  simp only [Finsupp.single_apply, eq_comm (a := (0 : ℤ))]; rfl

/-- **Theorem 1.** The sum of the absolute values of the coefficients of `W (<u> - <u°>)` is a multiple of 24. -/
theorem multiple_of_24 (b u : AddMonoidAlgebra ℤ ℤ) (W : AddMonoidAlgebra ℤ (ℤ × ℤ))
    (hW : br b - br (inv b) = -(W * D ℤ)) :
    (24 : ℤ) ∣ ∑ p ∈ (W * (br u - br (inv u))).coeff.support, |(W * (br u - br (inv u))).coeff p| := by
  set h := W * br u with hh
  have hS : mp eS h = h := by rw [hh, map_mul, W_S hW, br_S]
  have hC : mp eC h = h := by rw [hh, map_mul, W_C hW, br_C]
  have hg : W * (br u - br (inv u)) = h - mp eI h := by
    rw [hh, map_mul, W_I hW, br_I]; ring
  have hgc : ∀ p : ℤ × ℤ, (W * (br u - br (inv u))).coeff p = h.coeff p - h.coeff (-p.1, -p.2) := by
    intro p
    have := coeff_mp eI eI_inj h (-p.1, -p.2)
    have e : eI (-p.1, -p.2) = p := by simp [eI]
    rw [e] at this
    rw [hg, ← this]; simp
  obtain ⟨N, hN, hs⟩ := exists_hex (h.coeff.support ∪ (W * (br u - br (inv u))).coeff.support)
  have hs1 := Finset.union_subset_left hs
  have hs2 := Finset.union_subset_right hs
  rw [Finset.sum_subset hs2 (fun p _ hp => by rw [Finsupp.notMem_support_iff.1 hp, abs_zero])]
  simp only [hgc]
  refine count hN (fun p => h.coeff p) ?_ ?_ (axis_even_h hW u) ?_
  · intro i j
    have := coeff_mp eS eS_inj h (i, j)
    rw [hS] at this; exact this
  · intro i j
    have := coeff_mp eC eC_inj h (i, j)
    rw [hC] at this; exact this
  · have := line_mod hW u
    rwa [eps_Q _ hs1, coeff_Q _ hs1] at this

end Six
/-- The numbers of note 29 for a triangle: three integers with sum 0. If the three absolute values are the same
for two triangles, the triangles are the same, up to order and a common sign. -/
theorem same_triangle (a b c p q r : ℤ) (h : a + b + c = 0) (k : p + q + r = 0)
    (ha : a.natAbs = p.natAbs) (hb : b.natAbs = q.natAbs) (hc : c.natAbs = r.natAbs)
    (h0 : a ≠ 0) (h1 : b ≠ 0) (h2 : c ≠ 0) :
    (a = p ∧ b = q ∧ c = r) ∨ (a = -p ∧ b = -q ∧ c = -r) := by
  omega

/-- The last count. `s` short and `l` long unmatched triples on each side. The hypotheses are the results of note 29. -/
theorem at_least_seven (s l : ℕ) (h5 : 5 ≤ l) (h0 : s = 0 → 12 ≤ l) (h1 : ¬ (l = 5 ∧ s = 1)) : 7 ≤ s + l := by
  omega

#print axioms same_triangle
#print axioms at_least_seven
#print axioms Six.axis_even
#print axioms Six.multiple_of_24
