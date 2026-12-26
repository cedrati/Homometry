/-
Note 24, sections 4 et 6 : tout se lit sur les bords.
`G u v` est le polynôme v(xy)u(x)u(y) + u(xy)v(x)v(y), vu comme polynôme en y à coefficients dans K[x].
Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeur IA : Claude (Anthropic).
-/
import Homometry.Blocks.LongMilieu
import Mathlib.Tactic.ComputeDegree

namespace LongMilieu
open Polynomial
variable {K : Type*} [CommRing K]

noncomputable def G (u v : K[X]) : K[X][X] :=
  (v.map C).comp (C X * X) * C u * u.map C + (u.map C).comp (C X * X) * C v * v.map C

/-- Le bord du bas : en `y = 0`, `G` vaut `u₀v₀(u + v)`. -/
theorem G_bas (u v : K[X]) : (G u v).coeff 0 = C (u.coeff 0 * v.coeff 0) * (u + v) := by
  simp only [G, coeff_add, mul_coeff_zero, comp_C_mul_X_coeff, coeff_map, coeff_C_zero, pow_zero, C_mul]; ring

/-- Le bord du haut. -/
theorem G_haut (u v : K[X]) : (G u v).coeff (u.natDegree + v.natDegree) =
    C (u.leadingCoeff * v.leadingCoeff) * (X ^ v.natDegree * u + X ^ u.natDegree * v) := by
  have dc : ∀ w : K[X], ((w.map C).comp (C (X : K[X]) * X)).natDegree ≤ w.natDegree := fun w => by
    rw [natDegree_le_iff_coeff_eq_zero]; intro n hn
    rw [comp_C_mul_X_coeff, coeff_map, coeff_eq_zero_of_natDegree_lt hn]; simp
  have dm : ∀ w : K[X], (w.map (C : K →+* K[X])).natDegree ≤ w.natDegree := fun w => natDegree_map_le
  have t : ∀ a b : K[X], ((a.map C).comp (C X * X) * C b * b.map C).coeff (a.natDegree + b.natDegree)
      = C (a.leadingCoeff * b.leadingCoeff) * (X ^ a.natDegree * b) := by
    intro a b
    have h1 : ((a.map C).comp (C X * X) * C b).natDegree ≤ a.natDegree := (natDegree_mul_C_le _ _).trans (dc a)
    rw [coeff_mul_add_eq_of_natDegree_le h1 (dm b), coeff_mul_C, comp_C_mul_X_coeff, coeff_map, coeff_map, C_mul]
    simp only [leadingCoeff]; ring
  rw [G, coeff_add, add_comm u.natDegree, t v u, add_comm v.natDegree, t u v, mul_comm u.leadingCoeff]
  simp only [C_mul]; ring

/-- **`l = 0` est impossible** (section 4) : si `G = 0`, alors `v = −u`, donc le milieu est symétrique.
Sur `ℤ/2`, c'est l'argument qui élimine les solutions « doublées ». -/
theorem G_nul [IsDomain K] {u v : K[X]} (hu : u.coeff 0 ≠ 0) (hv : v.coeff 0 ≠ 0) (h : G u v = 0) : v = -u := by
  have := G_bas u v
  rw [h, coeff_zero] at this
  rcases mul_eq_zero.1 this.symm with k | k
  · exact (mul_ne_zero hu hv (C_eq_zero.1 k)).elim
  · linear_combination k

theorem G_oppose (u : K[X]) : G u (-u) = 0 := by
  simp only [G, Polynomial.map_neg, neg_comp, C_neg]; ring

/-- `(1 − x³)(1 − y³)(x³ + y³)`, le facteur trouvé pour le troisième candidat -/
noncomputable def T₀ : ℤ[X][X] := C (1 - X ^ 3) * (1 - X ^ 3) * (C (X ^ 3) + X ^ 3)
theorem T₀_eq : T₀ = C (X ^ 3 - X ^ 6) + C (1 - 2 * X ^ 3 + X ^ 6) * X ^ 3 - C (1 - X ^ 3) * X ^ 6 := by
  simp only [T₀, C_sub, C_add, C_mul, C_1, C_pow]
  rw [show (C (2 : ℤ[X]) : ℤ[X][X]) = 2 from rfl]; ring
theorem T₀_coeff (n : ℕ) : T₀.coeff n = (if n = 0 then X ^ 3 - X ^ 6 else 0) + (if n = 3 then 1 - 2 * X ^ 3 + X ^ 6 else 0)
    - (if n = 6 then 1 - X ^ 3 else 0) := by
  rw [T₀_eq, coeff_sub, coeff_add, coeff_C, coeff_C_mul_X_pow, coeff_C_mul_X_pow]

