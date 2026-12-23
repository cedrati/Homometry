/-
Factorisation de l'écart des triplets entre jumeaux homométriques.
Auteur principal et responsable scientifique : Olivier CEDRATI.
Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).
Portée : l’identité algébrique et son corollaire dans un anneau intègre, rien de plus.
La minoration (au moins trois triplets) et le lien avec les ensembles de points sont faits à la main dans la note.
-/
import Mathlib.Algebra.Ring.Basic
import Mathlib.Algebra.GroupWithZero.Basic
import Mathlib.Data.Multiset.Basic
import Mathlib.Data.Multiset.ZeroCons
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace Factorisation

/-- p, q : corrélations triples de P et Q ; p', q' : celles de leurs miroirs. -/
theorem ecart {R : Type*} [CommRing R] (p p' q q' : R) :
    (p * q + p' * q') - (p * q' + p' * q) = (p - p') * (q - q') := by ring

/-- Mêmes triplets non orientés si et seulement si l'un des facteurs n'a pas d'orientation. -/
theorem memes_triplets {R : Type*} [CommRing R] [IsDomain R] (p p' q q' : R) :
    p * q + p' * q' = p * q' + p' * q ↔ p = p' ∨ q = q' := by
  rw [← sub_eq_zero, ecart, mul_eq_zero, sub_eq_zero, sub_eq_zero]

/-- Orienté : T_A - T_B = p (q - q'). -/
theorem ecart_oriente {R : Type*} [CommRing R] (p q q' : R) :
    p * q - p * q' = p * (q - q') := by ring

end Factorisation
#print axioms Factorisation.memes_triplets
