/-
Note 25 : le prix d'un jumeau.
Le « prix » d'un polynôme est sa mesure de Mahler : |coefficient dominant| × produit des max(1, |racine|).
Théorème : si toute irréductible non réciproque de ℤ[X] a un prix ≥ θ (théorème de Smyth, 1971, pris ici comme
hypothèse explicite), alors tout ensemble d'entiers qui a un vrai jumeau a un prix ≥ θ².
Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeur IA : Claude (Anthropic).
-/
import Homometry.SevenTriples.UnJumeau
import Homometry.Blocks.UneTuile
import Mathlib.Analysis.Complex.Norm

namespace Prix
set_option linter.unusedSimpArgs false
set_option linter.deprecated false
open LaurentPolynomial Echelle
open Trois (co co_T)
local notation "τ" => LaurentPolynomial.T
local notation "L" => LaurentPolynomial ℤ

/-! ### Le prix -/
/-- mesure de Mahler, par les racines complexes comptées avec multiplicité -/
noncomputable def prixC (p : Polynomial ℂ) : ℝ := ‖p.leadingCoeff‖ * (p.roots.map fun z => max 1 ‖z‖).prod
noncomputable def prix (p : Polynomial ℤ) : ℝ := prixC (p.map (Int.castRingHom ℂ))

theorem inj : Function.Injective (Int.castRingHom ℂ) := Int.cast_injective

theorem prixC_mul {p q : Polynomial ℂ} (hp : p ≠ 0) (hq : q ≠ 0) : prixC (p * q) = prixC p * prixC q := by
  simp only [prixC, Polynomial.leadingCoeff_mul, Complex.norm_mul, Polynomial.roots_mul (mul_ne_zero hp hq),
    Multiset.map_add, Multiset.prod_add]; ring
theorem prix_mul {p q : Polynomial ℤ} (hp : p ≠ 0) (hq : q ≠ 0) : prix (p * q) = prix p * prix q := by
  rw [prix, Polynomial.map_mul]
  exact prixC_mul ((Polynomial.map_ne_zero_iff inj).2 hp) ((Polynomial.map_ne_zero_iff inj).2 hq)

theorem un_le_prod (s : Multiset ℂ) : 1 ≤ (s.map fun z => max 1 ‖z‖).prod := by
  induction s using Multiset.induction_on with
  | empty => simp
  | cons a s ih =>
    rw [Multiset.map_cons, Multiset.prod_cons]
    exact one_le_mul_of_one_le_of_one_le (le_max_left _ _) ih
theorem un_le_prix {p : Polynomial ℤ} (hp : p ≠ 0) : 1 ≤ prix p := by
  refine one_le_mul_of_one_le_of_one_le ?_ (un_le_prod _)
  rw [Polynomial.leadingCoeff_map_of_injective inj]
  have h : p.leadingCoeff ≠ 0 := Polynomial.leadingCoeff_ne_zero.2 hp
  have : (1 : ℤ) ≤ |p.leadingCoeff| := Int.one_le_abs h
  have e : ‖(Int.castRingHom ℂ) p.leadingCoeff‖ = ((|p.leadingCoeff| : ℤ) : ℝ) := by
    simp [Complex.norm_intCast]
  rw [e]; exact_mod_cast this
theorem prix_X_pow (n : ℕ) : prix (Polynomial.X ^ n) = 1 := by
  simp only [prix, prixC, Polynomial.map_pow, Polynomial.map_X, Polynomial.roots_X_pow]
  have : ‖(1 : ℂ)‖ = 1 := by simpa using Complex.norm_natCast 1
  simp [Multiset.map_nsmul, Multiset.prod_nsmul, this]

/-! ### Symétrie -/
/-- `f` est égal à son miroir, à une unité près -/
def Sym (f : L) : Prop := ∃ u : Lˣ, invert f = f * u
theorem Sym.mul {f g : L} (hf : Sym f) (hg : Sym g) : Sym (f * g) := by
  obtain ⟨u, hu⟩ := hf; obtain ⟨v, hv⟩ := hg
  exact ⟨u * v, by rw [map_mul, hu, hv]; push_cast; ring⟩
theorem Sym.unite {f : L} (hf : IsUnit f) : Sym f := by
  obtain ⟨u, rfl⟩ := hf
  have hi : IsUnit (invert (u : L)) := u.isUnit.map (invert : L ≃ₐ[ℤ] L)
  obtain ⟨v, hv⟩ := hi
  exact ⟨u⁻¹ * v, by rw [← hv]; push_cast; rw [← mul_assoc]; simp⟩

