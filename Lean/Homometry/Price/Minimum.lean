/-
Note 25, suite : le minimum θ² est atteint, avec θ = ρ, le nombre plastique (ρ³ = ρ + 1).
Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeur IA : Claude (Anthropic).
-/
import Homometry.Price.Prix
import Mathlib.Analysis.SpecialFunctions.Complex.Log

namespace Prix
open Polynomial

theorem prixC_lin (a : ℂ) : prixC (X - C a) = max 1 ‖a‖ := by simp [prixC]
theorem lin_ne (a : ℂ) : (X - C a : ℂ[X]) ≠ 0 := X_sub_C_ne_zero a
theorem prixC_trois (a b c : ℂ) :
    prixC ((X - C a) * (X - C b) * (X - C c)) = max 1 ‖a‖ * max 1 ‖b‖ * max 1 ‖c‖ := by
  rw [prixC_mul (mul_ne_zero (lin_ne a) (lin_ne b)) (lin_ne c), prixC_mul (lin_ne a) (lin_ne b), prixC_lin, prixC_lin, prixC_lin]

/-- une racine cubique de l'unité -/
theorem omega : ∃ w : ℂ, w ^ 2 + w + 1 = 0 ∧ ‖w‖ = 1 := by
  have h3 : ((Real.sqrt 3 : ℝ) : ℂ) ^ 2 = 3 := by
    rw [← Complex.ofReal_pow, Real.sq_sqrt (by norm_num)]; norm_num
  have e : ((-1 + (Real.sqrt 3 : ℝ) * Complex.I) / 2 : ℂ) ^ 2 + (-1 + (Real.sqrt 3 : ℝ) * Complex.I) / 2 + 1 = 0 := by
    linear_combination (1 / 4 : ℂ) * h3 * Complex.I ^ 2 + (3 / 4 : ℂ) * Complex.I_sq
  refine ⟨_, e, ?_⟩
  set w : ℂ := (-1 + (Real.sqrt 3 : ℝ) * Complex.I) / 2
  have : w ^ 3 = 1 := by linear_combination (w - 1) * e
  have h : ‖w‖ ^ 3 = 1 := by rw [← norm_pow, this, norm_one]
  exact (pow_eq_one_iff_of_nonneg (norm_nonneg _) (by norm_num)).1 h

/-- agrandir par 3 ne change pas le prix (facteur par facteur) -/
theorem prixC_cube (a : ℂ) : prixC (X ^ 3 - C a) = max 1 ‖a‖ := by
  obtain ⟨s, rfl⟩ : ∃ s : ℂ, s ^ 3 = a := by
    by_cases h : a = 0
    · exact ⟨0, by simp [h]⟩
    · refine ⟨Complex.exp (Complex.log a / 3), ?_⟩
      rw [← Complex.exp_natCast_mul]; push_cast
      rw [mul_div_cancel₀ _ (by norm_num : (3 : ℂ) ≠ 0), Complex.exp_log h]
  obtain ⟨w, hw, nw⟩ := omega
  have hw' : (C w : ℂ[X]) ^ 2 + C w + 1 = 0 := by rw [← C_pow, ← C_add, ← C_1, ← C_add, hw, C_0]
  have e : (X ^ 3 - C (s ^ 3) : ℂ[X]) = (X - C s) * (X - C (w * s)) * (X - C (w ^ 2 * s)) := by
    simp only [C_mul, C_pow]
    linear_combination (X ^ 2 * C s - X * C s ^ 2 * C w + C s ^ 3 * (C w - 1)) * hw'
  rw [e, prixC_trois, norm_mul, norm_mul, norm_pow, norm_pow, nw]
  simp only [one_pow, one_mul]
  rcases le_total ‖s‖ 1 with h | h
  · rw [max_eq_left h, max_eq_left (pow_le_one₀ (norm_nonneg _) h)]; norm_num
  · rw [max_eq_right h, max_eq_right (one_le_pow₀ h)]; ring

