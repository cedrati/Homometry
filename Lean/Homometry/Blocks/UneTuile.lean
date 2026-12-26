/-
Note 24, section 2 : les jumeaux à long milieu plein viennent d'une seule tuile.
Le cœur algébrique de la proposition, dans tout anneau intègre à pgcd muni d'un « miroir » σ (y ↦ 1/y).
Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeur IA : Claude (Anthropic).
-/
import Homometry.Blocks.LongMilieu
import Mathlib.Algebra.GCDMonoid.Basic
import Mathlib.Algebra.Ring.Equiv
import Mathlib.RingTheory.Localization.Ideal
import Mathlib.Algebra.Polynomial.SpecificDegree
import Mathlib.RingTheory.PrincipalIdealDomain
import Mathlib.Algebra.EuclideanDomain.Int
import Mathlib.RingTheory.Polynomial.UniqueFactorization
import Mathlib.RingTheory.UniqueFactorizationDomain.GCDMonoid

namespace LongMilieu

/-- Deux éléments sans facteur commun ayant le même produit avec leur miroir : l'un est le miroir de l'autre, à une unité
près. C'est l'argument « `xx° = zz°` et pgcd 1, donc `z = ±x°` ». -/
theorem miroir_associe {R : Type*} [CommRing R] [IsDomain R] [GCDMonoid R] (σ : R ≃+* R) (hσ : ∀ x, σ (σ x) = x)
    {x z : R} (h : x * σ x = z * σ z) (g : IsUnit (gcd x z)) : ∃ u : Rˣ, σ z = x * u := by
  rw [gcd_isUnit_iff_isRelPrime] at g
  have g' : IsRelPrime (σ z) (σ x) := by
    intro d hz hx
    have a := map_dvd σ hz; have b := map_dvd σ hx
    rw [hσ] at a b
    have := g b a
    simpa using this.map σ
  have d1 : x ∣ σ z := g.dvd_of_dvd_mul_left ⟨σ x, by rw [← h]⟩
  have d2 : σ z ∣ x := g'.dvd_of_dvd_mul_right ⟨z, by rw [h]; ring⟩
  obtain ⟨u, hu⟩ := dvd_dvd_iff_associated.1 ⟨d1, d2⟩
  exact ⟨u, hu.symm⟩

