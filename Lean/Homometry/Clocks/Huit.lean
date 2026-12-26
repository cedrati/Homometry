/-
Note 26, suite : sept points ne suffisent pas toujours.
Deux ensembles différents sur une horloge à 15120 = 7·135·16 positions ont les mêmes formes jusqu'à 7 points.
La construction en deux motifs est celle de Domina et Ceriotti (2026) ; les motifs choisis ici sont les nôtres.
Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeur IA : Claude (Anthropic).
-/
import Homometry.Clocks.Douze
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.IntervalCases

namespace Douze
open Finset
set_option linter.unusedSimpArgs false
set_option linter.unusedSectionVars false

section deux_motifs
variable {A B C : Type} [AddCommGroup A] [Fintype A] [DecidableEq A] [AddCommGroup B] [Fintype B] [DecidableEq B]
  [AddCommGroup C] [Fintype C] [DecidableEq C]

/-- le motif `α` sur les positions `a = 0`, le motif `β` sur les autres -/
def mele (α : Finset B) (β : Finset C) : Finset (A × B × C) := {x | if x.1 = 0 then x.2.1 ∈ α else x.2.2 ∈ β}
theorem mem_mele {α : Finset B} {β : Finset C} {x : A × B × C} :
    x ∈ mele α β ↔ if x.1 = 0 then x.2.1 ∈ α else x.2.2 ∈ β := by simp [mele]

/-- les points de `P` qui tombent sur `α` quand la première coordonnée est posée en `a`, et les autres -/
def ici (a : A) (P : Finset (A × B × C)) : Finset B := (P.filter fun p => a + p.1 = 0).image fun p => p.2.1
def ailleurs (a : A) (P : Finset (A × B × C)) : Finset C := (P.filter fun p => a + p.1 ≠ 0).image fun p => p.2.2
theorem ici_ailleurs (a : A) (P : Finset (A × B × C)) : #(ici a P) + #(ailleurs a P) ≤ #P := by
  have h := card_filter_add_card_filter_not (s := P) (fun p => a + p.1 = 0)
  have h1 : #(ici a P) ≤ _ := card_image_le
  have h2 : #(ailleurs a P) ≤ _ := card_image_le
  simp only [ne_eq] at h1 h2 h
  exact (Nat.add_le_add h1 h2).trans h.le

theorem compte_mele (α : Finset B) (β : Finset C) (P : Finset (A × B × C)) :
    d (mele α β) P = ∑ a : A, d α (ici a P) * d β (ailleurs a P) := by
  have e : ∀ g : A × B × C, pose g P ⊆ mele α β ↔ pose g.2.1 (ici g.1 P) ⊆ α ∧ pose g.2.2 (ailleurs g.1 P) ⊆ β := by
    rintro ⟨a, b, c⟩
    simp only [pose, ici, ailleurs, image_subset_iff, mem_mele, mem_image, mem_filter]
    constructor
    · intro h
      constructor
      · rintro _ ⟨p, ⟨hp, h0⟩, rfl⟩; simpa [h0] using h p hp
      · rintro _ ⟨p, ⟨hp, h0⟩, rfl⟩; simpa [h0] using h p hp
    · rintro ⟨h1, h2⟩ p hp
      by_cases h0 : a + p.1 = 0
      · simpa [h0] using h1 _ ⟨p, ⟨hp, h0⟩, rfl⟩
      · simpa [h0] using h2 _ ⟨p, ⟨hp, h0⟩, rfl⟩
  unfold d
  simp only [e, card_filter, Nat.cast_sum]
  rw [Fintype.sum_prod_type]
  refine sum_congr rfl fun a _ => ?_
  rw [Fintype.sum_prod_type, sum_mul_sum]
  refine sum_congr rfl fun b _ => sum_congr rfl fun c _ => ?_
  by_cases h1 : pose b (ici a P) ⊆ α <;> by_cases h2 : pose c (ailleurs a P) ⊆ β <;> simp [h1, h2]

theorem miroir_mele (α : Finset B) (β : Finset C) :
    envers 0 (mele (A := A) α β) = mele (envers 0 α) (envers 0 β) := by
  ext x; simp [mem_envers, mem_mele]

theorem dm (X P : Finset B) : d' (envers 0 X) P = d X P := by
  rw [← d_miroir]; congr 1; ext x; simp [mem_envers]

