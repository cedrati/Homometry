/-
  PR-16 — Esquisse de formalisation Lean 4 / Mathlib du théorème T et de T*.
  Statut : ESQUISSE NON COMPILÉE (Lean n'est pas installé dans l'environnement de rédaction).
  Toutes les preuves sont `sorry`. Les noms Mathlib cités sont à vérifier lors de la compilation.
  Auteur : Claude, 17/12/2026. Soumis à arbitrage ; aucun énoncé n'est revendiqué comme formellement vérifié.

  Architecture : on sépare
    (I)   les lemmes ALGÉBRIQUES sur F_q[Y][X] (degré total, spécialisation, reste à une racine double) ;
    (II)  les lemmes GÉOMÉTRIQUES (directions, projections, normalisation par GL₂) ;
    (III) l'assemblage (T*, puis T, puis la borne PR-16).
-/
import Mathlib

open Polynomial

namespace PR16

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-! ## (I) Lemmes algébriques -/

/-- Lemme A (degré total) : la division par un polynôme unitaire en X dont le coefficient
    de X^{n-k} est de degré ≤ k en Y ne fait pas croître le degré total.
    Formulation avec `Polynomial (Polynomial F)` (X = variable externe, Y = interne). -/
def totalDegLE (f : Polynomial (Polynomial F)) (D : ℕ) : Prop :=
  ∀ j, (f.coeff j).natDegree + j ≤ D ∨ f.coeff j = 0

theorem modByMonic_totalDegLE (H f : Polynomial (Polynomial F)) (hH : H.Monic)
    (hHdeg : ∀ k ≤ H.natDegree, (H.coeff (H.natDegree - k)).natDegree ≤ k)
    {D : ℕ} (hf : totalDegLE f D) :
    totalDegLE (f %ₘ H) D := by
  sorry

/-- Lemme B (spécialisation) : pour H unitaire, l'évaluation Y ↦ y commute avec le reste.
    Mathlib : voir `Polynomial.map_modByMonic`. -/
theorem eval_modByMonic (H f : Polynomial (Polynomial F)) (hH : H.Monic) (y : F) :
    (f %ₘ H).map (Polynomial.evalRingHom y) =
      (f.map (Polynomial.evalRingHom y)) %ₘ (H.map (Polynomial.evalRingHom y)) := by
  sorry -- attendu : `Polynomial.map_modByMonic _ hH`

/-- Reste de X^q − X modulo (X − c)^m · G, G scindé à racines simples ≠ c, appartenant à F :
    il est divisible par (X − c) · G et non nul dès que m ≥ 2. -/
theorem rest_div_of_multiplicity (c : F) (G : Polynomial F) (m : ℕ) (hm : 2 ≤ m)
    (hG : G.Monic) (hsplit : G ∣ (X ^ Fintype.card F - X)) (hc : G.eval c ≠ 0) :
    let R := (X ^ Fintype.card F - X) %ₘ ((X - C c) ^ m * G)
    ((X - C c) * G ∣ R) ∧ R ≠ 0 := by
  sorry -- dérivée de X^q − X = −1 ; voir `FiniteField.X_pow_card_sub_X`, `rootMultiplicity`

/-- Un polynôme de degré < N qui s'annule en N points est nul (Mathlib :
    `Polynomial.eq_zero_of_natDegree_lt_card_of_eval_eq_zero`). -/
example : True := trivial

/-! ## (II) Lemmes géométriques -/

/-- Un point du plan affine F². -/
abbrev Pt (F : Type*) := F × F

/-- Direction projective déterminée par deux points distincts : `none` = verticale, `some m` = pente m. -/
def dir (P Q : Pt F) : Option F :=
  if P.1 = Q.1 then none else some ((Q.2 - P.2) / (Q.1 - P.1))

/-- Ensemble des directions déterminées par U. -/
def D (U : Finset (Pt F)) : Finset (Option F) :=
  (U.offDiag).image (fun pq => dir pq.1 pq.2)

/-- Nombre de paires (non ordonnées) de U déterminant d. -/
def mult (U : Finset (Pt F)) (d : Option F) : ℕ :=
  ((U.offDiag).filter (fun pq => dir pq.1 pq.2 = d)).card / 2

/-- Nombre de droites de direction finie m qui rencontrent U (= nombre de valeurs b − m a). -/
def N (U : Finset (Pt F)) (m : F) : ℕ :=
  (U.image (fun P => P.2 - m * P.1)).card

/-- Normalisation : pour deux directions distinctes d₁ ≠ d₂, une application linéaire inversible
    envoie d₁ sur la verticale et d₂ sur une pente finie, en préservant `D` et `mult` (transportés). -/
theorem normalise (U : Finset (Pt F)) (d₁ d₂ : Option F) (h : d₁ ≠ d₂) :
    ∃ (φ : (F × F) ≃ₗ[F] (F × F)), True := by
  sorry -- énoncer précisément le transport de D, mult et N

/-! ## (III) Assemblage -/

/-- T* : U non aligné (au moins deux directions), m une pente finie déterminée, la verticale déterminée.
    Alors |D(U)| ≥ N(U, m) + 1. -/
theorem T_star (U : Finset (Pt F)) (m : F)
    (hvert : none ∈ D U) (hm : some m ∈ D U) :
    N U m + 1 ≤ (D U).card := by
  sorry

/-- Théorème T : |U| ≥ 3 et une direction déterminée par exactement une paire ⇒ |D(U)| ≥ |U|. -/
theorem T (U : Finset (Pt F)) (hU : 3 ≤ U.card) (d : Option F)
    (hd : mult U d = 1) :
    U.card ≤ (D U).card := by
  sorry -- normalise (une autre direction déterminée → verticale), puis T_star avec N = |U| − 1

/-- Borne PR-16, branche « direction ordinaire » : pour toute configuration P = passives ∪ actifs
    (dual : passive v ↦ (0,v), actif x = a + w t ↦ (w,a)) possédant un instant à paire témoin unique,
    le nombre d'instants (directions finies) est ≥ |P| − 1. -/
theorem pr16_branche_ordinaire (P : Finset (Pt F)) (hP : 2 ≤ P.card) (m : F)
    (hm : mult P (some m) = 1) :
    P.card ≤ ((D P).filter (· ≠ none)).card + 1 := by
  sorry

end PR16
