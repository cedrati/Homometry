/-
Lemme d'échelle, première partie : le cœur, pour deux ensembles de [0, N].
Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeur IA : Claude (Anthropic).
-/
import Homometry.AtLeastFour.Quatre

namespace Echelle
open LaurentPolynomial hiding T
local notation "τ" => LaurentPolynomial.T

/-- indicatrice -/
def ind (A : Finset ℤ) (x : ℤ) : ℤ := if x ∈ A then 1 else 0
theorem ind01 (A : Finset ℤ) (x : ℤ) : ind A x = 0 ∨ ind A x = 1 := by unfold ind; split_ifs <;> simp

noncomputable def pol (A : Finset ℤ) : ℤ[T;T⁻¹] := ∑ a ∈ A, τ a
noncomputable def lop (A : Finset ℤ) : ℤ[T;T⁻¹] := ∑ a ∈ A, τ (-a)

theorem co_pol (A : Finset ℤ) (v : ℤ) : Trois.co v (pol A) = ind A v := by
  simp [pol, ind, map_sum, Trois.co_T]
theorem co_lop (A : Finset ℤ) (k v : ℤ) : Trois.co v (τ k * lop A) = ind A (k - v) := by
  rw [lop, Finset.mul_sum, map_sum]
  simp only [← T_add, Trois.co_T, ind]
  rw [← Finset.sum_ite_eq A (k - v) (fun _ => (1 : ℤ))]
  exact Finset.sum_congr rfl fun a _ => by congr 1; exact propext ⟨fun h => by omega, fun h => by omega⟩
theorem ext_co {p q : ℤ[T;T⁻¹]} (h : ∀ v, Trois.co v p = Trois.co v q) : p = q := by
  ext v; exact h v

/-- Remarque du miroir. -/
theorem miroir (A B : Finset ℤ) (hom : pol A * lop A = pol B * lop B) (k : ℤ)
    (h : ∀ x, ind A x - ind B x = -(ind A (k - x) - ind B (k - x))) :
    A = B ∨ ∀ x, ind B x = ind A (k - x) := by
  have e : pol A - pol B = -(τ k * lop A - τ k * lop B) := by
    apply ext_co; intro v
    simp only [map_sub, map_neg, co_pol, co_lop]; exact h v
  have z : (pol A - pol B) * (τ k * lop A - pol B) = 0 := by
    linear_combination τ k * hom - pol B * e
  rcases mul_eq_zero.1 z with z | z
  · left; ext x
    have := congrArg (Trois.co x) (sub_eq_zero.1 z)
    rw [co_pol, co_pol] at this
    unfold ind at this; split_ifs at this <;> simp_all
  · right; intro x
    have := congrArg (Trois.co x) (sub_eq_zero.1 z)
    rw [co_pol, co_lop] at this; exact this.symm

/-- Deux ensembles « congruents » au sens utile ici. -/
def Cong (A B : Finset ℤ) : Prop := ∃ k, (∀ x, ind B x = ind A (k + x)) ∨ ∀ x, ind B x = ind A (k - x)

theorem cong_miroir {A B : Finset ℤ} (hom : pol A * lop A = pol B * lop B) (k : ℤ)
    (h : ∀ x, ind A x - ind B x = -(ind A (k - x) - ind B (k - x))) : Cong A B := by
  rcases miroir A B hom k h with h | h
  · exact ⟨0, Or.inl fun x => by rw [h, zero_add]⟩
  · exact ⟨k, Or.inr h⟩

