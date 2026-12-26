/-
Énoncé final : deux collections de trois triplets ne peuvent pas être l'écart entre deux jumeaux.
Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).
-/
import Homometry.AtLeastFour.Trois0
import Mathlib.Data.Multiset.Bind
import Mathlib.Algebra.Order.Ring.Int

namespace Trois

def datL : Dat where
  SA := [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0]]
  SB := [[0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1]]
  V := [[2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [-1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, -1, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 2, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 2, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, -1, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 2, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 1, 2, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, -1, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, -1, 1, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 1]]
  N := [[-1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, -1, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, -1, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, -1, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, -1, 1, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 1],
    [1, 1, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 1, -1, -1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 1, 1, -1, -1, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, -1, -1]]
  P := [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0]]
  D := [(([1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0]),([0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0])),
    (([1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0]),([0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0])),
    (([1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0]),([0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0])),
    (([1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0]),([0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0])),
    (([1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0]),([0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1])),
    (([1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]),([0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0])),
    (([0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0]),([0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0])),
    (([0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0]),([0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0])),
    (([0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0]),([0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0])),
    (([0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0]),([0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0])),
    (([0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0]),([0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1])),
    (([0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]),([0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0])),
    (([0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0]),([0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0])),
    (([0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0]),([0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0])),
    (([0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0]),([0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0])),
    (([0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0]),([0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0])),
    (([0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0]),([0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1])),
    (([0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]),([0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0],[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0]))]

def dep : List Form := [[1, 1, 1, 1, 1, 1, -1, -1, -1, -1, -1, -1], [1, 1, 0, 0, 0, 0, -1, -1, 0, 0, 0, 0]]

/-- les trois côtés du triplet d'écarts `t.1 ≤ t.2` -/
def cotes (t : ℤ × ℤ) : Multiset ℤ := {t.1, t.2, t.1 + t.2}
/-- les trois valeurs du lemme de parité -/
def vals (t : ℤ × ℤ) : Multiset ℤ := {2 * t.1 + t.2, t.1 + 2 * t.2, t.2 - t.1}

theorem bind3 (g : ℤ × ℤ → List ℤ) (x y z : ℤ × ℤ) :
    ({x, y, z} : Multiset (ℤ × ℤ)).bind (fun t => (g t : Multiset ℤ)) = ((g x ++ (g y ++ g z) : List ℤ) : Multiset ℤ) := by
  rw [Multiset.insert_eq_cons, Multiset.insert_eq_cons, Multiset.cons_bind, Multiset.cons_bind,
    Multiset.singleton_bind, Multiset.coe_add, Multiset.coe_add]
theorem cotes_eq : cotes = fun t => (([t.1, t.2, t.1 + t.2] : List ℤ) : Multiset ℤ) := rfl
theorem vals_eq : vals = fun t => (([2 * t.1 + t.2, t.1 + 2 * t.2, t.2 - t.1] : List ℤ) : Multiset ℤ) := rfl

theorem trie (A : Multiset (ℤ × ℤ)) (h : A.card = 3) :
    ∃ a b c, A = {a, b, c} ∧ b.1 + b.2 ≤ a.1 + a.2 ∧ c.1 + c.2 ≤ b.1 + b.2 := by
  obtain ⟨a, b, c, rfl⟩ := Multiset.card_eq_three.1 h
  have s1 : ∀ x y z : ℤ × ℤ, ({x, y, z} : Multiset (ℤ × ℤ)) = {y, x, z} := fun x y z => Multiset.cons_swap x y _
  have s2 : ∀ x y z : ℤ × ℤ, ({x, y, z} : Multiset (ℤ × ℤ)) = {x, z, y} := fun x y z =>
    congrArg (x ::ₘ ·) (Multiset.pair_comm y z)
  rcases le_total (a.1 + a.2) (b.1 + b.2) with h1 | h1 <;>
  rcases le_total (b.1 + b.2) (c.1 + c.2) with h2 | h2 <;>
  rcases le_total (a.1 + a.2) (c.1 + c.2) with h3 | h3
  · exact ⟨c, b, a, by rw [s1 a b c, s2 b a c, s1 b c a], h2, h1⟩
  · exact ⟨c, b, a, by rw [s1 a b c, s2 b a c, s1 b c a], h2, h1⟩
  · exact ⟨b, c, a, by rw [s1 a b c, s2 b a c], h2, h3⟩
  · exact ⟨b, a, c, by rw [s1 a b c], h1, h3⟩
  · exact ⟨c, a, b, by rw [s2 a b c, s1 a c b], h3, h1⟩
  · exact ⟨a, c, b, by rw [s2 a b c], h3, h2⟩
  · exact ⟨a, b, c, rfl, h1, h2⟩
  · exact ⟨a, b, c, rfl, h1, h2⟩

