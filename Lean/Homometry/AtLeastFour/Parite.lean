/-
Des ensembles de points aux triplets : côtés et lemme de parité.
Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).
-/
import Mathlib.Algebra.Polynomial.Laurent
import Mathlib.Data.Finset.Sort
import Mathlib.Data.Multiset.Bind
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Homometry.AtLeastFour.Trois3

namespace Trois
open LaurentPolynomial hiding T

section listes
variable {M N : Type*} [AddCommMonoid M] [AddCommMonoid N]
/-- somme sur les paires `(a,b)`, `a` avant `b` -/
def ps (K : ℤ → ℤ → M) : List ℤ → M
  | [] => 0
  | x :: l => (l.map (K x)).sum + ps K l
/-- somme sur les triplets `(a,b,c)` dans l'ordre de la liste -/
def ts (G : ℤ → ℤ → ℤ → M) : List ℤ → M
  | [] => 0
  | x :: l => ps (G x) l + ts G l

theorem ps_hom (φ : M →+ N) (K : ℤ → ℤ → M) (l : List ℤ) : φ (ps K l) = ps (fun a b => φ (K a b)) l := by
  induction l with
  | nil => simp [ps]
  | cons x l ih => simp [ps, ih, map_list_sum, Function.comp_def]
theorem ts_hom (φ : M →+ N) (G : ℤ → ℤ → ℤ → M) (l : List ℤ) :
    φ (ts G l) = ts (fun a b c => φ (G a b c)) l := by
  induction l with
  | nil => simp [ts]
  | cons x l ih => simp [ts, ih, ps_hom]
