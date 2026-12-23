/-
m = 3 est impossible : contrôleur d'arbre et preuve de sa correction.
Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).
-/
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Ring.Parity
import Mathlib.Data.Finset.Card
import Mathlib.Data.List.Nodup
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Trois
abbrev Form := List Int

def ev : Form → List Int → Int
  | a :: f, x :: xs => a * x + ev f xs
  | _, _ => 0

/-- `c • f + g` -/
def addS (c : Int) : Form → Form → Form
  | [], g => g
  | a :: f, [] => (c * a) :: addS c f []
  | a :: f, b :: g => (c * a + b) :: addS c f g

theorem ev_nil (x) : ev [] x = 0 := by cases x <;> rfl
theorem ev_addS (c : Int) : ∀ (f g : Form) (x : List Int), ev (addS c f g) x = c * ev f x + ev g x
  | [], g, x => by simp [addS, ev_nil]
  | a :: f, g, [] => by cases g <;> simp [addS, ev]
  | a :: f, [], y :: x => by simp only [addS, ev, ev_addS c f [] x]; ring
  | a :: f, b :: g, y :: x => by simp only [addS, ev, ev_addS c f g x]; ring

def isZ : Int → Bool
  | .ofNat n => Nat.beq n 0
  | .negSucc _ => false
theorem isZ_iff {a} (h : isZ a = true) : a = 0 := by
  cases a with
  | ofNat n => simp only [isZ] at h; rw [Nat.eq_of_beq_eq_true h]; rfl
  | negSucc n => simp [isZ] at h

def nul : Form → Bool
  | [] => true
  | a :: f => match isZ a with | true => nul f | false => false
theorem nul_ev : ∀ (f : Form) (x), nul f = true → ev f x = 0
  | [], x, _ => ev_nil x
  | a :: f, [], _ => rfl
  | a :: f, y :: x, h => by
    simp only [nul] at h; split at h
    · rename_i h1; simp [ev, isZ_iff h1, nul_ev f x h]
    · simp at h

def comb : List Int → List Form → Form → Form
  | c :: cs, f :: fs, acc => match isZ c with
    | true => comb cs fs acc
    | false => comb cs fs (addS c f acc)
  | _, _, acc => acc
theorem comb_ev (x) : ∀ (cs : List Int) (fs : List Form) (acc : Form), (∀ f ∈ fs, ev f x = 0) →
    ev (comb cs fs acc) x = ev acc x
  | [], _, _, _ => rfl
  | _ :: _, [], _, _ => rfl
  | c :: cs, f :: fs, acc, h => by
    simp only [comb]; split
    · exact comb_ev x cs fs acc fun g hg => h g (List.mem_cons_of_mem _ hg)
    · rw [comb_ev x cs fs _ fun g hg => h g (List.mem_cons_of_mem _ hg), ev_addS,
        h f List.mem_cons_self]; ring

def combN : List Nat → List Form → Form → Form
  | 0 :: cs, _ :: fs, acc => combN cs fs acc
  | (c+1) :: cs, f :: fs, acc => combN cs fs (addS (Int.ofNat (c+1)) f acc)
  | _, _, acc => acc
theorem combN_ev (x) : ∀ (cs : List Nat) (fs : List Form) (acc : Form), (∀ f ∈ fs, 0 ≤ ev f x) →
    ev acc x ≤ ev (combN cs fs acc) x
  | [], _, _, _ => by simp [combN]
  | 0 :: _, [], _, _ => by simp [combN]
  | (_+1) :: _, [], _, _ => by simp [combN]
  | 0 :: cs, f :: fs, acc, h => combN_ev x cs fs acc fun g hg => h g (List.mem_cons_of_mem _ hg)
  | (c+1) :: cs, f :: fs, acc, h => by
    have := combN_ev x cs fs (addS (Int.ofNat (c+1)) f acc) fun g hg => h g (List.mem_cons_of_mem _ hg)
    rw [ev_addS] at this
    have h2 : 0 ≤ (Int.ofNat (c+1)) * ev f x := mul_nonneg (Int.natCast_nonneg _) (h f List.mem_cons_self)
    simp only [combN]; linarith

/-- un coefficient non nul en face d'une forme -/
def pos : List Nat → List Form → Bool
  | 0 :: cs, _ :: fs => pos cs fs
  | (_+1) :: _, _ :: _ => true
  | _, _ => false
