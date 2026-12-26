/-
Théorème : deux ensembles homométriques (même taille, mêmes distances) ont les mêmes triplets, ou diffèrent par au moins 4 triplets.
Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).
-/
import Homometry.AtLeastFour.Parite
import Homometry.AtLeastFour.TroisTriplets
import Homometry.AtLeastFour.Trois

namespace Trois
open LaurentPolynomial hiding T
local notation "τ" => LaurentPolynomial.T

noncomputable def co (v : ℤ) : ℤ[T;T⁻¹] →+ ℤ where
  toFun p := p.coeff v
  map_zero' := by simp
  map_add' p q := by simp
theorem co_T (v n : ℤ) : co v (τ n) = if v = n then 1 else 0 := LaurentPolynomial.T_apply v n

theorem H_eq (a b c : ℤ) : H a b c = τ (b + c - 2 * a) + τ (-(b + c - 2 * a)) := by
  simp only [H, sq, ← T_add]; congr 2 <;> ring

theorem co_vh {v a b c : ℤ} (hv : 0 < v) (h1 : a < b) (h2 : b < c) :
    co v (vh a b c) = ((vals (nrm a b c)).count v : ℤ) := by
  simp only [vh, H_eq, map_add, co_T, vals, nrm, Multiset.insert_eq_cons, Multiset.count_cons,
    Multiset.count_singleton]
  rcases le_total (b - a) (c - b) with h | h
  · rw [min_eq_left h, max_eq_right h]; push_cast; split_ifs <;> omega
  · rw [min_eq_right h, max_eq_left h]; push_cast; split_ifs <;> omega

theorem ts_vh {v : ℤ} (hv : 0 < v) {l : List ℤ} (hl : l.Pairwise (· < ·)) :
    co v (ts vh l) = (((tripL l).bind vals).count v : ℤ) := by
  rw [ts_hom, ts_congr hl fun a b c h1 h2 => co_vh hv h1 h2]
  let φ : Multiset (ℤ × ℤ) →+ ℤ :=
    { toFun := fun s => ((s.bind vals).count v : ℤ), map_zero' := by simp, map_add' := by intro s t; simp }
  change _ = φ (tripL l)
  rw [tripL, ts_hom]; congr 1

theorem vals_nonneg {s : Multiset (ℤ × ℤ)} (hs : ∀ t ∈ s, 0 < t.1 ∧ t.1 ≤ t.2) {v : ℤ} (hv : v < 0) :
    (s.bind vals).count v = 0 := by
  rw [Multiset.count_eq_zero, Multiset.mem_bind]
  rintro ⟨t, ht, h⟩
  have := hs t ht
  simp only [vals, Multiset.insert_eq_cons, Multiset.mem_cons, Multiset.mem_singleton] at h
  omega

theorem h12_dist {A B : List ℤ} (h : distL A = distL B) : ps h12 A = ps h12 B := by
  let φ : Multiset ℤ →+ ℤ[T;T⁻¹] :=
    { toFun := fun s => (s.map (h12 0)).sum, map_zero' := by simp, map_add' := by intro s t; simp }
  have key : ∀ l, ps h12 l = φ (distL l) := by
    intro l
    rw [distL, ps_hom]; congr 1; funext a b
    change _ = (({b - a} : Multiset ℤ).map (h12 0)).sum
    rw [Multiset.map_singleton, Multiset.sum_singleton]
    simp only [h12, sq, ← T_add]
    congr 1
    · congr 1; congr 1 <;> congr 1 <;> ring
    · congr 1 <;> congr 1 <;> ring
  rw [key, key, h]

theorem EF (l : List ℤ) : E (p1 l) + F (p1 l) = p1 l ^ 2 * q2 l + q1 l ^ 2 * p2 l := by
  have a1 : sub (-1) (p1 l) = q1 l := by
    simp only [p1, q1, map_list_sum, List.map_map]; congr 1; apply List.map_congr_left; intro a _
    simp [sub_T]
  have a2 : sub 2 (p1 l) = p2 l := by
    simp only [p1, p2, map_list_sum, List.map_map]; congr 1; apply List.map_congr_left; intro a _
    simp [sub_T, sq, ← T_add, two_mul]
  have a3 : sub (-2) (p1 l) = q2 l := by
    simp only [p1, q2, map_list_sum, List.map_map]; congr 1; apply List.map_congr_left; intro a _
    simp only [Function.comp, sub_T, sq, ← T_add]; congr 1; ring
  rw [E, F, a1, a2, a3]