/-- **Théorème de Smyth (1971)**, comme hypothèse : un polynôme irréductible de ℤ[X], de terme constant non nul, qui
n'est pas égal à ± son miroir, a un prix d'au moins θ. Il est vrai pour θ = 1,3247…, racine de θ³ = θ + 1. -/
def Smyth (θ : ℝ) : Prop := ∀ q : Polynomial ℤ, Irreducible q → q.coeff 0 ≠ 0 → q.reverse ≠ q → q.reverse ≠ -q → θ ≤ prix q

theorem prix_irreductible {θ : ℝ} (hS : Smyth θ) {q : Polynomial ℤ} (hq : Irreducible q)
    (ns : ¬ Sym (Polynomial.toLaurent q)) : θ ≤ prix q := by
  have key : Polynomial.toLaurent q.reverse = invert (Polynomial.toLaurent q) * τ q.natDegree := toLaurent_reverse q
  have back : ∀ s : Lˣ, Polynomial.toLaurent q.reverse = Polynomial.toLaurent q * s → False := by
    intro s h
    obtain ⟨t, ht⟩ := isUnit_T (R := ℤ) (q.natDegree : ℤ)
    refine ns ⟨s * t⁻¹, ?_⟩
    rw [key, ← ht] at h
    push_cast
    rw [← mul_assoc, ← h, mul_assoc]; simp
  refine hS q hq ?_ (fun h => back 1 (by rw [h]; simp)) (fun h => back (-1) (by rw [h]; simp))
  intro h0
  have hX : Polynomial.X ∣ q := Polynomial.X_dvd_iff.2 h0
  obtain ⟨r, hr⟩ := hX
  rcases hq.isUnit_or_isUnit hr with h | h
  · exact Polynomial.not_isUnit_X h
  · apply ns; rw [hr, map_mul, Polynomial.toLaurent_X]
    exact Sym.unite ((isUnit_T 1).mul (h.map Polynomial.toLaurent))

/-- Un polynôme non symétrique coûte au moins θ. -/
theorem prix_non_sym {θ : ℝ} (hS : Smyth θ) (h1 : 1 ≤ θ) (f : Polynomial ℤ) (hf : f ≠ 0)
    (ns : ¬ Sym (Polynomial.toLaurent f)) : θ ≤ prix f := by
  induction f using UniqueFactorizationMonoid.induction_on_prime with
  | h₁ => exact (hf rfl).elim
  | h₂ x hx => exact (ns (Sym.unite (hx.map Polynomial.toLaurent))).elim
  | h₃ a q ha hq ih =>
    rw [prix_mul hq.ne_zero ha]
    by_cases sq : Sym (Polynomial.toLaurent q)
    · have sa : ¬ Sym (Polynomial.toLaurent a) := fun h => ns (by rw [map_mul]; exact sq.mul h)
      calc θ ≤ prix a := ih ha sa
        _ ≤ prix q * prix a := le_mul_of_one_le_left (by linarith [un_le_prix ha]) (un_le_prix hq.ne_zero)
    · calc θ ≤ prix q := prix_irreductible hS hq.irreducible sq
        _ ≤ prix q * prix a := le_mul_of_one_le_right (by linarith [un_le_prix hq.ne_zero]) (un_le_prix ha)

/-! ### Un vrai jumeau donne deux morceaux non symétriques -/
/-- `C` est une translatée de `A` ou de son miroir. -/
def Copie (A C : Finset ℤ) : Prop := ∃ k, (∀ x, x ∈ C ↔ x - k ∈ A) ∨ (∀ x, x ∈ C ↔ k - x ∈ A)

theorem unite_monome {w : L} (h : w * invert w = 1) : ∃ k, w = τ k ∨ w = -τ k := by
  have h1 : ∑ i ∈ w.coeff.support, co i w ^ 2 = 1 := by
    rw [← UnJumeau.carres, h, ← T_zero, co_T]; simp
  have nz : ∀ i ∈ w.coeff.support, 1 ≤ co i w ^ 2 := fun i hi => by
    have : co i w ≠ 0 := Finsupp.mem_support_iff.1 hi
    have : 0 < co i w ^ 2 := by positivity
    omega
  have c := Finset.card_nsmul_le_sum _ _ _ nz
  rw [h1] at c
  have ne : w.coeff.support.card ≠ 0 := by
    intro e; rw [Finset.card_eq_zero] at e; rw [e] at h1; simp at h1
  have c1 : w.coeff.support.card = 1 := by simp at c; omega
  obtain ⟨k, hk⟩ := Finset.card_eq_one.1 c1
  have e := UnJumeau.ecrire w
  rw [hk, Finset.sum_singleton] at e
  rw [hk, Finset.sum_singleton] at h1
  refine ⟨k, ?_⟩
  rcases (show co k w = 1 ∨ co k w = -1 from by
      have : (co k w - 1) * (co k w + 1) = 0 := by linear_combination h1
      rcases mul_eq_zero.1 this with h | h <;> omega) with h | h
  · left; rw [e, h, one_smul]
  · right; rw [e, h, neg_one_smul]