theorem ps_congr {K K' : ℤ → ℤ → M} {l : List ℤ} (hl : l.Pairwise (· < ·))
    (h : ∀ a ∈ l, ∀ b ∈ l, a < b → K a b = K' a b) : ps K l = ps K' l := by
  induction l with
  | nil => rfl
  | cons x l ih =>
    obtain ⟨h1, h2⟩ := List.pairwise_cons.1 hl
    simp only [ps]
    rw [ih h2 fun a ha b hb => h a (List.mem_cons_of_mem _ ha) b (List.mem_cons_of_mem _ hb),
      List.map_congr_left fun b hb => h x List.mem_cons_self b (List.mem_cons_of_mem _ hb) (h1 b hb)]
theorem ts_congr {G G' : ℤ → ℤ → ℤ → M} {l : List ℤ} (hl : l.Pairwise (· < ·))
    (h : ∀ a b c, a < b → b < c → G a b c = G' a b c) : ts G l = ts G' l := by
  induction l with
  | nil => rfl
  | cons x l ih =>
    obtain ⟨h1, h2⟩ := List.pairwise_cons.1 hl
    simp only [ts]
    rw [ih h2, ps_congr h2 fun a ha b _ hab => h x a b (h1 a ha) hab]
end listes

/-- multiensemble des distances -/
def distL : List ℤ → Multiset ℤ := ps fun a b => {b - a}
/-- triplet d'écarts, le plus petit d'abord -/
def nrm (a b c : ℤ) : ℤ × ℤ := (min (b - a) (c - b), max (b - a) (c - b))
def tripL : List ℤ → Multiset (ℤ × ℤ) := ts fun a b c => {nrm a b c}

theorem mem_lsum {t : ℤ × ℤ} : ∀ L : List (Multiset (ℤ × ℤ)), t ∈ L.sum → ∃ m ∈ L, t ∈ m
  | [], h => by simp at h
  | m :: L, h => by
    rcases Multiset.mem_add.1 (by simpa using h : t ∈ m + L.sum) with h | h
    · exact ⟨m, by simp, h⟩
    · obtain ⟨m', h1, h2⟩ := mem_lsum L h; exact ⟨m', by simp [h1], h2⟩

theorem mem_ts {G : ℤ → ℤ → ℤ → Multiset (ℤ × ℤ)} {l : List ℤ} (hl : l.Pairwise (· < ·)) {t}
    (h : t ∈ ts G l) : ∃ a b c, a < b ∧ b < c ∧ t ∈ G a b c := by
  have hp : ∀ (K : ℤ → ℤ → Multiset (ℤ × ℤ)) (l : List ℤ), l.Pairwise (· < ·) → t ∈ ps K l →
      ∃ a ∈ l, ∃ b ∈ l, a < b ∧ t ∈ K a b := by
    intro K l hl h
    induction l with
    | nil => simp [ps] at h
    | cons x l ih =>
      obtain ⟨h1, h2⟩ := List.pairwise_cons.1 hl
      rcases Multiset.mem_add.1 h with h | h
      · obtain ⟨m, hm, ht⟩ := mem_lsum _ h
        obtain ⟨b, hb, rfl⟩ := List.mem_map.1 hm
        exact ⟨x, by simp, b, by simp [hb], h1 b hb, ht⟩
      · obtain ⟨a, ha, b, hb, r⟩ := ih h2 h
        exact ⟨a, by simp [ha], b, by simp [hb], r⟩
  induction l with
  | nil => simp [ts] at h
  | cons x l ih =>
    obtain ⟨h1, h2⟩ := List.pairwise_cons.1 hl
    rcases Multiset.mem_add.1 h with h | h
    · obtain ⟨a, ha, b, hb, hab, ht⟩ := hp _ _ h2 h
      exact ⟨x, a, b, h1 a ha, hab, ht⟩
    · exact ih h2 h

theorem tripL_pos {l : List ℤ} (hl : l.Pairwise (· < ·)) : ∀ t ∈ tripL l, 0 < t.1 ∧ t.1 ≤ t.2 := by
  intro t ht
  obtain ⟨a, b, c, h1, h2, h⟩ := mem_ts hl ht
  rw [Multiset.mem_singleton] at h; subst h
  simp only [nrm]; omega

/-! ### Les côtés -/
def bindHom (g : ℤ × ℤ → Multiset ℤ) : Multiset (ℤ × ℤ) →+ Multiset ℤ where
  toFun s := s.bind g
  map_zero' := Multiset.zero_bind g
  map_add' s t := Multiset.add_bind s t g

theorem pairs_aux (x : ℤ) (l : List ℤ) :
    ps (fun b c => ({b - x} + {c - x} + {c - b} : Multiset ℤ)) l + (l.map fun b => ({b - x} : Multiset ℤ)).sum
      = l.length • (l.map fun b => ({b - x} : Multiset ℤ)).sum + distL l := by
  induction l with
  | nil => simp [ps, distL]
  | cons y l ih =>
    have e : (l.map fun c => ({y - x} + {c - x} + {c - y} : Multiset ℤ)).sum
        = l.length • ({y - x} : Multiset ℤ) + (l.map fun b => ({b - x} : Multiset ℤ)).sum
          + (l.map fun c => ({c - y} : Multiset ℤ)).sum := by
      clear ih
      induction l with
      | nil => simp
      | cons z l ih => simp only [List.map_cons, List.sum_cons, ih, List.length_cons, succ_nsmul]; abel
    simp only [ps, distL, List.map_cons, List.sum_cons, List.length_cons] at ih ⊢
    rw [e]
    calc _ = (ps (fun b c => ({b - x} + {c - x} + {c - b} : Multiset ℤ)) l + (l.map fun b => ({b - x} : Multiset ℤ)).sum)
          + (l.length • ({y - x} : Multiset ℤ) + (l.map fun b => ({b - x} : Multiset ℤ)).sum
          + (l.map fun c => ({c - y} : Multiset ℤ)).sum + {y - x}) := by abel
      _ = _ := by rw [ih]; simp only [succ_nsmul, nsmul_add]; abel

theorem cotes_dist {l : List ℤ} (hl : l.Pairwise (· < ·)) :
    (tripL l).bind cotes + 2 • distL l = l.length • distL l := by
  have h0 : (tripL l).bind cotes = ts (fun a b c => ({b - a} + {c - a} + {c - b} : Multiset ℤ)) l := by
    change bindHom cotes (tripL l) = _
    rw [tripL, ts_hom]
    apply ts_congr hl
    intro a b c h1 h2
    change ({nrm a b c} : Multiset (ℤ × ℤ)).bind cotes = _
    rw [Multiset.singleton_bind]
    have e : c - a = (b - a) + (c - b) := by ring
    simp only [cotes, nrm, Multiset.insert_eq_cons, e]
    rcases le_total (b - a) (c - b) with h | h
    · rw [min_eq_left h, max_eq_right h]
      simp only [← Multiset.singleton_add]; abel
    · rw [min_eq_right h, max_eq_left h, add_comm (c - b)]
      simp only [← Multiset.singleton_add]; abel
  rw [h0]; clear h0 hl
  induction l with
  | nil => simp [ts, distL, ps]
  | cons x l ih =>
    have := pairs_aux x l
    simp only [ts, List.length_cons]
    have hd : distL (x :: l) = (l.map fun b => ({b - x} : Multiset ℤ)).sum + distL l := rfl
    rw [hd]
    calc _ = (ps (fun b c => ({b - x} + {c - x} + {c - b} : Multiset ℤ)) l + (l.map fun b => ({b - x} : Multiset ℤ)).sum)
        + (ts (fun a b c => ({b - a} + {c - a} + {c - b} : Multiset ℤ)) l + 2 • distL l)
        + (l.map fun b => ({b - x} : Multiset ℤ)).sum := by simp only [two_nsmul]; abel
      _ = _ := by rw [this, ih]; simp only [succ_nsmul, nsmul_add]; abel

/-! ### Le lemme de parité -/
local notation "τ" => LaurentPolynomial.T
/-- `T(b+c-2a) + T(-(b+c-2a))` -/
noncomputable def H (a b c : ℤ) : ℤ[T;T⁻¹] := τ b * τ c * τ (-a) ^ 2 + τ (-b) * τ (-c) * τ a ^ 2
noncomputable def vh (a b c : ℤ) : ℤ[T;T⁻¹] := H a b c + H c a b + H b a c
noncomputable def h12 (a b : ℤ) : ℤ[T;T⁻¹] :=
  2 * (τ a * τ (-b) + τ (-a) * τ b) + (τ a ^ 2 * τ (-b) ^ 2 + τ (-a) ^ 2 * τ b ^ 2)
noncomputable def p1 (l : List ℤ) : ℤ[T;T⁻¹] := (l.map fun a => τ a).sum
noncomputable def q1 (l : List ℤ) : ℤ[T;T⁻¹] := (l.map fun a => τ (-a)).sum
noncomputable def p2 (l : List ℤ) : ℤ[T;T⁻¹] := (l.map fun a => τ a ^ 2).sum
noncomputable def q2 (l : List ℤ) : ℤ[T;T⁻¹] := (l.map fun a => τ (-a) ^ 2).sum
theorem TT (a : ℤ) : (τ a * τ (-a) : ℤ[T;T⁻¹]) = 1 := by rw [← T_add]; simp

theorem lin (x y : ℤ) (l : List ℤ) : (l.map (vh x y)).sum =
    τ x * (τ y * q2 l + p1 l * τ (-y) ^ 2) + τ y * p1 l * τ (-x) ^ 2
    + (τ (-x) * (τ (-y) * p2 l + q1 l * τ y ^ 2) + τ (-y) * q1 l * τ x ^ 2) := by
  induction l with
  | nil => simp [p1, q1, p2, q2]
  | cons z l ih =>
    simp only [p1, q1, p2, q2, List.map_cons, List.sum_cons] at ih ⊢
    rw [ih]; simp only [vh, H]; ring

theorem quad (x : ℤ) (l : List ℤ) :
    2 * τ x * p1 l * q2 l + p1 l ^ 2 * τ (-x) ^ 2 + (2 * τ (-x) * q1 l * p2 l + q1 l ^ 2 * τ x ^ 2)
      = 2 * ps (vh x) l + (l.map (h12 x)).sum := by
  induction l with
  | nil => simp [p1, q1, p2, q2, ps]
  | cons y l ih =>
    simp only [ps, lin, List.map_cons, List.sum_cons, mul_add]
    simp only [p1, q1, p2, q2, List.map_cons, List.sum_cons] at ih ⊢
    simp only [h12]
    linear_combination ih + (2 * τ x * τ (-y) + 2 * τ (-x) * τ y) * TT y

theorem cube (l : List ℤ) : p1 l ^ 2 * q2 l + q1 l ^ 2 * p2 l
    = 2 * ts vh l + 2 * ps h12 l + 2 * (l.length : ℤ[T;T⁻¹]) := by
  induction l with
  | nil => simp [p1, q1, p2, q2, ps, ts]
  | cons x l ih =>
    have q := quad x l
    have d : (l.map (h12 x)).sum = 2 * (τ x * q1 l + τ (-x) * p1 l) + (τ x ^ 2 * q2 l + τ (-x) ^ 2 * p2 l) := by
      clear ih q
      induction l with
      | nil => simp [p1, q1, p2, q2]
      | cons z l ih =>
        simp only [p1, q1, p2, q2, List.map_cons, List.sum_cons] at ih ⊢
        rw [ih]; simp only [h12]; ring
    simp only [ts, ps, List.length_cons, Nat.cast_add, Nat.cast_one, mul_add]
    simp only [p1, q1, p2, q2, List.map_cons, List.sum_cons] at ih q d ⊢
    linear_combination ih + q - d + (2 * τ (-x) * (l.map fun a => τ a).sum + 2 * τ x * (l.map fun a => τ (-a)).sum
      + 2 * (τ x * τ (-x) + 1)) * TT x

/-- substitution `T ↦ T^k` -/
noncomputable def sub (k : ℤ) : ℤ[T;T⁻¹] →+* ℤ[T;T⁻¹] :=
  AddMonoidAlgebra.mapDomainRingHom ℤ (AddMonoidHom.mulLeft k)
theorem sub_T (k n : ℤ) : sub k (τ n) = τ (k * n) := by
  change AddMonoidAlgebra.mapDomain _ (AddMonoidAlgebra.single n 1) = _
  rw [AddMonoidAlgebra.mapDomain_single]; rfl

theorem hom_ext {f g : ℤ[T;T⁻¹] →+* ℤ[T;T⁻¹]} (h : ∀ n, f (τ n) = g (τ n)) (p) : f p = g p := by
  induction p using LaurentPolynomial.induction_on' with
  | add p q hp hq => rw [map_add, map_add, hp, hq]
  | C_mul_T n a =>
    rw [map_mul, map_mul, h, show (C a : ℤ[T;T⁻¹]) = (a : ℤ[T;T⁻¹]) from eq_intCast C a, map_intCast, map_intCast]

theorem sub_sub (j k : ℤ) (p) : sub j (sub k p) = sub (j * k) p :=
  hom_ext (f := (sub j).comp (sub k)) (fun n => by simp [sub_T, mul_assoc]) p

/-- Frobenius modulo 2 -/
theorem frob (p : ℤ[T;T⁻¹]) : ∃ e, p ^ 2 = sub 2 p + 2 * e := by
  induction p using LaurentPolynomial.induction_on' with
  | add p q hp hq =>
    obtain ⟨a, ha⟩ := hp; obtain ⟨b, hb⟩ := hq
    exact ⟨a + b + p * q, by rw [map_add]; linear_combination ha + hb⟩
  | C_mul_T n a =>
    obtain ⟨k, hk⟩ : ∃ k, a ^ 2 = a + 2 * k := by
      rcases Int.even_or_odd' a with ⟨k, rfl | rfl⟩
      · exact ⟨2 * k ^ 2 - k, by ring⟩
      · exact ⟨2 * k ^ 2 + k, by ring⟩
    refine ⟨C k * τ (2 * n), ?_⟩
    rw [show (C a : ℤ[T;T⁻¹]) = (a : ℤ[T;T⁻¹]) from eq_intCast C a,
      show (C k : ℤ[T;T⁻¹]) = (k : ℤ[T;T⁻¹]) from eq_intCast C k, map_mul, map_intCast, sub_T,
      show τ (2 * n) = (τ n * τ n : ℤ[T;T⁻¹]) by rw [← T_add, two_mul]]
    have : (a : ℤ[T;T⁻¹]) ^ 2 = a + 2 * k := by exact_mod_cast congrArg (Int.cast : ℤ → ℤ[T;T⁻¹]) hk
    linear_combination τ n ^ 2 * this

noncomputable def E (p : ℤ[T;T⁻¹]) : ℤ[T;T⁻¹] := p ^ 2 * sub (-2) p
noncomputable def F (p : ℤ[T;T⁻¹]) : ℤ[T;T⁻¹] := sub (-1) p ^ 2 * sub 2 p
theorem deux_div (p) : ∃ e, E p - F p = 2 * e := by
  obtain ⟨a, ha⟩ := frob p
  obtain ⟨b, hb⟩ := frob (sub (-1) p)
  rw [sub_sub] at hb
  norm_num at hb
  exact ⟨a * sub (-2) p - b * sub 2 p, by simp only [E, F]; rw [ha, hb]; ring⟩

/-- Facteurs -/
theorem quatre_div (P Q : ℤ[T;T⁻¹]) : ∃ e, (E (P * Q) + F (P * Q))
    - (E (P * sub (-1) Q) + F (P * sub (-1) Q)) = 4 * e := by
  obtain ⟨a, ha⟩ := deux_div P
  obtain ⟨b, hb⟩ := deux_div Q
  refine ⟨a * b, ?_⟩
  have e1 : sub (-1) (sub (-1) Q) = Q := by
    rw [sub_sub]; exact hom_ext (g := RingHom.id _) (fun n => by simp [sub_T]) Q
  have : (E P - F P) * (E Q - F Q) = 2 * a * (2 * b) := by rw [ha, hb]
  simp only [E, F, map_mul, e1] at this ⊢
  simp only [sub_sub] at this ⊢
  norm_num at this ⊢
  linear_combination this
end Trois