set_option maxHeartbeats 2000000 in
theorem trois_impossible_of (core : Imp datL dep) (A B : Multiset (ℤ × ℤ)) (hA : A.card = 3) (hB : B.card = 3)
    (pA : ∀ t ∈ A, 0 < t.1 ∧ t.1 ≤ t.2) (pB : ∀ t ∈ B, 0 < t.1 ∧ t.1 ≤ t.2)
    (hs : A.bind cotes = B.bind cotes)
    (hv : ∀ v, v ≠ 0 → Even (((A + B).bind vals).count v))
    (hd : ∀ t ∈ A, t ∉ B) : False := by
  obtain ⟨a, b, c, rfl, ab, bc⟩ := trie A hA
  obtain ⟨d, e, f, rfl, de, ef⟩ := trie B hB
  obtain ⟨a1, a2⟩ := a; obtain ⟨b1, b2⟩ := b; obtain ⟨c1, c2⟩ := c
  obtain ⟨d1, d2⟩ := d; obtain ⟨e1, e2⟩ := e; obtain ⟨f1, f2⟩ := f
  simp only [Multiset.insert_eq_cons, Multiset.mem_cons, Multiset.mem_singleton, forall_eq_or_imp,
    forall_eq, not_or, Prod.mk.injEq] at pA pB hd ab bc de ef
  obtain ⟨⟨pa, qa⟩, ⟨pb, qb⟩, pc, qc⟩ := pA
  obtain ⟨⟨pd, qd⟩, ⟨pe, qe⟩, pf, qf⟩ := pB
  have hs' : ([a1, a2, a1+a2, b1, b2, b1+b2, c1, c2, c1+c2] : List ℤ).Perm
      [d1, d2, d1+d2, e1, e2, e1+e2, f1, f2, f1+f2] := by
    rw [cotes_eq, bind3, bind3, Multiset.coe_eq_coe] at hs
    simpa only [List.cons_append, List.nil_append] using hs
  have hv' : ∀ v, v ≠ 0 → Even (([2*a1+a2, a1+2*a2, a2-a1, 2*b1+b2, b1+2*b2, b2-b1, 2*c1+c2, c1+2*c2, c2-c1,
      2*d1+d2, d1+2*d2, d2-d1, 2*e1+e2, e1+2*e2, e2-e1, 2*f1+f2, f1+2*f2, f2-f1] : List ℤ).count v) := by
    intro v h0
    have := hv v h0
    rw [vals_eq, Multiset.add_bind, bind3, bind3, Multiset.coe_add, Multiset.coe_count] at this
    simpa only [List.cons_append, List.nil_append] using this
  have hsum := hs'.sum_eq
  have m1 := hs'.subset (show a1 + a2 ∈ _ by simp)
  have m2 := hs'.symm.subset (show d1 + d2 ∈ _ by simp)
  simp only [List.mem_cons, List.not_mem_nil, or_false] at m1 m2
  simp only [List.sum_cons, List.sum_nil] at hsum
  have hmax : a1 + a2 = d1 + d2 := by omega
  clear hs hv hA hB m1 m2
  have key := core [a1, a2, b1, b2, c1, c2, d1, d2, e1, e2, f1, f2]
  clear core
  refine key ⟨?_, ?_, ?_, ?_, ?_⟩ ?_
  · clear key hs' hv' hd
    simp only [datL, List.mem_cons, List.not_mem_nil, or_false, forall_eq_or_imp, forall_eq, ev,
      one_mul, zero_mul, add_zero, zero_add]
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith
  · clear key hs' hv' hd
    simp only [datL, List.mem_cons, List.not_mem_nil, or_false, forall_eq_or_imp, forall_eq, ev,
      one_mul, zero_mul, add_zero, zero_add]
    exact ⟨pa, pb, pc, pd, pe, pf⟩
  · intro v
    have := hs'.count_eq v
    clear key hs' hv' hd
    simpa only [datL, List.map_cons, List.map_nil, ev, one_mul, zero_mul, add_zero, zero_add] using this
  · intro v h0
    have := hv' v h0
    clear key hs' hv' hd
    convert this using 3
    simp only [datL, List.map_cons, List.map_nil, ev, List.cons.injEq, and_true]
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> ring
  · clear key hs' hv' hsum hmax ab bc de ef
    simp only [datL, List.mem_cons, List.not_mem_nil, or_false, forall_eq_or_imp, forall_eq, ev,
      one_mul, zero_mul, add_zero, zero_add]
    obtain ⟨⟨h1, h2, h3⟩, ⟨h4, h5, h6⟩, h7, h8, h9⟩ := hd
    refine ⟨h1, ?_, h2, ?_, h3, ?_, h4, ?_, h5, ?_, h6, ?_, h7, ?_, h8, ?_, h9, ?_⟩ <;>
      (rintro ⟨u, v⟩)
    · exact h1 ⟨by linarith, by linarith⟩
    · exact h2 ⟨by linarith, by linarith⟩
    · exact h3 ⟨by linarith, by linarith⟩
    · exact h4 ⟨by linarith, by linarith⟩
    · exact h5 ⟨by linarith, by linarith⟩
    · exact h6 ⟨by linarith, by linarith⟩
    · exact h7 ⟨by linarith, by linarith⟩
    · exact h8 ⟨by linarith, by linarith⟩
    · exact h9 ⟨by linarith, by linarith⟩
  · clear key hs' hv' hd
    simp only [dep, List.mem_cons, List.not_mem_nil, or_false, forall_eq_or_imp, forall_eq, ev]
    constructor <;> linarith
end Trois
#print axioms Trois.trois_impossible_of
