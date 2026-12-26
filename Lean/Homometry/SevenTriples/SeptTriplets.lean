/-
Paires homométriques séparées par sept triplets.
Auteur principal et responsable scientifique : Olivier CEDRATI.
Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).
Lean 4.37.0, Mathlib b19a33db.
-/
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Data.Sym.Sym2
import Mathlib.Data.Multiset.UnionInter
import Mathlib.Data.Multiset.Count
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace SeptTriplets
set_option linter.unusedSimpArgs false
open Finset

/-- Somme de `g` sur les paires `(a,b)`, `a` avant `b` dans la liste. -/
def psum (g : ℤ → ℤ → ℤ) : List ℤ → ℤ
  | [] => 0
  | a :: l => (l.map (g a)).sum + psum g l

/-- Somme de `h` sur les triplets `(a,b,c)` pris dans l'ordre de la liste. -/
def tsum (h : ℤ → ℤ → ℤ → ℤ) : List ℤ → ℤ
  | [] => 0
  | a :: l => psum (h a) l + tsum h l

/-- Bloc central `3, 4, …, m+2`. -/
def J (m : ℕ) : List ℤ := (List.range m).map (fun i : ℕ => 3 + (i : ℤ))

lemma psum_append (g : ℤ → ℤ → ℤ) (X Y : List ℤ) :
    psum g (X ++ Y) = psum g X + (X.map (fun a => (Y.map (g a)).sum)).sum + psum g Y := by
  induction X with
  | nil => simp [psum]
  | cons a X ih => simp only [List.cons_append, psum, List.map_append, List.sum_append, ih,
      List.map_cons, List.sum_cons]; ring

lemma tsum_append (h : ℤ → ℤ → ℤ → ℤ) (X Y : List ℤ) :
    tsum h (X ++ Y) = tsum h X + (Y.map (fun c => psum (fun a b => h a b c) X)).sum
      + (X.map (fun a => psum (h a) Y)).sum + tsum h Y := by
  induction X with
  | nil => simp [tsum, psum]
  | cons a X ih =>
    simp only [List.cons_append, tsum, psum_append, ih, List.map_cons, List.sum_cons, psum]
    have : (Y.map (fun c => (X.map (fun b => h a b c)).sum + psum (fun a b => h a b c) X)).sum
      = (X.map (fun b => (Y.map (h a b)).sum)).sum
        + (Y.map (fun c => psum (fun a b => h a b c) X)).sum := by
      clear ih
      induction Y with
      | nil => simp
      | cons y Y ihY =>
        simp only [List.map_cons, List.sum_cons, ihY]
        have e : (X.map (fun b => h a b y + (Y.map (h a b)).sum)).sum
          = (X.map (fun b => h a b y)).sum + (X.map (fun b => (Y.map (h a b)).sum)).sum := by
          clear ihY
          induction X with
          | nil => simp
          | cons x X ihX => simp only [List.map_cons, List.sum_cons, ihX]; ring
        rw [e]; ring
    rw [this]; ring

lemma sum_J (φ : ℤ → ℤ) (m : ℕ) : ((J m).map φ).sum = ∑ i ∈ range m, φ (3 + i) := by
  induction m with
  | zero => simp [J]
  | succ m ih => rw [sum_range_succ, ← ih]; simp [J, List.range_succ]

lemma psum_J (g : ℤ → ℤ → ℤ) (m : ℕ) :
    psum g (J m) = ∑ j ∈ range m, ∑ i ∈ range j, g (3 + i) (3 + j) := by
  induction m with
  | zero => simp [J, psum]
  | succ m ih =>
    have : J (m+1) = J m ++ [3 + (m : ℤ)] := by simp [J, List.range_succ]
    rw [this, psum_append, ih, sum_range_succ, sum_J]; simp [psum]

