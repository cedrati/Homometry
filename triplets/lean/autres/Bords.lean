import Mathlib.Algebra.Polynomial.Laurent
import Mathlib.Data.Int.Interval
import Mathlib.Tactic.LinearCombination
import Mathlib.Algebra.Group.UniqueProds.Basic

/-!
# Classification des paires homométriques à bloc plein

Auteur principal et responsable scientifique : Olivier CEDRATI.
Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).
-/

namespace Bords
set_option linter.deprecated false
open LaurentPolynomial Finset

local notation "L" => LaurentPolynomial ℤ

/-- Polynôme de Laurent à exposants dans `[i, j]`. -/
noncomputable def In (i j : ℤ) : Submodule ℤ L := Submodule.span ℤ ((fun n : ℤ => (T n : L)) '' Set.Icc i j)

lemma T_mem {i j n : ℤ} (h : i ≤ n) (h' : n ≤ j) : (T n : L) ∈ In i j :=
  Submodule.subset_span ⟨n, ⟨h, h'⟩, rfl⟩

lemma In_mul {i j k l : ℤ} {f g : L} (hf : f ∈ In i j) (hg : g ∈ In k l) :
    f * g ∈ In (i + k) (j + l) := by
  unfold In at hf hg
  induction hf using Submodule.span_induction with
  | zero => simp
  | add x y _ _ hx hy => rw [add_mul]; exact Submodule.add_mem _ hx hy
  | smul r x _ hx => rw [smul_mul_assoc]; exact Submodule.smul_mem _ r hx
  | mem x hx =>
    obtain ⟨n, hn, rfl⟩ := hx
    induction hg using Submodule.span_induction with
    | zero => simp
    | add x y _ _ hx hy => rw [mul_add]; exact Submodule.add_mem _ hx hy
    | smul r x _ hx => rw [mul_smul_comm]; exact Submodule.smul_mem _ r hx
    | mem y hy =>
      obtain ⟨m, hm, rfl⟩ := hy
      simp only [← T_add]
      exact T_mem (add_le_add hn.1 hm.1) (add_le_add hn.2 hm.2)

lemma In_invert {i j : ℤ} {f : L} (hf : f ∈ In i j) : invert f ∈ In (-j) (-i) := by
  unfold In at hf
  induction hf using Submodule.span_induction with
  | zero => simp
  | add x y _ _ hx hy => rw [map_add]; exact Submodule.add_mem _ hx hy
  | smul r x _ hx => rw [map_smul]; exact Submodule.smul_mem _ r hx
  | mem x hx =>
    obtain ⟨n, hn, rfl⟩ := hx
    simp only [invert_T]
    exact T_mem (neg_le_neg hn.2) (neg_le_neg hn.1)

lemma coeff_In {i j : ℤ} {f : L} (hf : f ∈ In i j) {n : ℤ} (hn : n < i ∨ j < n) :
    f.coeff n = 0 := by
  unfold In at hf
  induction hf using Submodule.span_induction with
  | zero => simp
  | add x y _ _ hx hy => simp [hx, hy]
  | smul r x _ hx => rw [AddMonoidAlgebra.coeff_smul, Finsupp.smul_apply, hx, smul_zero]
  | mem x hx =>
    obtain ⟨m, hm, rfl⟩ := hx
    have h1 := hm.1
    have h2 := hm.2
    have : m ≠ n := by omega
    change (Finsupp.single m (1 : ℤ)) n = 0
    rw [Finsupp.single_apply, if_neg (Ne.symm this)]

/-- Trois supports séparés : une relation `x = y + z` force `x = y = z = 0`. -/
lemma separation {x y z : L} {i1 j1 i2 j2 i3 j3 : ℤ} (hx : x ∈ In i1 j1) (hy : y ∈ In i2 j2)
    (hz : z ∈ In i3 j3) (h12 : j1 < i2) (h31 : j3 < i1) (h32 : j3 < i2) (h : x = y + z) :
    x = 0 ∧ y = 0 ∧ z = 0 := by
  have hc : ∀ n, x.coeff n = y.coeff n + z.coeff n := fun n => by rw [h]; simp
  have hx0 : x = 0 := by
    ext n
    by_cases h1 : n < i1 ∨ j1 < n
    · simpa using coeff_In hx h1
    · push Not at h1
      rw [hc, coeff_In hy (by omega), coeff_In hz (by omega)]; simp
  have hy0 : y = 0 := by
    ext n
    by_cases h1 : n < i2 ∨ j2 < n
    · simpa using coeff_In hy h1
    · push Not at h1
      have := hc n
      rw [hx0, coeff_In hz (by omega)] at this
      simpa using this.symm
  refine ⟨hx0, hy0, ?_⟩
  rw [hx0, hy0, zero_add] at h
  exact h.symm

/-- Même somme et même produit dans un anneau intègre : mêmes éléments. -/
lemma somme_produit {R : Type*} [CommRing R] [IsDomain R] {x y x' y' : R}
    (hs : x + y = x' + y') (hp : x * y = x' * y') : (x = x' ∧ y = y') ∨ (x = y' ∧ y = x') := by
  have : (x - x') * (x - y') = 0 := by linear_combination x * hs - hp
  rcases mul_eq_zero.mp this with h | h
  · have hx := sub_eq_zero.mp h
    exact Or.inl ⟨hx, by rw [hx] at hs; exact add_left_cancel hs⟩
  · have hx := sub_eq_zero.mp h
    refine Or.inr ⟨hx, ?_⟩
    rw [hx, add_comm x' y'] at hs; exact add_left_cancel hs

/-- `a - T^M b*` : l'ensemble multiplié par `1 - T`, écrit avec ses deux bords. -/
noncomputable def F (M : ℤ) (a b : L) : L := a - T M * invert b

lemma F_norme (M : ℤ) (a b : L) : F M a b * invert (F M a b)
    = (a * invert a + b * invert b) - T M * invert (a * b) - T (-M) * (a * b) := by
  have h : (T M : L) * T (-M) = 1 := by rw [← T_add]; simp
  have hi : invert (invert b) = b := involutive_invert b
  simp only [F, map_sub, map_mul, invert_T, hi]
  linear_combination (invert b * b) * h

/-- **Classification des bords.** -/
theorem classification {K M : ℤ} (hK : 0 ≤ K) (hM : 3 * K < M) {a b a' b' : L}
    (ha : a ∈ In 0 K) (hb : b ∈ In 0 K) (ha' : a' ∈ In 0 K) (hb' : b' ∈ In 0 K)
    (h : F M a b * invert (F M a b) = F M a' b' * invert (F M a' b')) :
    a * b = a' * b' ∧
      ((a * invert a = a' * invert a' ∧ b * invert b = b' * invert b') ∨
       (a * invert a = b' * invert b' ∧ b * invert b = a' * invert a')) := by
  rw [F_norme, F_norme] at h
  have hn : ∀ {f : L}, f ∈ In 0 K → f * invert f ∈ In (-K) K := fun hf => by
    simpa using In_mul hf (In_invert hf)
  have hp : a * b - a' * b' ∈ In 0 (2 * K) := by
    have := Submodule.sub_mem _ (In_mul ha hb) (In_mul ha' hb')
    simpa [two_mul] using this
  have hx : (a * invert a + b * invert b) - (a' * invert a' + b' * invert b') ∈ In (-K) K :=
    Submodule.sub_mem _ (Submodule.add_mem _ (hn ha) (hn hb))
      (Submodule.add_mem _ (hn ha') (hn hb'))
  have hy : T M * invert (a * b - a' * b') ∈ In (M - 2 * K) M := by
    have := In_mul (T_mem (le_refl M) (le_refl M)) (In_invert hp)
    simpa [sub_eq_add_neg] using this
  have hz : T (-M) * (a * b - a' * b') ∈ In (-M) (-M + 2 * K) := by
    have := In_mul (T_mem (le_refl (-M)) (le_refl (-M))) hp
    simpa using this
  obtain ⟨h1, -, h3⟩ := separation hx hy hz (by omega) (by omega) (by omega) (by
    rw [map_sub]; linear_combination h)
  have hab : a * b = a' * b' := by
    have : (T M : L) * (T (-M) * (a * b - a' * b')) = 0 := by rw [h3, mul_zero]
    rw [← mul_assoc, ← T_add] at this
    simpa [sub_eq_zero] using this
  refine ⟨hab, somme_produit (sub_eq_zero.mp h1) ?_⟩
  have := congrArg (fun x => x * invert x) hab
  simp only [map_mul] at this
  linear_combination this

/-- **Réciproque et stabilité** : ces conditions donnent l'homométrie pour toute longueur. -/
theorem stabilite {a b a' b' : L} (hab : a * b = a' * b')
    (h : a * invert a + b * invert b = a' * invert a' + b' * invert b') (M : ℤ) :
    F M a b * invert (F M a b) = F M a' b' * invert (F M a' b') := by
  rw [F_norme, F_norme, h, hab]

/-! ## Retour aux ensembles -/

/-- Série génératrice d'un ensemble fini. -/
noncomputable def gen (S : Finset ℤ) : L := ∑ x ∈ S, T x

/-- Multiensemble de toutes les différences ordonnées. -/
def diffs (S : Finset ℤ) : Multiset ℤ := (S ×ˢ S).val.map (fun x => x.1 - x.2)

lemma coeff_sum_T {ι : Type*} (s : Finset ι) (f : ι → ℤ) (n : ℤ) :
    (∑ i ∈ s, (T (f i) : L)).coeff n = ((s.val.map f).count n : ℤ) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [sum_insert ha, AddMonoidAlgebra.coeff_add, Finsupp.add_apply, ih, insert_val_of_notMem ha,
      Multiset.map_cons, Multiset.count_cons]
    have : (T (f a) : L).coeff n = if n = f a then 1 else 0 := by
      change (Finsupp.single (f a) (1 : ℤ)) n = _
      rw [Finsupp.single_apply]
    rw [this]; push_cast; ring

lemma gen_norme (S : Finset ℤ) : gen S * invert (gen S) = ∑ x ∈ S ×ˢ S, T (x.1 - x.2) := by
  unfold gen
  rw [map_sum, sum_mul_sum, ← sum_product']
  exact sum_congr rfl (fun x _ => by rw [invert_T, ← T_add, sub_eq_add_neg])

/-- L'homométrie est l'égalité `S S* = S' S'*`. -/
lemma homometrie_iff (S S' : Finset ℤ) :
    diffs S = diffs S' ↔ gen S * invert (gen S) = gen S' * invert (gen S') := by
  rw [gen_norme, gen_norme]
  constructor
  · intro h
    ext n
    rw [coeff_sum_T, coeff_sum_T]
    exact_mod_cast congrArg (Multiset.count n) h
  · intro h
    ext n
    have := congrArg (fun f : L => f.coeff n) h
    simp only [coeff_sum_T] at this
    exact_mod_cast this

lemma gen_inj {S S' : Finset ℤ} (h : gen S = gen S') : S = S' := by
  have : S.val = S'.val := by
    ext n
    have h1 := coeff_sum_T S (fun x => x) n
    have h2 := coeff_sum_T S' (fun x => x) n
    rw [Multiset.map_id'] at h1 h2
    have h3 : (gen S).coeff n = (gen S').coeff n := by rw [h]
    have h4 : ((S.val.count n : ℕ) : ℤ) = S'.val.count n := h1.symm.trans (h3.trans h2)
    exact_mod_cast h4
  exact Finset.val_injective this

/-- Ensemble retourné dans `[0, N]`. -/
def ref (N : ℤ) (S : Finset ℤ) : Finset ℤ := S.image (fun x => N - x)

/-- Polynôme du bord gauche. -/
noncomputable def bord (K : ℤ) (S : Finset ℤ) : L :=
  (1 - T 1) * (∑ x ∈ S.filter (· < K), T x) + T K

/-- Hypothèse du bloc plein. -/
structure Plein (N K : ℤ) (S : Finset ℤ) : Prop where
  borne : ∀ x ∈ S, 0 ≤ x ∧ x ≤ N
  bloc : ∀ x, K ≤ x → x ≤ N - K → x ∈ S

lemma Plein.ref {N K : ℤ} {S : Finset ℤ} (h : Plein N K S) : Plein N K (ref N S) := by
  constructor
  · intro x hx
    obtain ⟨y, hy, rfl⟩ := mem_image.mp hx
    have := h.borne y hy; omega
  · intro x h1 h2
    exact mem_image.mpr ⟨N - x, h.bloc _ (by omega) (by omega), by ring⟩

lemma telescope (K : ℤ) (n : ℕ) :
    (1 - T 1 : L) * ∑ x ∈ Icc K (K + n - 1), T x = T K - T (K + n) := by
  induction n with
  | zero => rw [Icc_eq_empty (by push_cast; omega)]; simp
  | succ n ih =>
    have : Icc K (K + (n + 1 : ℕ) - 1) = insert (K + n : ℤ) (Icc K (K + n - 1)) := by
      ext x; simp only [mem_insert, mem_Icc]; push_cast; omega
    rw [this, sum_insert (by simp), mul_add, ih]
    have e : (T (K + (n + 1 : ℕ)) : L) = T 1 * T (K + n) := by
      rw [← T_add]; congr 1; push_cast; ring
    rw [e]; ring

/-- **Le bloc disparaît** : `(1 - T) S = a - T^{N+1} b*`. -/
theorem bloc_efface {N K : ℤ} {S : Finset ℤ} (h : Plein N K S) (hN : 2 * K ≤ N) :
    (1 - T 1) * gen S = F (N + 1) (bord K S) (bord K (ref N S)) := by
  have hS : gen S = (∑ x ∈ S.filter (· < K), T x) + ((∑ x ∈ Icc K (N - K), T x)
      + ∑ x ∈ S.filter (fun x => N - K < x), T x) := by
    unfold gen
    rw [← sum_union, ← sum_union]
    · refine sum_congr ?_ (fun _ _ => rfl)
      ext x
      simp only [mem_union, mem_filter, mem_Icc]
      constructor
      · intro hx
        by_cases h1 : x < K
        · exact Or.inl ⟨hx, h1⟩
        · by_cases h2 : N - K < x
          · exact Or.inr (Or.inr ⟨hx, h2⟩)
          · exact Or.inr (Or.inl ⟨by omega, by omega⟩)
      · rintro (⟨hx, _⟩ | ⟨h1, h2⟩ | ⟨hx, _⟩)
        · exact hx
        · exact h.bloc x h1 h2
        · exact hx
    · rw [disjoint_left]; intro x h1 h2
      simp only [mem_union, mem_filter, mem_Icc] at h1 h2; omega
    · rw [disjoint_left]; intro x h1 h2
      simp only [mem_filter, mem_Icc] at h1 h2; omega
  have hR : (T N : L) * invert (∑ x ∈ (ref N S).filter (· < K), T x)
      = ∑ x ∈ S.filter (fun x => N - K < x), T x := by
    rw [map_sum, mul_sum]
    refine sum_nbij' (fun x => N - x) (fun x => N - x) ?_ ?_ ?_ ?_ ?_
    · intro x hx
      simp only [ref, mem_filter, mem_image] at hx ⊢
      obtain ⟨⟨y, hy, rfl⟩, h1⟩ := hx
      exact ⟨by simpa using hy, by omega⟩
    · intro x hx
      simp only [ref, mem_filter, mem_image] at hx ⊢
      exact ⟨⟨x, hx.1, rfl⟩, by omega⟩
    · intro x _; simp
    · intro x _; simp
    · intro x _; rw [invert_T, ← T_add, sub_eq_add_neg]
  have ht := telescope K (N - 2 * K + 1).toNat
  rw [Int.toNat_of_nonneg (by omega)] at ht
  rw [show K + (N - 2 * K + 1) - 1 = N - K by ring,
    show K + (N - 2 * K + 1) = N + 1 + -K by ring] at ht
  have h1 : (T (N + 1) : L) = T 1 * T N := by rw [← T_add, add_comm]
  have h2 : (T (N + 1) : L) * T (-1) = T N := by rw [← T_add]; congr 1; ring
  have h3 : (T (N + 1 + -K) : L) = T (N + 1) * T (-K) := T_add _ _
  rw [hS]
  simp only [F, bord, map_add, map_mul, map_sub, map_one, invert_T]
  rw [← hR, mul_add, mul_add, ht, h3]
  linear_combination -(invert (∑ x ∈ (ref N S).filter (· < K), (T x : L))) * h2
    + (invert (∑ x ∈ (ref N S).filter (· < K), (T x : L))) * h1

lemma bord_mem {N K : ℤ} (hK : 0 ≤ K) {S : Finset ℤ} (h : ∀ x ∈ S, 0 ≤ x ∧ x ≤ N) :
    bord K S ∈ In 0 K := by
  unfold bord
  rw [sub_mul, one_mul, mul_sum]
  refine Submodule.add_mem _ (Submodule.sub_mem _ ?_ ?_) (T_mem hK le_rfl)
  · refine Submodule.sum_mem _ (fun x hx => ?_)
    rw [mem_filter] at hx
    exact T_mem (h x hx.1).1 (by omega)
  · refine Submodule.sum_mem _ (fun x hx => ?_)
    rw [mem_filter] at hx
    rw [← T_add]
    have := h x hx.1
    exact T_mem (by omega) (by omega)

lemma un_moins_T_ne : (1 - T 1 : L) ≠ 0 := by
  intro h
  have := congrArg (fun f : L => f.coeff 0) h
  rw [← T_zero] at this
  simp only [AddMonoidAlgebra.coeff_sub, Finsupp.sub_apply] at this
  have h0 : (T 0 : L).coeff 0 = 1 := by
    change (Finsupp.single (0:ℤ) (1 : ℤ)) 0 = 1; simp
  have h1 : (T 1 : L).coeff 0 = 0 := by
    change (Finsupp.single (1:ℤ) (1 : ℤ)) 0 = 0; simp
  rw [h0, h1] at this
  simp at this

/-- Homométrie de deux ensembles à bloc plein, lue sur les bords. -/
lemma homometrie_bords {N K : ℤ} {S S' : Finset ℤ} (h : Plein N K S) (h' : Plein N K S')
    (hN : 2 * K ≤ N) : diffs S = diffs S' ↔
      F (N + 1) (bord K S) (bord K (ref N S)) * invert (F (N + 1) (bord K S) (bord K (ref N S)))
      = F (N + 1) (bord K S') (bord K (ref N S'))
        * invert (F (N + 1) (bord K S') (bord K (ref N S'))) := by
  rw [homometrie_iff, ← bloc_efface h hN, ← bloc_efface h' hN]
  have hu : (1 - T 1 : L) * invert (1 - T 1 : L) ≠ 0 :=
    mul_ne_zero un_moins_T_ne (by
      rw [Ne, map_eq_zero_iff _ (invert (R := ℤ)).injective]; exact un_moins_T_ne)
  constructor
  · intro e
    rw [map_mul, map_mul]
    linear_combination ((1 - T 1 : L) * invert (1 - T 1 : L)) * e
  · intro e
    rw [map_mul, map_mul] at e
    refine mul_left_cancel₀ hu ?_
    linear_combination e

/-- **Théorème de classification, version ensembles.** -/
theorem classification_ensembles {N K : ℤ} {S S' : Finset ℤ} (hK : 0 ≤ K) (hN : 3 * K ≤ N)
    (h : Plein N K S) (h' : Plein N K S') :
    diffs S = diffs S' ↔
      bord K S * bord K (ref N S) = bord K S' * bord K (ref N S') ∧
      ((bord K S * invert (bord K S) = bord K S' * invert (bord K S') ∧
        bord K (ref N S) * invert (bord K (ref N S))
          = bord K (ref N S') * invert (bord K (ref N S'))) ∨
       (bord K S * invert (bord K S) = bord K (ref N S') * invert (bord K (ref N S')) ∧
        bord K (ref N S) * invert (bord K (ref N S)) = bord K S' * invert (bord K S'))) := by
  rw [homometrie_bords h h' (by omega)]
  constructor
  · intro e
    exact classification hK (by omega) (bord_mem hK h.borne) (bord_mem hK h.ref.borne)
      (bord_mem hK h'.borne) (bord_mem hK h'.ref.borne) e
  · rintro ⟨hab, ⟨h1, h2⟩ | ⟨h1, h2⟩⟩
    · exact stabilite hab (by rw [h1, h2]) _
    · exact stabilite hab (by rw [h1, h2, add_comm]) _

/-! ## Un bord propre suffit -/

lemma coeff_zero_mul_invert (f g : L) :
    (f * invert g).coeff 0 = ∑ n ∈ f.coeff.support, f.coeff n * g.coeff n := by
  have key : ∀ f : L, (f * invert g).coeff 0 = f.coeff.sum (fun n r => r * g.coeff n) := by
    intro f
    induction f using LaurentPolynomial.induction_on' with
    | add p q hp hq =>
      rw [add_mul, AddMonoidAlgebra.coeff_add, Finsupp.add_apply, hp, hq,
        AddMonoidAlgebra.coeff_add, Finsupp.sum_add_index' (by simp) (by intros; ring)]
    | C_mul_T n a =>
      rw [← single_eq_C_mul_T, AddMonoidAlgebra.coeff_single_mul_apply]
      rw [invert_apply]
      change _ = (Finsupp.single n a).sum _
      rw [Finsupp.sum_single_index (by simp)]
      congr 2; ring
  exact key f

/-- Un élément de norme `1` et de terme constant `1` vaut `1`. -/
lemma eq_one_of_norme {f : L} (h : f * invert f = 1) (h0 : f.coeff 0 = 1) : f = 1 := by
  have h1 := coeff_zero_mul_invert f f
  rw [h] at h1
  have h2 : (1 : L).coeff 0 = 1 := by
    rw [← T_zero]; change (Finsupp.single (0:ℤ) (1 : ℤ)) 0 = 1; simp
  rw [h2] at h1
  have hm : (0:ℤ) ∈ f.coeff.support := by rw [Finsupp.mem_support_iff, h0]; exact one_ne_zero
  rw [← add_sum_erase _ _ hm, h0] at h1
  have h3 : ∑ n ∈ f.coeff.support.erase 0, f.coeff n * f.coeff n = 0 := by linarith
  have h4 := (sum_eq_zero_iff_of_nonneg (fun n _ => mul_self_nonneg (f.coeff n))).mp h3
  ext n
  rw [← T_zero]
  change _ = (Finsupp.single (0:ℤ) (1 : ℤ)) n
  rw [Finsupp.single_apply]
  by_cases hn : n = 0
  · subst hn; simp [h0]
  · rw [if_neg (by first | exact hn | exact Ne.symm hn)]
    by_contra hc
    exact hc (mul_self_eq_zero.mp (h4 n (mem_erase.mpr ⟨hn, Finsupp.mem_support_iff.mpr hc⟩)))

/-- Bord sans défaut : polynôme `1`. -/
lemma bord_plein {N K : ℤ} (hK : 0 ≤ K) {S : Finset ℤ} (h : ∀ x ∈ S, 0 ≤ x ∧ x ≤ N)
    (hp : ∀ x, 0 ≤ x → x < K → x ∈ S) : bord K S = 1 := by
  have e : S.filter (· < K) = Icc 0 (0 + (K.toNat : ℤ) - 1) := by
    rw [Int.toNat_of_nonneg hK]
    ext x; simp only [mem_filter, mem_Icc]
    constructor
    · rintro ⟨hx, h1⟩; have := h x hx; omega
    · rintro ⟨h1, h2⟩; exact ⟨hp x h1 (by omega), by omega⟩
  unfold bord
  rw [e, telescope, Int.toNat_of_nonneg hK]; simp

/-- Si `0 ∈ S`, le polynôme du bord a pour terme constant `1`. -/
lemma bord_zero {N K : ℤ} (hK : 0 < K) {S : Finset ℤ} (h : ∀ x ∈ S, 0 ≤ x ∧ x ≤ N)
    (h0 : 0 ∈ S) : (bord K S).coeff 0 = 1 := by
  have h1 : (T 1 * ∑ x ∈ S.filter (· < K), (T x : L)) ∈ In 1 K := by
    rw [mul_sum]
    refine Submodule.sum_mem _ (fun x hx => ?_)
    rw [mem_filter] at hx
    have := h x hx.1
    rw [← T_add]; exact T_mem (by omega) (by omega)
  have h2 : (∑ x ∈ S.filter (· < K), (T x : L)).coeff 0 = 1 := by
    have := coeff_sum_T (S.filter (· < K)) (fun x => x) 0
    rw [Multiset.map_id'] at this
    rw [this, Multiset.count_eq_one_of_mem (S.filter (· < K)).nodup
      (mem_filter.mpr ⟨h0, hK⟩)]; rfl
  have h3 : (T K : L).coeff 0 = 0 := coeff_In (T_mem le_rfl le_rfl) (Or.inl hK)
  unfold bord
  rw [sub_mul, one_mul, AddMonoidAlgebra.coeff_add, Finsupp.add_apply,
    AddMonoidAlgebra.coeff_sub, Finsupp.sub_apply, h2, h3, coeff_In h1 (Or.inl one_pos)]
  ring

/-- Un ensemble à bloc plein est déterminé par ses deux bords. -/
lemma eq_of_bords {N K : ℤ} {S S' : Finset ℤ} (h : Plein N K S) (h' : Plein N K S')
    (hN : 2 * K ≤ N) (h1 : bord K S = bord K S') (h2 : bord K (ref N S) = bord K (ref N S')) :
    S = S' := by
  apply gen_inj
  refine mul_left_cancel₀ un_moins_T_ne ?_
  rw [bloc_efface h hN, bloc_efface h' hN, h1, h2]

lemma ref_ref (N : ℤ) (S : Finset ℤ) : ref N (ref N S) = S := by
  unfold ref; rw [image_image]; simp [Function.comp_def]

/-- **Un bord propre suffit.** Si `S` n'a aucun trou dans son bord gauche, tout ensemble à bloc
plein ayant les mêmes distances est `S` ou son miroir. -/
theorem bord_propre {N K : ℤ} {S S' : Finset ℤ} (hK : 0 < K) (hN : 3 * K ≤ N)
    (h : Plein N K S) (h' : Plein N K S') (hp : ∀ x, 0 ≤ x → x < K → x ∈ S) (hNS : N ∈ S)
    (hd : diffs S = diffs S') : S' = S ∨ S' = ref N S := by
  -- `S'` contient 0 et N
  have hdN : N ∈ diffs S' := by
    rw [← hd]
    exact Multiset.mem_map.mpr ⟨(N, 0), by
      rw [mem_val, mem_product]; exact ⟨hNS, hp 0 le_rfl hK⟩, by simp⟩
  obtain ⟨⟨x, y⟩, hxy, he⟩ := Multiset.mem_map.mp hdN
  rw [mem_val, mem_product] at hxy
  have bx := h'.borne x hxy.1
  have by' := h'.borne y hxy.2
  simp only at he
  have h0S : (0:ℤ) ∈ S' := by have : y = 0 := by omega
                              rw [← this]; exact hxy.2
  have hNS' : N ∈ S' := by have : x = N := by omega
                           rw [← this]; exact hxy.1
  have h0R : (0:ℤ) ∈ ref N S' := mem_image.mpr ⟨N, hNS', by ring⟩
  have ha : bord K S = 1 := bord_plein hK.le h.borne hp
  obtain ⟨hab, hc⟩ := (classification_ensembles hK.le hN h h').mp hd
  rw [ha, one_mul] at hab
  rw [ha, map_one, mul_one] at hc
  rcases hc with ⟨h1, -⟩ | ⟨h1, -⟩
  · have e := eq_one_of_norme h1.symm (bord_zero hK h'.borne h0S)
    rw [e, one_mul] at hab
    exact Or.inl (eq_of_bords h' h (by omega) (by rw [e, ha]) hab.symm)
  · have e := eq_one_of_norme h1.symm (bord_zero hK h'.ref.borne h0R)
    rw [e, mul_one] at hab
    refine Or.inr (eq_of_bords h' h.ref (by omega) hab.symm ?_)
    rw [ref_ref, e, ha]

end Bords
#print axioms Bords.classification
#print axioms Bords.stabilite
#print axioms Bords.bloc_efface
#print axioms Bords.classification_ensembles
#print axioms Bords.bord_propre
