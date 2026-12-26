/-
Lemme d'échelle, seconde partie : lien avec les triplets et les distances, et énoncé final.
Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeur IA : Claude (Anthropic).
-/
import Homometry.Scale.Echelle1

namespace Echelle
open LaurentPolynomial hiding T
open Trois

/-- nombre de c avec c, c+p, c+p+q dans A -/
def Tr (A : Finset ℤ) (p q : ℤ) : ℤ := ∑ c ∈ A, ind A (c + p) * ind A (c + p + q)
def Di (A : Finset ℤ) (u : ℤ) : ℤ := ∑ c ∈ A, ind A (c + u)

theorem list_sum_finset (A : Finset ℤ) (f : ℤ → ℤ) : ((A.sort (· ≤ ·)).map f).sum = ∑ a ∈ A, f a := by
  rw [← List.sum_toFinset _ (Finset.sort_nodup _ _), Finset.sort_toFinset]

/-- somme sur les paires croissantes d'une liste triée -/
theorem ps_sum {l : List ℤ} (hl : l.Pairwise (· < ·)) (K : ℤ → ℤ → ℤ) :
    ps K l = (l.map fun a => (l.map fun b => if a < b then K a b else 0).sum).sum := by
  induction l with
  | nil => rfl
  | cons x l ih =>
    obtain ⟨h1, h2⟩ := List.pairwise_cons.1 hl
    simp only [ps, ih h2, List.map_cons, List.sum_cons, lt_irrefl, if_false, zero_add]
    congr 1
    · congr 1; exact List.map_congr_left fun b hb => by rw [if_pos (h1 b hb)]
    · congr 1; refine List.map_congr_left fun a ha => ?_
      rw [if_neg (by have := h1 a ha; omega), zero_add]

theorem sum_zero {l : List ℤ} {f : ℤ → ℤ} (h : ∀ a ∈ l, f a = 0) : (l.map f).sum = 0 := by
  apply List.sum_eq_zero; intro x hx
  obtain ⟨a, ha, rfl⟩ := List.mem_map.1 hx; exact h a ha

theorem ts_sum {l : List ℤ} (hl : l.Pairwise (· < ·)) (G : ℤ → ℤ → ℤ → ℤ) :
    ts G l = (l.map fun a => (l.map fun b => (l.map fun c => if a < b ∧ b < c then G a b c else 0).sum).sum).sum := by
  induction l with
  | nil => rfl
  | cons x l ih =>
    obtain ⟨h1, h2⟩ := List.pairwise_cons.1 hl
    simp only [ts, ih h2, ps_sum h2, List.map_cons, List.sum_cons, lt_irrefl, false_and, and_false, if_false, zero_add]
    congr 1
    · rw [sum_zero (l := l) (f := fun _ => 0) (fun _ _ => rfl)]
      rw [zero_add]
      congr 1; refine List.map_congr_left fun b hb => ?_
      rw [if_neg (by have := h1 b hb; omega), zero_add]
      congr 1; refine List.map_congr_left fun c hc => ?_
      simp [h1 b hb]
    · congr 1; refine List.map_congr_left fun a ha => ?_
      have := h1 a ha
      have z1 : (l.map fun c => if a < x ∧ x < c then G a x c else 0).sum = 0 :=
        sum_zero fun c _ => by rw [if_neg (by omega)]
      rw [z1, zero_add]
      congr 1; refine List.map_congr_left fun b hb => ?_
      rw [if_neg (by have := h1 b hb; omega), zero_add]

theorem tri (A : Finset ℤ) : (A.sort (· ≤ ·)).Pairwise (· < ·) := (Finset.sortedLT_sort A).pairwise

theorem sum_ind (A : Finset ℤ) (e : ℤ) : (∑ c ∈ A, if c = e then (1 : ℤ) else 0) = ind A e := by
  simp [ind]