theorem combN_pos (x) : ∀ (cs : List Nat) (fs : List Form) (acc : Form), (∀ f ∈ fs, 0 < ev f x) →
    pos cs fs = true → ev acc x < ev (combN cs fs acc) x
  | [], _, _, _, h => by simp [pos] at h
  | 0 :: _, [], _, _, h => by simp [pos] at h
  | (_+1) :: _, [], _, _, h => by simp [pos] at h
  | 0 :: cs, f :: fs, acc, h, hp =>
    combN_pos x cs fs acc (fun g hg => h g (List.mem_cons_of_mem _ hg)) hp
  | (c+1) :: cs, f :: fs, acc, h, _ => by
    have := combN_ev x cs fs (addS (Int.ofNat (c+1)) f acc)
      fun g hg => (h g (List.mem_cons_of_mem _ hg)).le
    rw [ev_addS] at this
    have h2 : 0 < (Int.ofNat (c+1)) * ev f x :=
      mul_pos (by exact Int.natCast_pos.2 (Nat.succ_pos c)) (h f List.mem_cons_self)
    simp only [combN]; linarith

abbrev Pr := List (Nat × Int × List Int)

/-- `E` entraîne `f = g`, prouvé par `k (f-g) = Σ l E` -/
def egal (E : List Form) (k : Int) (l : List Int) (f g : Form) : Bool :=
  match isZ k with
  | true => false
  | false => nul (comb l E (addS (-k) f (addS k g [])))
theorem egal_ev {E k l f g} (x) (hE : ∀ e ∈ E, ev e x = 0) (h : egal E k l f g = true) :
    ev f x = ev g x := by
  simp only [egal] at h; split at h
  · simp at h
  · rename_i hk
    have h1 := nul_ev _ x h
    rw [comb_ev x _ _ _ hE, ev_addS, ev_addS, ev_nil] at h1
    have hk' : k ≠ 0 := by rintro rfl; simp [isZ] at hk
    have : k * (ev f x - ev g x) = 0 := by linarith
    rcases mul_eq_zero.1 this with h | h
    · exact absurd h hk'
    · linarith

def mem (i : Nat) : List Nat → Bool
  | [] => false
  | j :: l => match Nat.beq i j with | true => true | false => mem i l
theorem mem_iff (i) : ∀ l, mem i l = true ↔ i ∈ l
  | [] => by simp [mem]
  | j :: l => by
    simp only [mem]; split
    · rename_i h; simp [Nat.eq_of_beq_eq_true h]
    · rename_i h; have : i ≠ j := Nat.ne_of_beq_eq_false h
      simp [mem_iff i l, this]
def nodup : List Nat → Bool
  | [] => true
  | j :: l => match mem j l with | true => false | false => nodup l
theorem nodup_iff : ∀ l, nodup l = true → l.Nodup
  | [], _ => List.nodup_nil
  | j :: l, h => by
    simp only [nodup] at h; split at h
    · simp at h
    · rename_i h1; exact List.nodup_cons.2 ⟨fun hm => by rw [(mem_iff j l).2 hm] at h1; simp at h1, nodup_iff l h⟩

def nth : List Form → Nat → Option Form
  | [], _ => none
  | f :: _, 0 => some f
  | _ :: l, n+1 => nth l n
theorem nth_eq : ∀ l n, nth l n = l[n]?
  | [], _ => by simp [nth]
  | f :: _, 0 => by simp [nth]
  | _ :: l, n+1 => by simp [nth, nth_eq l n]

/-- toutes les formes d'indices dans `G` sont égales à `f` -/
def grp (E : List Form) (f : Form) (X : List Form) : Pr → Bool
  | [] => true
  | (i, k, l) :: G => match nth X i with
    | none => false
    | some g => match egal E k l f g with | true => grp E f X G | false => false
def idx : Pr → List Nat
  | [] => []
  | g :: G => g.1 :: idx G
theorem idx_len : ∀ G, (idx G).length = G.length
  | [] => rfl
  | _ :: G => by simp [idx, idx_len G]
theorem grp_ev {E f X} (x) (hE : ∀ e ∈ E, ev e x = 0) : ∀ G, grp E f X G = true →
    ∀ i ∈ idx G, (X.map (ev · x))[i]? = some (ev f x)
  | [], _ => by simp [idx]
  | (i, k, l) :: G, h => by
    simp only [grp] at h; split at h
    · simp at h
    · rename_i g hg; split at h
      · rename_i he; intro j hj
        rcases List.mem_cons.1 hj with rfl | hj
        · rw [nth_eq] at hg; simp [hg, egal_ev x hE he]
        · exact grp_ev x hE G h j hj
      · simp at h