/-- **Sept points ne voient rien.** Si trois points ne donnent ni le sens de `α`, ni celui de `β`, alors retourner `α`
seul ne change aucune forme d'au plus sept points. -/
theorem sept {α : Finset B} {β : Finset C} (hα : ∀ P : Finset B, #P ≤ 3 → d α P = d' α P)
    (hβ : ∀ P : Finset C, #P ≤ 3 → d β P = d' β P) :
    MemesFormes 7 (mele (A := A) α β) (mele (envers 0 α) β) := by
  intro P hP
  have s : d (mele (A := A) α β) P + d' (mele α β) P = d (mele (envers 0 α) β) P + d' (mele (envers 0 α) β) P := by
    rw [← d_miroir, ← d_miroir (mele (envers 0 α) β), miroir_mele, miroir_mele]
    simp only [compte_mele, ← sum_add_distrib]
    refine sum_congr rfl fun a _ => ?_
    have i : envers 0 (envers 0 α) = α := by ext x; simp [mem_envers]
    rw [i, d_miroir, d_miroir]
    have k := ici_ailleurs a P
    rcases (show #(ici a P) ≤ 3 ∨ #(ailleurs a P) ≤ 3 by omega) with h | h
    · rw [hα _ h]
    · rw [hβ _ h]; ring
  rw [compte, compte] at s
  have v : (0 : ℤ) < voies P P := by
    have : 0 < #{g : A × B × C | pose g P = P} := card_pos.2 ⟨0, mem_filter.2 ⟨mem_univ _, by ext x; rw [mem_pose, sub_zero]⟩⟩
    unfold voies; omega
  exact_mod_cast mul_right_cancel₀ v.ne' s

/-- Si `α` et `β` ne sont pas symétriques, retourner `α` seul donne un autre ensemble. -/
theorem autres [Nontrivial A] {α : Finset B} {β : Finset C} (hα : ∀ g, envers g α ≠ α) (hβ : ∀ g, envers g β ≠ β) :
    ¬ Forme (mele (A := A) α β) (mele (envers 0 α) β) := by
  have nv : ∀ {G : Type} [AddCommGroup G] [Fintype G] [DecidableEq G] {γ : Finset G}, (∀ g, envers g γ ≠ γ) →
      (∃ x, x ∈ γ) ∧ ∃ x, x ∉ γ := by
    intro G _ _ _ γ h
    constructor
    · by_contra k; push Not at k; exact h 0 (by ext x; simp [mem_envers, k])
    · by_contra k; push Not at k; exact h 0 (by ext x; simp [mem_envers, k])
  obtain ⟨⟨b1, hb1⟩, b2, hb2⟩ := nv hα
  obtain ⟨⟨c1, hc1⟩, c2, hc2⟩ := nv hβ
  obtain ⟨a1, ha1⟩ := exists_ne (0 : A)
  rintro ⟨⟨a, b, c⟩, h | h⟩
  · have e := fun x => Finset.ext_iff.1 h x
    simp only [mem_pose, mem_mele, mem_envers] at e
    by_cases h0 : a = 0
    · subst h0
      refine hα (-b) ?_
      ext x; rw [mem_envers]
      have := e (0, -x, 0)
      simp at this
      rw [this]; congr! 1; abel
    · have p := e (0, -b1, c + c2); have q := e (0, -b1, c + c1)
      simp [h0, hc1, hc2, hb1] at p q
  · have e := fun x => Finset.ext_iff.1 h x
    simp only [mem_envers, mem_mele] at e
    by_cases h0 : a = 0
    · subst h0
      refine hβ c ?_
      ext x; rw [mem_envers]
      have := e (a1, 0, x)
      simp [ha1] at this
      exact this.symm
    · have p := e (0, -b1, c - c2); have q := e (0, -b1, c - c1)
      simp [h0, hc1, hc2, hb1] at p q
end deux_motifs

/-! ### Trois points : une vérification finie -/
section trois
variable {G : Type} [AddCommGroup G] [Fintype G] [DecidableEq G]
def T (X : Finset G) (a b : G) : ℕ := #{g ∈ X | g + a ∈ X ∧ g + b ∈ X}

theorem d_pose (X P : Finset G) (t : G) : d X (pose t P) = d X P := by
  unfold d; congr 1
  refine card_bij' (fun g _ => g + t) (fun g _ => g - t) ?_ ?_ (by simp) (by simp) <;>
  · intro g hg; simp only [mem_filter, mem_univ, true_and, pose, image_subset_iff, mem_image, forall_exists_index, and_imp,
      forall_apply_eq_imp_iff₂] at hg ⊢
    intro p hp; have := hg p hp; convert this using 1; abel
theorem d'_pose (X P : Finset G) (t : G) : d' X (pose t P) = d' X P := by
  rw [← d_miroir, ← d_miroir, d_pose]
theorem d_trois (X : Finset G) (a b : G) : d X {0, a, b} = T X a b := by
  unfold d T; congr 2; ext g; simp [pose, insert_subset_iff]
theorem d'_trois (X : Finset G) (a b : G) : d' X {0, a, b} = T X (b - a) b := by
  rw [show ({0, a, b} : Finset G) = pose b (envers 0 {0, b - a, b}) by
    ext x
    have k : ∀ t, 0 - (x - b) = t ↔ x = b - t := fun t =>
      ⟨fun h => by rw [← h]; abel, fun h => by rw [h]; abel⟩
    simp only [mem_pose, mem_envers, mem_insert, mem_singleton, k, sub_zero, sub_self, sub_sub_cancel]
    tauto,
    d'_pose, ← d_trois]
  unfold d d'; congr 2; ext g
  rw [mem_filter, mem_filter, show envers g (envers 0 ({0, b - a, b} : Finset G)) = pose g {0, b - a, b} by
    ext x; simp only [mem_pose, mem_envers]; rw [show 0 - (g - x) = x - g by abel]]

/-- il suffit de tester les motifs `{0, a, b}` -/
theorem petit {X : Finset G} (h : ∀ a b, T X a b = T X (b - a) b) (P : Finset G) (hP : #P ≤ 3) : d X P = d' X P := by
  have k : ∀ a b, d X {0, a, b} = d' X {0, a, b} := fun a b => by rw [d_trois, d'_trois, h]
  rcases P.eq_empty_or_nonempty with rfl | ⟨x, hx⟩
  · simp [d, d', pose, envers]
  obtain ⟨y, z, e⟩ : ∃ y z, P = {x, y, z} := by
    have c : #(P.erase x) ≤ 2 := by rw [card_erase_of_mem hx]; omega
    rcases (show #(P.erase x) = 0 ∨ #(P.erase x) = 1 ∨ #(P.erase x) = 2 by omega) with q | q | q
    · exact ⟨x, x, by rw [← insert_erase hx, card_eq_zero.1 q]; simp⟩
    · obtain ⟨y, hy⟩ := card_eq_one.1 q; exact ⟨y, y, by rw [← insert_erase hx, hy]; simp⟩
    · obtain ⟨y, z, _, hy⟩ := card_eq_two.1 q; exact ⟨y, z, by rw [← insert_erase hx, hy]⟩
  have : P = pose x {0, y - x, z - x} := by rw [e]; simp [pose]
  rw [this, d_pose, d'_pose, k]
end trois

/-! ### Motifs donnés par un nombre en binaire -/
section masque
variable {n : ℕ} [NeZero n]
def masque (n : ℕ) [NeZero n] (N : ℕ) : Finset (ZMod n) := {x | N.testBit x.val}
theorem mem_masque {N k : ℕ} : ((k : ℕ) : ZMod n) ∈ masque n N ↔ N.testBit (k % n) := by
  simp [masque, ZMod.val_natCast]

/-- le même compte que `T`, sur des nombres -/
def cnt (n N : ℕ) (l : List ℕ) (a b : ℕ) : ℕ := l.countP fun g => N.testBit ((g + a) % n) && N.testBit ((g + b) % n)

theorem T_cnt {N : ℕ} {l : List ℕ} (hl : (List.range n).filter (N.testBit ·) = l) (a b : ℕ) :
    T (masque n N) (a : ZMod n) b = cnt n N l a b := by
  have h : T (masque n N) (a : ZMod n) b =
      #{g ∈ range n | N.testBit g ∧ N.testBit ((g + a) % n) ∧ N.testBit ((g + b) % n)} := by
    unfold T
    refine card_bij' (fun g _ => g.val) (fun g _ => (g : ZMod n)) ?_ ?_ (by simp) ?_
    · intro g hg
      rw [mem_filter] at hg
      have e : ((g.val : ℕ) : ZMod n) = g := by simp
      rw [← e, ← Nat.cast_add, ← Nat.cast_add, mem_masque, mem_masque, mem_masque, Nat.mod_eq_of_lt (ZMod.val_lt g)] at hg
      exact mem_filter.2 ⟨mem_range.2 (ZMod.val_lt g), hg⟩
    · intro g hg
      obtain ⟨h1, h2⟩ := mem_filter.1 hg
      rw [mem_filter, ← Nat.cast_add, ← Nat.cast_add, mem_masque, mem_masque, mem_masque, Nat.mod_eq_of_lt (mem_range.1 h1)]
      exact h2
    · intro g hg; exact ZMod.val_cast_of_lt (mem_range.1 (mem_filter.1 hg).1)
  rw [h, ← filter_filter, cnt, ← hl, List.countP_eq_length_filter]
  change (List.filter _ (List.filter _ (List.range n))).length = _
  congr 1

def ligne (n N : ℕ) (l : List ℕ) (b : ℕ) : Bool :=
  (fun l' => (List.range n).all fun a => (l'.countP fun g => N.testBit ((g + a) % n)) ==
    l'.countP fun g => N.testBit ((g + (b + n - a)) % n)) (l.filter fun g => N.testBit ((g + b) % n))
theorem ligne_cnt {n N : ℕ} {l : List ℕ} {b : ℕ} (h : ligne n N l b = true) {a : ℕ} (ha : a < n) :
    cnt n N l a b = cnt n N l (b + n - a) b := by
  have := beq_iff_eq.1 (List.all_eq_true.1 h a (List.mem_range.2 ha))
  rw [List.countP_filter, List.countP_filter] at this
  exact this
def asym (n N : ℕ) : Bool := (List.range n).all fun g => (List.range n).any fun x => N.testBit x != N.testBit ((g + n - x) % n)

theorem cache {N : ℕ} {l : List ℕ} (hl : (List.range n).filter (N.testBit ·) = l) (h : ∀ b < n, ligne n N l b = true)
    (P : Finset (ZMod n)) (hP : #P ≤ 3) : d (masque n N) P = d' (masque n N) P := by
  refine petit (fun a b => ?_) P hP
  have := ligne_cnt (h b.val (ZMod.val_lt b)) (ZMod.val_lt a)
  rw [← T_cnt hl, ← T_cnt hl, Nat.cast_sub (by have := ZMod.val_lt a; omega), Nat.cast_add] at this
  simpa using this

theorem pas_sym {N : ℕ} (h : asym n N = true) (g : ZMod n) : envers g (masque n N) ≠ masque n N := by
  intro e
  have := List.all_eq_true.1 h g.val (List.mem_range.2 (ZMod.val_lt g))
  obtain ⟨x, hx, k⟩ := List.any_eq_true.1 this
  have hx := List.mem_range.1 hx
  have q := Finset.ext_iff.1 e (x : ZMod n)
  rw [mem_envers, show g - (x : ZMod n) = ((g.val + n - x : ℕ) : ZMod n) by
    rw [Nat.cast_sub (by omega), Nat.cast_add]; simp, mem_masque, mem_masque, Nat.mod_eq_of_lt hx] at q
  rw [bne_iff_ne] at k
  exact k (Bool.eq_iff_iff.2 q.symm)
end masque

/-! ### Passage à une seule horloge -/
section transport
variable {G H : Type} [AddCommGroup G] [Fintype G] [DecidableEq G] [AddCommGroup H] [Fintype H] [DecidableEq H]
def tr (e : G ≃+ H) (X : Finset H) : Finset G := {x | e x ∈ X}
theorem mem_tr {e : G ≃+ H} {X : Finset H} {x : G} : x ∈ tr e X ↔ e x ∈ X := by simp [tr]
theorem tr_tr (e : G ≃+ H) (X : Finset G) : tr e (tr e.symm X) = X := by ext x; simp [mem_tr]
theorem tr_tr' (e : G ≃+ H) (X : Finset H) : tr e.symm (tr e X) = X := by ext x; simp [mem_tr]
theorem forme_tr (e : G ≃+ H) {P Q : Finset H} (h : Forme P Q) : Forme (tr e P) (tr e Q) := by
  obtain ⟨g, rfl | rfl⟩ := h
  · exact ⟨e.symm g, Or.inl (by ext x; simp [mem_tr, mem_pose])⟩
  · exact ⟨e.symm g, Or.inr (by ext x; simp [mem_tr, mem_envers])⟩
theorem formes_tr (e : G ≃+ H) (X : Finset H) (P : Finset G) : formes (tr e X) P = formes X (tr e.symm P) := by
  unfold formes
  refine card_bij' (fun Q _ => tr e.symm Q) (fun Q _ => tr e Q) ?_ ?_ (by simp [tr_tr]) (by simp [tr_tr'])
  · intro Q hQ
    rw [mem_filter, mem_powerset] at hQ ⊢
    exact ⟨fun x hx => by simpa [mem_tr] using hQ.1 (mem_tr.1 hx), forme_tr _ hQ.2⟩
  · intro Q hQ
    rw [mem_filter, mem_powerset] at hQ ⊢
    refine ⟨fun x hx => mem_tr.2 (hQ.1 (mem_tr.1 hx)), ?_⟩
    have := forme_tr e hQ.2; rwa [tr_tr] at this
theorem card_tr (e : G ≃+ H) (P : Finset H) : #(tr e P) = #P :=
  card_bij' (fun x _ => e x) (fun x _ => e.symm x) (fun _ h => mem_tr.1 h) (fun _ h => mem_tr.2 (by simpa using h))
    (by simp) (by simp)
theorem memes_tr (e : G ≃+ H) {k : ℕ} {X Y : Finset H} (h : MemesFormes k X Y) : MemesFormes k (tr e X) (tr e Y) :=
  fun P hP => by rw [formes_tr, formes_tr]; exact h _ (by rwa [card_tr])
end transport

def lα : List ℕ := [0, 1, 2, 3, 4, 5, 7, 26, 28, 29, 31, 32, 34, 42, 45, 48, 53, 55, 56, 58, 59, 61, 80, 82, 83, 85, 86, 87, 88, 90, 93, 107, 109, 110, 112, 113, 115, 132, 134]
def Nα : ℕ := 27222648578322857200733532903982304854207
def α : Finset (ZMod 135) := masque 135 Nα
def β : Finset (ZMod 16) := masque 16 1275

theorem bloc0 : ∀ r < 15, ligne 135 Nα lα (15 * 0 + r) = true := by decide +kernel
theorem bloc1 : ∀ r < 15, ligne 135 Nα lα (15 * 1 + r) = true := by decide +kernel
theorem bloc2 : ∀ r < 15, ligne 135 Nα lα (15 * 2 + r) = true := by decide +kernel
theorem bloc3 : ∀ r < 15, ligne 135 Nα lα (15 * 3 + r) = true := by decide +kernel
theorem bloc4 : ∀ r < 15, ligne 135 Nα lα (15 * 4 + r) = true := by decide +kernel
theorem bloc5 : ∀ r < 15, ligne 135 Nα lα (15 * 5 + r) = true := by decide +kernel
theorem bloc6 : ∀ r < 15, ligne 135 Nα lα (15 * 6 + r) = true := by decide +kernel
theorem bloc7 : ∀ r < 15, ligne 135 Nα lα (15 * 7 + r) = true := by decide +kernel
theorem bloc8 : ∀ r < 15, ligne 135 Nα lα (15 * 8 + r) = true := by decide +kernel

theorem α_cache : ∀ P : Finset (ZMod 135), #P ≤ 3 → d α P = d' α P :=
  cache (l := lα) (by decide +kernel) fun b hb => by
    have k : b = 15 * (b / 15) + b % 15 := by omega
    have h1 : b / 15 < 9 := by omega
    have h2 : b % 15 < 15 := by omega
    rw [k]; generalize b / 15 = q at h1; generalize b % 15 = r at h2
    interval_cases q
    · exact bloc0 r h2
    · exact bloc1 r h2
    · exact bloc2 r h2
    · exact bloc3 r h2
    · exact bloc4 r h2
    · exact bloc5 r h2
    · exact bloc6 r h2
    · exact bloc7 r h2
    · exact bloc8 r h2
theorem β_cache : ∀ P : Finset (ZMod 16), #P ≤ 3 → d β P = d' β P :=
  cache (l := [0, 1, 3, 4, 5, 6, 7, 10]) (by decide +kernel) (by decide +kernel)

noncomputable def crt : ZMod (7 * (135 * 16)) ≃+ ZMod 7 × ZMod 135 × ZMod 16 :=
  (ZMod.chineseRemainder (by decide : Nat.Coprime 7 (135 * 16))).toAddEquiv.trans
    (AddEquiv.prodCongr (AddEquiv.refl _) (ZMod.chineseRemainder (by decide : Nat.Coprime 135 16)).toAddEquiv)

/-- **Sept points ne suffisent pas.** Sur une horloge à 15120 positions, deux ensembles différents ont les mêmes formes
jusqu'à 7 points. -/
theorem huit : ∃ X Y : Finset (ZMod 15120), MemesFormes 7 X Y ∧ ¬ Forme X Y := by
  have : Fact (1 < 7) := ⟨by decide⟩
  have key : ∃ X Y : Finset (ZMod (7 * (135 * 16))), MemesFormes 7 X Y ∧ ¬ Forme X Y := by
    refine ⟨tr crt (mele α β), tr crt (mele (envers 0 α) β), memes_tr crt (sept α_cache β_cache), fun h => ?_⟩
    have := forme_tr crt.symm h
    rw [tr_tr', tr_tr'] at this
    exact autres (pas_sym (by decide +kernel)) (pas_sym (by decide +kernel)) this
  exact key
end Douze
#print axioms Douze.sept
#print axioms Douze.autres
#print axioms Douze.petit
#print axioms Douze.huit
