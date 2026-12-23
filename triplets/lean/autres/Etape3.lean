import Mathlib.RingTheory.TensorProduct.Maps
import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.RingTheory.Ideal.Quotient.Operations
import Mathlib.Algebra.Module.Torsion.Basic
import Mathlib.RingTheory.Nilpotent.Basic

/-!
# Boue du produit fibré : étape 3 (caractère non trivial)

Auteur principal et responsable scientifique : Olivier CEDRATI.
Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).

`G` groupe fini agissant sur l'anneau commutatif `S` ; `B` est l'anneau des invariants
(hypothèse `hinv`) ; `|G|` est inversible dans `B`.
-/

open scoped TensorProduct
open Polynomial

namespace Reflexions

set_option linter.unusedSectionVars false
set_option linter.deprecated false

variable {G B S : Type*} [Group G] [Fintype G] [CommRing B] [CommRing S] [Algebra B S]
  [MulSemiringAction G S] [SMulCommClass G B S]

/-- Restriction au graphe `y = g x` : `a ⊗ b ↦ a * (g • b)`. -/
noncomputable def graphe (g : G) : S ⊗[B] S →ₐ[B] S :=
  Algebra.TensorProduct.lift (AlgHom.id B S) (MulSemiringAction.toAlgHom B S g)
    (fun _ _ => Commute.all _ _)

@[simp] lemma graphe_tmul (g : G) (a b : S) :
    graphe (B := B) g (a ⊗ₜ b) = a * (g • b) := by
  simp [graphe]

/-- Action de `g` sur le second facteur. -/
noncomputable def droite (g : G) : S ⊗[B] S →ₐ[B] S ⊗[B] S :=
  Algebra.TensorProduct.map (AlgHom.id B S) (MulSemiringAction.toAlgHom B S g)

@[simp] lemma droite_tmul (g : G) (a b : S) :
    droite (B := B) g (a ⊗ₜ b) = a ⊗ₜ (g • b) := by
  simp [droite]

lemma droite_mul (g h : G) (x : S ⊗[B] S) :
    droite g (droite h x) = droite (g * h) x := by
  induction x with
  | tmul a b => simp [mul_smul]
  | add x y hx hy => simp [hx, hy]

lemma droite_one (x : S ⊗[B] S) : droite (1 : G) x = x := by
  induction x with
  | tmul a b => simp
  | add x y hx hy => simp [hx, hy]

lemma graphe_one_droite (g : G) (x : S ⊗[B] S) :
    graphe (1 : G) (droite g x) = graphe g x := by
  induction x with
  | tmul a b => simp
  | add x y hx hy => simp [hx, hy]

