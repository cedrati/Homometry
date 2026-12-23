/-
  Énoncés Lean 4 / Mathlib de T, T* et de la conjecture K (Claude, 17/12/2026).

  STATUT : NON COMPILÉ.
  - L'environnement de travail ne peut pas installer la chaîne Lean : l'hôte de la chaîne
    (release.lean-lang.org) est bloqué par la politique réseau de la session.
  - Il ne pourrait pas non plus recompiler Mathlib depuis les sources (2 cœurs, 7 Go).
  Les noms Mathlib et les instances (Fintype (ZMod p), Field (ZMod p) via Fact p.Prime) sont à vérifier.

  Ce fichier ne contient AUCUNE preuve (`sorry`). Son seul but est la FIDÉLITÉ DES ÉNONCÉS : chacun est
  commenté par l'énoncé mathématique visé, pour être relu par un humain, puis comparé, avant toute tentative
  de preuve. Voir FIDELITE_ENONCES.md.
-/
import Mathlib

open Finset

namespace PR16

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- Direction de la droite joignant deux points d'abscisses différentes (`some` pente) ;
    `none` pour deux points de même abscisse (direction verticale). Symétrique en (P, Q). -/
def dir (P Q : F × F) : Option F :=
  if P.1 = Q.1 then none else some ((Q.2 - P.2) / (Q.1 - P.1))

/-- D(U) : ensemble des directions déterminées par les couples de points distincts de U. -/
def D (U : Finset (F × F)) : Finset (Option F) :=
  U.offDiag.image (fun pq => dir pq.1 pq.2)

/-- Valeur projetée de P le long de la direction d : la droite de direction d passant par P est
    {Q | proj d Q = proj d P}. Verticale : abscisse ; pente m : b − m·a. -/
def proj (d : Option F) (P : F × F) : F :=
  match d with
  | none => P.1
  | some m => P.2 - m * P.1

/-- N_d(U) : nombre de droites de direction d qui rencontrent U. -/
def N (U : Finset (F × F)) (d : Option F) : ℕ := (U.image (proj d)).card

/-- U est contenu dans une droite. -/
def Aligne (U : Finset (F × F)) : Prop := ∃ d c, ∀ P ∈ U, proj d P = c

/-- Nombre de couples ORDONNÉS de points distincts qui déterminent d (= 2 × nombre de paires). -/
def couples (U : Finset (F × F)) (d : Option F) : ℕ :=
  (U.offDiag.filter (fun pq => dir pq.1 pq.2 = d)).card

/-- T* : U non aligné, y direction déterminée ⇒ |D(U)| ≥ N_y(U) + 1.
    [D-cand] (PR #11, #12) ; [Calc] q ∈ {4,5,7,8,9,11,13}. Valable sur tout corps fini. -/
theorem T_star (U : Finset (F × F)) (hU : ¬ Aligne U) (y : Option F) (hy : y ∈ D U) :
    N U y + 1 ≤ (D U).card := by
  sorry

/-- T : |U| ≥ 3 et une direction déterminée par exactement UNE paire (2 couples ordonnés) ⇒ |D(U)| ≥ |U|.
    Le non-alignement est une conséquence : un U aligné de cardinal ≥ 3 détermine sa direction ≥ 3 fois. -/
theorem T (U : Finset (F × F)) (h3 : 3 ≤ U.card) (y : Option F) (hy : couples U y = 2) :
    U.card ≤ (D U).card := by
  sorry

/-- m(U) : nombre maximal de points de U sur une même droite. -/
def maxCol (U : Finset (F × F)) : ℕ :=
  ((univ : Finset (Option F)) ×ˢ (univ : Finset F)).sup
    (fun dc => (U.filter (fun P => proj dc.1 P = dc.2)).card)

/-- Conjecture K' (étiquette locale ; CORRIGE la conjecture K de la PR #14, réfutée pour |U| grand) :
    p premier IMPAIR, U ⊂ AG(2,p) non aligné, |U| ≤ p + 1  ⇒  |D(U)| ≥ |U| − m(U) + 2.
    Écrite sans soustraction naturelle.
    [Conj] ; [Calc] exhaustif p = 5 (|U| ≤ 7), p = 7 (|U| ≤ 8) ; aléatoire p = 11, 13, 17 (|U| ≤ p + 1).
    FAUSSE sans l'hypothèse |U| ≤ p + 1 (deux droites parallèles complètes : |U| = 2p, m = p, |D| = p + 1),
    et FAUSSE sur GF(4) (parallélogramme : diagonales parallèles). -/
theorem K' {p : ℕ} [Fact p.Prime] (hp : p ≠ 2) (U : Finset (ZMod p × ZMod p)) (hU : ¬ Aligne U)
    (hcard : U.card ≤ p + 1) :
    U.card + 2 ≤ (D U).card + maxCol U := by
  sorry

/-- Contrôle de fidélité (réfutation de la version SANS borne de cardinal) : deux droites parallèles
    complètes de AG(2,3). À prouver par `decide` une fois compilé. -/
-- example : ¬ (∀ U : Finset (ZMod 3 × ZMod 3), ¬ Aligne U → U.card + 2 ≤ (D U).card + maxCol U) := by decide

/-- Contrôle de fidélité attendu (à prouver par `decide` une fois compilé) : l'analogue de K sur GF(4)
    est FAUX. Il faut un modèle de GF(4) dans Mathlib (`GaloisField 2 2`) ; à écrire. -/
-- example : ¬ ∀ U : Finset (GaloisField 2 2 × GaloisField 2 2), ¬ Aligne U → U.card + 2 ≤ (D U).card + maxCol U := by sorry

end PR16