/-- **Une seule tuile.** `α, β` (bouts de `A`) et `γ, δ` (bouts de `B`) vérifient `α β° = γ δ°` et
`αα° + ββ° = γγ° + δδ°`. Alors ou bien `A` et `B` s'écrivent avec une même tuile `b` et son miroir `b°`
(`α = b·m, β = b·u·s, γ = b°·u°·m, δ = b°·s`), ou bien une tuile `a` divise les quatre bouts
(`α = a·fq, β = a·w·r°f°, γ = a·fr, δ = a·w·q°f°`), ce qui est la même situation après un retournement de `B`. -/
theorem une_tuile {R : Type*} [CommRing R] [IsDomain R] [GCDMonoid R] (σ : R ≃+* R) (hσ : ∀ x, σ (σ x) = x)
    {α β γ δ : R} (hα : α ≠ 0) (hγ : γ ≠ 0) (h1 : α * σ β = γ * σ δ)
    (h2 : α * σ α + β * σ β = γ * σ γ + δ * σ δ) :
    (∃ (b m s : R) (u : Rˣ), α = b * m ∧ β = b * (u * s) ∧ γ = σ b * (σ u * m) ∧ δ = σ b * s) ∨
    (∃ (a f q r : R) (w : Rˣ), α = a * (f * q) ∧ β = a * (w * (σ r * σ f)) ∧ γ = a * (f * r) ∧ δ = a * (w * (σ q * σ f))) := by
  obtain ⟨q, r, eq, er, g⟩ := extract_gcd α γ
  set p := gcd α γ
  have hp : p ≠ 0 := fun e => hα (by rw [eq, e, zero_mul])
  have hr : r ≠ 0 := fun e => hγ (by rw [er, e, mul_zero])
  have hq : q ≠ 0 := fun e => hα (by rw [eq, e, mul_zero])
  have g1 := (gcd_isUnit_iff_isRelPrime (a := q) (b := r)).1 g
  -- β° = r t, δ° = q t
  have k : q * σ β = r * σ δ := mul_left_cancel₀ hp (by rw [← mul_assoc, ← eq, h1, er]; ring)
  obtain ⟨t, ht⟩ := g1.symm.dvd_of_dvd_mul_left (y := q) ⟨σ δ, k⟩
  have ht' : σ δ = q * t := mul_left_cancel₀ hr (by rw [← k, ht]; ring)
  have eβ : β = σ r * σ t := by rw [← map_mul, ← ht, hσ]
  have eδ : δ = σ q * σ t := by rw [← map_mul, ← ht', hσ]
  have key : (p * σ p - t * σ t) * (q * σ q - r * σ r) = 0 := by
    rw [← cle]
    have := h2
    rw [ht, ht', eβ, eδ, eq, er, map_mul, map_mul] at this
    linear_combination this
  rcases mul_eq_zero.1 key with k | k
  · -- pp° = tt° : la tuile commune est a
    right
    have k := sub_eq_zero.1 k
    obtain ⟨a, c, ep, et, gc⟩ := extract_gcd p t
    set f := gcd p t
    have hf : f ≠ 0 := fun e => hp (by rw [ep, e, zero_mul])
    have hfσ : σ f ≠ 0 := by simpa using hf
    have k2 : a * σ a = c * σ c := by
      apply mul_left_cancel₀ (mul_ne_zero hf hfσ)
      have k := k
      rw [ep, et, map_mul, map_mul] at k
      linear_combination k
    obtain ⟨w, hw⟩ := miroir_associe σ hσ k2 gc
    refine ⟨a, f, q, r, w, ?_, ?_, ?_, ?_⟩
    · rw [eq, ep]; ring
    · rw [eβ, et, map_mul, hw]; ring
    · rw [er, ep]; ring
    · rw [eδ, et, map_mul, hw]; ring
  · -- qq° = rr° : r est le miroir de q
    left
    have k := sub_eq_zero.1 k
    obtain ⟨u, hu⟩ := miroir_associe σ hσ k g
    have hr' : r = σ q * σ u := by rw [← map_mul, ← hu, hσ]
    refine ⟨q, p, σ t, u, ?_, ?_, ?_, ?_⟩
    · rw [eq]; ring
    · rw [eβ, hu]; ring
    · rw [er, hr']; ring
    · rw [eδ]

/-! ### Les polynômes à exposants de signe quelconque -/
section Laurent
open Polynomial LaurentPolynomial

theorem premier_laurent {q : ℤ[X]} (hq : Prime q) (hX : ¬ q ∣ X) : Prime (toLaurent q) := by
  have I := (Ideal.span_singleton_prime hq.ne_zero).2 hq
  have dj : Disjoint ((Submonoid.powers (X : ℤ[X]) : Submonoid ℤ[X]) : Set ℤ[X]) (Ideal.span {q} : Set ℤ[X]) := by
    rw [Set.disjoint_left]
    rintro _ ⟨k, rfl⟩ hk
    exact hX (hq.dvd_of_dvd_pow (Ideal.mem_span_singleton.1 hk))
  have J := IsLocalization.isPrime_of_isPrime_disjoint (Submonoid.powers (X : ℤ[X])) ℤ[T;T⁻¹] _ I dj
  rw [Ideal.map_span, Set.image_singleton] at J
  have q0 : toLaurent q ≠ 0 := fun h => hq.ne_zero (toLaurent_injective (by rw [h, map_zero]))
  exact (Ideal.span_singleton_prime q0).1 J

theorem unite_T (n : ℤ) : IsUnit (LaurentPolynomial.T n : ℤ[T;T⁻¹]) := isUnit_T n

theorem facteurs_laurent (p : ℤ[X]) (hp : p ≠ 0) :
    ∃ f : Multiset ℤ[T;T⁻¹], (∀ b ∈ f, Prime b) ∧ Associated f.prod (toLaurent p) := by
  induction p using UniqueFactorizationMonoid.induction_on_prime with
  | h₁ => exact (hp rfl).elim
  | h₂ x hx => exact ⟨0, by simp, by simpa using (associated_one_iff_isUnit.2 (hx.map toLaurent)).symm⟩
  | h₃ a q ha hq ih =>
    obtain ⟨f, hf, e⟩ := ih ha
    by_cases hX : q ∣ X
    · refine ⟨f, hf, ?_⟩
      have u : IsUnit (toLaurent q) := by
        have := map_dvd (toLaurent : ℤ[X] →+* ℤ[T;T⁻¹]) hX
        rw [toLaurent_X] at this
        exact isUnit_of_dvd_unit this (unite_T 1)
      rw [map_mul]
      exact (associated_isUnit_mul_right_iff u).2 e
    · refine ⟨toLaurent q ::ₘ f, ?_, ?_⟩
      · intro b hb; rcases Multiset.mem_cons.1 hb with rfl | hb
        · exact premier_laurent hq hX
        · exact hf b hb
      · rw [Multiset.prod_cons, map_mul]; exact e.mul_left _

instance : UniqueFactorizationMonoid ℤ[T;T⁻¹] :=
  UniqueFactorizationMonoid.of_exists_prime_factors fun a ha => by
    obtain ⟨n, p, hp⟩ := LaurentPolynomial.exists_T_pow a
    have p0 : p ≠ 0 := by
      rintro rfl; rw [map_zero] at hp
      exact mul_ne_zero ha (unite_T n).ne_zero hp.symm
    obtain ⟨f, hf, e⟩ := facteurs_laurent p p0
    exact ⟨f, hf, e.trans (by rw [hp]; exact (associated_mul_isUnit_left_iff (unite_T n)).2 (Associated.refl a))⟩

/-- **Une seule tuile**, pour les vrais bouts des figures : `σ = invert` est le miroir `y ↦ 1/y`. -/
theorem une_tuile_laurent {α β γ δ : ℤ[T;T⁻¹]} (hα : α ≠ 0) (hγ : γ ≠ 0) (h1 : α * invert β = γ * invert δ)
    (h2 : α * invert α + β * invert β = γ * invert γ + δ * invert δ) :
    (∃ (b m s : ℤ[T;T⁻¹]) (u : ℤ[T;T⁻¹]ˣ), α = b * m ∧ β = b * (u * s) ∧ γ = invert b * (invert (u : ℤ[T;T⁻¹]) * m) ∧ δ = invert b * s) ∨
    (∃ (a f q r : ℤ[T;T⁻¹]) (w : ℤ[T;T⁻¹]ˣ), α = a * (f * q) ∧ β = a * (w * (invert r * invert f)) ∧
      γ = a * (f * r) ∧ δ = a * (w * (invert q * invert f))) := by
  classical
  letI : GCDMonoid ℤ[T;T⁻¹] := UniqueFactorizationMonoid.toGCDMonoid _
  exact une_tuile (invert : ℤ[T;T⁻¹] ≃ₐ[ℤ] ℤ[T;T⁻¹]).toRingEquiv (fun x => involutive_invert x) hα hγ h1 h2
end Laurent

end LongMilieu
#print axioms LongMilieu.miroir_associe
#print axioms LongMilieu.une_tuile
#print axioms LongMilieu.une_tuile_laurent
