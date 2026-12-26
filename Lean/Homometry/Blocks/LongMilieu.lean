/-
Note 24 (long milieu plein) : les étapes vérifiées par Lean.
Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeur IA : Claude (Anthropic).
-/
import Homometry.Scale.Echelle2
import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.Data.Int.Interval

namespace LongMilieu
set_option linter.unusedSimpArgs false
set_option linter.deprecated false
open Finset Echelle

/-- nombre de paires `{c, c + d}` dans `X` -/
theorem Di_card (X : Finset ℤ) (d : ℤ) : Di X d = ((X.filter fun c => c + d ∈ X).card : ℤ) := by
  rw [Di, Finset.card_filter]; push_cast; refine Finset.sum_congr rfl fun c _ => ?_; unfold ind; split_ifs <;> simp

/-- les places `c ≤ 2w` où la paire `{c, c + d}` manque -/
def mauvais (X : Finset ℤ) (w d : ℤ) : Finset ℤ := (Icc 0 (2 * w)).filter fun c => ¬ (c ∈ X ∧ c + d ∈ X)

theorem compte {X : Finset ℤ} {N w : ℤ} (hX : X ⊆ Icc 0 N) (hw : 0 ≤ w) (h2 : 2 * w ≤ N) :
    Di X (N - 2 * w) + (mauvais X w (N - 2 * w)).card = 2 * w + 1 := by
  have e : X.filter (fun c => c + (N - 2 * w) ∈ X) = (Icc 0 (2 * w)).filter fun c => c ∈ X ∧ c + (N - 2 * w) ∈ X := by
    ext c; simp only [mem_filter, mem_Icc]
    constructor
    · rintro ⟨a, b⟩; have := hX b; simp only [mem_Icc] at this; have := hX a; simp only [mem_Icc] at this; exact ⟨⟨by omega, by omega⟩, a, b⟩
    · rintro ⟨_, a, b⟩; exact ⟨a, b⟩
  rw [Di_card, e, mauvais]
  have := Finset.card_filter_add_card_filter_not (s := Icc 0 (2 * w)) (fun c => c ∈ X ∧ c + (N - 2 * w) ∈ X)
  rw [Int.card_Icc] at this; push_cast; omega

