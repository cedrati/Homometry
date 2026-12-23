/-
Section L (boue des ensembles symetriques) : les deux etapes algebriques de la preuve.
Auteur principal et responsable scientifique : Olivier CEDRATI ; co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).
-/
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.LinearAlgebra.Matrix.Symmetric
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

open Finset Matrix

namespace CedratiMaths.Homometry.Miroirs

/-- **Etape 3 : annulation par miroir.** Sur une classe d'aretes stable par le miroir `σ`
(involution), si `s` est invariant et `p` change de signe, les termes croises disparaissent. -/
theorem termes_croises_nuls {E R : Type*} [CommRing R] [NoZeroDivisors R] [CharZero R]
    (C : Finset E) (σ : E → E) (hσ : ∀ e ∈ C, σ e ∈ C) (hinv : ∀ e ∈ C, σ (σ e) = e)
    (s p : E → R) (hs : ∀ e ∈ C, s (σ e) = s e) (hp : ∀ e ∈ C, p (σ e) = - p e) :
    ∑ e ∈ C, s e * p e = 0 := by
  have h : ∑ e ∈ C, s e * p e = ∑ e ∈ C, s (σ e) * p (σ e) :=
    (Finset.sum_nbij' (s := C) (t := C) (f := fun e => s (σ e) * p (σ e)) (g := fun e => s e * p e)
      σ σ hσ hσ hinv hinv (fun e _ => rfl)).symm
  have h2 : ∑ e ∈ C, s (σ e) * p (σ e) = - ∑ e ∈ C, s e * p e := by
    rw [← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun e he => by rw [hs e he, hp e he]; ring
  have h3 : (2 : R) * ∑ e ∈ C, s e * p e = 0 := by linear_combination h.trans h2
  rcases mul_eq_zero.mp h3 with h4 | h4
  · exact absurd h4 two_ne_zero
  · exact h4

/-- Consequence : la quadrique de classe ne depend que des parties qui brisent la symetrie. -/
theorem quadrique_de_classe {E R : Type*} [CommRing R] [NoZeroDivisors R] [CharZero R]
    (C : Finset E) (σ : E → E) (hσ : ∀ e ∈ C, σ e ∈ C) (hinv : ∀ e ∈ C, σ (σ e) = e)
    (s p q : E → R) (hs : ∀ e ∈ C, s (σ e) = s e) (hp : ∀ e ∈ C, p (σ e) = - p e)
    (hq : ∀ e ∈ C, q (σ e) = - q e) :
    ∑ e ∈ C, (s e + p e) ^ 2 - ∑ e ∈ C, (s e + q e) ^ 2
      = ∑ e ∈ C, p e ^ 2 - ∑ e ∈ C, q e ^ 2 := by
  have hp0 := termes_croises_nuls C σ hσ hinv s p hs hp
  have hq0 := termes_croises_nuls C σ hσ hinv s q hs hq
  have e1 : ∑ e ∈ C, (s e + p e) ^ 2 = ∑ e ∈ C, s e ^ 2 + 2 * ∑ e ∈ C, s e * p e + ∑ e ∈ C, p e ^ 2 := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun e _ => by ring
  have e2 : ∑ e ∈ C, (s e + q e) ^ 2 = ∑ e ∈ C, s e ^ 2 + 2 * ∑ e ∈ C, s e * q e + ∑ e ∈ C, q e ^ 2 := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun e _ => by ring
  rw [e1, e2, hp0, hq0]; ring

/-- Les matrices symetriques forment un sous-module. -/
def symetriques (n K : Type*) [Fintype n] [Field K] : Submodule K (Matrix n n K) where
  carrier := {A | Aᵀ = A}
  add_mem' := by intro A B hA hB; simp only [Set.mem_ofPred_eq] at *; rw [Matrix.transpose_add, hA, hB]
  zero_mem' := by simp
  smul_mem' := by intro c A hA; simp only [Set.mem_ofPred_eq] at *; rw [Matrix.transpose_smul, hA]

/-- **Etape 5 : obstruction.** Aucune combinaison de regles symetriques ne produit une regle
antisymetrique non nulle, en caracteristique nulle. -/
theorem antisymetrique_hors_du_span {n K : Type*} [Fintype n] [Field K] [CharZero K]
    (S : Set (Matrix n n K)) (hS : ∀ A ∈ S, Aᵀ = A)
    (B : Matrix n n K) (hB : Bᵀ = -B) (hB0 : B ≠ 0) : B ∉ Submodule.span K S := by
  intro hmem
  have hsym : Bᵀ = B := (Submodule.span_le.mpr (fun A hA => hS A hA) : Submodule.span K S ≤ symetriques n K) hmem
  apply hB0
  have h2 : (2 : K) • B = 0 := by
    rw [two_smul]; nth_rewrite 1 [← hsym]; rw [hB, neg_add_cancel]
  exact (smul_eq_zero.mp h2).resolve_left two_ne_zero

/-- Forme ensembliste : le span des regles symetriques et l'espace des regles antisymetriques
ne se rencontrent qu'en zero ; le deficit est donc au moins la dimension de ce dernier. -/
theorem intersection_nulle {n K : Type*} [Fintype n] [Field K] [CharZero K]
    (S : Set (Matrix n n K)) (hS : ∀ A ∈ S, Aᵀ = A) (B : Matrix n n K)
    (hmem : B ∈ Submodule.span K S) (hB : Bᵀ = -B) : B = 0 := by
  by_contra h; exact antisymetrique_hors_du_span S hS B hB h hmem

end CedratiMaths.Homometry.Miroirs

#print axioms CedratiMaths.Homometry.Miroirs.termes_croises_nuls
#print axioms CedratiMaths.Homometry.Miroirs.quadrique_de_classe
#print axioms CedratiMaths.Homometry.Miroirs.antisymetrique_hors_du_span
#print axioms CedratiMaths.Homometry.Miroirs.intersection_nulle