/-- un bloc plein est gratuit -/
theorem prix_bloc (n : ℕ) : prix (∑ i ∈ Finset.range (n + 1), X ^ i) = 1 := by
  have mo : (∑ i ∈ Finset.range (n + 1), (X : ℂ[X]) ^ i).Monic := monic_geom_sum_X (Nat.succ_ne_zero n)
  have e : (∑ i ∈ Finset.range (n + 1), (X : ℤ[X]) ^ i).map (Int.castRingHom ℂ) = ∑ i ∈ Finset.range (n + 1), X ^ i := by
    simp [Polynomial.map_sum]
  rw [prix, prixC, e, mo.leadingCoeff, norm_one, one_mul]
  apply Multiset.prod_eq_one
  intro x hx
  obtain ⟨z, hz, rfl⟩ := Multiset.mem_map.1 hx
  have r : ∑ i ∈ Finset.range (n + 1), z ^ i = 0 := by
    have := (mem_roots'.1 hz).2
    simpa [IsRoot, eval_finsetSum] using this
  have p : z ^ (n + 1) = 1 := by
    have := geom_sum_mul z (n + 1); rw [r, zero_mul] at this; exact (sub_eq_zero.1 this.symm)
  have q : ‖z‖ ^ (n + 1) = 1 := by rw [← norm_pow, p, norm_one]
  rw [(pow_eq_one_iff_of_nonneg (norm_nonneg _) (Nat.succ_ne_zero n)).1 q, max_self]

/-- la tuile `1 − y² + y³` -/
noncomputable def tuile : ℤ[X] := X ^ 3 - X ^ 2 + 1
/-- la même, agrandie par 3 -/
noncomputable def tuile3 : ℤ[X] := X ^ 9 - X ^ 6 + 1

variable {ρ : ℝ}
/-- les trois racines de la tuile -/
theorem racines (h : ρ ^ 3 = ρ + 1) (h1 : 1 ≤ ρ) : ∃ a b c : ℂ, ‖a‖ ≤ 1 ∧ ‖b‖ ^ 2 = ρ ∧ ‖c‖ ^ 2 = ρ ∧
    a + b + c = 1 ∧ a * b + a * c + b * c = 0 ∧ a * b * c = -1 := by
  have h2 : ρ < 2 := by nlinarith [sq_nonneg ρ, sq_nonneg (ρ - 1)]
  have hv : 0 ≤ ρ * (3 - ρ) := mul_nonneg (by linarith) (by linarith)
  set v := Real.sqrt (ρ * (3 - ρ)) with hvd
  have v2 : v ^ 2 = ρ * (3 - ρ) := Real.sq_sqrt hv
  have v2c : (v : ℂ) ^ 2 = ρ * (3 - ρ) := by exact_mod_cast congrArg (fun t : ℝ => (t : ℂ)) v2
  have hc : (ρ : ℂ) ^ 3 = ρ + 1 := by exact_mod_cast congrArg (fun t : ℝ => (t : ℂ)) h
  have n : ∀ t : ℝ, t ^ 2 = v ^ 2 → ‖((ρ ^ 2 / 2 : ℝ) + (t / 2 : ℝ) * Complex.I : ℂ)‖ ^ 2 = ρ := by
    intro t ht
    rw [Complex.norm_add_mul_I, Real.sq_sqrt (by positivity)]
    nlinarith [congrArg (· * ρ) h]
  refine ⟨((1 - ρ ^ 2 : ℝ) : ℂ), _, _, ?_, n v rfl, n (-v) (by ring), ?_, ?_, ?_⟩
  · rw [Complex.norm_real, Real.norm_eq_abs, abs_le]
    constructor
    · by_contra hh
      nlinarith
    · nlinarith
  · push_cast; ring
  · push_cast
    linear_combination (-(v : ℂ) ^ 2 / 4) * Complex.I_sq + (1 / 4 : ℂ) * v2c + (-(3 / 4 : ℂ) * ρ) * hc
  · push_cast
    linear_combination (-(1 - (ρ : ℂ) ^ 2) * (v : ℂ) ^ 2 / 4) * Complex.I_sq + ((1 - (ρ : ℂ) ^ 2) / 4) * v2c
      + (-((ρ : ℂ) ^ 3) / 4 + 1 / 4 * ρ - 1) * hc

theorem mm {b c : ℝ} (h1 : 1 ≤ ρ) (hb0 : 0 ≤ b) (hc0 : 0 ≤ c) (hb : b ^ 2 = ρ) (hc : c ^ 2 = ρ) : max 1 b * max 1 c = ρ := by
  have e : b = c := by rw [← abs_of_nonneg hb0, ← abs_of_nonneg hc0]; exact sq_eq_sq_iff_abs_eq_abs _ _ |>.1 (hb.trans hc.symm)
  have : 1 ≤ b := by by_contra hh; nlinarith
  rw [← e, max_eq_right this, ← sq, hb]

/-- **Le prix de la tuile est le nombre plastique.** -/
theorem prix_tuile (h : ρ ^ 3 = ρ + 1) (h1 : 1 ≤ ρ) : prix tuile = ρ := by
  obtain ⟨a, b, c, na, nb, nc, s1, s2, s3⟩ := racines h h1
  have e : tuile.map (Int.castRingHom ℂ) = (X - C a) * (X - C b) * (X - C c) := by
    have t1 : (C a + C b + C c : ℂ[X]) = 1 := by rw [← C_add, ← C_add, s1, C_1]
    have t2 : (C a * C b + C a * C c + C b * C c : ℂ[X]) = 0 := by simp only [← C_mul, ← C_add]; rw [s2, C_0]
    have t3 : (C a * C b * C c : ℂ[X]) = -1 := by simp only [← C_mul]; rw [s3, C_neg, C_1]
    simp only [tuile, Polynomial.map_add, Polynomial.map_sub, Polynomial.map_pow, map_X, Polynomial.map_one]
    linear_combination X ^ 2 * t1 - X * t2 + t3
  rw [prix, e, prixC_trois, max_eq_left na, one_mul, mm h1 (norm_nonneg _) (norm_nonneg _) nb nc]

theorem prix_tuile3 (h : ρ ^ 3 = ρ + 1) (h1 : 1 ≤ ρ) : prix tuile3 = ρ := by
  obtain ⟨a, b, c, na, nb, nc, s1, s2, s3⟩ := racines h h1
  have e : tuile3.map (Int.castRingHom ℂ) = (X ^ 3 - C a) * (X ^ 3 - C b) * (X ^ 3 - C c) := by
    have t1 : (C a + C b + C c : ℂ[X]) = 1 := by rw [← C_add, ← C_add, s1, C_1]
    have t2 : (C a * C b + C a * C c + C b * C c : ℂ[X]) = 0 := by simp only [← C_mul, ← C_add]; rw [s2, C_0]
    have t3 : (C a * C b * C c : ℂ[X]) = -1 := by simp only [← C_mul]; rw [s3, C_neg, C_1]
    simp only [tuile3, Polynomial.map_add, Polynomial.map_sub, Polynomial.map_pow, map_X, Polynomial.map_one]
    linear_combination X ^ 6 * t1 - X ^ 3 * t2 + t3
  have nz : ∀ a : ℂ, (X ^ 3 - C a : ℂ[X]) ≠ 0 := fun a => X_pow_sub_C_ne_zero (by norm_num) a
  rw [prix, e, prixC_mul (mul_ne_zero (nz a) (nz b)) (nz c), prixC_mul (nz a) (nz b), prixC_cube, prixC_cube, prixC_cube,
    max_eq_left na, one_mul, mm h1 (norm_nonneg _) (norm_nonneg _) nb nc]

theorem tuile_ne : tuile ≠ 0 := fun h => by simpa [tuile] using congrArg (eval 0) h
theorem tuile3_ne : tuile3 ≠ 0 := fun h => by simpa [tuile3] using congrArg (eval 0) h

/-- tuile × tuile agrandie × bloc plein : prix ρ², quelle que soit la longueur du bloc -/
theorem prix_modele (h : ρ ^ 3 = ρ + 1) (h1 : 1 ≤ ρ) (n : ℕ) :
    prix (tuile * tuile3 * ∑ i ∈ Finset.range (n + 1), X ^ i) = ρ ^ 2 := by
  have b0 : (∑ i ∈ Finset.range (n + 1), (X : ℤ[X]) ^ i) ≠ 0 := (monic_geom_sum_X (Nat.succ_ne_zero n)).ne_zero
  rw [prix_mul (mul_ne_zero tuile_ne tuile3_ne) b0, prix_mul tuile_ne tuile3_ne, prix_tuile h h1, prix_tuile3 h h1, prix_bloc, mul_one, sq]

/-- un exemple à 9 points : le bloc plein a 9 cases -/
def A₉ : Finset ℤ := {0, 1, 3, 4, 5, 8, 15, 16, 20}
def C₉ : Finset ℤ := {0, 1, 5, 12, 13, 15, 16, 17, 20}

theorem pas_copie : ¬ Copie A₉ C₉ := by
  rintro ⟨k, h | h⟩
  · have a := h 0; have b := h k; have c := h 3
    simp [A₉, C₉] at a b c
    have : k = 0 := by omega
    subst this; simp at c
  · have a := h 20; have b := h k; have c := h 19
    simp [A₉, C₉] at a b c
    omega

theorem tri {A : Finset ℤ} (l : List ℤ) (e : A = l.toFinset) (n : l.Nodup) (p : l.Pairwise (· ≤ ·)) :
    A.sort (· ≤ ·) = l := by rw [e]; exact (List.toFinset_sort _ n).2 p
theorem memes_distances : Trois.distances C₉ = Trois.distances A₉ := by
  unfold Trois.distances
  rw [tri (A := C₉) [0, 1, 5, 12, 13, 15, 16, 17, 20] (by decide) (by decide) (by decide),
    tri (A := A₉) [0, 1, 3, 4, 5, 8, 15, 16, 20] (by decide) (by decide) (by decide)]
  decide +kernel

/-- **Le minimum est atteint** : deux ensembles de 9 points, mêmes distances, pas copies, et prix exactement ρ². -/
theorem minimum_atteint (h : ρ ^ 3 = ρ + 1) (h1 : 1 ≤ ρ) :
    C₉.card = A₉.card ∧ Trois.distances C₉ = Trois.distances A₉ ∧ ¬ Copie A₉ C₉ ∧ prix (poly A₉) = ρ ^ 2 := by
  refine ⟨by decide, memes_distances, pas_copie, ?_⟩
  rw [← prix_modele h h1 8]; congr 1
  simp [poly, A₉, tuile, tuile3, Finset.sum_range_succ]; ring

/-- Le prix minimal d'un jumeau est ρ² : borne (avec Smyth) et égalité. -/
theorem prix_minimal (h : ρ ^ 3 = ρ + 1) (h1 : 1 ≤ ρ) (hS : Smyth ρ) :
    (∀ A C : Finset ℤ, (∀ a ∈ A, 0 ≤ a) → C.card = A.card → Trois.distances C = Trois.distances A → ¬ Copie A C →
      ρ ^ 2 ≤ prix (poly A)) ∧
    ∃ A C : Finset ℤ, (∀ a ∈ A, 0 ≤ a) ∧ C.card = A.card ∧ Trois.distances C = Trois.distances A ∧ ¬ Copie A C ∧
      prix (poly A) = ρ ^ 2 :=
  ⟨prix_jumeau hS h1, A₉, C₉, by decide, (minimum_atteint h h1)⟩

/-- La tuile s'annule en −1/ρ. -/
theorem racine_plastique (h : ρ ^ 3 = ρ + 1) (h1 : 1 ≤ ρ) : 1 - (-1 / ρ) ^ 2 + (-1 / ρ) ^ 3 = 0 := by
  have : ρ ≠ 0 := by linarith
  field_simp; linear_combination h

/-- Filtre passe-tout, sans division : les deux jumeaux de la famille ne diffèrent que par le miroir de la tuile. -/
theorem passe_tout {n : ℤ} (hn : 10 ≤ n) : UnJumeau.P * Echelle.pol (UnJumeau.B n) = UnJumeau.P' * Echelle.pol (UnJumeau.A n) := by
  rw [UnJumeau.A_PQ hn, UnJumeau.B_PQ hn]; ring
end Prix
#print axioms Prix.prix_jumeau
#print axioms Prix.prix_minimal
#print axioms Prix.minimum_atteint
#print axioms Prix.racine_plastique
#print axioms Prix.passe_tout
