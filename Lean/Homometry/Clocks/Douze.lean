/-
Note 26 : sur une horloge, douze points suffisent.
Si deux ensembles de positions ont les mêmes formes à au plus 2r points (à rotation et retournement près, avec
multiplicité), alors leurs comptes orientés à r points sont égaux, quitte à retourner l'un des deux.
Avec le théorème de Pebody (r = 6), pris ici comme hypothèse explicite, les ensembles sont les mêmes à rotation et
retournement près.
Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeur IA : Claude (Anthropic).
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Image
import Mathlib.Data.ZMod.Defs
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Abel

namespace Douze
open Finset
set_option linter.unusedSimpArgs false
set_option linter.unusedSectionVars false
variable {G : Type} [AddCommGroup G] [Fintype G] [DecidableEq G]

/-- motif `P` posé en `g` -/
def pose (g : G) (P : Finset G) : Finset G := P.image (g + ·)
/-- motif `P` retourné, posé en `g` -/
def envers (g : G) (P : Finset G) : Finset G := P.image (g - ·)

theorem mem_pose {g x : G} {P : Finset G} : x ∈ pose g P ↔ x - g ∈ P := by
  simp only [pose, mem_image]
  exact ⟨by rintro ⟨a, h, rfl⟩; simpa using h, fun h => ⟨_, h, by abel⟩⟩
theorem mem_envers {g x : G} {P : Finset G} : x ∈ envers g P ↔ g - x ∈ P := by
  simp only [envers, mem_image]
  exact ⟨by rintro ⟨a, h, rfl⟩; simpa using h, fun h => ⟨_, h, by abel⟩⟩

/-- compte orienté : nombre de façons de poser `P` dans `X`, sans le retourner -/
def d (X P : Finset G) : ℤ := #{g : G | pose g P ⊆ X}
/-- le même, avec `P` retourné -/
def d' (X P : Finset G) : ℤ := #{g : G | envers g P ⊆ X}

/-- `Q` a la même forme que `P` : une rotation, ou un retournement, envoie `P` sur `Q`. -/
def Forme (P Q : Finset G) : Prop := ∃ g, Q = pose g P ∨ Q = envers g P
instance (P Q : Finset G) : Decidable (Forme P Q) := by unfold Forme; infer_instance
/-- nombre de parties de `X` qui ont la forme de `P` -/
def formes (X P : Finset G) : ℕ := #{Q ∈ X.powerset | Forme P Q}

/-! ### Des formes aux comptes -/
/-- nombre de façons d'envoyer `P` sur `Q` -/
def voies (P Q : Finset G) : ℤ := #{g : G | pose g P = Q} + #{g : G | envers g P = Q}

theorem voies_const {P Q : Finset G} (h : Forme P Q) : voies P Q = voies P P := by
  obtain ⟨h, rfl | rfl⟩ := h
  · unfold voies; congr 2
    · refine card_bij' (fun g _ => g - h) (fun g _ => g + h) ?_ ?_ (by simp) (by simp)
      · intro g hg; simp only [mem_filter, mem_univ, true_and] at hg ⊢
        ext x; have := Finset.ext_iff.1 hg (x + h); simp only [mem_pose] at this ⊢
        rw [show x - (g - h) = x + h - g by abel, this]; simp
      · intro g hg; simp only [mem_filter, mem_univ, true_and] at hg ⊢
        ext x; have := Finset.ext_iff.1 hg (x - h); simp only [mem_pose] at this ⊢
        rw [show x - (g + h) = x - h - g by abel, this]
    · refine card_bij' (fun g _ => g - h) (fun g _ => g + h) ?_ ?_ (by simp) (by simp)
      · intro g hg; simp only [mem_filter, mem_univ, true_and] at hg ⊢
        ext x; have := Finset.ext_iff.1 hg (x + h); simp only [mem_pose, mem_envers] at this ⊢
        rw [show g - h - x = g - (x + h) by abel, this]; simp
      · intro g hg; simp only [mem_filter, mem_univ, true_and] at hg ⊢
        ext x; have := Finset.ext_iff.1 hg (x - h); simp only [mem_pose, mem_envers] at this ⊢
        rw [show g + h - x = g - (x - h) by abel, this]
  · unfold voies; rw [add_comm]; congr 2
    · refine card_bij' (fun g _ => h - g) (fun g _ => h - g) ?_ ?_ (by simp) (by simp)
      · intro g hg; simp only [mem_filter, mem_univ, true_and] at hg ⊢
        ext x; have := Finset.ext_iff.1 hg (h - x); simp only [mem_pose, mem_envers] at this ⊢
        rw [show x - (h - g) = g - (h - x) by abel, this]; simp
      · intro g hg; simp only [mem_filter, mem_univ, true_and] at hg ⊢
        ext x; have := Finset.ext_iff.1 hg (h - x); simp only [mem_pose, mem_envers] at this ⊢
        rw [show h - g - x = h - x - g by abel, this]
    · refine card_bij' (fun g _ => h - g) (fun g _ => h - g) ?_ ?_ (by simp) (by simp)
      · intro g hg; simp only [mem_filter, mem_univ, true_and] at hg ⊢
        ext x; have := Finset.ext_iff.1 hg (h - x); simp only [mem_pose, mem_envers] at this ⊢
        rw [show h - g - x = h - x - g by abel, this]; simp
      · intro g hg; simp only [mem_filter, mem_univ, true_and] at hg ⊢
        ext x; have := Finset.ext_iff.1 hg (h - x); simp only [mem_pose, mem_envers] at this ⊢
        rw [show x - (h - g) = g - (h - x) by abel, this]