theorem u_six (ε ε' : ℤ) (u : ℤ[X]) (h : (1 - X ^ 6) * u = (1 - X ^ 3) * (C ε' - C ε * X ^ 9)) :
    u = C ε' * (1 - X ^ 3 + X ^ 6) ∧ ε = -ε' := by
  have h3 : (1 - X ^ 3 : ℤ[X]) ≠ 0 := by
    intro e; have := congrArg (eval 2) e; norm_num at this
  have k2 : (1 + X ^ 3) * u = C ε' - C ε * X ^ 9 := mul_left_cancel₀ h3 (by rw [← h]; ring)
  have e1 := congrArg (eval (-1)) k2
  norm_num at e1
  have hε : ε = -ε' := by linarith
  refine ⟨?_, hε⟩
  have h1 : (1 + X ^ 3 : ℤ[X]) ≠ 0 := by
    intro e; have := congrArg (eval 1) e; norm_num at this
  apply mul_left_cancel₀ h1
  rw [hε, C_neg] at k2
  linear_combination k2

/-- **Section 6.** Si `G = ±(1 − x³)(1 − y³)(x³ + y³)`, avec `u₀, v₀` et les coefficients dominants égaux à ±1, alors
`{u, v} = {c, −c(1 − y³ + y⁶)}` avec `c = ±1` : c'est le milieu de la famille. -/
theorem milieu_famille {u v : ℤ[X]} {c : ℤ} (hc : c = 1 ∨ c = -1) (h : G u v = C (C c) * T₀)
    (h0 : u.coeff 0 * v.coeff 0 = 1 ∨ u.coeff 0 * v.coeff 0 = -1)
    (hl : u.leadingCoeff * v.leadingCoeff = 1 ∨ u.leadingCoeff * v.leadingCoeff = -1) :
    ∃ e : ℤ, (e = 1 ∨ e = -1) ∧
      ((u = C e ∧ v = -(C e * (1 - X ^ 3 + X ^ 6))) ∨ (v = C e ∧ u = -(C e * (1 - X ^ 3 + X ^ 6)))) := by
  have u0 : u.coeff 0 ≠ 0 := by rintro e; rw [e] at h0; omega
  have v0 : v.coeff 0 ≠ 0 := by rintro e; rw [e] at h0; omega
  -- bord du bas
  have bas := G_bas u v
  rw [h, coeff_C_mul, T₀_coeff] at bas
  simp only [if_pos rfl, ite_true, show (0 : ℕ) ≠ 3 by norm_num, show (0 : ℕ) ≠ 6 by norm_num, if_false, add_zero, sub_zero] at bas
  obtain ⟨ε, hε, hv⟩ : ∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧ v = -u + C ε * (X ^ 3 - X ^ 6) := by
    rcases h0 with e | e <;> rw [e] at bas
    · exact ⟨c, hc, by simp only [C_1, one_mul] at bas; linear_combination -bas⟩
    · refine ⟨-c, by omega, ?_⟩
      simp only [C_neg, C_1] at bas ⊢; linear_combination bas
  have hG : G u v ≠ 0 := by
    intro e; have := G_nul u0 v0 e
    rw [this] at hv
    have := congrArg (eval 2) (show C ε * (X ^ 3 - X ^ 6 : ℤ[X]) = 0 by linear_combination -hv)
    simp only [eval_mul, eval_C, eval_sub, eval_pow, eval_X] at this; norm_num at this; omega
  -- le coefficient du haut ne s'annule pas
  set du := u.natDegree; set dv := v.natDegree
  have hlu : u.leadingCoeff ≠ 0 := by rintro e; rw [e] at hl; omega
  have hlv : v.leadingCoeff ≠ 0 := by rintro e; rw [e] at hl; omega
  have top : X ^ dv * u + X ^ du * v ≠ 0 := by
    intro e
    have c1 := congrArg (fun q : ℤ[X] => q.coeff dv) e
    have c2 := congrArg (fun q : ℤ[X] => q.coeff du) e
    simp only [coeff_add, coeff_X_pow_mul', coeff_zero, le_refl, if_true, Nat.sub_self] at c1 c2
    have hd : du = dv := by
      by_contra hne
      rcases lt_or_gt_of_ne hne with l | l
      · rw [if_neg (by omega)] at c2; simp at c2; exact v0 (by linarith [c2])
      · rw [if_neg (by omega)] at c1; simp at c1; exact u0 (by linarith [c1])
    rw [hd] at e
    have e2 : X ^ dv * (u + v) = 0 := by linear_combination e
    rcases mul_eq_zero.1 e2 with k | k
    · exact pow_ne_zero _ X_ne_zero k
    · exact hG (by rw [show v = -u by linear_combination k]; exact G_oppose u)
  have haut : (G u v).coeff (du + dv) = C (u.leadingCoeff * v.leadingCoeff) * (X ^ dv * u + X ^ du * v) := G_haut u v
  -- degré de G en y
  have dG : (G u v).natDegree = du + dv := by
    apply natDegree_eq_of_le_of_coeff_ne_zero
    · have dc : ∀ w : ℤ[X], ((w.map C).comp (C (X : ℤ[X]) * X)).natDegree ≤ w.natDegree := fun w => by
        rw [natDegree_le_iff_coeff_eq_zero]; intro n hn
        rw [comp_C_mul_X_coeff, coeff_map, coeff_eq_zero_of_natDegree_lt hn]; simp
      unfold G
      refine (natDegree_add_le _ _).trans (max_le ?_ ?_)
      · exact (natDegree_mul_le).trans (add_le_add ((natDegree_mul_C_le _ _).trans (dc v)) natDegree_map_le) |>.trans (by omega)
      · exact (natDegree_mul_le).trans (add_le_add ((natDegree_mul_C_le _ _).trans (dc u)) natDegree_map_le) |>.trans (by omega)
    · rw [haut]; exact mul_ne_zero (by simpa using mul_ne_zero hlu hlv) top
  have dT : (C (C c) * T₀).natDegree = 6 := by
    rw [T₀_eq]; apply natDegree_eq_of_le_of_coeff_ne_zero
    · compute_degree
    · simp only [coeff_C_mul, coeff_add, coeff_sub, coeff_C, coeff_C_mul_X_pow]; norm_num
      rcases hc with rfl | rfl <;> refine ⟨by norm_num, fun e => ?_⟩ <;> have := congrArg (eval 2) e <;> norm_num at this
  have h6 : du + dv = 6 := by rw [← dG, h, dT]
  rw [h, coeff_C_mul, T₀_coeff, h6] at haut
  simp only [show (6 : ℕ) ≠ 0 by norm_num, show (6 : ℕ) ≠ 3 by norm_num, if_false, if_pos rfl, ite_true, zero_add] at haut
  -- l'équation de la section 6
  obtain ⟨s, hs, es⟩ : ∃ s : ℤ, (s = 1 ∨ s = -1) ∧ u.leadingCoeff * v.leadingCoeff = s := ⟨_, hl, rfl⟩
  have eq : (X ^ dv - X ^ du) * u = (1 - X ^ 3) * (C (-(c * s)) - C ε * X ^ (du + 3)) := by
    rw [es] at haut
    have hss : C s * C s = (1 : ℤ[X]) := by rw [← C_mul]; rcases hs with rfl | rfl <;> simp
    rw [hv] at haut
    have := congrArg (fun q => C s * q) haut
    rw [C_neg, C_mul]
    linear_combination -this - (X ^ dv * u + X ^ du * (-u + C ε * (X ^ 3 - X ^ 6))) * hss
  have he' : -(c * s) = 1 ∨ -(c * s) = -1 := by rcases hc with rfl | rfl <;> rcases hs with rfl | rfl <;> simp
  -- d = 0, d = 6, ou rien
  rcases (show du = 0 ∨ (1 ≤ du ∧ du ≤ 5) ∨ du = 6 by omega) with hd | hd | hd
  · -- d = 0
    have hdv : dv = 6 := by omega
    rw [hdv, hd] at eq; simp only [pow_zero, zero_add] at eq
    obtain ⟨hu, hε'⟩ := u_constant ε (-(c * s)) u (by linear_combination eq)
    have he : c * s = 1 ∨ c * s = -1 := by rcases he' with e | e <;> [right; left] <;> linarith
    refine ⟨c * s, he, Or.inl ⟨by rw [hu, neg_neg], ?_⟩⟩
    rw [hv, hu, hε', neg_neg]; ring
  · exfalso
    rw [show dv = 6 - du by omega] at eq
    exact pas_de_u du hd.1 hd.2 ε _ he' u eq
  · -- d = 6
    have hdv : dv = 0 := by omega
    rw [hdv, hd] at eq; simp only [pow_zero] at eq
    obtain ⟨hu, hε'⟩ := u_six ε (-(c * s)) u (by linear_combination eq)
    refine ⟨c * s, by rcases he' with e | e <;> [right; left] <;> linarith, Or.inr ⟨?_, ?_⟩⟩
    · rw [hv, hu, hε', neg_neg]; simp only [C_neg]; ring
    · rw [hu]; simp only [C_neg]; ring

end LongMilieu
#print axioms LongMilieu.G_bas
#print axioms LongMilieu.G_haut
#print axioms LongMilieu.G_nul
#print axioms LongMilieu.milieu_famille