/-- **Lemme 1 de la note 24.** Si `A` contient tout le bloc de `w` à `N - w`, un ensemble `B` placé dans `[0, N]`,
de même taille et de mêmes distances, contient tout le bloc de `2w + 1` à `N - 2w - 1`. -/
theorem milieu_plein {A B : Finset ℤ} {N w : ℤ} (hw : 0 < w) (hN : 4 * w + 2 ≤ N)
    (hA : A ⊆ Icc 0 N) (hB : B ⊆ Icc 0 N) (hAw : Icc w (N - w) ⊆ A)
    (hc : A.card = B.card) (hd : Trois.distances A = Trois.distances B) :
    Icc (2 * w + 1) (N - 2 * w - 1) ⊆ B := by
  set d := N - 2 * w with hdd
  have hDi : Di A d = Di B d := by rw [← dist_count A (by omega), ← dist_count B (by omega), hd]
  have cA : Di A d + (mauvais A w d).card = 2 * w + 1 := compte hA hw.le (by omega)
  have cB : Di B d + (mauvais B w d).card = 2 * w + 1 := compte hB hw.le (by omega)
  have mA : ∀ x, x ∈ Icc 0 N → x ∉ A → x < w ∨ N - w < x := by
    intro x hx hn; simp only [mem_Icc] at hx; by_contra c; exact hn (hAw (by simp only [mem_Icc]; omega))
  -- les trous de `A` et les paires manquantes se correspondent
  have bA : (mauvais A w d).card = (Icc 0 N \ A).card := by
    refine Finset.card_bij (fun c _ => if c ∈ A then c + d else c) ?_ ?_ ?_
    · intro c hc; simp only [mauvais, mem_filter, mem_Icc, not_and] at hc; simp only [mem_sdiff, mem_Icc]
      split_ifs with h
      · exact ⟨⟨by omega, by omega⟩, hc.2 h⟩
      · exact ⟨⟨by omega, by omega⟩, h⟩
    · intro a ha b hb e; simp only [mauvais, mem_filter, mem_Icc, not_and] at ha hb
      split_ifs at e with h1 h2 h2
      · omega
      · have := mA b (by simp only [mem_Icc]; omega) h2
        omega
      · have := mA a (by simp only [mem_Icc]; omega) h1
        omega
      · omega
    · intro h hh; simp only [mem_sdiff, mem_Icc] at hh
      rcases mA h (by simp only [mem_Icc]; omega) hh.2 with l | l
      · exact ⟨h, by simp only [mauvais, mem_filter, mem_Icc]; exact ⟨⟨by omega, by omega⟩, fun c => hh.2 c.1⟩, by simp only [if_neg hh.2]⟩
      · refine ⟨h - d, ?_, ?_⟩
        · simp only [mauvais, mem_filter, mem_Icc]; refine ⟨⟨by omega, by omega⟩, fun c => hh.2 (by simpa using c.2)⟩
        · have : h - d ∈ A := hAw (by simp only [mem_Icc]; omega)
          simp only [if_pos this]; ring
  -- pour `B`, chaque paire manquante vient d'un trou près d'un bout
  have bB : (mauvais B w d).card ≤ ((Icc 0 N \ B).filter fun h => h ≤ 2 * w ∨ d ≤ h).card := by
    refine Finset.card_le_card_of_injOn (fun c => if c ∈ B then c + d else c) ?_ ?_
    · intro c hc; simp only [mauvais, coe_filter, Set.mem_setOf_eq, mem_Icc, not_and] at hc
      simp only [coe_filter, mem_sdiff, mem_Icc, Set.mem_setOf_eq]
      split_ifs with h
      · exact ⟨⟨⟨by omega, by omega⟩, hc.2 h⟩, by omega⟩
      · exact ⟨⟨⟨by omega, by omega⟩, h⟩, by omega⟩
    · intro a ha b hb e; simp only [mauvais, coe_filter, Set.mem_setOf_eq, mem_Icc] at ha hb
      simp only at e; split_ifs at e <;> omega
  intro x hx
  by_contra hxB
  simp only [mem_Icc] at hx
  have lt : ((Icc 0 N \ B).filter fun h => h ≤ 2 * w ∨ d ≤ h).card < (Icc 0 N \ B).card := by
    apply Finset.card_lt_card
    refine Finset.ssubset_iff_subset_ne.2 ⟨Finset.filter_subset _ _, fun e => ?_⟩
    have : x ∈ (Icc 0 N \ B).filter fun h => h ≤ 2 * w ∨ d ≤ h := by
      rw [e]; simp only [mem_sdiff, mem_Icc]; exact ⟨⟨by omega, by omega⟩, hxB⟩
    simp only [mem_filter] at this; omega
  have sA := Finset.card_sdiff_of_subset hA
  have sB := Finset.card_sdiff_of_subset hB
  have hI := Int.card_Icc 0 N
  have lA := Finset.card_le_card hA
  have lB := Finset.card_le_card hB
  omega

/-- **Clé de la proposition.** Avec `α = pq`, `γ = pr`, `β = r°t°`, `δ = q°t°` (les primes notent les miroirs),
l'égalité des parties courtes des autocorrélations s'écrit `(pp° − tt°)(qq° − rr°) = 0`. -/
theorem cle {R : Type*} [CommRing R] (p p' q q' r r' t t' : R) :
    (p * q) * (p' * q') + (r' * t') * (r * t) - ((p * r) * (p' * r') + (q' * t') * (q * t))
      = (p * p' - t * t') * (q * q' - r * r') := by ring