/-- Décalage d'un cran d'une somme sur un intervalle. -/
lemma shift (φ : ℤ → ℤ) (a : ℤ) (m : ℕ) :
    ∑ i ∈ range m, φ (a + 1 + i) = ∑ i ∈ range m, φ (a + i) + φ (a + m) - φ a := by
  have h1 := sum_range_succ (fun i : ℕ => φ (a + i)) m
  have h2 := sum_range_succ' (fun i : ℕ => φ (a + i)) m
  have : ∑ i ∈ range m, φ (a + ((i + 1 : ℕ) : ℤ)) = ∑ i ∈ range m, φ (a + 1 + i) :=
    sum_congr rfl (fun i _ => by congr 1; push_cast; ring)
  simp only [this, Nat.cast_zero, add_zero] at h2
  linarith

lemma reflect (φ : ℤ → ℤ) (m : ℕ) :
    ∑ i ∈ range m, φ i = ∑ i ∈ range m, φ ((m : ℤ) - 1 - i) := by
  rw [← sum_range_reflect]
  refine sum_congr rfl (fun i hi => ?_)
  have := mem_range.mp hi
  congr 1; omega

/-- `A` : `0, 1, 3…m+2, m+5, m+6, m+7, m+11` (soit `m+6` points). -/
def A (m : ℕ) : List ℤ := 0 :: 1 :: (J m ++ [(m:ℤ)+5, m+6, m+7, m+11])
/-- `B` : `0, 3…m+2, m+4, m+5, m+6, m+10, m+11`. -/
def B (m : ℕ) : List ℤ := 0 :: (J m ++ [(m:ℤ)+4, m+5, m+6, m+10, m+11])


/-- Ligne : `∑ f k (a+i)`. -/
def row (f : ℤ → ℤ → ℤ) (m : ℕ) (k a : ℤ) : ℤ := ∑ i ∈ range m, f k (a + i)
/-- Diagonale : `∑ f (a+i) (s-(a+i))`. -/
def dg (f : ℤ → ℤ → ℤ) (m : ℕ) (s a : ℤ) : ℤ := ∑ i ∈ range m, f (a + i) (s - (a + i))
/-- Triangle : deux points du bloc et un point à droite. -/
def G (f : ℤ → ℤ → ℤ) (m : ℕ) (s : ℤ) : ℤ :=
  ∑ j ∈ range m, ∑ i ∈ range j, f (1 + i) (m + s - j)

lemma row_succ (f : ℤ → ℤ → ℤ) (m : ℕ) (k a : ℤ) :
    row f m k (a + 1) = row f m k a + f k (a + m) - f k a := shift (f k) a m

lemma dg_succ (f : ℤ → ℤ → ℤ) (m : ℕ) (s a : ℤ) :
    dg f m s (a + 1) = dg f m s a + f (a + m) (s - (a + m)) - f a (s - a) :=
  shift (fun x => f x (s - x)) a m

lemma G_succ (f : ℤ → ℤ → ℤ) (hf : ∀ a b, f a b = f b a) (m : ℕ) (s : ℤ) :
    G f m (s + 1) = G f m s + dg f m (m + s + 1) 1 - row f m (s + 1) 1 := by
  let K : ℕ → ℤ := fun j => ∑ i ∈ range j, f (1 + i) (m + (s + 1) - j)
  have h1 := sum_range_succ K m
  have h2 := sum_range_succ' K m
  have e1 : K m = row f m (s + 1) 1 :=
    sum_congr rfl (fun i _ => by rw [hf]; congr 1; ring)
  have e2 : K 0 = 0 := by simp [K]
  have e3 : ∑ j ∈ range m, K (j + 1) = G f m s + dg f m (m + s + 1) 1 := by
    simp only [K, G, dg, ← sum_add_distrib, sum_range_succ]
    refine sum_congr rfl (fun j _ => ?_)
    have : (m : ℤ) + (s + 1) - ((j + 1 : ℕ) : ℤ) = m + s - j := by push_cast; ring
    rw [this]; congr 2; ring
  have e4 : ∑ j ∈ range m, K j = G f m (s + 1) := rfl
  linarith

