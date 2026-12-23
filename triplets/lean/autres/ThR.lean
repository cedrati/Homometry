import Mathlib.RingTheory.Polynomial.Resultant.Basic
import Mathlib.RingTheory.LocalRing.ResidueField.Basic

/-!
# Cœur du Théorème R (homométrie) : unicité de la factorisation en blocs

Si deux polynômes unitaires sur un anneau local ont la même factorisation unitaire
modulo l'idéal maximal en deux facteurs premiers entre eux, et le même produit,
alors leurs facteurs coïncident. C'est l'argument qui ramène l'égalité de tous les
multiensembles de longueurs à l'égalité classe par classe (lemme de type Hensel,
partie unicité). Preuve par le résultant : aucun recours à la complétude.
-/

open Polynomial IsLocalRing

namespace CedratiMaths.Homometry.TheoremR

variable {R : Type*} [CommRing R] [IsLocalRing R]

/-- Deux unitaires dont les réductions sont premières entre elles sont premiers entre eux. -/
theorem isCoprime_of_isCoprime_map {f g : R[X]} (hf : f.Monic) (hg : g.Monic)
    (h : IsCoprime (f.map (residue R)) (g.map (residue R))) : IsCoprime f g := by
  have hres : IsUnit (resultant (f.map (residue R)) (g.map (residue R))) :=
    (isUnit_resultant_iff_isCoprime (hf.map _)).mpr h
  rw [hf.natDegree_map, hg.natDegree_map, resultant_map_map] at hres
  exact (isUnit_resultant_iff_isCoprime hf).mp ((isUnit_map_iff (residue R) _).mp hres)

/-- **Unicité de la factorisation en blocs** sur un anneau local. -/
theorem block_factor_unique {g₁ g₂ h₁ h₂ : R[X]}
    (hg₁ : g₁.Monic) (hh₁ : h₁.Monic) (hh₂ : h₂.Monic)
    (hprod : g₁ * g₂ = h₁ * h₂)
    (e₁ : g₁.map (residue R) = h₁.map (residue R))
    (e₂ : g₂.map (residue R) = h₂.map (residue R))
    (hcop : IsCoprime (g₁.map (residue R)) (g₂.map (residue R))) :
    g₁ = h₁ ∧ g₂ = h₂ := by
  have c : IsCoprime g₁ h₂ := isCoprime_of_isCoprime_map hg₁ hh₂ (by rwa [← e₂])
  have hdvd : g₁ ∣ h₁ := c.dvd_of_dvd_mul_right ⟨g₂, by rw [← hprod]⟩
  have hdeg : h₁.natDegree ≤ g₁.natDegree := by
    rw [← hh₁.natDegree_map (residue R), ← hg₁.natDegree_map (residue R), e₁]
  have h1 : h₁ = g₁ := eq_of_monic_of_dvd_of_natDegree_le hg₁ hh₁ hdvd hdeg
  subst h1
  refine ⟨rfl, ?_⟩
  have : h₁ * (g₂ - h₂) = 0 := by rw [mul_sub, hprod, sub_self]
  exact sub_eq_zero.mp (hh₁.mul_right_eq_zero_iff.mp this)

/-- **Version à un nombre fini quelconque de blocs** (une classe de longueur par bloc). -/
theorem blocks_unique {ι : Type*} [DecidableEq ι] (s : Finset ι) (g h : ι → R[X])
    (hg : ∀ i ∈ s, (g i).Monic) (hh : ∀ i ∈ s, (h i).Monic)
    (hprod : ∏ i ∈ s, g i = ∏ i ∈ s, h i)
    (e : ∀ i ∈ s, (g i).map (residue R) = (h i).map (residue R))
    (hcop : ∀ i ∈ s, ∀ j ∈ s, i ≠ j →
      IsCoprime ((g i).map (residue R)) ((g j).map (residue R))) :
    ∀ i ∈ s, g i = h i := by
  intro i hi
  have hp : g i * ∏ j ∈ s.erase i, g j = h i * ∏ j ∈ s.erase i, h j := by
    rw [Finset.mul_prod_erase s g hi, Finset.mul_prod_erase s h hi, hprod]
  refine (block_factor_unique (hg i hi) (hh i hi)
    (monic_prod_of_monic _ _ fun j hj => hh j (Finset.mem_of_mem_erase hj)) hp (e i hi) ?_ ?_).1
  · rw [Polynomial.map_prod, Polynomial.map_prod]
    exact Finset.prod_congr rfl fun j hj => e j (Finset.mem_of_mem_erase hj)
  · rw [Polynomial.map_prod]
    exact IsCoprime.prod_right fun j hj =>
      hcop i hi j (Finset.mem_of_mem_erase hj) (Finset.ne_of_mem_erase hj).symm

end CedratiMaths.Homometry.TheoremR
#print axioms CedratiMaths.Homometry.TheoremR.block_factor_unique
#print axioms CedratiMaths.Homometry.TheoremR.blocks_unique