theorem compte (X P : Finset G) : d X P + d' X P = formes X P * voies P P := by
  have a : d X P = ∑ Q ∈ X.powerset with Forme P Q, (#{g : G | pose g P = Q} : ℤ) := by
    rw [d, card_eq_sum_card_fiberwise (f := fun g => pose g P) (t := {Q ∈ X.powerset | Forme P Q})]
    · push_cast; refine sum_congr rfl fun Q hQ => ?_
      congr 2; ext g; simp only [mem_filter, mem_univ, true_and, mem_powerset] at hQ ⊢
      exact ⟨fun h => h.2, fun h => ⟨h ▸ hQ.1, h⟩⟩
    · intro g hg; simp only [coe_filter, mem_univ, true_and, Set.mem_ofPred_eq, mem_powerset] at hg ⊢
      exact ⟨hg, g, Or.inl rfl⟩
  have b : d' X P = ∑ Q ∈ X.powerset with Forme P Q, (#{g : G | envers g P = Q} : ℤ) := by
    rw [d', card_eq_sum_card_fiberwise (f := fun g => envers g P) (t := {Q ∈ X.powerset | Forme P Q})]
    · push_cast; refine sum_congr rfl fun Q hQ => ?_
      congr 2; ext g; simp only [mem_filter, mem_univ, true_and, mem_powerset] at hQ ⊢
      exact ⟨fun h => h.2, fun h => ⟨h ▸ hQ.1, h⟩⟩
    · intro g hg; simp only [coe_filter, mem_univ, true_and, Set.mem_ofPred_eq, mem_powerset] at hg ⊢
      exact ⟨hg, g, Or.inr rfl⟩
  have c : ∑ Q ∈ X.powerset with Forme P Q, voies P Q = ∑ Q ∈ X.powerset with Forme P Q, voies P P :=
    sum_congr rfl fun Q hQ => voies_const (mem_filter.1 hQ).2
  rw [sum_const, nsmul_eq_mul] at c
  rw [a, b, ← sum_add_distrib]; exact c

/-! ### Le produit de deux comptes à r points est une somme de comptes à 2r points -/
theorem pose_union (g t : G) (P Q : Finset G) : pose g (P ∪ pose t Q) = pose g P ∪ pose (g + t) Q := by
  ext x; simp only [mem_pose, mem_union]; rw [show x - (g + t) = x - g - t by abel]
theorem envers_union (g t : G) (P Q : Finset G) : envers g (P ∪ pose t Q) = envers g P ∪ envers (g - t) Q := by
  ext x; simp only [mem_pose, mem_envers, mem_union]; rw [show g - t - x = g - x - t by abel]
theorem pose_union' (g t : G) (P Q : Finset G) : pose g (P ∪ envers t Q) = pose g P ∪ envers (g + t) Q := by
  ext x; simp only [mem_pose, mem_envers, mem_union]; rw [show g + t - x = t - (x - g) by abel]
theorem envers_union' (g t : G) (P Q : Finset G) : envers g (P ∪ envers t Q) = envers g P ∪ pose (g - t) Q := by
  ext x; simp only [mem_pose, mem_envers, mem_union]; rw [show x - (g - t) = t - (g - x) by abel]

theorem produit (e : G → G → G) (he : ∀ g, Function.Bijective (e g)) (p q : G → Prop) [DecidablePred p] [DecidablePred q] :
    (#{g : G | p g} : ℤ) * #{g : G | q g} = ∑ t : G, (#{g : G | p g ∧ q (e g t)} : ℤ) := by
  simp only [card_filter, Nat.cast_sum, sum_mul_sum]
  rw [sum_comm (s := univ) (t := univ) (f := fun t g => ((if p g ∧ q (e g t) then 1 else 0 : ℕ) : ℤ))]
  refine sum_congr rfl fun g _ => ?_
  rw [← (he g).sum_comp (fun j => ((if p g then 1 else 0 : ℕ) : ℤ) * ((if q j then 1 else 0 : ℕ) : ℤ))]
  refine sum_congr rfl fun t _ => ?_
  by_cases h1 : p g <;> by_cases h2 : q (e g t) <;> simp [h1, h2]
theorem bp (g : G) : Function.Bijective (g + · : G → G) := (Equiv.addLeft g).bijective
theorem bm (g : G) : Function.Bijective (g - · : G → G) := (Equiv.subLeft g).bijective

theorem meme_sens (X P Q : Finset G) :
    d X P * d X Q + d' X P * d' X Q = ∑ t : G, (d X (P ∪ pose t Q) + d' X (P ∪ pose t Q)) := by
  unfold d d'
  rw [produit _ bp, produit _ bm, ← sum_add_distrib]
  simp only [pose_union, envers_union, union_subset_iff]
theorem sens_contraire (X P Q : Finset G) :
    d X P * d' X Q + d' X P * d X Q = ∑ t : G, (d X (P ∪ envers t Q) + d' X (P ∪ envers t Q)) := by
  unfold d d'
  rw [produit _ bp, produit _ bm, ← sum_add_distrib]
  simp only [pose_union', envers_union', union_subset_iff]

/-! ### Le théorème -/
/-- mêmes formes jusqu'à `k` points -/
def MemesFormes (k : ℕ) (X Y : Finset G) : Prop := ∀ P : Finset G, #P ≤ k → formes X P = formes Y P

/-- **Doubler pour oublier le sens.** Mêmes formes jusqu'à `r + j` points, où un motif d'au plus `j` points distingue
`X` de son miroir : les comptes orientés jusqu'à `r` points sont ceux de `X` ou ceux de son miroir. -/
theorem orienter {r j : ℕ} (hj : j ≤ r) {X Y : Finset G} (h : MemesFormes (r + j) X Y) {S : Finset G} (hS : #S ≤ j)
    (aS : d X S ≠ d' X S) :
    (∀ P : Finset G, #P ≤ r → d Y P = d X P ∧ d' Y P = d' X P) ∨ (∀ P : Finset G, #P ≤ r → d Y P = d' X P ∧ d' Y P = d X P) := by
  have D : ∀ P : Finset G, #P ≤ r + j → d X P + d' X P = d Y P + d' Y P := fun P hP => by
    rw [compte, compte, h P hP]
  have cp : ∀ t (P : Finset G), #(pose t P) ≤ #P := fun _ _ => card_image_le
  have ce : ∀ t (P : Finset G), #(envers t P) ≤ #P := fun _ _ => card_image_le
  have pr : ∀ P : Finset G, #P ≤ r → (d X P - d' X P) * (d X S - d' X S) = (d Y P - d' Y P) * (d Y S - d' Y S) := by
    intro P hP
    have a : ∑ t : G, (d X (P ∪ pose t S) + d' X (P ∪ pose t S)) = ∑ t : G, (d Y (P ∪ pose t S) + d' Y (P ∪ pose t S)) :=
      sum_congr rfl fun t _ => D _ ((card_union_le _ _).trans (by have := cp t S; omega))
    have b : ∑ t : G, (d X (P ∪ envers t S) + d' X (P ∪ envers t S)) = ∑ t : G, (d Y (P ∪ envers t S) + d' Y (P ∪ envers t S)) :=
      sum_congr rfl fun t _ => D _ ((card_union_le _ _).trans (by have := ce t S; omega))
    rw [← meme_sens, ← meme_sens] at a
    rw [← sens_contraire, ← sens_contraire] at b
    linear_combination a - b
  have u0 : d X S - d' X S ≠ 0 := sub_ne_zero.2 aS
  have s := pr S (hS.trans hj)
  have : (d Y S - d' Y S - (d X S - d' X S)) * (d Y S - d' Y S + (d X S - d' X S)) = 0 := by linear_combination -s
  rcases mul_eq_zero.1 this with e | e
  · left; intro P hP
    have q := pr P hP; have w := D P (by omega)
    have : (d Y P - d' Y P - (d X P - d' X P)) * (d X S - d' X S) = 0 := by linear_combination -q - (d Y P - d' Y P) * e
    rcases mul_eq_zero.1 this with f | f
    · constructor <;> omega
    · exact (u0 f).elim
  · right; intro P hP
    have q := pr P hP; have w := D P (by omega)
    have : (d Y P - d' Y P + (d X P - d' X P)) * (d X S - d' X S) = 0 := by linear_combination q + (d Y P - d' Y P) * e
    rcases mul_eq_zero.1 this with f | f
    · constructor <;> omega
    · exact (u0 f).elim

theorem d_miroir (X P : Finset G) : d (envers 0 X) P = d' X P := by
  unfold d d'; congr 1
  refine card_bij' (fun g _ => -g) (fun g _ => -g) ?_ ?_ (by simp) (by simp) <;>
  · intro g hg; simp only [mem_filter, mem_univ, true_and] at hg ⊢
    intro x hx
    have := @hg (-x) (by simp only [mem_pose, mem_envers] at hx ⊢; convert hx using 1; abel)
    simpa [mem_envers] using this

/-- les comptes orientés jusqu'à `r` points déterminent toute partie de `G`, à translation près -/
def Reconstruit (G : Type) [AddCommGroup G] [Fintype G] [DecidableEq G] (r : ℕ) : Prop :=
  ∀ X Y : Finset G, (∀ P : Finset G, #P ≤ r → d X P = d Y P) → ∃ g, Y = pose g X

/-- **Le double suffit sans le sens.** -/
theorem double {r : ℕ} (hr : Reconstruit G r) {X Y : Finset G} (h : MemesFormes (2 * r) X Y) : Forme X Y := by
  by_cases s : ∃ S : Finset G, #S ≤ r ∧ d X S ≠ d' X S
  · obtain ⟨S, hS, aS⟩ := s
    rcases orienter le_rfl (by rwa [← two_mul]) hS aS with e | e
    · obtain ⟨g, hg⟩ := hr X Y fun P hP => (e P hP).1.symm
      exact ⟨g, Or.inl hg⟩
    · obtain ⟨g, hg⟩ := hr (envers 0 X) Y fun P hP => by rw [d_miroir, (e P hP).1]
      refine ⟨g, Or.inr ?_⟩
      rw [hg]; ext x; simp only [mem_pose, mem_envers]; rw [show 0 - (x - g) = g - x by abel]
  · push Not at s
    -- X a les mêmes comptes que son miroir ; ceux de Y aussi, car (d - d')² est déterminé
    have D : ∀ (Z : Finset G) (P : Finset G), d Z P + d' Z P = formes Z P * voies P P := compte
    have sq : ∀ P : Finset G, #P ≤ r → d Y P = d' Y P := by
      intro P hP
      by_contra k
      rcases orienter (X := Y) (Y := X) le_rfl (fun Q hQ => (h Q (by omega)).symm) hP k with e | e
      · exact k (by rw [← (e P hP).1, ← (e P hP).2]; exact s P hP)
      · exact k (by rw [← (e P hP).1, ← (e P hP).2]; exact (s P hP).symm)
    obtain ⟨g, hg⟩ := hr X Y fun P hP => by
      have a := D X P; have b := D Y P; rw [h P (by omega)] at a
      have := s P hP; have := sq P hP; omega
    exact ⟨g, Or.inl hg⟩

/-- Version plus fine : si un motif d'au plus `j` points distingue `X` de son miroir, `r + j` points suffisent. -/
theorem plus_fin {r j : ℕ} (hr : Reconstruit G r) (hj : j ≤ r) {X Y : Finset G} (h : MemesFormes (r + j) X Y) {S : Finset G}
    (hS : #S ≤ j) (aS : d X S ≠ d' X S) : Forme X Y := by
  rcases orienter hj h hS aS with e | e
  · obtain ⟨g, hg⟩ := hr X Y fun P hP => (e P hP).1.symm
    exact ⟨g, Or.inl hg⟩
  · obtain ⟨g, hg⟩ := hr (envers 0 X) Y fun P hP => by rw [d_miroir, (e P hP).1]
    refine ⟨g, Or.inr ?_⟩
    rw [hg]; ext x; simp only [mem_pose, mem_envers]; rw [show 0 - (x - g) = g - x by abel]

/-- **Théorème de Pebody (2004)**, comme hypothèse : six points orientés suffisent sur toute horloge. -/
def Pebody : Prop := ∀ (n : ℕ) [NeZero n], Reconstruit (ZMod n) 6

/-- **Sur une horloge, les formes à au plus douze points suffisent.** -/
theorem douze (hP : Pebody) (n : ℕ) [NeZero n] (X Y : Finset (ZMod n)) (h : MemesFormes 12 X Y) : Forme X Y :=
  double (hP n) h

end Douze
#print axioms Douze.double
#print axioms Douze.douze
#print axioms Douze.orienter
#print axioms Douze.plus_fin