/-- Deux paires de même somme et de même produit, dans un anneau intègre, sont égales. -/
theorem paires {R : Type*} [CommRing R] [IsDomain R] {a b c e : R} (s : a + b = c + e) (m : a * b = c * e) :
    a = c ∨ a = e := by
  have : (a - c) * (a - e) = 0 := by linear_combination a * s - m
  rcases mul_eq_zero.1 this with h | h
  · left; exact sub_eq_zero.1 h
  · right; exact sub_eq_zero.1 h

/-- Le troisième candidat du puzzle (section 5) : g se factorise en (1 − x³)(1 − y³)(x³ + y³)·x²y²·W_P. -/
theorem candidat {R : Type*} [CommRing R] (x y : R) :
    let e := fun (i j : ℕ) => x ^ i * y ^ j + x ^ j * y ^ i
    (e 0 4 + e 1 3 + e 3 7 + e 6 10 + e 7 9) - (e 0 7 + e 1 9 + e 3 4 + e 3 10 + e 6 7)
      = (1 - x ^ 3) * (1 - y ^ 3) * (x ^ 3 + y ^ 3) *
        (x ^ 4 * y ^ 3 + x ^ 3 * y ^ 4 + x ^ 3 * y + x * y ^ 3 + x + y) := by
  intro e; simp only [e]; ring

open Polynomial in
/-- **Fin de la section 6.** Pour `1 ≤ d ≤ 5`, l'équation `(Y^(6−d) − Y^d)·u = (1 − Y³)(ε′ − ε·Y^(d+3))` n'a pas de
solution : en `Y = 0`, le membre de gauche vaut 0 et celui de droite vaut `ε′ = ±1`. -/
theorem pas_de_u (d : ℕ) (hd1 : 1 ≤ d) (hd5 : d ≤ 5) (ε ε' : ℤ) (h' : ε' = 1 ∨ ε' = -1) (u : ℤ[X]) :
    (X ^ (6 - d) - X ^ d) * u ≠ (1 - X ^ 3) * (C ε' - C ε * X ^ (d + 3)) := by
  intro h
  have := congrArg (eval 0) h
  simp only [eval_mul, eval_sub, eval_pow, eval_X, eval_one, eval_C] at this
  rw [zero_pow (by omega), zero_pow (by omega), zero_pow (by omega), zero_pow (by omega)] at this
  rcases h' with rfl | rfl <;> simp at this

open Polynomial in
/-- Pour `d = 0`, la seule solution est `u = −ε′`, avec `ε = −ε′`. -/
theorem u_constant (ε ε' : ℤ) (u : ℤ[X]) (h : (X ^ 6 - 1) * u = (1 - X ^ 3) * (C ε' - C ε * X ^ 3)) :
    u = C (-ε') ∧ ε = -ε' := by
  have h3 : (1 - X ^ 3 : ℤ[X]) ≠ 0 := by
    intro e; have := congrArg (eval 2) e; norm_num at this
  have k2 : -(1 + X ^ 3) * u = C ε' - C ε * X ^ 3 :=
    mul_left_cancel₀ h3 (by rw [← h]; ring)
  have e1 := congrArg (eval (-1)) k2
  norm_num at e1
  have hε : ε = -ε' := by linarith
  refine ⟨?_, hε⟩
  have h1 : (1 + X ^ 3 : ℤ[X]) ≠ 0 := by
    intro e; have := congrArg (eval 1) e; norm_num at this
  apply mul_left_cancel₀ h1
  rw [hε, C_neg] at k2
  rw [C_neg]
  linear_combination -k2

end LongMilieu
#print axioms LongMilieu.milieu_plein
#print axioms LongMilieu.cle
#print axioms LongMilieu.paires
#print axioms LongMilieu.candidat
#print axioms LongMilieu.pas_de_u
#print axioms LongMilieu.u_constant
