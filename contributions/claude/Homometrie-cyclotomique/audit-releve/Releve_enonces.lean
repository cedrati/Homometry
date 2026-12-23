/-
  Énoncés Lean 4 / Mathlib du théorème de relèvement (audit-releve, §1).
  NON COMPILÉ : Lean n'est pas installable dans l'environnement (release.lean-lang.org et les releases GitHub
  sont bloqués). Ce fichier fixe la FORME des énoncés pour un audit de fidélité, pas leur preuve.
  Claude (Anthropic), 18/12/2026.
-/
import Mathlib

open Matrix

variable {k : ℕ}

/-- Paires non ordonnées {i < j} de `Fin k`. -/
def Paires (k : ℕ) := {e : Fin k × Fin k // e.1 < e.2}

/-- Un appariement signé : bijection des paires de A vers celles de B, et un signe par paire. -/
structure Appariement (k : ℕ) where
  σ : Paires k ≃ Paires k
  ε : Paires k → ℤˣ

/-- La matrice entière M_σ : ligne e = e_i − e_j − ε(e) (f_{i'} − f_{j'}), colonnes `Fin k ⊕ Fin k`. -/
def matApp (S : Appariement k) : Matrix (Paires k) (Fin k ⊕ Fin k) ℤ :=
  fun e c =>
    let i := e.1.1; let j := e.1.2; let i' := (S.σ e).1.1; let j' := (S.σ e).1.2
    match c with
    | Sum.inl a => (if a = i then 1 else 0) - (if a = j then 1 else 0)
    | Sum.inr b => -((S.ε e : ℤ) * ((if b = i' then 1 else 0) - (if b = j' then 1 else 0)))

/- (L'admissibilité de (σ, ε) pour (a, b) n'est pas nécessaire aux énoncés ci-dessous : elle revient à
   hx dans `releve_si_rang_conserve` avec x = Sum.elim a b.) -/

/-- Lemme 2(a) : chaque ligne a quatre coefficients ±1, donc une norme euclidienne au carré égale à 4. -/
theorem norme_ligne (S : Appariement k) (e : Paires k) :
    ∑ c, (matApp S e c) ^ 2 = 4 := by
  sorry

/-- Lemme 2(b) : les deux translations sont dans le noyau, donc rang ≤ 2k − 2. -/
theorem rang_le (S : Appariement k) (hk : 2 ≤ k) :
    ((matApp S).map (Int.cast : ℤ → ℚ)).rank ≤ 2 * k - 2 := by
  sorry

/-- Théorème (forme Cramer, sans Smith) : si le rang modulo p égale le rang sur ℚ, tout vecteur du noyau
    modulo p est la réduction d'un vecteur entier du noyau. -/
theorem releve_si_rang_conserve (p : ℕ) [Fact p.Prime] (M : Matrix (Paires k) (Fin k ⊕ Fin k) ℤ)
    (hr : (M.map (Int.cast : ℤ → ZMod p)).rank = (M.map (Int.cast : ℤ → ℚ)).rank)
    (x : Fin k ⊕ Fin k → ZMod p) (hx : (M.map (Int.cast : ℤ → ZMod p)) *ᵥ x = 0) :
    ∃ y : Fin k ⊕ Fin k → ℤ, M *ᵥ y = 0 ∧ (fun c => ((y c : ℤ) : ZMod p)) = x := by
  sorry

/-- Borne de chute de rang (Hadamard) : si le rang baisse modulo p, alors p ≤ 4^(k−1). -/
theorem chute_rang_borne (p : ℕ) [Fact p.Prime] (S : Appariement k) (hk : 2 ≤ k)
    (h : ((matApp S).map (Int.cast : ℤ → ZMod p)).rank < ((matApp S).map (Int.cast : ℤ → ℚ)).rank) :
    p ≤ 4 ^ (k - 1) := by
  sorry