def rest (f : Form) (G : List Nat) : Nat → List Form → List Form
  | _, [] => []
  | i, g :: X => match mem i G with
    | true => rest f G (i+1) X
    | false => addS (-1) g f :: rest f G (i+1) X
theorem mem_rest (f G) : ∀ (X : List Form) (s j : Nat) (g : Form), X[j]? = some g → s + j ∉ G →
    addS (-1) g f ∈ rest f G s X
  | [], _, _, _, h, _ => by simp at h
  | g' :: X, s, 0, g, h, hn => by
    simp only [List.getElem?_cons_zero, Option.some.injEq] at h; subst h
    simp only [rest]; split
    · rename_i hm; exact absurd ((mem_iff _ _).1 hm) (by simpa using hn)
    · exact List.mem_cons_self
  | g' :: X, s, j+1, g, h, hn => by
    have := mem_rest f G X (s+1) j g (by simpa using h) (by rwa [Nat.add_right_comm, Nat.add_assoc])
    simp only [rest]; split
    · exact this
    · exact List.mem_cons_of_mem _ this

theorem count_card (v : Int) (L : List Int) :
    L.count v = ((Finset.range L.length).filter (fun i => L[i]? = some v)).card := by
  induction L using List.reverseRecOn with
  | nil => simp
  | append_singleton L a ih =>
    rw [List.count_append, List.length_append, List.length_singleton, Finset.range_add_one,
      Finset.filter_insert]
    have h1 : (Finset.range L.length).filter (fun i => (L ++ [a])[i]? = some v)
        = (Finset.range L.length).filter (fun i => L[i]? = some v) := by
      apply Finset.filter_congr; intro i hi
      rw [List.getElem?_append_left (Finset.mem_range.1 hi)]
    rw [h1, ih]
    by_cases h : a = v
    · subst h; simp
    · simp [h]

theorem le_count {v : Int} {L : List Int} {G : List Nat} (hn : G.Nodup)
    (hG : ∀ i ∈ G, L[i]? = some v) : G.length ≤ L.count v := by
  rw [count_card, ← List.toFinset_card_of_nodup hn]
  apply Finset.card_le_card; intro i hi
  have := hG i (List.mem_toFinset.1 hi)
  exact Finset.mem_filter.2 ⟨Finset.mem_range.2 (List.getElem?_eq_some_iff.1 this).1, this⟩

theorem exists_out {v : Int} {L : List Int} {G : List Nat} (hn : G.Nodup)
    (hG : ∀ i ∈ G, L[i]? = some v) (h : L.count v ≠ G.length) : ∃ j, j ∉ G ∧ L[j]? = some v := by
  by_contra hc; push Not at hc
  apply h; apply le_antisymm _ (le_count hn hG)
  rw [count_card, ← List.toFinset_card_of_nodup hn]
  apply Finset.card_le_card; intro i hi
  by_contra hi2
  exact hc i (fun hh => hi2 (List.mem_toFinset.2 hh)) (Finset.mem_filter.1 hi).2

theorem exists_rest {x f X G} (hn : (G : List Nat).Nodup)
    (hG : ∀ i ∈ G, (X.map (ev · x))[i]? = some (ev f x)) (h : (X.map (ev · x)).count (ev f x) ≠ G.length) :
    ∃ g ∈ rest f G 0 X, ev g x = 0 := by
  obtain ⟨j, hj, hv⟩ := exists_out hn hG h
  rw [List.getElem?_map, Option.map_eq_some_iff] at hv
  obtain ⟨g, hg, hv⟩ := hv
  exact ⟨_, mem_rest f G X 0 j g hg (by simpa using hj), by rw [ev_addS, hv]; ring⟩

/-- Données : côtés de A et de B, valeurs de parité, formes ≥ 0, formes > 0, coïncidences interdites. -/
structure Dat where
  SA : List Form
  SB : List Form
  V : List Form
  N : List Form
  P : List Form
  D : List ((Form × Form) × (Form × Form))

structure Sat (d : Dat) (x : List Int) : Prop where
  nn : ∀ f ∈ d.N, 0 ≤ ev f x
  pp : ∀ f ∈ d.P, 0 < ev f x
  sides : ∀ v, (d.SA.map (ev · x)).count v = (d.SB.map (ev · x)).count v
  par : ∀ v, v ≠ 0 → Even ((d.V.map (ev · x)).count v)
  dis : ∀ c ∈ d.D, ¬ (ev c.1.1 x = ev c.1.2 x ∧ ev c.2.1 x = ev c.2.2 x)