/-- Deux points du bloc puis `y`. -/
lemma JJy (f : ℤ → ℤ → ℤ) (m : ℕ) (y : ℤ) :
    ∑ j ∈ range m, ∑ i ∈ range j, f (3 + (j:ℤ) - (3 + i)) (y - (3 + j)) = G f m (y - m - 3) := by
  refine sum_congr rfl (fun j _ => ?_)
  have e : (y - (3 + (j:ℤ))) = m + (y - m - 3) - j := by ring
  rw [e]
  have := reflect (fun x => f (1 + x) (m + (y - m - 3) - j)) j
  rw [this]
  exact sum_congr rfl (fun i _ => by congr 1; ring)

/-- `p` puis deux points du bloc : par retournement. -/
lemma pJJ (f : ℤ → ℤ → ℤ) (hf : ∀ a b, f a b = f b a) (m : ℕ) :
    ∑ j ∈ range m, ∑ i ∈ range j, f (3 + (i:ℤ) - 1) (3 + j - (3 + i)) = G f m 1 := by
  have h := JJy f m (m + 4)
  rw [show (m:ℤ) + 4 - m - 3 = 1 by ring] at h
  rw [← h, sum_sigma', sum_sigma']
  refine sum_nbij' (fun x => ⟨m - 1 - x.2, m - 1 - x.1⟩) (fun x => ⟨m - 1 - x.2, m - 1 - x.1⟩)
    ?_ ?_ ?_ ?_ ?_
  · rintro ⟨j, i⟩ hx; simp only [mem_sigma, mem_range] at hx ⊢; omega
  · rintro ⟨j, i⟩ hx; simp only [mem_sigma, mem_range] at hx ⊢; omega
  · rintro ⟨j, i⟩ hx; simp only [mem_sigma, mem_range] at hx
    simp only [Sigma.mk.injEq, heq_eq_eq]; omega
  · rintro ⟨j, i⟩ hx; simp only [mem_sigma, mem_range] at hx
    simp only [Sigma.mk.injEq, heq_eq_eq]; omega
  · rintro ⟨j, i⟩ hx; simp only [mem_sigma, mem_range] at hx
    rw [hf]; dsimp only; congr 1 <;> omega

lemma pJy (f : ℤ → ℤ → ℤ) (m : ℕ) (p y : ℤ) :
    ∑ i ∈ range m, f (3 + (i:ℤ) - p) (y - (3 + i)) = dg f m (y - p) (3 - p) :=
  sum_congr rfl (fun i _ => by congr 1 <;> ring)

