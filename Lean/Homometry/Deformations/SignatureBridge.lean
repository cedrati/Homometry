import Mathlib.Tactic.ComputeDegree
import Homometry.Deformations.MultisetCancellation

/-!
# Pont Phi → signatures résiduelles

Les signatures sont des vecteurs de coordonnées rationnelles sur une base de
déformations. L'équation Phi = 0, restreinte à une classe de longueur, affirme
que les sommes de ces vecteurs sont égales coordonnée par coordonnée.

Après annulation d'un multiensemble commun, le théorème générique de
MultisetCancellation s'applique aux résidus de signatures. Ce module formalise
ce pont abstrait en dimension finie. La construction des signatures à partir
des arêtes ordonnées d'une paire homométrique et l'identification des
multiensembles communs restent des obligations distinctes.
-/

namespace CedratiMaths.Homometry.SignatureBridge

/-- La balance Phi d'une classe : les sommes des signatures coïncident
dans chaque coordonnée de la base rationnelle. -/
def PhiBalanced (r : Nat) (A B : Multiset (Fin r → ℚ)) : Prop :=
  ∀ i, (A.sum) i = (B.sum) i

/-- Une égalité coordonnée par coordonnée des sommes de signatures est
une égalité dans l'espace vectoriel des signatures. -/
theorem signature_sum_eq_of_phi_balanced
    (r : Nat) (A B : Multiset (Fin r → ℚ))
    (hPhi : PhiBalanced r A B) :
    A.sum = B.sum := by
  ext i
  exact hPhi i

/-- Pont abstrait entre la balance Phi et le cardinal résiduel.

Les hypothèses hcard et hPhi correspondent respectivement à l'égalité
des multiplicités de la classe et à l'équation Phi sur une base de ker Phi.
hdisj exprime que les signatures communes ont déjà été annulées.
La conclusion est le cardinal résiduel 0 ou 2 lorsque celui-ci est au plus 2.
-/
def SignatureBridgeStatement : Prop :=
  ∀ (r : Nat) (c x y : Multiset (Fin r → ℚ)),
    (∀ s, s ∈ x → s ∉ y) →
    (c + x).card = (c + y).card →
    PhiBalanced r (c + x) (c + y) →
    x.card ≤ 2 →
    x.card = 0 ∨ x.card = 2

/-- La balance Phi fournit l'égalité des sommes requise après annulation. -/
theorem signature_bridge : SignatureBridgeStatement := by
  intro r c x y hdisj hcard hPhi hsmall
  have hsumAll : (c + x).sum = (c + y).sum :=
    signature_sum_eq_of_phi_balanced r (c + x) (c + y) hPhi
  exact CedratiMaths.Homometry.MultisetCancellation.effective_card_zero_or_two
    c x y hdisj hcard hsumAll hsmall

/-!
## Concrete edge-signature construction

Coordinates are split into the A- and B-point coordinates. This avoids
encoding-dependent casts between Fin k and Fin (2*k). A basis direction is a
pair of rational coordinate functions. The kernel condition says that, in
each length class, the sum of first-order length variations on A equals the
corresponding sum on B. The theorem below derives the vector-valued signature
balance from those scalar kernel equations.
-/

/-- Ordered edges on k labelled vertices. -/
def orderedEdges (k : Nat) : Finset (Fin k × Fin k) :=
  Finset.univ.filter (fun e => e.1 < e.2)

/-- Edges of A belonging to a fixed length class. -/
def classEdgesA {k : Nat} (lenA : Fin k → Fin k → ℚ) (ell : ℚ) :
    Finset (Fin k × Fin k) :=
  (orderedEdges k).filter (fun e => lenA e.1 e.2 = ell)

/-- Edges of B belonging to a fixed length class. -/
def classEdgesB {k : Nat} (lenB : Fin k → Fin k → ℚ) (ell : ℚ) :
    Finset (Fin k × Fin k) :=
  (orderedEdges k).filter (fun e => lenB e.1 e.2 = ell)

/-- A basis direction in the two blocks of point coordinates. -/
abbrev ConfigurationDirection (k : Nat) := (Fin k → ℚ) × (Fin k → ℚ)

/-- First-order variation of an A-edge in one direction. -/
def deltaA {k : Nat} (v : ConfigurationDirection k)
    (e : Fin k × Fin k) : ℚ :=
  v.1 e.2 - v.1 e.1