inductive T
  | inf (l : List Int) (mu nu : List Nat)
  | com (c : Nat) (k : Int) (l : List Int) (k' : Int) (l' : List Int)
  | side (dr : Bool) (a : Nat) (GA GB : Pr) (t : T)
  | par (a : Nat) (G : Pr) (t : T)
  | ref (n : Nat)
  | nil
  | cons (h t : T)

def eqF : Form → Form → Bool
  | [], [] => true
  | a :: f, b :: g => match isZ (a - b) with | true => eqF f g | false => false
  | _, _ => false
theorem eqF_eq : ∀ f g, eqF f g = true → f = g
  | [], [], _ => rfl
  | [], _ :: _, h => by simp [eqF] at h
  | _ :: _, [], h => by simp [eqF] at h
  | a :: f, b :: g, h => by
    simp only [eqF] at h; split at h
    · rename_i h1; rw [eqF_eq f g h, sub_eq_zero.1 (isZ_iff h1)]
    · simp at h
def eqL : List Form → List Form → Bool
  | [], [] => true
  | a :: f, b :: g => match eqF a b with | true => eqL f g | false => false
  | _, _ => false
theorem eqL_eq : ∀ f g, eqL f g = true → f = g
  | [], [], _ => rfl
  | [], _ :: _, h => by simp [eqL] at h
  | _ :: _, [], h => by simp [eqL] at h
  | a :: f, b :: g, h => by
    simp only [eqL] at h; split at h
    · rename_i h1; rw [eqL_eq f g h, eqF_eq _ _ h1]
    · simp at h

def odd : List Nat → Bool
  | [] => false
  | [_] => true
  | _ :: _ :: l => odd l
theorem odd_iff : ∀ l, odd l = true → ¬ Even l.length
  | [], h => by simp [odd] at h
  | [_], _ => by simp
  | _ :: _ :: l, h => by
    have := odd_iff l h
    simp only [List.length_cons]; intro h2; apply this
    rcases h2 with ⟨k, hk⟩; exact ⟨k - 1, by omega⟩

def X1 (d : Dat) : Bool → List Form | true => d.SB | false => d.SA
def X2 (d : Dat) : Bool → List Form | true => d.SA | false => d.SB

def chk (d : Dat) (tab : List (List Form)) : T → Option (List Form) → List Form → Bool
  | .inf l mu nu, none, E => match pos nu d.P with
    | true => nul (comb l E (combN mu d.N (combN nu d.P [])))
    | false => false
  | .com c k l k' l', none, E => match d.D[c]? with
    | none => false
    | some ((a, b), (a', b')) => match egal E k l a b with
      | true => egal E k' l' a' b'
      | false => false
  | .side dr a GA GB t, none, E => match nth (X1 d dr) a with
    | none => false
    | some f => match grp E f (X1 d dr) GA, grp E f (X2 d dr) GB, nodup (idx GA), nodup (idx GB),
        Nat.blt GB.length GA.length with
      | true, true, true, true, true => chk d tab t (some (rest f (idx GB) 0 (X2 d dr))) E
      | _, _, _, _, _ => false
  | .par a G t, none, E => match nth d.V a with
    | none => false
    | some f => match grp E f d.V G, nodup (idx G), odd (idx G) with
      | true, true, true => chk d tab t (some (f :: rest f (idx G) 0 d.V)) E
      | _, _, _ => false
  | .ref n, none, E => match tab[n]? with
    | none => false
    | some E' => eqL E E'
  | .nil, some [], _ => true
  | .cons h t, some (f :: fs), E => match chk d tab h none (f :: E) with
    | true => chk d tab t (some fs) E
    | false => false
  | _, _, _ => false

theorem X_count {d x} (h : Sat d x) (dr v) :
    ((X1 d dr).map (ev · x)).count v = ((X2 d dr).map (ev · x)).count v := by
  cases dr
  · exact h.sides v
  · exact (h.sides v).symm