lemma Jyy (f : ℤ → ℤ → ℤ) (hf : ∀ a b, f a b = f b a) (m : ℕ) (y y' : ℤ) :
    ∑ i ∈ range m, f (y - (3 + (i:ℤ))) (y' - y) = row f m (y' - y) (y - m - 2) := by
  rw [reflect (fun x => f (y - (3 + x)) (y' - y))]
  exact sum_congr rfl (fun i _ => by rw [hf]; congr 1; ring)

lemma ppJ (f : ℤ → ℤ → ℤ) (m : ℕ) (k : ℤ) :
    ∑ i ∈ range m, f k (3 + (i:ℤ) - 1) = row f m k 2 :=
  sum_congr rfl (fun i _ => by congr 1; ring)

/-- **Identité des triplets**, contre toute fonction symétrique `f` des deux écarts. -/
theorem tri_eq (f : ℤ → ℤ → ℤ) (hf : ∀ a b, f a b = f b a) (m : ℕ) :
    tsum (fun a b c => f (b - a) (c - b)) (A m)
      + (f 2 2 + f 4 4 + f 1 (m+4) + f 1 (m+7) + f 7 (m+1) + f 7 (m+4) + f 8 (m+2))
    = tsum (fun a b c => f (b - a) (c - b)) (B m)
      + (f 1 7 + f 1 7 + f 2 (m+2) + f 2 (m+8) + f 4 (m+1) + f 4 (m+4) + f 4 (m+7)) := by
  simp only [A, B, tsum, psum, tsum_append, psum_append, List.map_append, List.sum_append,
    List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, sum_J, psum_J, add_zero,
    sum_add_distrib, JJy, pJJ f hf]
  simp only [ppJ, pJy, Jyy f hf]
  have g4 := G_succ f hf m 4
  have g5 := G_succ f hf m 5
  have g6 := G_succ f hf m 6
  have r12 := row_succ f m 1 2
  have r1 : ∀ a, row f m 1 (a + 1) = _ := row_succ f m 1
  have r13 := r1 3
  have r14 := r1 4
  have r15 := r1 5
  have r16 := r1 6
  have r17 := r1 7
  have r22 := row_succ f m 2 2
  have r44 := row_succ f m 4 4
  have r51 := row_succ f m 5 1
  have r52 := row_succ f m 5 2
  have r61 := row_succ f m 6 1
  have r71 := row_succ f m 7 1
  have d4 := dg_succ f m (m+4) 2
  have d5 := dg_succ f m (m+5) 1
  have d6 := dg_succ f m (m+6) 1
  have d7 := dg_succ f m (m+7) 1
  have d7' := dg_succ f m (m+7) 2
  have d10 := dg_succ f m (m+10) 2
  have c0 : ∀ k : ℤ, f (m:ℤ) k = f k m := fun k => hf _ _
  have c1 : ∀ t k : ℤ, f (t + (m:ℤ)) k = f k (t + m) := fun t k => hf _ _
  clear r1
  ring_nf at g4 g5 g6 r12 r13 r14 r15 r16 r17 r22 r44 r51 r52 r61 r71 d4 d5 d6 d7 d7' d10 ⊢
  simp only [c0, c1, hf 2 1, hf 3 1, hf 3 2, hf 4 1, hf 4 2, hf 4 3, hf 5 1, hf 5 2, hf 5 3, hf 5 4, hf 6 1, hf 6 2, hf 6 3, hf 6 4, hf 6 5, hf 7 1, hf 7 2, hf 7 3, hf 7 4, hf 7 5, hf 7 6, hf 8 1, hf 8 2, hf 8 3, hf 8 4, hf 8 5, hf 8 6, hf 8 7] at g4 g5 g6 r12 r13 r14 r15 r16 r17 r22 r44 r51 r52 r61 r71 d4 d5 d6 d7 d7' d10 ⊢
  linarith

/-- **Homométrie** : les distances coïncident (contre toute fonction `φ` de la distance). -/
theorem dist_eq (φ : ℤ → ℤ) (m : ℕ) :
    psum (fun a b => φ (b - a)) (A m) = psum (fun a b => φ (b - a)) (B m) := by
  simp only [A, B, psum, psum_append, List.map_append, List.sum_append, List.map_cons,
    List.map_nil, List.sum_cons, List.sum_nil, sum_J, sum_add_distrib, add_zero]
  have e0 : ∀ p : ℤ, ∑ i ∈ range m, φ (3 + (i:ℤ) - p) = ∑ i ∈ range m, φ (3 - p + i) :=
    fun p => sum_congr rfl (fun i _ => by congr 1; ring)
  have e1 : ∀ y : ℤ, ∑ i ∈ range m, φ (y - (3 + (i:ℤ))) = ∑ i ∈ range m, φ (y - m - 2 + i) := by
    intro y
    rw [reflect (fun x => φ (y - (3 + x)))]
    exact sum_congr rfl (fun i _ => by congr 1; ring)
  simp only [e0, e1]
  have s5 := shift φ 5 m
  have s6 := shift φ 6 m
  have s7 := shift φ 7 m
  ring_nf at *
  linarith

/-! ## Énoncé en multiensembles -/

/-- Écart d'une sous-liste à deux points. -/
def ecart : List ℤ → ℤ
  | [a, b] => b - a
  | _ => 0

/-- Type (non orienté) d'une sous-liste à trois points : la paire de ses deux écarts. -/
def type : List ℤ → Sym2 ℤ
  | [a, b, c] => s(b - a, c - b)
  | _ => s(0, 0)

/-- Multiensemble des distances. -/
def distances (l : List ℤ) : Multiset ℤ := ((l.sublistsLen 2).map ecart : List ℤ)
/-- Multiensemble des triplets non orientés. -/
def triplets (l : List ℤ) : Multiset (Sym2 ℤ) := ((l.sublistsLen 3).map type : List (Sym2 ℤ))

lemma psum_eq (F : List ℤ → ℤ) (l : List ℤ) :
    ((l.sublistsLen 2).map F).sum = psum (fun a b => F [a, b]) l := by
  induction l with
  | nil => simp [psum]
  | cons a l ih =>
    rw [List.sublistsLen_succ_cons, List.map_append, List.sum_append, ih, psum]
    simp [List.sublistsLen_one, List.map_map, Function.comp_def, add_comm]

lemma tsum_eq (F : List ℤ → ℤ) (l : List ℤ) :
    ((l.sublistsLen 3).map F).sum = tsum (fun a b c => F [a, b, c]) l := by
  induction l with
  | nil => simp [tsum]
  | cons a l ih =>
    rw [List.sublistsLen_succ_cons, List.map_append, List.sum_append, ih, tsum, List.map_map]
    rw [show (F ∘ List.cons a) = (fun x => F (a :: x)) from rfl, psum_eq (fun x => F (a :: x)) l]
    ring

lemma count_map {α β : Type*} [DecidableEq β] (F : α → β) (t : β) (L : List α) :
    ((Multiset.count t ((L.map F : List β) : Multiset β) : ℕ) : ℤ)
      = (L.map (fun x => if F x = t then (1:ℤ) else 0)).sum := by
  induction L with
  | nil => simp
  | cons a L ih =>
    simp only [Multiset.coe_count, List.map_cons, List.count_cons, List.sum_cons] at ih ⊢
    push_cast
    rw [ih]
    by_cases h : F a = t <;> simp [h, add_comm]

/-- `A` et `B` sont homométriques. -/
theorem homometrique (m : ℕ) : distances (A m) = distances (B m) := by
  ext t
  have h := dist_eq (fun x => if x = t then 1 else 0) m
  have hA := count_map ecart t ((A m).sublistsLen 2)
  have hB := count_map ecart t ((B m).sublistsLen 2)
  rw [psum_eq] at hA hB
  have : ((Multiset.count t (distances (A m)) : ℕ) : ℤ) = Multiset.count t (distances (B m)) :=
    hA.trans (h.trans hB.symm)
  exact_mod_cast this

/-- Les sept triplets propres à `A`. -/
def LA (m : ℕ) : Multiset (Sym2 ℤ) :=
  {s(1, 7), s(1, 7), s(2, (m:ℤ)+2), s(2, (m:ℤ)+8), s(4, (m:ℤ)+1), s(4, (m:ℤ)+4), s(4, (m:ℤ)+7)}
/-- Les sept triplets propres à `B`. -/
def LB (m : ℕ) : Multiset (Sym2 ℤ) :=
  {s(2, 2), s(4, 4), s(1, (m:ℤ)+4), s(1, (m:ℤ)+7), s(7, (m:ℤ)+1), s(7, (m:ℤ)+4), s(8, (m:ℤ)+2)}

/-- Indicatrice. -/
def ind (t x : Sym2 ℤ) : ℤ := if x = t then 1 else 0

lemma ind_eq (t x : Sym2 ℤ) [Decidable (x = t)] : (if x = t then (1:ℤ) else 0) = ind t x := by
  unfold ind; split_ifs <;> rfl

/-- Les triplets de `A` et de `B` ne diffèrent que par ces sept-là. -/
theorem triplets_eq (m : ℕ) : triplets (A m) + LB m = triplets (B m) + LA m := by
  ext t
  have h := tri_eq (fun a b => ind t s(a, b))
    (fun a b => by rw [Sym2.eq_swap]) m
  have hA := count_map type t ((A m).sublistsLen 3)
  have hB := count_map type t ((B m).sublistsLen 3)
  rw [tsum_eq] at hA hB
  have hA' : ((Multiset.count t (triplets (A m)) : ℕ) : ℤ) = _ := hA
  have hB' : ((Multiset.count t (triplets (B m)) : ℕ) : ℤ) = _ := hB
  have key : ((Multiset.count t (triplets (A m) + LB m) : ℕ) : ℤ)
      = Multiset.count t (triplets (B m) + LA m) := by
    simp only [Multiset.count_add, Nat.cast_add, hA', hB', LA, LB, Multiset.insert_eq_cons,
      Multiset.count_cons, Multiset.count_singleton, Nat.cast_ite, Nat.cast_one, Nat.cast_zero,
      eq_comm (a := t), ind_eq]
    simp only [type]
    linarith
  exact_mod_cast key

lemma disjoints (m : ℕ) (hm : 4 ≤ m) : ∀ t ∈ LA m, t ∉ LB m := by
  intro t ht ht'
  simp only [LA, LB, Multiset.insert_eq_cons, Multiset.mem_cons, Multiset.mem_singleton] at ht ht'
  rcases ht with h | h | h | h | h | h | h <;> subst h <;>
    simp only [Sym2.eq_iff] at ht' <;> omega

/-- **Théorème.** Pour tout `m ≥ 4`, les ensembles `A` et `B` (à `m+6` points) ont les mêmes
distances, et exactement 7 triplets de chacun ne se retrouvent pas dans l'autre. -/
theorem sept_triplets (m : ℕ) (hm : 4 ≤ m) :
    (A m).length = m + 6 ∧ (B m).length = m + 6
      ∧ (A m).Pairwise (· < ·) ∧ (B m).Pairwise (· < ·)
      ∧ distances (A m) = distances (B m)
      ∧ (triplets (A m) - triplets (B m)).card = 7
      ∧ (triplets (B m) - triplets (A m)).card = 7 := by
  have hc : ∀ t, Multiset.count t (LA m) = 0 ∨ Multiset.count t (LB m) = 0 := by
    intro t
    by_cases h : t ∈ LA m
    · exact Or.inr (Multiset.count_eq_zero.mpr (disjoints m hm t h))
    · exact Or.inl (Multiset.count_eq_zero.mpr h)
  have he : ∀ t, Multiset.count t (triplets (A m)) + Multiset.count t (LB m)
      = Multiset.count t (triplets (B m)) + Multiset.count t (LA m) := by
    intro t
    have := congrArg (Multiset.count t) (triplets_eq m)
    simpa only [Multiset.count_add] using this
  have h1 : triplets (A m) - triplets (B m) = LA m := by
    ext t; rw [Multiset.count_sub]; have := he t; rcases hc t with h | h <;> omega
  have h2 : triplets (B m) - triplets (A m) = LB m := by
    ext t; rw [Multiset.count_sub]; have := he t; rcases hc t with h | h <;> omega
  have hJ : (J m).Pairwise (· < ·) := by
    unfold J
    rw [List.pairwise_map]
    exact List.pairwise_lt_range.imp (fun h => by omega)
  have mJ : ∀ x ∈ J m, 3 ≤ x ∧ x ≤ m + 2 := by
    intro x hx
    simp only [J, List.mem_map, List.mem_range] at hx
    obtain ⟨i, hi, rfl⟩ := hx; omega
  refine ⟨by simp [A, J], by simp [B, J], ?_, ?_, homometrique m, ?_, ?_⟩
  · simp only [A, List.pairwise_cons, List.pairwise_append, List.mem_cons, List.mem_append,
      List.not_mem_nil, or_false]
    refine ⟨?_, ?_, hJ, ?_, ?_⟩
    · rintro x (rfl | h | h)
      · omega
      · have := mJ x h; omega
      · omega
    · rintro x (h | h)
      · have := mJ x h; omega
      · omega
    · simp
    · intro x h y hy; have := mJ x h; omega
  · simp only [B, List.pairwise_cons, List.pairwise_append, List.mem_cons, List.mem_append,
      List.not_mem_nil, or_false]
    refine ⟨?_, hJ, ?_, ?_⟩
    · rintro x (h | h)
      · have := mJ x h; omega
      · omega
    · simp
    · intro x h y hy; have := mJ x h; omega
  · rw [h1]; rfl
  · rw [h2]; rfl

end SeptTriplets
#print axioms SeptTriplets.homometrique
#print axioms SeptTriplets.triplets_eq
#print axioms SeptTriplets.sept_triplets
