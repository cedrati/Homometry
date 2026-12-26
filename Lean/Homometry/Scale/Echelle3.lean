/-
Lemme des extrémités : les triplets restants engendrent toutes les positions à partir des deux bouts.
Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeur IA : Claude (Anthropic).
-/
import Homometry.Scale.Echelle2

namespace Echelle
open LaurentPolynomial hiding T
open Trois

/-- Une étape : si la tranche `N - j` est la même et si aucune position plus proche des bouts n'y contribue,
la distance `j` aux deux bouts est vide dans les deux ensembles. -/
theorem pas {A B : Finset ℤ} {N j : ℤ} (j0 : 0 < j) (jN : j < N) (hA : Cadre A N) (hB : Cadre B N)
    (hom : pol A * lop A = pol B * lop B) (nc : ¬ Cong A B)
    (S : ∀ v, tc A (N - j) v = tc B (N - j) v)
    (mid : ∀ c, 0 < c → c < j → (ind A c * ind A (c + (N - j)) = 0 ∧ ind B c * ind B (c + (N - j)) = 0)) :
    ind A j = 0 ∧ ind A (N - j) = 0 ∧ ind B j = 0 ∧ ind B (N - j) = 0 := by
  have w0 : ¬ ∀ v, ind A v + ind A (N - v) = ind B v + ind B (N - v) := by
    intro h; apply nc
    exact cong_miroir hom N (fun x => by have := h x; omega)
  have E : ∀ v, _ := fun v => S v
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

/-- **Lemme des extrémités.** `A` et `B` ont pour extrémités `0` et `N`, la même taille, les mêmes distances, mais pas
les mêmes triplets. Si une position à distance `j` d'un bout est occupée dans `A` ou dans `B`, alors `N - j` est un côté
d'un triplet restant, ou bien `j = i + i'` avec `i` et `N - i'` dans le même ensemble. -/
theorem bouts (A B : Finset ℤ) (N j : ℤ) (hA : Cadre A N) (hB : Cadre B N) (hn : A.card = B.card)
    (hd : distances A = distances B) (hne : triplets A ≠ triplets B) (j0 : 0 < j) (jN : j < N)
    (occ : j ∈ A ∨ N - j ∈ A ∨ j ∈ B ∨ N - j ∈ B) :
    (∃ t ∈ (triplets A - triplets B) + (triplets B - triplets A),
      t.1 = N - j ∨ t.2 = N - j ∨ t.1 + t.2 = N - j) ∨
    ∃ i i', 0 < i ∧ 0 < i' ∧ i + i' = j ∧ ((i ∈ A ∧ N - i' ∈ A) ∨ (i ∈ B ∧ N - i' ∈ B)) := by
  by_contra hc
  rw [not_or] at hc
  obtain ⟨h1, h2⟩ := hc
  have key : ∀ p q, 0 < p → 0 < q → (p = N - j ∨ q = N - j ∨ p + q = N - j) → Sy A p q = Sy B p q := by
    have k : ∀ p q, 0 < p → p ≤ q → (p = N - j ∨ q = N - j ∨ p + q = N - j) → Sy A p q = Sy B p q := by
      intro p q hp hq h
      apply Sy_eq hp hq
      by_contra c
      apply h1
      refine ⟨(p, q), ?_, h⟩
      rw [Multiset.mem_add, ← Multiset.count_pos, ← Multiset.count_pos, Multiset.count_sub, Multiset.count_sub]; omega
    intro p q hp hq h
    rcases le_total p q with l | l
    · exact k p q hp l h
    · rw [Sy_comm A, Sy_comm B]; exact k q p hq l (by omega)
  have S : ∀ v, tc A (N - j) v = tc B (N - j) v := by
    intro v
    have hu : 0 < N - j := by omega
    by_cases v0 : v = 0 ∨ v = N - j
    · rw [tc_zero _ _ _ v0, tc_zero _ _ _ v0, ← dist_count A hu, ← dist_count B hu, hd]
    rcases lt_or_gt_of_ne (fun h => v0 (Or.inl h)) with a | a
    · rw [tc_neg, tc_neg]; exact key _ _ hu (by omega) (Or.inl rfl)
    · rcases lt_or_gt_of_ne (fun h => v0 (Or.inr h)) with b | b
      · rw [tc_mid, tc_mid]; exact key _ _ a (by omega) (Or.inr (Or.inr (by ring)))
      · rw [tc_grand, tc_grand]; exact key _ _ hu (by omega) (Or.inl rfl)
  have z : ∀ X : Finset ℤ, (∀ c, 0 < c → c < j → ¬ (c ∈ X ∧ c + (N - j) ∈ X)) →
      ∀ c, 0 < c → c < j → ind X c * ind X (c + (N - j)) = 0 := by
    intro X h c c0 cj
    by_cases a : c ∈ X
    · have : c + (N - j) ∉ X := fun b => h c c0 cj ⟨a, b⟩
      simp [ind, this]
    · simp [ind, a]
  have m := pas j0 jN hA hB
    (by rw [pol_sort, lop_sort, pol_sort, lop_sort]; exact autoc_dist hd (by simpa using hn))
    (fun hc => hne (trip_ext fun p q => Sy_cong hc p q)) S
    (fun c c0 cj => ⟨
      z A (fun c c0 cj h => h2 ⟨c, j - c, c0, by omega, by ring, Or.inl ⟨h.1, by
        rw [show N - (j - c) = c + (N - j) by ring]; exact h.2⟩⟩) c c0 cj,
      z B (fun c c0 cj h => h2 ⟨c, j - c, c0, by omega, by ring, Or.inr ⟨h.1, by
        rw [show N - (j - c) = c + (N - j) by ring]; exact h.2⟩⟩) c c0 cj⟩)
  unfold ind at m
  rcases occ with h | h | h | h <;> simp [h] at m
end Echelle
#print axioms Echelle.bouts