theorem copie_de_unite {A C : Finset ℤ} (hC : 0 < C.card) (hA : 0 < A.card) (hom : pol C * lop C = pol A * lop A)
    (h : (∃ w : L, pol C = w * pol A) ∨ ∃ w : L, pol C = w * lop A) : Copie A C := by
  have ii : ∀ X : L, invert (invert X) = X := fun X => involutive_invert X
  have a0 : pol A ≠ 0 := by
    intro e; have := UnJumeau.aug_pol A; rw [e, map_zero] at this; omega
  have a0' : lop A ≠ 0 := by
    intro e; have := UnJumeau.aug_lop A; rw [e, map_zero] at this; omega
  rcases h with ⟨w, hw⟩ | ⟨w, hw⟩
  · have hu : w * invert w = 1 := by
      apply mul_right_cancel₀ (mul_ne_zero a0 a0')
      rw [UnJumeau.lop_inv C, hw, map_mul, ← UnJumeau.lop_inv] at hom; linear_combination hom
    obtain ⟨k, e | e⟩ := unite_monome hu
    · exact ⟨k, Or.inl (UnJumeau.copie (by rw [hw, e]))⟩
    · exact (UnJumeau.sans_signe hC k _ (UnJumeau.aug_pol A) (by rw [hw, e]; ring)).elim
  · have hu : w * invert w = 1 := by
      apply mul_right_cancel₀ (mul_ne_zero a0 a0')
      rw [UnJumeau.lop_inv C, hw, map_mul, UnJumeau.lop_inv A, ii] at hom
      rw [UnJumeau.lop_inv A]; linear_combination hom
    obtain ⟨k, e | e⟩ := unite_monome hu
    · exact ⟨k, Or.inr (UnJumeau.copie_miroir (by rw [hw, e]))⟩
    · exact (UnJumeau.sans_signe hC k _ (UnJumeau.aug_lop A) (by rw [hw, e]; ring)).elim

/-- Un vrai jumeau coupe `A` en deux facteurs non symétriques. -/
theorem deux_morceaux {A C : Finset ℤ} (hA : 0 < A.card) (hC : 0 < C.card) (hom : pol C * lop C = pol A * lop A)
    (hne : ¬ Copie A C) : ∃ p q : L, pol A = p * q ∧ ¬ Sym p ∧ ¬ Sym q := by
  classical
  letI : GCDMonoid L := UniqueFactorizationMonoid.toGCDMonoid _
  have ii : ∀ X : L, invert (invert X) = X := fun X => involutive_invert X
  obtain ⟨q, r, eq, er, g⟩ := extract_gcd (pol A) (pol C)
  set p := gcd (pol A) (pol C)
  have a0 : pol A ≠ 0 := by
    intro e; have := UnJumeau.aug_pol A; rw [e, map_zero] at this; omega
  have hp : p ≠ 0 := fun e => a0 (by rw [eq, e, zero_mul])
  have hp' : invert p ≠ 0 := by simpa using hp
  have k : q * invert q = r * invert r := by
    apply mul_left_cancel₀ (mul_ne_zero hp hp')
    rw [UnJumeau.lop_inv, UnJumeau.lop_inv, eq, er, map_mul, map_mul] at hom; linear_combination -hom
  obtain ⟨u, hu⟩ := LongMilieu.miroir_associe (invert : L ≃ₐ[ℤ] L).toRingEquiv (fun x => involutive_invert x) k g
  have hu : invert r = q * u := hu
  have hr : r = invert q * invert (u : L) := by rw [← map_mul, ← hu, ii]
  refine ⟨p, q, eq, ?_, ?_⟩
  · rintro ⟨v, hv⟩
    apply hne; apply copie_de_unite hC hA hom; right
    refine ⟨((v⁻¹ : Lˣ) : L) * invert (u : L), ?_⟩
    rw [er, hr, UnJumeau.lop_inv, eq, map_mul, hv]
    have : ((v⁻¹ : Lˣ) : L) * (v : L) = 1 := by simp
    linear_combination -(p * invert q * invert (u : L)) * this
  · rintro ⟨v, hv⟩
    apply hne; apply copie_de_unite hC hA hom; left
    exact ⟨(v : L) * invert (u : L), by rw [er, hr, eq, hv]; ring⟩

/-- le polynôme d'un ensemble d'entiers positifs ou nuls -/
noncomputable def poly (A : Finset ℤ) : Polynomial ℤ := ∑ a ∈ A, Polynomial.X ^ a.toNat
theorem poly_laurent {A : Finset ℤ} (h0 : ∀ a ∈ A, 0 ≤ a) : Polynomial.toLaurent (poly A) = pol A := by
  rw [poly, map_sum, pol]
  exact Finset.sum_congr rfl fun a ha => by rw [Polynomial.toLaurent_X_pow, Int.toNat_of_nonneg (h0 a ha)]

/-- **Le prix d'un jumeau.** Si `A` a un vrai jumeau `C` (même taille, mêmes distances, ni translaté ni retourné),
alors le prix de `A` est au moins `θ²`. -/
theorem prix_jumeau {θ : ℝ} (hS : Smyth θ) (h1 : 1 ≤ θ) (A C : Finset ℤ) (h0 : ∀ a ∈ A, 0 ≤ a)
    (hc : C.card = A.card) (hd : Trois.distances C = Trois.distances A) (hne : ¬ Copie A C) : θ ^ 2 ≤ prix (poly A) := by
  have hA : 0 < A.card := by
    rcases Nat.eq_zero_or_pos A.card with h | h
    · exfalso; apply hne
      have hC := hc.trans h
      rw [Finset.card_eq_zero] at h hC
      exact ⟨0, Or.inl (by simp [h, hC])⟩
    · exact h
  have hom : pol C * lop C = pol A * lop A := by
    rw [pol_sort, lop_sort, pol_sort, lop_sort]; exact Trois.autoc_dist hd (by simpa using hc)
  obtain ⟨p, q, e, np, nq⟩ := deux_morceaux hA (by omega) hom hne
  obtain ⟨n, p', hp'⟩ := LaurentPolynomial.exists_T_pow p
  obtain ⟨m, q', hq'⟩ := LaurentPolynomial.exists_T_pow q
  have sT : ∀ (f : L) (k : ℕ), Sym (f * τ k) → Sym f := by
    intro f k h
    have := h.mul (Sym.unite (isUnit_T (R := ℤ) (-(k : ℤ))))
    rwa [mul_assoc, ← T_add, add_neg_cancel, T_zero, mul_one] at this
  have np' : ¬ Sym (Polynomial.toLaurent p') := fun h => np (sT p n (by rwa [← hp']))
  have nq' : ¬ Sym (Polynomial.toLaurent q') := fun h => nq (sT q m (by rwa [← hq']))
  have z : ¬ ¬ Sym (0 : L) := by simp only [not_not]; exact ⟨1, by simp⟩
  have p0 : p' ≠ 0 := fun h => z (by rwa [h, map_zero] at np')
  have q0 : q' ≠ 0 := fun h => z (by rwa [h, map_zero] at nq')
  have E : poly A * Polynomial.X ^ (n + m) = p' * q' := by
    apply Polynomial.toLaurent_injective
    rw [map_mul, map_mul, poly_laurent h0, hp', hq', Polynomial.toLaurent_X_pow, e]; push_cast; rw [T_add]; ring
  have A0 : poly A ≠ 0 := fun h => mul_ne_zero p0 q0 (by rw [← E, h, zero_mul])
  have F : prix (poly A) = prix p' * prix q' := by
    rw [← prix_mul p0 q0, ← E, prix_mul A0 (pow_ne_zero _ Polynomial.X_ne_zero), prix_X_pow, mul_one]
  rw [F, sq]
  exact mul_le_mul (prix_non_sym hS h1 p' p0 np') (prix_non_sym hS h1 q' q0 nq') (by linarith) (by linarith [un_le_prix p0])

/-- **Le test.** Sous `θ²`, les distances suffisent : pas de vrai jumeau. -/
theorem distances_suffisent {θ : ℝ} (hS : Smyth θ) (h1 : 1 ≤ θ) (A C : Finset ℤ) (h0 : ∀ a ∈ A, 0 ≤ a)
    (hc : C.card = A.card) (hd : Trois.distances C = Trois.distances A) (hp : prix (poly A) < θ ^ 2) : Copie A C := by
  by_contra h; exact absurd (prix_jumeau hS h1 A C h0 hc hd h) (not_le.2 hp)

end Prix
#print axioms Prix.prix_jumeau
#print axioms Prix.distances_suffisent