/-- La somme des translatés d'un élément est de la forme `s ⊗ 1`. -/
lemma somme_droite (hinv : ∀ s : S, (∀ g : G, g • s = s) → ∃ b : B, algebraMap B S b = s)
    (x : S ⊗[B] S) :
    ∑ g : G, droite g x = (graphe (1 : G) (∑ g : G, droite g x)) ⊗ₜ[B] (1 : S) := by
  induction x with
  | add x y hx hy =>
    simp only [map_add, Finset.sum_add_distrib, TensorProduct.add_tmul]
    rw [← hx, ← hy]
  | tmul a b =>
    obtain ⟨c, hc⟩ := hinv (∑ g : G, g • b) (by
      intro h
      rw [Finset.smul_sum]
      simp only [← mul_smul]
      exact Fintype.sum_equiv (Equiv.mulLeft h) _ _ (fun _ => rfl))
    have : ∑ g : G, droite (B := B) g (a ⊗ₜ b) = a ⊗ₜ[B] (algebraMap B S c) := by
      simp only [droite_tmul, ← TensorProduct.tmul_sum, hc]
    rw [this, graphe_tmul, smul_algebraMap, Algebra.algebraMap_eq_smul_one,
      TensorProduct.tmul_smul, mul_smul_comm, mul_one, TensorProduct.smul_tmul']

/-- Un élément invariant à droite est de la forme `s ⊗ 1`. -/
lemma invariant_droite (hinv : ∀ s : S, (∀ g : G, g • s = s) → ∃ b : B, algebraMap B S b = s)
    (hG : IsUnit (Fintype.card G : B)) (x : S ⊗[B] S)
    (hx : ∀ g : G, droite g x = x) :
    (graphe (1 : G) x) ⊗ₜ[B] (1 : S) = x := by
  have h := somme_droite hinv x
  simp only [hx, Finset.sum_const, Finset.card_univ] at h
  rw [← Nat.cast_smul_eq_nsmul B, map_smul, ← TensorProduct.smul_tmul'] at h
  exact (hG.smul_left_cancel.mp h).symm

/-- **Fait préliminaire.** Un élément nul sur tous les graphes est nilpotent,
d'exposant au plus `|G|`. -/
theorem nilpotent_of_graphes
    (hinv : ∀ s : S, (∀ g : G, g • s = s) → ∃ b : B, algebraMap B S b = s)
    (hG : IsUnit (Fintype.card G : B)) (x : S ⊗[B] S)
    (hx : ∀ g : G, graphe g x = 0) : x ^ Fintype.card G = 0 := by
  classical
  let P : (S ⊗[B] S)[X] := ∏ g : G, (X - C (droite g x))
  have hP : ∀ h : G, P.map (droite (B := B) h : S ⊗[B] S →ₐ[B] S ⊗[B] S).toRingHom = P := by
    intro h
    simp only [P, Polynomial.map_prod, Polynomial.map_sub, Polynomial.map_X, Polynomial.map_C]
    refine Fintype.prod_equiv (Equiv.mulLeft h) _ _ (fun g => ?_)
    have : (droite (B := B) h : S ⊗[B] S →ₐ[B] S ⊗[B] S).toRingHom (droite g x)
        = droite (h * g) x := droite_mul h g x
    rw [this]; rfl
  have hQ : P.map (graphe (B := B) (1 : G) : S ⊗[B] S →ₐ[B] S).toRingHom
      = X ^ Fintype.card G := by
    simp only [P, Polynomial.map_prod, Polynomial.map_sub, Polynomial.map_X, Polynomial.map_C]
    have : ∀ g : G, graphe (1 : G) (droite g x) = 0 :=
      fun g => (graphe_one_droite g x).trans (hx g)
    simp [this]
  have hX : P = X ^ Fintype.card G := by
    ext n
    have h1 : ∀ h : G, droite h (P.coeff n) = P.coeff n := by
      intro h
      have := congrArg (fun p => p.coeff n) (hP h)
      simpa [Polynomial.coeff_map] using this
    have h2 : graphe (1 : G) (P.coeff n) = (X ^ Fintype.card G : S[X]).coeff n := by
      have := congrArg (fun p => p.coeff n) hQ
      simpa [Polynomial.coeff_map] using this
    rw [← invariant_droite hinv hG _ h1, h2, coeff_X_pow, coeff_X_pow]
    split_ifs
    · rfl
    · simp
  have h0 : P.eval x = 0 := by
    simp only [P, eval_prod]
    refine Finset.prod_eq_zero (Finset.mem_univ (1 : G)) ?_
    simp [droite_one]
  rw [hX] at h0
  simpa using h0

/-- Semi-invariants de caractère `χ`. -/
def semi (χ : G →* Bˣ) : Submodule B S where
  carrier := {m | ∀ g : G, g • m = (χ g : B) • m}
  add_mem' ha hb g := by rw [smul_add, ha g, hb g, smul_add]
  zero_mem' g := by simp
  smul_mem' b m hm g := by rw [smul_comm, hm g, smul_comm]

/-- L'élément `m₁ ⊗ m₂ - m₂ ⊗ m₁` s'annule sur tous les graphes. -/
theorem graphe_antisym (χ : G →* Bˣ) {m₁ m₂ : S}
    (h₁ : m₁ ∈ semi χ) (h₂ : m₂ ∈ semi χ) (g : G) :
    graphe g (m₁ ⊗ₜ[B] m₂ - m₂ ⊗ₜ[B] m₁) = 0 := by
  rw [map_sub, graphe_tmul, graphe_tmul, h₁ g, h₂ g, mul_smul_comm, mul_smul_comm,
    mul_comm, sub_self]

/-- Somme tordue `∑ χ(g)⁻¹ g`, à valeurs dans les semi-invariants. -/
noncomputable def tordue (χ : G →* Bˣ) : S →ₗ[B] semi (S := S) χ :=
  LinearMap.codRestrict (semi χ)
    (∑ g : G, ((χ g)⁻¹ : Bˣ).val • (MulSemiringAction.toAlgHom B S g).toLinearMap) (by
      intro s h
      simp only [LinearMap.sum_apply, LinearMap.smul_apply, AlgHom.toLinearMap_apply,
        MulSemiringAction.toAlgHom_apply, Finset.smul_sum]
      refine Fintype.sum_equiv (Equiv.mulLeft h) _ _ (fun g => ?_)
      have key : ((χ g)⁻¹ : Bˣ).val = (χ h : B) * ((χ (h * g))⁻¹ : Bˣ).val := by
        rw [← Units.val_mul, map_mul, mul_inv, mul_inv_cancel_left]
      rw [Equiv.coe_mulLeft, smul_comm h, key, mul_smul, mul_smul])

lemma tordue_apply (χ : G →* Bˣ) (m : semi (S := S) χ) :
    tordue χ (m : S) = (Fintype.card G : B) • m := by
  apply Subtype.ext
  have : ∀ g : G, ((χ g)⁻¹ : Bˣ).val • (g • (m : S)) = m := by
    intro g; rw [m.2 g, smul_smul, Units.inv_mul, one_smul]
  change (∑ g : G, ((χ g)⁻¹ : Bˣ).val • (MulSemiringAction.toAlgHom B S g).toLinearMap) (m : S)
    = (Fintype.card G : B) • (m : S)
  rw [LinearMap.sum_apply]
  change ∑ g : G, ((χ g)⁻¹ : Bˣ).val • (g • (m : S)) = _
  rw [Finset.sum_congr rfl (fun g _ => this g), Finset.sum_const, Finset.card_univ,
    Nat.cast_smul_eq_nsmul]

/-- **Non-nullité.** Si `m₁, m₂` sont indépendants modulo un idéal maximal `𝔪`
(« générateurs minimaux distincts »), alors `m₁ ⊗ m₂ - m₂ ⊗ m₁ ≠ 0` dans `S ⊗_B S`. -/
theorem antisym_ne_zero (χ : G →* Bˣ) (hG : IsUnit (Fintype.card G : B))
    (𝔪 : Ideal B) [𝔪.IsMaximal] (m₁ m₂ : semi (S := S) χ)
    (hli : LinearIndependent (B ⧸ 𝔪)
      ![(Submodule.Quotient.mk m₁ : semi (S := S) χ ⧸ (𝔪 • ⊤ : Submodule B (semi (S := S) χ))),
        Submodule.Quotient.mk m₂]) :
    (m₁ : S) ⊗ₜ[B] (m₂ : S) - (m₂ : S) ⊗ₜ[B] (m₁ : S) ≠ 0 := by
  let : Field (B ⧸ 𝔪) := Ideal.Quotient.field 𝔪
  let V := semi (S := S) χ ⧸ (𝔪 • ⊤ : Submodule B (semi (S := S) χ))
  have hdual : ∀ i : Fin 2, ∃ f : V →ₗ[B ⧸ 𝔪] (B ⧸ 𝔪),
      ∀ j, f (![(Submodule.Quotient.mk m₁ : V), Submodule.Quotient.mk m₂] j)
        = if j = i then 1 else 0 := by
    intro i
    obtain ⟨f, hf⟩ := LinearMap.exists_extend ((Finsupp.lapply i : (Fin 2 →₀ (B ⧸ 𝔪)) →ₗ[B ⧸ 𝔪] (B ⧸ 𝔪)).comp hli.repr)
    refine ⟨f, fun j => ?_⟩
    have hj := hli.repr_eq_single j ⟨_, Submodule.subset_span ⟨j, rfl⟩⟩ rfl
    have := LinearMap.congr_fun hf ⟨_, Submodule.subset_span ⟨j, rfl⟩⟩
    simp only [LinearMap.comp_apply, Submodule.subtype_apply] at this
    rw [this]
    erw [hj]
    change (Finsupp.single j (1 : B ⧸ 𝔪)) i = _
    simp only [Finsupp.single_apply, eq_comm]
  obtain ⟨f₁, hf₁⟩ := hdual 0
  obtain ⟨f₂, hf₂⟩ := hdual 1
  have a11 : f₁ (Submodule.Quotient.mk m₁) = 1 := by simpa using hf₁ 0
  have a12 : f₁ (Submodule.Quotient.mk m₂) = 0 := by simpa using hf₁ 1
  have a21 : f₂ (Submodule.Quotient.mk m₁) = 0 := by simpa using hf₂ 0
  have a22 : f₂ (Submodule.Quotient.mk m₂) = 1 := by simpa using hf₂ 1
  let φ (f : V →ₗ[B ⧸ 𝔪] (B ⧸ 𝔪)) : S →ₗ[B] (B ⧸ 𝔪) :=
    (f.restrictScalars B).comp ((Submodule.mkQ _).comp (tordue χ))
  have hφ : ∀ f (m : semi (S := S) χ),
      φ f (m : S) = (Fintype.card G : B) • f (Submodule.Quotient.mk m) := by
    intro f m
    change (f.restrictScalars B) (Submodule.mkQ _ (tordue χ (m : S))) = _
    rw [tordue_apply, map_smul, map_smul]; rfl
  intro h0
  have h := congrArg
    (TensorProduct.lift ((LinearMap.mul B (B ⧸ 𝔪)).compl₁₂ (φ f₁) (φ f₂))) h0
  simp only [map_sub, map_zero, TensorProduct.lift.tmul, LinearMap.compl₁₂_apply,
    LinearMap.mul_apply', hφ, a11, a12, a21, a22, smul_zero, sub_zero] at h
  have hu : IsUnit ((Fintype.card G : B) • (1 : B ⧸ 𝔪)) := by
    rw [← Algebra.algebraMap_eq_smul_one]
    exact hG.map (algebraMap B (B ⧸ 𝔪))
  exact (hu.mul hu).ne_zero h

/-- **Étape 3.** S'il existe un caractère `χ` et deux semi-invariants indépendants modulo
un idéal maximal, le produit fibré `S ⊗_B S` n'est pas réduit. -/
theorem not_isReduced
    (hinv : ∀ s : S, (∀ g : G, g • s = s) → ∃ b : B, algebraMap B S b = s)
    (hG : IsUnit (Fintype.card G : B)) (χ : G →* Bˣ)
    (𝔪 : Ideal B) [𝔪.IsMaximal] (m₁ m₂ : semi (S := S) χ)
    (hli : LinearIndependent (B ⧸ 𝔪)
      ![(Submodule.Quotient.mk m₁ : semi (S := S) χ ⧸ (𝔪 • ⊤ : Submodule B (semi (S := S) χ))),
        Submodule.Quotient.mk m₂]) :
    ¬ IsReduced (S ⊗[B] S) := by
  intro hred
  refine antisym_ne_zero χ hG 𝔪 m₁ m₂ hli (hred.eq_zero _ ⟨Fintype.card G, ?_⟩)
  exact nilpotent_of_graphes hinv hG _ (graphe_antisym χ m₁.2 m₂.2)

end Reflexions

#print axioms Reflexions.nilpotent_of_graphes
#print axioms Reflexions.graphe_antisym
#print axioms Reflexions.antisym_ne_zero
#print axioms Reflexions.not_isReduced
