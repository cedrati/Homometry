/-
Deux triplets plats ne suffisent pas : partie combinatoire du théorème « m ≥ 3 ».
Auteur principal et responsable scientifique : Olivier CEDRATI.
Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).
Un triplet d'écarts {p,q} a pour côtés p, q, p+q. On montre que un ou deux triplets
sont déterminés par la réunion de leurs côtés.
-/
import Mathlib.Algebra.BigOperators.Group.Multiset.Basic
import Mathlib.Algebra.Order.Ring.Nat
import Mathlib.Data.Multiset.Basic
import Mathlib.Data.Multiset.ZeroCons
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace TroisTriplets

/-- Même triplet non orienté. -/
def Meme (a b c d : ℕ) : Prop := (a = c ∧ b = d) ∨ (a = d ∧ b = c)

theorem meme_of_somme_produit {a b c d : ℕ} (hs : a + b = c + d) (hp : a * b = c * d) :
    Meme a b c d := by
  have h : ((a : ℤ) - c) * ((a : ℤ) - d) = 0 := by
    have hs' : (a : ℤ) + b = c + d := by exact_mod_cast hs
    have hp' : (a : ℤ) * b = c * d := by exact_mod_cast hp
    linear_combination (a : ℤ) * hs' - hp'
  rcases mul_eq_zero.mp h with h | h
  · left; omega
  · right; omega

def cotes (a b : ℕ) : Multiset ℕ := {a, b, a + b}

/-- Un seul triplet est déterminé par ses côtés. -/
theorem un {a b c d : ℕ} (h : cotes a b = cotes c d) : Meme a b c d := by
  have h1 := congrArg (fun s => (s.map fun x => x).sum) h
  have h2 := congrArg (fun s => (s.map fun x => x ^ 2).sum) h
  simp only [cotes, Multiset.insert_eq_cons, Multiset.map_cons, Multiset.map_singleton,
    Multiset.sum_cons, Multiset.sum_singleton] at h1 h2
  have hs : a + b = c + d := by omega
  refine meme_of_somme_produit hs ?_
  have e : (a + b) ^ 2 = (c + d) ^ 2 := by rw [hs]
  nlinarith

