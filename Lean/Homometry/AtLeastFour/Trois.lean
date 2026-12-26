/-
Théorème : deux collections de trois triplets (écarts p ≤ q), sans triplet commun, avec les mêmes côtés et la
parité des valeurs 2p+q, p+2q, q-p, n'existent pas. Aucune borne sur la taille.
Le lien avec les ensembles de points (lemme de parité, factorisation A = PQ, B = PQ°) est fait à la main dans la note.
-/
import Homometry.AtLeastFour.Trois2
import Homometry.AtLeastFour.Trois3
namespace Trois
theorem core : Imp datL dep := c157
theorem trois_impossible (A B : Multiset (ℤ × ℤ)) (hA : A.card = 3) (hB : B.card = 3)
    (pA : ∀ t ∈ A, 0 < t.1 ∧ t.1 ≤ t.2) (pB : ∀ t ∈ B, 0 < t.1 ∧ t.1 ≤ t.2)
    (hs : A.bind cotes = B.bind cotes)
    (hv : ∀ v, v ≠ 0 → Even (((A + B).bind vals).count v))
    (hd : ∀ t ∈ A, t ∉ B) : False :=
  trois_impossible_of core A B hA hB pA pB hs hv hd
end Trois
#print axioms Trois.trois_impossible