theorem dist_count (A : Finset ℤ) {u : ℤ} (hu : 0 < u) : ((distances A).count u : ℤ) = Di A u := by
  let φ : Multiset ℤ →+ ℤ := { toFun := fun s => (s.count u : ℤ), map_zero' := by simp, map_add' := by intro s t; simp }
  change φ (distL _) = _
  rw [distL, ps_hom, ps_sum (tri A), list_sum_finset, Di]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [list_sum_finset, ← sum_ind]
  refine Finset.sum_congr rfl fun b _ => ?_
  change (if a < b then ((({b - a} : Multiset ℤ).count u : ℕ) : ℤ) else 0) = _
  rw [Multiset.count_singleton]
  split_ifs <;> first | omega | simp

theorem trip_count (A : Finset ℤ) {p q : ℤ} (hp : 0 < p) (hq : p ≤ q) :
    ((triplets A).count (p, q) : ℤ) = if p = q then Tr A p p else Tr A p q + Tr A q p := by
  let φ : Multiset (ℤ × ℤ) →+ ℤ := { toFun := fun s => (s.count (p, q) : ℤ), map_zero' := by simp, map_add' := by intro s t; simp }
  have T1 : ∀ r s, Tr A r s = ∑ a ∈ A, ∑ b ∈ A, ∑ c ∈ A, if b = a + r ∧ c = a + r + s then (1 : ℤ) else 0 := by
    intro r s; rw [Tr]
    refine Finset.sum_congr rfl fun a _ => ?_
    rw [← sum_ind A (a + r), ← sum_ind A (a + r + s), Finset.sum_mul_sum]
    refine Finset.sum_congr rfl fun b _ => Finset.sum_congr rfl fun c _ => ?_
    split_ifs <;> simp_all
  change φ (tripL _) = _
  rw [tripL, ts_hom, ts_sum (tri A), list_sum_finset]
  simp only [list_sum_finset]
  have e : ∀ a b c : ℤ, (if a < b ∧ b < c then φ {nrm a b c} else 0)
      = if p = q then (if b = a + p ∧ c = a + p + p then (1 : ℤ) else 0)
        else (if b = a + p ∧ c = a + p + q then (1 : ℤ) else 0) + (if b = a + q ∧ c = a + q + p then (1 : ℤ) else 0) := by
    intro a b c
    change (if a < b ∧ b < c then ((({nrm a b c} : Multiset (ℤ × ℤ)).count (p, q) : ℕ) : ℤ) else 0) = _
    rw [Multiset.count_singleton]
    simp only [nrm, Prod.mk.injEq]
    rcases le_total (b - a) (c - b) with h | h
    · rw [min_eq_left h, max_eq_right h]; split_ifs <;> first | omega | simp
    · rw [min_eq_right h, max_eq_left h]; split_ifs <;> first | omega | simp
  simp only [e]
  split_ifs with h
  · rw [T1]
  · rw [T1, T1]; simp only [Finset.sum_add_distrib]

/-- changement d'origine -/
theorem recentre (A : Finset ℤ) (p : ℤ) (X : ℤ → ℤ) :
    ∑ c ∈ A, ind A (c - p) * X c = ∑ c ∈ A, ind A (c + p) * X (c + p) := by
  have l : ∀ c, ind A (c - p) * X c = ∑ d ∈ A, if d = c - p then X c else 0 := by
    intro c; simp [ind]
  have r : ∀ d, ind A (d + p) * X (d + p) = ∑ c ∈ A, if c = d + p then X c else 0 := by
    intro d; simp [ind]
  simp only [l, r]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun d _ => Finset.sum_congr rfl fun c _ => ?_
  by_cases h : c = d + p
  · rw [if_pos h, if_pos (by omega)]
  · rw [if_neg h, if_neg (by omega)]

theorem ind_sq (A : Finset ℤ) (x : ℤ) : ind A x * ind A x = ind A x := by
  rcases ind01 A x with h | h <;> rw [h] <;> norm_num

def Sy (A : Finset ℤ) (p q : ℤ) : ℤ := Tr A p q + Tr A q p