/-- Lemme de parité, pour les ensembles de points. -/
theorem parite {A B : List ℤ} (hA : A.Pairwise (· < ·)) (hB : B.Pairwise (· < ·)) (P Q : ℤ[T;T⁻¹])
    (fA : p1 A = P * Q) (fB : p1 B = P * sub (-1) Q) (hd : distL A = distL B) (hn : A.length = B.length)
    (v : ℤ) (hv : v ≠ 0) :
    Even (((tripL A).bind vals).count v + ((tripL B).bind vals).count v) := by
  rcases lt_or_gt_of_ne hv with hv | hv
  · rw [vals_nonneg (tripL_pos hA) hv, vals_nonneg (tripL_pos hB) hv]; exact Even.zero
  · obtain ⟨e, he⟩ := quatre_div P Q
    rw [← fA, ← fB, EF, EF, cube, cube, h12_dist hd, hn] at he
    have h2 : ts vh A + ts vh A = ts vh B + ts vh B + (e + e + e + e) := by linear_combination he
    have h3 := congrArg (co v) h2
    simp only [map_add, ts_vh hv hA, ts_vh hv hB] at h3
    rw [Nat.even_iff]; omega

theorem card_cotes (s : Multiset (ℤ × ℤ)) : (s.bind cotes).card = 3 * s.card := by
  induction s using Multiset.induction with
  | empty => simp
  | cons a s ih => rw [Multiset.cons_bind, Multiset.card_add, ih, Multiset.card_cons]; simp [cotes]; ring

theorem meme_eq {a b c d : ℕ} (h1 : a ≤ b) (h2 : c ≤ d) (h : TroisTriplets.Meme a b c d) : a = c ∧ b = d := by
  rcases h with h | h <;> omega

theorem cotes_nat (a b : ℕ) : (cotes ((a : ℤ), (b : ℤ))).map Int.toNat = TroisTriplets.cotes a b := by
  have e : ((a : ℤ) + b).toNat = a + b := by omega
  simp only [cotes, TroisTriplets.cotes, Multiset.insert_eq_cons, Multiset.map_cons, Multiset.map_singleton,
    Int.toNat_natCast, e]