/-- Cas ordonné : le premier triplet de chaque collection porte le plus grand côté. -/
theorem deux_aux {a b c d a' b' c' d' : ℕ}
    (h : cotes a b + cotes c d = cotes a' b' + cotes c' d')
    (o : c + d ≤ a + b) (o' : c' + d' ≤ a' + b') :
    (Meme a b a' b' ∧ Meme c d c' d') ∨ (Meme a b c' d' ∧ Meme c d a' b') := by
  have m1 : a + b ∈ cotes a' b' + cotes c' d' := by rw [← h]; simp [cotes]
  have m2 : a' + b' ∈ cotes a b + cotes c d := by rw [h]; simp [cotes]
  simp only [cotes, Multiset.insert_eq_cons, Multiset.mem_add, Multiset.mem_cons,
    Multiset.mem_singleton] at m1 m2
  have L : a + b = a' + b' := by omega
  have h1 := congrArg (fun s : Multiset ℕ => (s.map fun x : ℕ => (x : ℤ)).sum) h
  have h2 := congrArg (fun s : Multiset ℕ => (s.map fun x : ℕ => (x : ℤ) ^ 2).sum) h
  have h3 := congrArg (fun s : Multiset ℕ => (s.map fun x : ℕ => (x : ℤ) ^ 3).sum) h
  have h4 := congrArg (fun s : Multiset ℕ => (s.map fun x : ℕ => (x : ℤ) ^ 4).sum) h
  simp only [cotes, Multiset.insert_eq_cons, Multiset.map_add, Multiset.map_cons,
    Multiset.map_singleton, Multiset.sum_add, Multiset.sum_cons, Multiset.sum_singleton,
    Nat.cast_add] at h1 h2 h3 h4
  have LZ : (a : ℤ) + b = a' + b' := by exact_mod_cast L
  have SZ : (c : ℤ) + d = c' + d' := by linarith
  have S : c + d = c' + d' := by exact_mod_cast SZ
  -- u = ab, v = cd
  have eb : (b : ℤ) = a' + b' - a := by linarith
  have ed : (d : ℤ) = c' + d' - c := by linarith
  have E2 : (a : ℤ) * b + c * d = a' * b' + c' * d' := by
    have : (2 : ℤ) * ((a : ℤ) * b + c * d - (a' * b' + c' * d')) = 0 := by
      rw [eb, ed] at h2 ⊢
      linear_combination -h2
    linarith [(mul_eq_zero.mp this).resolve_left (by norm_num)]
  have E3 : ((a : ℤ) + b - (c + d)) * (a * b - a' * b') = 0 := by
    have : (3 : ℤ) * (((a : ℤ) + b - (c + d)) * (a * b - a' * b')) = 0 := by
      have E2' := E2
      rw [eb, ed] at h3 E2' ⊢
      linear_combination -h3 - 3 * (c' + d' : ℤ) * E2'
    exact (mul_eq_zero.mp this).resolve_left (by norm_num)
  rcases mul_eq_zero.mp E3 with e | e
  · -- mêmes hypoténuses : {ab, cd} = {a'b', c'd'}
    have E4 : ((a : ℤ) * b - a' * b') * (a * b - c' * d') = 0 := by
      have k : (4 : ℤ) * (((a : ℤ) * b - a' * b') * (a * b - c' * d')) = 0 := by
        have q1 : (a : ℤ) ^ 4 + b ^ 4 = (a + b) ^ 4 - 4 * (a + b) ^ 2 * (a * b) + 2 * (a * b) ^ 2 := by ring
        have q2 : (c : ℤ) ^ 4 + d ^ 4 = (c + d) ^ 4 - 4 * (c + d) ^ 2 * (c * d) + 2 * (c * d) ^ 2 := by ring
        have q3 : (a' : ℤ) ^ 4 + b' ^ 4 = (a' + b') ^ 4 - 4 * (a' + b') ^ 2 * (a' * b') + 2 * (a' * b') ^ 2 := by ring
        have q4 : (c' : ℤ) ^ 4 + d' ^ 4 = (c' + d') ^ 4 - 4 * (c' + d') ^ 2 * (c' * d') + 2 * (c' * d') ^ 2 := by ring
        have T : (c : ℤ) + d = a' + b' := by linarith
        have T' : (c' : ℤ) + d' = a' + b' := by linarith
        rw [LZ] at q1; rw [T] at q2; rw [T'] at q4
        rw [LZ, T, T'] at h4
        have v : (c : ℤ) * d = a' * b' + c' * d' - a * b := by linarith
        rw [v] at q2
        linear_combination h4 - q1 - q2 + q3 + q4
      exact (mul_eq_zero.mp k).resolve_left (by norm_num)
    rcases mul_eq_zero.mp E4 with f | f
    · left
      refine ⟨meme_of_somme_produit L (by exact_mod_cast (by linarith : (a : ℤ) * b = a' * b')),
        meme_of_somme_produit S (by exact_mod_cast (by linarith : (c : ℤ) * d = c' * d'))⟩
    · right
      refine ⟨meme_of_somme_produit (by omega) (by exact_mod_cast (by linarith : (a : ℤ) * b = c' * d')),
        meme_of_somme_produit (by omega) (by exact_mod_cast (by linarith : (c : ℤ) * d = a' * b'))⟩
  · left
    refine ⟨meme_of_somme_produit L (by exact_mod_cast (by linarith : (a : ℤ) * b = a' * b')),
      meme_of_somme_produit S (by exact_mod_cast (by linarith : (c : ℤ) * d = c' * d'))⟩

/-- Deux triplets sont déterminés, à l'ordre près, par la réunion de leurs côtés. -/
theorem deux {a b c d a' b' c' d' : ℕ}
    (h : cotes a b + cotes c d = cotes a' b' + cotes c' d') :
    (Meme a b a' b' ∧ Meme c d c' d') ∨ (Meme a b c' d' ∧ Meme c d a' b') := by
  rcases le_total (c + d) (a + b) with o | o <;> rcases le_total (c' + d') (a' + b') with o' | o'
  · exact deux_aux h o o'
  · have := deux_aux (h.trans (add_comm _ _)) o o'; tauto
  · have := deux_aux ((add_comm _ _).trans h) o o'; tauto
  · have := deux_aux ((add_comm _ _).trans (h.trans (add_comm _ _))) o o'; tauto

/-- Trois triplets : l'énoncé analogue est faux. -/
theorem trois_faux : cotes 1 2 + cotes 1 2 + cotes 1 4 = cotes 1 1 + cotes 1 3 + cotes 2 3 := by
  decide

end TroisTriplets
#print axioms TroisTriplets.un
#print axioms TroisTriplets.deux