/-- même chose après avoir retourné `B` -/
theorem cong_miroir' {A B : Finset ℤ} (hom : pol A * lop A = pol B * lop B) (N k : ℤ)
    (h : ∀ x, ind A x - ind B (N - x) = -(ind A (k - x) - ind B (N - (k - x)))) : Cong A B := by
  have inj : ∀ x ∈ B, ∀ y ∈ B, N - x = N - y → x = y := fun x _ y _ h => by omega
  have i : ∀ x, ind (B.image fun b => N - b) x = ind B (N - x) := by
    intro x; unfold ind; congr 1; simp only [Finset.mem_image, eq_iff_iff]
    exact ⟨fun ⟨b, hb, e⟩ => by rwa [← e, sub_sub_cancel], fun h => ⟨N - x, h, by ring⟩⟩
  have p1 : pol (B.image fun b => N - b) = τ N * lop B := by
    rw [pol, Finset.sum_image inj, lop, Finset.mul_sum]
    exact Finset.sum_congr rfl fun b _ => by rw [← T_add, sub_eq_add_neg]
  have p2 : lop (B.image fun b => N - b) = τ (-N) * pol B := by
    rw [lop, Finset.sum_image inj, pol, Finset.mul_sum]
    exact Finset.sum_congr rfl fun b _ => by rw [← T_add]; congr 1; ring
  have u : (τ N * τ (-N) : ℤ[T;T⁻¹]) = 1 := by rw [← T_add]; simp
  obtain ⟨m, h | h⟩ := cong_miroir (A := A) (B := B.image fun b => N - b)
    (by rw [p1, p2, hom]; linear_combination -(lop B * pol B) * u) k (fun x => by simp only [i]; exact h x)
  · refine ⟨m + N, Or.inr fun x => ?_⟩
    have := h (N - x); rw [i, sub_sub_cancel] at this; rw [this]; congr 1; ring
  · refine ⟨m - N, Or.inl fun x => ?_⟩
    have := h (N - x); rw [i, sub_sub_cancel] at this; rw [this]; congr 1; ring

/-- compte des triplets de grand côté marqué `u`, position `v` -/
def tc (A : Finset ℤ) (u v : ℤ) : ℤ := ∑ c ∈ A, ind A (c + u) * (ind A (c + v) + ind A (c + u - v))

structure Cadre (A : Finset ℤ) (N : ℤ) : Prop where
  bas : ∀ x ∈ A, 0 ≤ x
  haut : ∀ x ∈ A, x ≤ N
  zero : (0 : ℤ) ∈ A
  fin : N ∈ A

/-- tranche `N - j` : seuls les bouts comptent -/
theorem tranche {A : Finset ℤ} {N j : ℤ} (hA : Cadre A N) (hj : 0 < j)
    (hi : ∀ c, 0 < c → c < j → ind A c * ind A (c + (N - j)) = 0) (v : ℤ) :
    tc A (N - j) v = ind A (N - j) * (ind A v + ind A (N - j - v)) + ind A j * (ind A (j + v) + ind A (N - v)) := by
  have hN : ind A N = 1 := by simp [ind, hA.fin]
  have h0 : ind A 0 = 1 := by simp [ind, hA.zero]
  have key : tc A (N - j) v = ∑ c ∈ ({0, j} : Finset ℤ), ind A c * (ind A (c + (N - j)) * (ind A (c + v) + ind A (c + (N - j) - v))) := by
    have e1 : tc A (N - j) v = ∑ c ∈ A ∪ {0, j}, ind A c * (ind A (c + (N - j)) * (ind A (c + v) + ind A (c + (N - j) - v))) := by
      rw [tc]
      rw [← Finset.sum_subset (Finset.subset_union_left (s₁ := A) (s₂ := {0, j}))]
      · exact Finset.sum_congr rfl fun c hc => by simp [ind, hc]
      · intro c _ hc; simp [ind, hc]
    rw [e1]; symm
    apply Finset.sum_subset Finset.subset_union_right
    intro c _ hc
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hc
    by_cases h1 : c ∈ A
    · have := hA.bas c h1
      by_cases h2 : c < j
      · rw [← mul_assoc, hi c (by omega) h2, zero_mul]
      · have : c + (N - j) ∉ A := fun h => by have := hA.haut _ h; omega
        simp [ind, this]
    · simp [ind, h1]
  rw [key, Finset.sum_pair (by omega)]
  rw [h0, zero_add, zero_add, show j + (N - j) = N by ring, hN]; ring