/-- Correction du contrôleur. -/
theorem sound {d : Dat} {tab : List (List Form)} {x : List Int} (hs : Sat d x)
    (htab : ∀ E ∈ tab, ¬ ∀ e ∈ E, ev e x = 0) (t : T) :
    (∀ E, chk d tab t none E = true → ¬ ∀ e ∈ E, ev e x = 0) ∧
    (∀ fs E, chk d tab t (some fs) E = true → (∀ e ∈ E, ev e x = 0) → ∀ f ∈ fs, ev f x ≠ 0) := by
  induction t with
  | inf l mu nu =>
    refine ⟨fun E h hE => ?_, fun fs E h => by simp [chk] at h⟩
    simp only [chk] at h; split at h
    · rename_i hp
      have h1 := nul_ev _ x h
      rw [comb_ev x _ _ _ hE] at h1
      have h2 := combN_ev x mu d.N (combN nu d.P []) hs.nn
      have h3 := combN_pos x nu d.P [] hs.pp hp
      rw [ev_nil] at h3; linarith
    · simp at h
  | com c k l k' l' =>
    refine ⟨fun E h hE => ?_, fun fs E h => by simp [chk] at h⟩
    simp only [chk] at h; split at h
    · simp at h
    · rename_i a b a' b' hc; split at h
      · rename_i h1
        exact hs.dis _ (List.mem_of_getElem? hc) ⟨egal_ev x hE h1, egal_ev x hE h⟩
      · simp at h
  | side dr a GA GB t ih =>
    refine ⟨fun E h hE => ?_, fun fs E h => by simp [chk] at h⟩
    simp only [chk] at h; split at h
    · simp at h
    · rename_i f hf; split at h
      · rename_i h1 h2 h3 h4 h5
        have c1 := le_count (nodup_iff _ h3) (grp_ev x hE GA h1)
        have hlt : GB.length < GA.length := by simpa [Nat.blt_eq] using h5
        rw [X_count hs, idx_len] at c1
        obtain ⟨g, hg, hz⟩ := exists_rest (nodup_iff _ h4) (grp_ev x hE GB h2)
          (by rw [idx_len]; omega)
        exact ih.2 _ E h hE g hg hz
      · simp at h
  | par a G t ih =>
    refine ⟨fun E h hE => ?_, fun fs E h => by simp [chk] at h⟩
    simp only [chk] at h; split at h
    · simp at h
    · rename_i f hf; split at h
      · rename_i h1 h2 h3
        have key := ih.2 _ E h hE
        have h0 : ev f x ≠ 0 := key f List.mem_cons_self
        obtain ⟨g, hg, hz⟩ := exists_rest (nodup_iff _ h2) (grp_ev x hE G h1)
          (fun hc => odd_iff _ h3 (hc ▸ hs.par _ h0))
        exact key g (List.mem_cons_of_mem _ hg) hz
      · simp at h
  | ref n =>
    refine ⟨fun E h hE => ?_, fun fs E h => by simp [chk] at h⟩
    simp only [chk] at h; split at h
    · simp at h
    · rename_i E' h'; rw [eqL_eq _ _ h] at hE; exact htab E' (List.mem_of_getElem? h') hE
  | nil =>
    refine ⟨fun E h => by simp [chk] at h, fun fs E h _ => ?_⟩
    cases fs with
    | nil => simp
    | cons f fs => simp [chk] at h
  | cons a t iha iht =>
    refine ⟨fun E h => by simp [chk] at h, fun fs E h hE => ?_⟩
    cases fs with
    | nil => simp [chk] at h
    | cons f fs =>
      simp only [chk] at h; split at h
      · rename_i h1; intro g hg
        rcases List.mem_cons.1 hg with rfl | hg
        · intro hz; exact iha.1 _ h1 (fun e he => (List.mem_cons.1 he).elim (fun h => h ▸ hz) (hE e))
        · exact iht.2 fs E h hE g hg
      · simp at h

def Imp (d : Dat) (E : List Form) : Prop := ∀ x, Sat d x → ¬ ∀ e ∈ E, ev e x = 0
def Tous (d : Dat) : List (List Form) → Prop
  | [] => True
  | E :: l => Imp d E ∧ Tous d l
theorem Tous_mem {d} : ∀ {l}, Tous d l → ∀ E ∈ l, Imp d E
  | [], _, _, h => by simp at h
  | _ :: _, h, E, hE => (List.mem_cons.1 hE).elim (fun e => e ▸ h.1) (Tous_mem h.2 E)
theorem imp_of_chk {d tab} (ht : Tous d tab) (t : T) (E) (h : chk d tab t none E = true) : Imp d E :=
  fun x hs => (sound hs (fun E' hE' => Tous_mem ht E' hE' x hs) t).1 E h
end Trois
#print axioms Trois.imp_of_chk