/-- First-order variation of a B-edge in one direction. -/
def deltaB {k : Nat} (v : ConfigurationDirection k)
    (e : Fin k × Fin k) : ℚ :=
  v.2 e.2 - v.2 e.1

/-- The Phi-kernel condition for one direction: every length-class row
annihilates the direction. -/
def PhiKernelDirection {k : Nat}
    (lenA lenB : Fin k → Fin k → ℚ)
    (v : ConfigurationDirection k) : Prop :=
  ∀ ell,
    (classEdgesA lenA ell).sum (deltaA v) =
      (classEdgesB lenB ell).sum (deltaB v)

/-- The signature of an A-edge in a finite family of Phi-kernel directions. -/
def concreteSignatureA {k r : Nat}
    (basis : Fin r → ConfigurationDirection k)
    (e : Fin k × Fin k) : Fin r → ℚ :=
  fun t => deltaA (basis t) e

/-- The signature of a B-edge in a finite family of Phi-kernel directions. -/
def concreteSignatureB {k r : Nat}
    (basis : Fin r → ConfigurationDirection k)
    (e : Fin k × Fin k) : Fin r → ℚ :=
  fun t => deltaB (basis t) e

/-- Exact statement of the concrete Phi-to-signature bridge. -/
def ConcreteSignatureBalanceStatement : Prop :=
  ∀ {k r : Nat}
    (lenA lenB : Fin k → Fin k → ℚ)
    (basis : Fin r → ConfigurationDirection k),
    (∀ t, PhiKernelDirection lenA lenB (basis t)) →
    ∀ ell,
      (classEdgesA lenA ell).sum (concreteSignatureA basis) =
        (classEdgesB lenB ell).sum (concreteSignatureB basis)

/-- Each basis vector lies in ker Phi, hence the A- and B-signature sums
agree as vectors in Q^r in every length class. This is the concrete
linear-algebra bridge from Phi to signatures. -/
theorem concrete_signature_balance : ConcreteSignatureBalanceStatement := by
  intro k r lenA lenB basis hker ell
  ext t
  simp only [concreteSignatureA, concreteSignatureB, Finset.sum_apply]
  exact hker t ell


/-!
## Multisets attached to concrete edge classes

The finite edge classes carry multiplicity automatically: mapping their
underlying multisets to signatures retains repeated signatures. Their
multiset cardinalities are therefore exactly the numbers of edges in the
corresponding classes. This isolates the equal-class-size hypothesis needed
for the later common-part cancellation.
-/

/-- Multiset of A-edge signatures in one length class, with multiplicity. -/
def signatureMultisetA {k r : Nat}
    (lenA : Fin k → Fin k → ℚ)
    (basis : Fin r → ConfigurationDirection k) (ell : ℚ) :
    Multiset (Fin r → ℚ) :=
  (classEdgesA lenA ell).val.map (concreteSignatureA basis)

/-- Multiset of B-edge signatures in one length class, with multiplicity. -/
def signatureMultisetB {k r : Nat}
    (lenB : Fin k → Fin k → ℚ)
    (basis : Fin r → ConfigurationDirection k) (ell : ℚ) :
    Multiset (Fin r → ℚ) :=
  (classEdgesB lenB ell).val.map (concreteSignatureB basis)

/-- Mapping edges to signatures retains repetitions, so its cardinal is the
number of edges in the original length class. -/
theorem signature_multiset_A_card {k r : Nat}
    (lenA : Fin k → Fin k → ℚ)
    (basis : Fin r → ConfigurationDirection k) (ell : ℚ) :
    (signatureMultisetA lenA basis ell).card = (classEdgesA lenA ell).card := by
  simp [signatureMultisetA]

/-- B-side counterpart of the cardinality identity. -/
theorem signature_multiset_B_card {k r : Nat}
    (lenB : Fin k → Fin k → ℚ)
    (basis : Fin r → ConfigurationDirection k) (ell : ℚ) :
    (signatureMultisetB lenB basis ell).card = (classEdgesB lenB ell).card := by
  simp [signatureMultisetB]


/-- The multiset sum of A-signatures is the finite edge-class sum. -/
theorem signature_multiset_A_sum {k r : Nat}
    (lenA : Fin k → Fin k → ℚ)
    (basis : Fin r → ConfigurationDirection k) (ell : ℚ) :
    (signatureMultisetA lenA basis ell).sum =
      (classEdgesA lenA ell).sum (concreteSignatureA basis) := by
  simp [signatureMultisetA]