theorem tranche0 {A : Finset ℤ} {N : ℤ} (hA : Cadre A N) (v : ℤ) : tc A N v = ind A v + ind A (N - v) := by
  have hN : ind A N = 1 := by simp [ind, hA.fin]
  rw [tc, Finset.sum_eq_single_of_mem 0 hA.zero]
  · simp [hN]
  · intro c hc h
    have := hA.bas c hc
    have : c + N ∉ A := fun h => by have := hA.haut _ h; omega
    simp [ind, this]

/-- une fonction à support borné vérifiant w(v+j) = -w(v) est nulle -/
theorem antiperiode {w : ℤ → ℤ} {N j : ℤ} (hj : 0 < j) (hs : ∀ v, w v ≠ 0 → 0 ≤ v ∧ v ≤ N) (h : ∀ v, w v + w (v + j) = 0) :
    ∀ v, w v = 0 := by
  have key : ∀ n : ℕ, ∀ v, N - v < n → w v = 0 := by
    intro n
    induction n with
    | zero => intro v hv; by_contra hw; have := hs v hw; push_cast at hv; omega
    | succ n ih => intro v hv; have := ih (v + j) (by push_cast at hv; omega); have := h v; omega
  intro v
  exact key (N - v + 1).toNat v (by have := Int.self_le_toNat (N - v + 1); omega)