/-- Un ou deux triplets restants : impossible, par les côtés seuls. -/
theorem un_impossible (t s : ℤ × ℤ) (ht : 0 < t.1 ∧ t.1 ≤ t.2) (hs : 0 < s.1 ∧ s.1 ≤ s.2)
    (h : cotes t = cotes s) : t = s := by
  obtain ⟨a, b⟩ := t; obtain ⟨c, d⟩ := s
  simp only at ht hs
  lift a to ℕ using by omega
  lift b to ℕ using by omega
  lift c to ℕ using by omega
  lift d to ℕ using by omega
  have h' := congrArg (Multiset.map Int.toNat) h
  rw [cotes_nat, cotes_nat] at h'
  have := meme_eq (by omega) (by omega) (TroisTriplets.un h')
  simp [this.1, this.2]

theorem deux_impossible (t u s w : ℤ × ℤ) (ht : 0 < t.1 ∧ t.1 ≤ t.2) (hu : 0 < u.1 ∧ u.1 ≤ u.2)
    (hs : 0 < s.1 ∧ s.1 ≤ s.2) (hw : 0 < w.1 ∧ w.1 ≤ w.2)
    (h : cotes t + cotes u = cotes s + cotes w) : t = s ∨ t = w := by
  obtain ⟨a, b⟩ := t; obtain ⟨c, d⟩ := u; obtain ⟨a', b'⟩ := s; obtain ⟨c', d'⟩ := w
  simp only at ht hu hs hw
  lift a to ℕ using by omega
  lift b to ℕ using by omega
  lift c to ℕ using by omega
  lift d to ℕ using by omega
  lift a' to ℕ using by omega
  lift b' to ℕ using by omega
  lift c' to ℕ using by omega
  lift d' to ℕ using by omega
  have h' := congrArg (Multiset.map Int.toNat) h
  rw [Multiset.map_add, Multiset.map_add, cotes_nat, cotes_nat, cotes_nat, cotes_nat] at h'
  rcases TroisTriplets.deux h' with ⟨h, _⟩ | ⟨h, _⟩
  · have := meme_eq (by omega) (by omega) h; left; simp [this.1, this.2]
  · have := meme_eq (by omega) (by omega) h; right; simp [this.1, this.2]

/-- Distances d'un ensemble fini, avec multiplicité. -/
def distances (A : Finset ℤ) : Multiset ℤ := distL (A.sort (· ≤ ·))
/-- Triplets d'un ensemble fini, donnés par leurs deux écarts, le plus petit d'abord, avec multiplicité. -/
def triplets (A : Finset ℤ) : Multiset (ℤ × ℤ) := tripL (A.sort (· ≤ ·))

/-- Identité clé : modulo 4, `E p + F p` ne dépend que de `p p°`. Aucune factorisation n'est utilisée. -/
theorem EF_mod (p : ℤ[T;T⁻¹]) : ∃ e, E p + F p = sub 2 (p * sub (-1) p) + (p * sub (-1) p) ^ 2 - 4 * e := by
  obtain ⟨a, ha⟩ := frob p
  obtain ⟨b, hb⟩ := frob (sub (-1) p)
  have h2 : sub 2 (sub (-1) p) = sub (-2) p := by rw [sub_sub]; norm_num
  rw [h2] at hb
  refine ⟨a * b, ?_⟩
  rw [E, F, map_mul, h2, mul_pow, ha, hb]; ring

theorem autoc (l : List ℤ) : p1 l * q1 l = ps (fun a b => τ (b - a) + τ (-(b - a))) l + (l.length : ℤ[T;T⁻¹]) := by
  induction l with
  | nil => simp [p1, q1, ps]
  | cons x l ih =>
    have e : (l.map fun b => (τ (b - x) + τ (-(b - x)) : ℤ[T;T⁻¹])).sum = τ (-x) * p1 l + τ x * q1 l := by
      clear ih
      induction l with
      | nil => simp [p1, q1]
      | cons y l ih =>
        simp only [p1, q1, List.map_cons, List.sum_cons] at ih ⊢
        rw [ih, show y - x = -x + y by ring, show -(-x + y) = x + -y by ring, T_add, T_add]; ring
    simp only [ps, e, List.length_cons, Nat.cast_add, Nat.cast_one]
    simp only [p1, q1, List.map_cons, List.sum_cons] at ih ⊢
    linear_combination ih + TT x

theorem autoc_dist {A B : List ℤ} (h : distL A = distL B) (hn : A.length = B.length) :
    p1 A * q1 A = p1 B * q1 B := by
  let φ : Multiset ℤ →+ ℤ[T;T⁻¹] :=
    { toFun := fun s => (s.map fun d => τ d + τ (-d)).sum, map_zero' := by simp, map_add' := by intro s t; simp }
  have key : ∀ l, ps (fun a b => (τ (b - a) + τ (-(b - a)) : ℤ[T;T⁻¹])) l = φ (distL l) := by
    intro l
    rw [distL, ps_hom]; congr 1; funext a b
    change _ = (({b - a} : Multiset ℤ).map fun d => (τ d + τ (-d) : ℤ[T;T⁻¹])).sum
    rw [Multiset.map_singleton, Multiset.sum_singleton]
  rw [autoc, autoc, key, key, h, hn]

theorem sub_p1 (l : List ℤ) : sub (-1) (p1 l) = q1 l := by
  simp only [p1, q1, map_list_sum, List.map_map]; congr 1; apply List.map_congr_left; intro a _
  simp [sub_T]

/-- Lemme de parité, sans factorisation. -/
theorem parite_h {A B : List ℤ} (hA : A.Pairwise (· < ·)) (hB : B.Pairwise (· < ·))
    (hd : distL A = distL B) (hn : A.length = B.length) (v : ℤ) (hv : v ≠ 0) :
    Even (((tripL A).bind vals).count v + ((tripL B).bind vals).count v) := by
  rcases lt_or_gt_of_ne hv with hv | hv
  · rw [vals_nonneg (tripL_pos hA) hv, vals_nonneg (tripL_pos hB) hv]; exact Even.zero
  · obtain ⟨e, he⟩ := EF_mod (p1 A)
    obtain ⟨f, hf⟩ := EF_mod (p1 B)
    rw [sub_p1, autoc_dist hd hn] at he
    rw [sub_p1] at hf
    rw [EF, cube] at he hf
    rw [h12_dist hd, hn] at he
    have h2 : ts vh A + ts vh A + (e + e + e + e) = ts vh B + ts vh B + (f + f + f + f) := by
      linear_combination he - hf
    have h3 := congrArg (co v) h2
    simp only [map_add, ts_vh hv hA, ts_vh hv hB] at h3
    rw [Nat.even_iff]; omega

/-- Deux ensembles finis d'entiers de même taille et de mêmes distances ont exactement les mêmes
triplets non orientés, ou bien au moins 4 triplets de A manquent dans B. Aucune hypothèse de factorisation. -/
theorem au_moins_quatre (A B : Finset ℤ)
    (hn : A.card = B.card) (hd : distances A = distances B) :
    triplets A = triplets B ∨ 4 ≤ (triplets A - triplets B).card := by
  have sA : (A.sort (· ≤ ·)).Pairwise (· < ·) := (Finset.sortedLT_sort A).pairwise
  have sB : (B.sort (· ≤ ·)).Pairwise (· < ·) := (Finset.sortedLT_sort B).pairwise
  have hlen : (A.sort (· ≤ ·)).length = (B.sort (· ≤ ·)).length := by simpa using hn
  have par := parite_h sA sB hd hlen
  have cot : (triplets A).bind cotes = (triplets B).bind cotes := by
    have h1 := cotes_dist sA
    have h2 := cotes_dist sB
    rw [show distL _ = distL _ from hd, hlen, ← h2] at h1
    exact add_right_cancel h1
  have posA := tripL_pos sA
  have posB := tripL_pos sB
  change ∀ t ∈ triplets A, _ at posA
  change ∀ t ∈ triplets B, _ at posB
  change ∀ v, v ≠ 0 → Even (((triplets A).bind vals).count v + ((triplets B).bind vals).count v) at par
  generalize triplets A = X at *
  generalize triplets B = Y at *
  have eX : X - Y + X ∩ Y = X := Multiset.sub_add_inter X Y
  have eY : Y - X + X ∩ Y = Y := by rw [Multiset.inter_comm]; exact Multiset.sub_add_inter Y X
  have hsU : ∀ t ∈ X - Y, 0 < t.1 ∧ t.1 ≤ t.2 := fun t h => posA t (Multiset.mem_of_le (Multiset.sub_le_self X Y) h)
  have hsW : ∀ t ∈ Y - X, 0 < t.1 ∧ t.1 ≤ t.2 := fun t h => posB t (Multiset.mem_of_le (Multiset.sub_le_self Y X) h)
  have dis : ∀ t ∈ X - Y, t ∉ Y - X := by
    intro t h1 h2
    rw [← Multiset.count_pos, Multiset.count_sub] at h1 h2; omega
  have cUW : (X - Y).bind cotes = (Y - X).bind cotes := by
    have h1 := congrArg (fun s => Multiset.bind s cotes) eX
    have h2 := congrArg (fun s => Multiset.bind s cotes) eY
    simp only [Multiset.add_bind] at h1 h2
    exact add_right_cancel (h1.trans (cot.trans h2.symm))
  have pUW : ∀ v, v ≠ 0 → Even (((X - Y + (Y - X)).bind vals).count v) := by
    intro v hv
    have h := par v hv
    have h1 := congrArg (fun s => (Multiset.bind s vals).count v) eX
    have h2 := congrArg (fun s => (Multiset.bind s vals).count v) eY
    simp only [Multiset.add_bind, Multiset.count_add] at h1 h2 ⊢
    rw [Nat.even_iff] at h ⊢; omega
  have cc : (X - Y).card = (Y - X).card := by
    have := congrArg Multiset.card cUW
    rw [card_cotes, card_cotes] at this; omega
  by_contra hc
  push Not at hc
  obtain ⟨hne, hlt⟩ := hc
  generalize X - Y = U at *
  generalize Y - X = W at *
  have : U.card = 0 ∨ U.card = 1 ∨ U.card = 2 ∨ U.card = 3 := by omega
  rcases this with h | h | h | h
  · have hW : W.card = 0 := by omega
    rw [Multiset.card_eq_zero] at h hW
    subst h; subst hW
    exact hne (eX.symm.trans eY)
  · obtain ⟨t, rfl⟩ := Multiset.card_eq_one.1 h
    obtain ⟨s, rfl⟩ := Multiset.card_eq_one.1 (cc ▸ h)
    rw [Multiset.singleton_bind, Multiset.singleton_bind] at cUW
    have := un_impossible t s (hsU t (by simp)) (hsW s (by simp)) cUW
    exact dis t (by simp) (by simp [this])
  · obtain ⟨t, u, rfl⟩ := Multiset.card_eq_two.1 h
    obtain ⟨s, w, rfl⟩ := Multiset.card_eq_two.1 (cc ▸ h)
    simp only [Multiset.insert_eq_cons, Multiset.cons_bind, Multiset.singleton_bind] at cUW
    have := deux_impossible t u s w (hsU t (by simp)) (hsU u (by simp)) (hsW s (by simp)) (hsW w (by simp)) cUW
    exact dis t (by simp) (by simpa using this)
  · exact trois_impossible U W h (by omega) hsU hsW cUW pUW dis
end Trois
#print axioms Trois.au_moins_quatre
#print axioms Trois.parite_h