/-- The multiset sum of B-signatures is the finite edge-class sum. -/
theorem signature_multiset_B_sum {k r : Nat}
    (lenB : Fin k → Fin k → ℚ)
    (basis : Fin r → ConfigurationDirection k) (ell : ℚ) :
    (signatureMultisetB lenB basis ell).sum =
      (classEdgesB lenB ell).sum (concreteSignatureB basis) := by
  simp [signatureMultisetB]

/-- Concrete Phi-kernel directions imply equality of the sums of the
multiplicity-preserving signature multisets. -/
theorem concrete_signature_multiset_sum_eq {k r : Nat}
    (lenA lenB : Fin k → Fin k → ℚ)
    (basis : Fin r → ConfigurationDirection k)
    (hker : ∀ t, PhiKernelDirection lenA lenB (basis t))
    (ell : ℚ) :
    (signatureMultisetA lenA basis ell).sum =
      (signatureMultisetB lenB basis ell).sum := by
  rw [signature_multiset_A_sum, signature_multiset_B_sum]
  exact concrete_signature_balance lenA lenB basis hker ell

/-- Equal edge-class cardinalities imply equal cardinalities of the
signature multisets, with repetitions retained. -/
theorem concrete_signature_multiset_card_eq {k r : Nat}
    (lenA lenB : Fin k → Fin k → ℚ)
    (basis : Fin r → ConfigurationDirection k)
    (ell : ℚ)
    (hclass : (classEdgesA lenA ell).card = (classEdgesB lenB ell).card) :
    (signatureMultisetA lenA basis ell).card =
      (signatureMultisetB lenB basis ell).card := by
  rw [signature_multiset_A_card, signature_multiset_B_card]
  exact hclass


/-!
## Instantiating maximal cancellation on the concrete signature multisets

The preceding results now combine: Phi-kernel directions give equal
signature sums, equal edge-class sizes give equal signature multiset
cardinalities, and the canonical intersection cancels every common
signature occurrence. The residuals are therefore disjoint, have equal
cardinality, and have equal vector sum.
-/

/-- Full residual conclusion for one concrete length class, conditional only
on the equality of the two edge-class cardinalities and the Phi-kernel
condition for the chosen finite family of directions. -/
def ConcreteSignatureResidualStatement : Prop :=
  ∀ {k r : Nat}
    (lenA lenB : Fin k → Fin k → ℚ)
    (basis : Fin r → ConfigurationDirection k),
    (∀ t, PhiKernelDirection lenA lenB (basis t)) →
    ∀ ell,
      (classEdgesA lenA ell).card = (classEdgesB lenB ell).card →
      (MultisetCancellation.leftResidual
          (signatureMultisetA lenA basis ell)
          (signatureMultisetB lenB basis ell)).card =
        (MultisetCancellation.rightResidual
          (signatureMultisetA lenA basis ell)
          (signatureMultisetB lenB basis ell)).card
      ∧
      (MultisetCancellation.leftResidual
          (signatureMultisetA lenA basis ell)
          (signatureMultisetB lenB basis ell)).sum =
        (MultisetCancellation.rightResidual
          (signatureMultisetA lenA basis ell)
          (signatureMultisetB lenB basis ell)).sum
      ∧
      (∀ s,
        s ∈ MultisetCancellation.leftResidual
          (signatureMultisetA lenA basis ell)
          (signatureMultisetB lenB basis ell) →
        s ∉ MultisetCancellation.rightResidual
          (signatureMultisetA lenA basis ell)
          (signatureMultisetB lenB basis ell))

/-- Concrete instantiation of maximal multiset cancellation for edge
signatures. This establishes the residual decomposition properties, but
does not establish the bound that the residual cardinality is at most two. -/
theorem concrete_signature_residuals : ConcreteSignatureResidualStatement := by
  intro k r lenA lenB basis hker ell hclass
  have hcard := concrete_signature_multiset_card_eq lenA lenB basis ell hclass
  have hsum := concrete_signature_multiset_sum_eq lenA lenB basis hker ell
  exact ⟨
    MultisetCancellation.maximalResidual_card_eq
      (signatureMultisetA lenA basis ell)
      (signatureMultisetB lenB basis ell) hcard,
    MultisetCancellation.maximalResidual_sum_eq
      (signatureMultisetA lenA basis ell)
      (signatureMultisetB lenB basis ell) hsum,
    MultisetCancellation.residuals_disjoint
      (signatureMultisetA lenA basis ell)
      (signatureMultisetB lenB basis ell)⟩