theorem coeur {A B : Finset ℤ} {N g : ℤ} (hN : 0 < N) (hA : Cadre A N) (hB : Cadre B N)
    (hom : pol A * lop A = pol B * lop B) (nc : ¬ Cong A B)
    (S : ∀ u, 0 < u → ¬ g ∣ u → ∀ v, tc A u v = tc B u v) :
    ∀ x, (x ∈ A ∨ x ∈ B) → g ∣ x := by
  have w0 : ¬ ∀ v, ind A v + ind A (N - v) = ind B v + ind B (N - v) := by
    intro h; apply nc
    exact cong_miroir hom N (fun x => by have := h x; omega)
  have gN : g ∣ N := by
    by_contra hg; apply w0; intro v
    rw [← tranche0 hA, ← tranche0 hB]; exact S N hN hg v
  have key : ∀ n : ℕ, ∀ j : ℤ, 0 < j → j < N → j < n → ¬ g ∣ j →
      ind A j = 0 ∧ ind A (N - j) = 0 ∧ ind B j = 0 ∧ ind B (N - j) = 0 := by
    intro n
    induction n with
    | zero => intro j h1 _ h2; push_cast at h2; omega
    | succ n ih =>
      intro j j0 jN jn gj
      by_cases hjn : j < n
      · exact ih j j0 jN hjn gj
      have gu : ¬ g ∣ N - j := fun h => gj (by have := dvd_sub gN h; rwa [show N - (N - j) = j by ring] at this)
      have mid : ∀ c, 0 < c → c < j → (ind A c * ind A (c + (N - j)) = 0 ∧ ind B c * ind B (c + (N - j)) = 0) := by
        intro c c0 cj
        by_cases gc : g ∣ c
        · have := ih (j - c) (by omega) (by omega) (by push_cast at *; omega)
            (fun h => gj (by have := dvd_add h gc; rwa [show j - c + c = j by ring] at this))
          rw [show c + (N - j) = N - (j - c) by ring, this.2.1, this.2.2.2]; simp
        · have := ih c c0 (by omega) (by push_cast at *; omega) gc
          rw [this.1, this.2.2.1]; simp
      have E : ∀ v, _ := fun v => S (N - j) (by omega) gu v
      simp only [tranche hA j0 (fun c a b => (mid c a b).1), tranche hB j0 (fun c a b => (mid c a b).2)] at E
      have F : ind A j + ind A (N - j) = ind B j + ind B (N - j) := by
        have h0 : ∀ X : Finset ℤ, Cadre X N → ind X 0 = 1 := fun X h => by simp [ind, h.zero]
        have h1 : ∀ X : Finset ℤ, Cadre X N → ind X N = 1 := fun X h => by simp [ind, h.fin]
        have := E 0
        simp only [add_zero, sub_zero, h0 A hA, h0 B hB, h1 A hA, h1 B hB] at this
        rcases ind01 A j with a | a <;> rcases ind01 A (N - j) with b | b <;>
          rcases ind01 B j with c | c <;> rcases ind01 B (N - j) with d | d <;>
          simp only [a, b, c, d] at this ⊢ <;> omega
      have fin : ind A j + ind A (N - j) = 0 := by
        by_contra hne; apply nc
        rcases ind01 A j with a | a <;> rcases ind01 A (N - j) with b | b <;>
          rcases ind01 B j with c | c <;> rcases ind01 B (N - j) with d | d <;>
          simp only [a, b, c, d] at E F hne <;> first
          | (exfalso; omega)
          | exact cong_miroir hom (N - j) (fun x => by have := E x; omega)
          | exact cong_miroir' hom N (N - j) (fun x => by
              have := E x; rw [show N - (N - j - x) = j + x by ring]; omega)
          | exact cong_miroir hom (N + j) (fun x => by
              have := E (x - j); rw [show j + (x - j) = x by ring, show N - (x - j) = N + j - x by ring] at this; omega)
          | exact cong_miroir' hom N (N + j) (fun x => by
              have := E (N - x); rw [show j + (N - x) = N + j - x by ring, show N - (N - x) = x by ring,
                show N - j - (N - x) = N - (N + j - x) by ring] at this; omega)
          | (exfalso; apply w0
             have z := antiperiode (w := fun v => ind A v + ind A (N - v) - ind B v - ind B (N - v)) (N := N) j0
               (fun v hv => by
                 by_contra hc
                 have o : ∀ X : Finset ℤ, Cadre X N → ind X v = 0 ∧ ind X (N - v) = 0 := fun X hX =>
                   ⟨if_neg fun h => hc ⟨hX.bas _ h, hX.haut _ h⟩,
                    if_neg fun h => hc (by have := hX.bas _ h; have := hX.haut _ h; constructor <;> omega)⟩
                 have o1 := o A hA; have o2 := o B hB
                 apply hv; simp only [o1.1, o1.2, o2.1, o2.2]; norm_num)
               (fun v => by
                 have := E v
                 rw [show j + v = v + j by ring, show N - j - v = N - (v + j) by ring] at this
                 show ind A v + ind A (N - v) - ind B v - ind B (N - v) + (ind A (v + j) + ind A (N - (v + j)) - ind B (v + j) - ind B (N - (v + j))) = 0
                 omega)
             intro v; have := z v; omega)
      rcases ind01 A j with a | a <;> rcases ind01 A (N - j) with b | b <;>
        rcases ind01 B j with c | c <;> rcases ind01 B (N - j) with d | d <;> omega
  intro x hx
  by_contra gx
  have b : 0 ≤ x ∧ x ≤ N := by
    rcases hx with h | h
    · exact ⟨hA.bas x h, hA.haut x h⟩
    · exact ⟨hB.bas x h, hB.haut x h⟩
  have n0 : x ≠ 0 := fun h => gx (h ▸ dvd_zero g)
  have nN : x ≠ N := fun h => gx (h ▸ gN)
  have := key (x.toNat + 1) x (by omega) (by omega) (by have := Int.self_le_toNat x; push_cast; omega) gx
  rcases hx with h | h
  · have := this.1; simp [ind, h] at this
  · have := this.2.2.1; simp [ind, h] at this
end Echelle