theorem tc_mid (A : Finset ℤ) (u v : ℤ) : tc A u v = Sy A v (u - v) := by
  simp only [tc, Sy, Tr, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun c _ => ?_
  rw [show c + v + (u - v) = c + u by ring, show c + (u - v) + v = c + u by ring, show c + (u - v) = c + u - v by ring]; ring
theorem tc_grand (A : Finset ℤ) (u v : ℤ) : tc A u v = Sy A u (v - u) := by
  have h := recentre A (v - u) (fun c => ind A (c + u))
  simp only [tc, Sy, Tr, mul_add, Finset.sum_add_distrib]
  congr 1
  · refine Finset.sum_congr rfl fun c _ => ?_
    rw [show c + u + (v - u) = c + v by ring]
  · rw [← h]
    refine Finset.sum_congr rfl fun c _ => ?_
    rw [show c + u - v = c - (v - u) by ring]; ring
theorem tc_neg (A : Finset ℤ) (u v : ℤ) : tc A u v = Sy A u (-v) := by
  have h := recentre A (-v) (fun c => ind A (c + u))
  simp only [tc, Sy, Tr, mul_add, Finset.sum_add_distrib]
  rw [add_comm (∑ c ∈ A, ind A (c + u) * ind A (c + v))]
  congr 1
  · rw [← h]
    refine Finset.sum_congr rfl fun c _ => ?_
    rw [show c - -v = c + v by ring]; ring
theorem tc_zero (A : Finset ℤ) (u v : ℤ) (h : v = 0 ∨ v = u) : tc A u v = 2 * Di A u := by
  rw [tc, Di, Finset.mul_sum]
  refine Finset.sum_congr rfl fun c hc => ?_
  have hc1 : ind A c = 1 := by simp [ind, hc]
  have := ind_sq A (c + u)
  rcases h with rfl | rfl
  · rw [add_zero, sub_zero, hc1]; linarith
  · rw [show c + v - v = c by ring, hc1]; linarith

theorem Sy_comm (A : Finset ℤ) (p q : ℤ) : Sy A p q = Sy A q p := by simp [Sy, add_comm]

/-- La somme symétrique se lit sur les triplets. -/
theorem Sy_eq {A B : Finset ℤ} {p q : ℤ} (hp : 0 < p) (hq : p ≤ q)
    (h : (triplets A).count (p, q) = (triplets B).count (p, q)) : Sy A p q = Sy B p q := by
  have h' : ((triplets A).count (p, q) : ℤ) = (triplets B).count (p, q) := by exact_mod_cast h
  rw [trip_count A hp hq, trip_count B hp hq] at h'
  unfold Sy; split_ifs at h' with e
  · subst e; omega
  · exact h'

/-- Les triplets se lisent sur les sommes symétriques. -/
theorem trip_ext {A B : Finset ℤ} (h : ∀ p q, Sy A p q = Sy B p q) : triplets A = triplets B := by
  ext ⟨p, q⟩
  by_cases hp : 0 < p ∧ p ≤ q
  · have a := trip_count A hp.1 hp.2
    have b := trip_count B hp.1 hp.2
    have := h p q; unfold Sy at this
    split_ifs at a b with e
    · subst e; omega
    · omega
  · have z : ∀ X : Finset ℤ, (triplets X).count (p, q) = 0 := fun X =>
      Multiset.count_eq_zero.2 fun hm => hp (tripL_pos (tri X) _ hm)
    rw [z, z]

/-- translatés et miroirs ont les mêmes sommes symétriques -/
theorem Sy_cong {A B : Finset ℤ} (h : Cong A B) (p q : ℤ) : Sy A p q = Sy B p q := by
  obtain ⟨k, h | h⟩ := h
  · have t : ∀ r s, Tr B r s = Tr A r s := by
      intro r s
      have e : B = A.image fun a => a - k := by
        ext x; have := h x; unfold ind at this
        simp only [Finset.mem_image]
        constructor
        · intro hx; refine ⟨k + x, ?_, by ring⟩; by_contra c; simp [hx, c] at this
        · rintro ⟨a, ha, rfl⟩; by_contra c; rw [show k + (a - k) = a by ring] at this; simp [ha, c] at this
      conv_lhs => rw [Tr, Finset.sum_congr e fun _ _ => rfl]
      rw [Finset.sum_image fun x _ y _ h => by simpa using h, Tr]
      refine Finset.sum_congr rfl fun c _ => ?_
      rw [h, h]; congr 2 <;> ring
    rw [Sy, Sy, t, t]
  · have t : ∀ r s, Tr B r s = Tr A s r := by
      intro r s
      have e : B = A.image fun a => k - a := by
        ext x; have := h x; unfold ind at this
        simp only [Finset.mem_image]
        constructor
        · intro hx; refine ⟨k - x, ?_, by ring⟩; by_contra c; simp [hx, c] at this
        · rintro ⟨a, ha, rfl⟩; by_contra c; rw [show k - (k - a) = a by ring] at this; simp [ha, c] at this
      conv_lhs => rw [Tr, Finset.sum_congr e fun _ _ => rfl]
      rw [Finset.sum_image fun x _ y _ h => by simpa using h]
      have a1 := recentre A (r + s) (fun c => ind A (c - r))
      rw [Tr]
      calc _ = ∑ c ∈ A, ind A (c - (r + s)) * ind A (c - r) := by
            refine Finset.sum_congr rfl fun c _ => ?_
            rw [h, h, show k - (k - c + r) = c - r by ring, show k - (k - c + r + s) = c - (r + s) by ring]; ring
        _ = _ := by
            rw [a1]; refine Finset.sum_congr rfl fun c _ => ?_
            rw [show c + (r + s) - r = c + s by ring, show c + s + r = c + (r + s) by ring]; ring
    rw [Sy, Sy, t, t, add_comm]

/-- le translaté qui commence en 0 -/
def tr0 (A : Finset ℤ) (α : ℤ) : Finset ℤ := A.image fun a => a - α
theorem ind_tr0 (A : Finset ℤ) (α x : ℤ) : ind (tr0 A α) x = ind A (α + x) := by
  unfold ind tr0; congr 1; simp only [Finset.mem_image, eq_iff_iff]
  exact ⟨fun ⟨a, ha, e⟩ => by rwa [← e, add_sub_cancel], fun h => ⟨α + x, h, by ring⟩⟩
theorem sum_tr0 (A : Finset ℤ) (α : ℤ) (f : ℤ → ℤ) : ∑ c ∈ tr0 A α, f c = ∑ c ∈ A, f (c - α) :=
  Finset.sum_image fun x _ y _ h => by simpa using h
theorem tc_tr0 (A : Finset ℤ) (α u v : ℤ) : tc (tr0 A α) u v = tc A u v := by
  rw [tc, sum_tr0, tc]
  refine Finset.sum_congr rfl fun c _ => ?_
  simp only [ind_tr0]
  rw [show α + (c - α + u) = c + u by ring, show α + (c - α + v) = c + v by ring, show α + (c - α + u - v) = c + u - v by ring]

theorem pol_sort (A : Finset ℤ) : pol A = p1 (A.sort (· ≤ ·)) := by
  rw [p1, ← List.sum_toFinset _ (Finset.sort_nodup _ _), Finset.sort_toFinset]; rfl
theorem lop_sort (A : Finset ℤ) : lop A = q1 (A.sort (· ≤ ·)) := by
  rw [q1, ← List.sum_toFinset _ (Finset.sort_nodup _ _), Finset.sort_toFinset]; rfl
theorem hom_tr0 (A : Finset ℤ) (α : ℤ) : pol (tr0 A α) * lop (tr0 A α) = pol A * lop A := by
  have a : pol (tr0 A α) = LaurentPolynomial.T (-α) * pol A := by
    rw [pol, tr0, Finset.sum_image fun x _ y _ h => by simpa using h, pol, Finset.mul_sum]
    exact Finset.sum_congr rfl fun c _ => by rw [← T_add]; congr 1; ring
  have b : lop (tr0 A α) = LaurentPolynomial.T α * lop A := by
    rw [lop, tr0, Finset.sum_image fun x _ y _ h => by simpa using h, lop, Finset.mul_sum]
    exact Finset.sum_congr rfl fun c _ => by rw [← T_add]; congr 1; ring
  have u : (LaurentPolynomial.T (-α) * LaurentPolynomial.T α : ℤ[T;T⁻¹]) = 1 := by rw [← T_add]; simp
  rw [a, b]; linear_combination (pol A * lop A) * u

/-- **Lemme d'échelle.** Deux ensembles finis d'entiers de même taille et de mêmes distances, mais pas de mêmes
triplets. Si g divise les deux écarts de chaque triplet restant, g divise toutes les distances des deux ensembles. -/
theorem echelle (A B : Finset ℤ) (hn : A.card = B.card) (hd : distances A = distances B)
    (hne : triplets A ≠ triplets B) (g : ℤ)
    (hg : ∀ t ∈ (triplets A - triplets B) + (triplets B - triplets A), g ∣ t.1 ∧ g ∣ t.2) :
    (∀ a ∈ A, ∀ b ∈ A, g ∣ a - b) ∧ ∀ a ∈ B, ∀ b ∈ B, g ∣ a - b := by
  have neA : A.Nonempty := by
    rw [Finset.nonempty_iff_ne_empty]; rintro rfl
    have : B = ∅ := by rw [← Finset.card_eq_zero, ← hn]; simp
    exact hne (by rw [this])
  have neB : B.Nonempty := by rw [← Finset.card_pos, ← hn]; exact Finset.card_pos.2 neA
  have D : ∀ u, 0 < u → Di A u = Di B u := fun u hu => by rw [← dist_count A hu, ← dist_count B hu, hd]
  -- les diamètres coïncident
  have diam : ∀ X Y : Finset ℤ, ∀ (hX : X.Nonempty) (hY : Y.Nonempty), (∀ u, 0 < u → Di X u = Di Y u) →
      X.max' hX - X.min' hX ≤ Y.max' hY - Y.min' hY := by
    intro X Y hX hY h
    rcases le_or_gt (X.max' hX - X.min' hX) 0 with l | l
    · have := Y.min'_le _ (Y.max'_mem hY); omega
    · have e := h _ l
      have pos : 0 < Di X (X.max' hX - X.min' hX) := by
        rw [Di]; apply Finset.sum_pos' (fun c _ => by rcases ind01 X (c + (X.max' hX - X.min' hX)) with h | h <;> rw [h] <;> norm_num)
        refine ⟨_, X.min'_mem hX, ?_⟩
        rw [show X.min' hX + (X.max' hX - X.min' hX) = X.max' hX by ring]; simp [ind, X.max'_mem hX]
      rw [e, Di] at pos
      obtain ⟨c, hc, h1⟩ := Finset.exists_ne_zero_of_sum_ne_zero (ne_of_gt pos)
      have h2 : c + (X.max' hX - X.min' hX) ∈ Y := by by_contra k; exact h1 (by simp [ind, k])
      have := Y.min'_le _ hc; have := Y.le_max' _ h2; omega
  have dd := le_antisymm (diam A B neA neB D) (diam B A neB neA fun u hu => (D u hu).symm)
  set α := A.min' neA with hα
  set β := B.min' neB with hβ
  set N := A.max' neA - α with hNdef
  have cadre : ∀ X : Finset ℤ, ∀ hX : X.Nonempty, Cadre (tr0 X (X.min' hX)) (X.max' hX - X.min' hX) := by
    intro X hX
    refine ⟨?_, ?_, Finset.mem_image.2 ⟨_, X.min'_mem hX, by ring⟩, Finset.mem_image.2 ⟨_, X.max'_mem hX, rfl⟩⟩
    · intro x hx; obtain ⟨a, ha, rfl⟩ := Finset.mem_image.1 hx; have := X.min'_le _ ha; omega
    · intro x hx; obtain ⟨a, ha, rfl⟩ := Finset.mem_image.1 hx; have := X.le_max' _ ha; omega
  have cA : Cadre (tr0 A α) N := cadre A neA
  have cB : Cadre (tr0 B β) N := by rw [dd]; exact cadre B neB
  have N0 : 0 ≤ N := cA.haut 0 cA.zero
  have fin : (∀ x, (x ∈ tr0 A α ∨ x ∈ tr0 B β) → g ∣ x) →
      (∀ a ∈ A, ∀ b ∈ A, g ∣ a - b) ∧ ∀ a ∈ B, ∀ b ∈ B, g ∣ a - b := by
    intro h
    constructor
    · intro a ha b hb
      have := dvd_sub (h (a - α) (Or.inl (Finset.mem_image_of_mem _ ha))) (h (b - α) (Or.inl (Finset.mem_image_of_mem _ hb)))
      rwa [show a - α - (b - α) = a - b by ring] at this
    · intro a ha b hb
      have := dvd_sub (h (a - β) (Or.inr (Finset.mem_image_of_mem _ ha))) (h (b - β) (Or.inr (Finset.mem_image_of_mem _ hb)))
      rwa [show a - β - (b - β) = a - b by ring] at this
  apply fin
  rcases N0.lt_or_eq with NP | NZ
  swap
  · intro x hx
    have : x = 0 := by
      rcases hx with h | h
      · have := cA.bas x h; have := cA.haut x h; omega
      · have := cB.bas x h; have := cB.haut x h; omega
    rw [this]; exact dvd_zero g
  apply coeur NP cA cB
  · rw [hom_tr0, hom_tr0, pol_sort, lop_sort, pol_sort, lop_sort]
    exact autoc_dist hd (by simpa using hn)
  · intro hc; apply hne; apply trip_ext; intro p q
    have a : ∀ X : Finset ℤ, ∀ γ, Sy (tr0 X γ) p q = Sy X p q := fun X γ => by
      have := tc_tr0 X γ (p + q) p; rwa [tc_mid, tc_mid, show p + q - p = q by ring] at this
    rw [← a A α, ← a B β]; exact Sy_cong hc p q
  · intro u hu gu v
    rw [tc_tr0, tc_tr0]
    -- un type dont un côté n'est pas multiple de g est commun
    have key : ∀ p q, 0 < p → 0 < q → ¬ (g ∣ p ∧ g ∣ q) → Sy A p q = Sy B p q := by
      have k : ∀ p q, 0 < p → p ≤ q → ¬ (g ∣ p ∧ g ∣ q) → Sy A p q = Sy B p q := by
        intro p q hp hq h
        apply Sy_eq hp hq
        by_contra c
        apply h
        apply hg (p, q)
        rw [Multiset.mem_add, ← Multiset.count_pos, ← Multiset.count_pos, Multiset.count_sub, Multiset.count_sub]; omega
      intro p q hp hq h
      rcases le_total p q with l | l
      · exact k p q hp l h
      · rw [Sy_comm A, Sy_comm B]; exact k q p hq l fun c => h ⟨c.2, c.1⟩
    by_cases v0 : v = 0 ∨ v = u
    · rw [tc_zero _ _ _ v0, tc_zero _ _ _ v0, D u hu]
    rcases lt_or_gt_of_ne (fun h => v0 (Or.inl h)) with h1 | h1
    · rw [tc_neg, tc_neg]; exact key _ _ hu (by omega) fun c => gu c.1
    · rcases lt_or_gt_of_ne (fun h => v0 (Or.inr h)) with h2 | h2
      · rw [tc_mid, tc_mid]
        exact key _ _ h1 (by omega) fun c => gu (by have := dvd_add c.1 c.2; rwa [show v + (u - v) = u by ring] at this)
      · rw [tc_grand, tc_grand]; exact key _ _ hu (by omega) fun c => gu c.1
end Echelle
#print axioms Echelle.echelle