/-!
## Recovering equal class cardinalities from homometry

The global homometry datum is equality of the multisets of edge lengths.
Counting one length in those multisets recovers the cardinality of its
corresponding edge class. This removes the previously explicit class-size
hypothesis from the concrete residual theorem.
-/

/-- Multiset of A-edge lengths, retaining repeated lengths. -/
def edgeLengthMultisetA {k : Nat}
    (lenA : Fin k → Fin k → ℚ) : Multiset ℚ :=
  (orderedEdges k).val.map (fun e => lenA e.1 e.2)

/-- Multiset of B-edge lengths, retaining repeated lengths. -/
def edgeLengthMultisetB {k : Nat}
    (lenB : Fin k → Fin k → ℚ) : Multiset ℚ :=
  (orderedEdges k).val.map (fun e => lenB e.1 e.2)

/-- The number of A-edges in a length class is the multiplicity of that
length in the full A-edge-length multiset. -/
theorem classEdgesA_card_eq_length_count {k : Nat}
    (lenA : Fin k → Fin k → ℚ) (ell : ℚ) :
    (classEdgesA lenA ell).card = (edgeLengthMultisetA lenA).count ell := by
  simp [classEdgesA, edgeLengthMultisetA, orderedEdges, Multiset.count_map,
    Finset.filter_filter, eq_comm, and_comm, Finset.card_def]

/-- B-side counterpart of the class multiplicity identity. -/
theorem classEdgesB_card_eq_length_count {k : Nat}
    (lenB : Fin k → Fin k → ℚ) (ell : ℚ) :
    (classEdgesB lenB ell).card = (edgeLengthMultisetB lenB).count ell := by
  simp [classEdgesB, edgeLengthMultisetB, orderedEdges, Multiset.count_map,
    Finset.filter_filter, eq_comm, and_comm, Finset.card_def]

/-- Equality of the complete edge-length multisets implies equality of the
cardinality of every individual length class. This is the precise
homometry-to-class-size implication. -/
theorem class_card_eq_of_homometric_lengths {k : Nat}
    (lenA lenB : Fin k → Fin k → ℚ)
    (hhom : edgeLengthMultisetA lenA = edgeLengthMultisetB lenB)
    (ell : ℚ) :
    (classEdgesA lenA ell).card = (classEdgesB lenB ell).card := by
  rw [classEdgesA_card_eq_length_count, classEdgesB_card_eq_length_count, hhom]

/-- Residual signature conclusion with class-size equality derived from
global homometry, rather than supplied as a separate hypothesis. -/
def HomometricConcreteSignatureResidualStatement : Prop :=
  ∀ {k r : Nat}
    (lenA lenB : Fin k → Fin k → ℚ)
    (basis : Fin r → ConfigurationDirection k),
    edgeLengthMultisetA lenA = edgeLengthMultisetB lenB →
    (∀ t, PhiKernelDirection lenA lenB (basis t)) →
    ∀ ell,
      (MultisetCancellation.leftResidual
          (signatureMultisetA lenA basis ell)
          (signatureMultisetB lenB basis ell)).card =
        (MultisetCancellation.rightResidual
          (signatureMultisetA lenA basis ell)
          (signatureMultisetB lenB basis ell)).card
      ∧
      (MultisetCancellation.leftResidual
          (signatureMultisetA lenA basis ell)
          (signatureMultisetB lenB basis ell)).sum =
        (MultisetCancellation.rightResidual
          (signatureMultisetA lenA basis ell)
          (signatureMultisetB lenB basis ell)).sum
      ∧
      (∀ s,
        s ∈ MultisetCancellation.leftResidual
          (signatureMultisetA lenA basis ell)
          (signatureMultisetB lenB basis ell) →
        s ∉ MultisetCancellation.rightResidual
          (signatureMultisetA lenA basis ell)
          (signatureMultisetB lenB basis ell))

/-- The concrete residual theorem now takes global homometry of edge lengths
as its sole class-cardinality input. -/
theorem homometric_concrete_signature_residuals :
    HomometricConcreteSignatureResidualStatement := by
  intro k r lenA lenB basis hhom hker ell
  apply concrete_signature_residuals lenA lenB basis hker ell
  exact class_card_eq_of_homometric_lengths lenA lenB hhom ell

end CedratiMaths.Homometry.SignatureBridge
