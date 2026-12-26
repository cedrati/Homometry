import Mathlib.Data.Finset.Card
import Mathlib.Data.Int.Interval
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-!
# Théorème du bloc plein

Auteur principal et responsable scientifique : Olivier CEDRATI.
Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).

`S` est un ensemble fini d'entiers de `[0, N]` contenant tout `[K, N-K]`.
Hors des bords, le nombre de triplets d'écarts `{p, q}` est déterminé par les distances.
-/

namespace BlocPlein
open Finset

/-- Nombre de paires de `S` à distance `d`. -/
def D (S : Finset ℤ) (d : ℤ) : ℕ := (S.filter (fun x => x + d ∈ S)).card
/-- Nombre de triplets `x, x+p, x+p+q` dans `S`. -/
def T (S : Finset ℤ) (p q : ℤ) : ℕ :=
  (S.filter (fun x => x + p ∈ S ∧ x + p + q ∈ S)).card

variable {S : Finset ℤ} {N K : ℤ}

/-- Deux grands écarts : le point du milieu tombe toujours dans le bloc plein. -/
theorem T_grand (h0 : ∀ x ∈ S, 0 ≤ x ∧ x ≤ N) (hK : ∀ x, K ≤ x → x ≤ N - K → x ∈ S)
    {p q : ℤ} (hp : K ≤ p) (hq : K ≤ q) : T S p q = D S (p + q) := by
  unfold T D
  congr 1
  refine filter_congr (fun x hx => ?_)
  constructor
  · rintro ⟨_, h⟩; rwa [← add_assoc]
  · intro h
    rw [← add_assoc] at h
    have h1 := h0 x hx
    have h2 := h0 _ h
    exact ⟨hK _ (by omega) (by omega), h⟩

/-- Pertes au bord gauche. -/
def a (S : Finset ℤ) (K p : ℤ) : ℕ := (S.filter (fun x => x + p ∉ S ∧ x + p < K)).card
/-- Pertes au bord droit. -/
def b (S : Finset ℤ) (N K p : ℤ) : ℕ := (S.filter (fun y => y - p ∉ S ∧ N - K < y - p)).card

lemma perte_gauche (h0 : ∀ x ∈ S, 0 ≤ x ∧ x ≤ N) (hK : ∀ x, K ≤ x → x ≤ N - K → x ∈ S)
    {p q : ℤ} (hp : 0 ≤ p) (hq : K ≤ q) (hq' : q ≤ N - 2 * K) :
    D S (p + q) = T S p q + a S K p := by
  unfold D T a
  rw [← card_union_of_disjoint]
  · congr 1
    ext x
    simp only [mem_filter, mem_union]
    constructor
    · rintro ⟨hx, h⟩
      rw [← add_assoc] at h
      by_cases h' : x + p ∈ S
      · exact Or.inl ⟨hx, h', h⟩
      · refine Or.inr ⟨hx, h', ?_⟩
        by_contra hc
        have := h0 _ h
        exact h' (hK _ (by omega) (by omega))
    · rintro (⟨hx, _, h⟩ | ⟨hx, _, h⟩)
      · exact ⟨hx, by rwa [← add_assoc]⟩
      · have := h0 x hx
        exact ⟨hx, hK _ (by omega) (by omega)⟩
  · rw [disjoint_left]
    intro x h1 h2
    simp only [mem_filter] at h1 h2
    exact h2.2.1 h1.2.1

lemma perte_droite (h0 : ∀ x ∈ S, 0 ≤ x ∧ x ≤ N) (hK : ∀ x, K ≤ x → x ≤ N - K → x ∈ S)
    {p q : ℤ} (hp : 0 ≤ p) (hq : K ≤ q) (hq' : q ≤ N - 2 * K) :
    D S (p + q) = T S q p + b S N K p := by
  have hb : b S N K p = (S.filter (fun x => x + (p + q) ∈ S ∧ x + q ∉ S)).card := by
    unfold b
    refine card_nbij' (fun y => y - (p + q)) (fun x => x + (p + q)) ?_ ?_ ?_ ?_
    · intro y hy
      simp only [coe_filter, Set.mem_ofPred_eq] at hy ⊢
      obtain ⟨hy, h1, h2⟩ := hy
      have := h0 y hy
      refine ⟨hK _ (by omega) (by omega), by simpa using hy, ?_⟩
      rwa [show y - (p + q) + q = y - p by ring]
    · intro x hx
      simp only [coe_filter, Set.mem_ofPred_eq] at hx ⊢
      obtain ⟨hx, h1, h2⟩ := hx
      have := h0 x hx
      refine ⟨h1, by rwa [show x + (p + q) - p = x + q by ring], ?_⟩
      by_contra hc
      exact h2 (hK _ (by omega) (by omega))
    · intro y _; simp
    · intro x _; simp
  rw [hb]
  unfold D T
  rw [← card_union_of_disjoint]
  · congr 1
    ext x
    simp only [mem_filter, mem_union, show x + q + p = x + (p + q) by ring]
    tauto
  · rw [disjoint_left]
    intro x h1 h2
    simp only [mem_filter] at h1 h2
    exact h2.2.2 h1.2.1

/-- Bilan des bords : `|S| = D(p) + a + b + p`. -/
lemma bilan (_h0 : ∀ x ∈ S, 0 ≤ x ∧ x ≤ N) (hK : ∀ x, K ≤ x → x ≤ N - K → x ∈ S)
    {p : ℤ} (hp : 0 ≤ p) (hpK : p ≤ K) (hN : 3 * K ≤ N) :
    (S.card : ℤ) = D S p + a S K p + b S N K p + p := by
  -- points au-delà du bloc
  let c := (S.filter (fun x => x + p ∉ S ∧ N - K < x + p)).card
  have e1 : S.card = D S p + (a S K p + c) := by
    unfold D a
    rw [← card_union_of_disjoint (s := S.filter (fun x => x + p ∉ S ∧ x + p < K))]
    · rw [← card_filter_add_card_filter_not (s := S) (fun x => x + p ∈ S)]
      congr 2
      ext x
      simp only [mem_filter, mem_union]
      constructor
      · rintro ⟨hx, h⟩
        by_cases h1 : x + p < K
        · exact Or.inl ⟨hx, h, h1⟩
        · refine Or.inr ⟨hx, h, ?_⟩
          by_contra h2
          exact h (hK _ (by omega) (by omega))
      · tauto
    · rw [disjoint_left]
      intro x h1 h2
      simp only [mem_filter] at h1 h2
      omega
  -- P : paires (x, x+p) avec x > N-K
  let P := (S.filter (fun x => x + p ∈ S ∧ N - K < x)).card
  have e2 : (S.filter (fun y => N - K + p < y)).card = b S N K p + P := by
    have hP : P = (S.filter (fun y => y - p ∈ S ∧ N - K < y - p)).card := by
      refine card_nbij' (fun x => x + p) (fun y => y - p) ?_ ?_ ?_ ?_
      · intro x hx
        simp only [coe_filter, Set.mem_ofPred_eq] at hx ⊢
        exact ⟨hx.2.1, by simpa using hx.1, by simpa using hx.2.2⟩
      · intro y hy
        simp only [coe_filter, Set.mem_ofPred_eq] at hy ⊢
        exact ⟨hy.2.1, by simpa using hy.1, hy.2.2⟩
      · intro x _; simp
      · intro x _; simp
    rw [hP]; unfold b
    rw [← card_union_of_disjoint]
    · congr 1; ext y; simp only [mem_filter, mem_union]
      constructor
      · rintro ⟨hy, h⟩
        by_cases h' : y - p ∈ S
        · exact Or.inr ⟨hy, h', by omega⟩
        · exact Or.inl ⟨hy, h', by omega⟩
      · rintro (⟨hy, _, h⟩ | ⟨hy, _, h⟩) <;> exact ⟨hy, by omega⟩
    · rw [disjoint_left]; intro x h1 h2; simp only [mem_filter] at h1 h2; exact h1.2.1 h2.2.1
  -- P' : paires (x, x+p) avec x+p > N-K
  let P' := (S.filter (fun x => x + p ∈ S ∧ N - K < x + p)).card
  have e3 : (S.filter (fun x => N - K < x + p)).card = c + P' := by
    rw [← card_union_of_disjoint]
    · congr 1; ext x; simp only [mem_filter, mem_union]; tauto
    · rw [disjoint_left]; intro x h1 h2; simp only [mem_filter] at h1 h2; exact h1.2.1 h2.2.1
  let M := (S.filter (fun y => N - K < y ∧ y ≤ N - K + p)).card
  have e4 : P' = P + M := by
    have hM : M = (S.filter (fun x => x + p ∈ S ∧ N - K - p < x ∧ x ≤ N - K)).card := by
      refine card_nbij' (fun y => y - p) (fun x => x + p) ?_ ?_ ?_ ?_
      · intro y hy
        simp only [coe_filter, Set.mem_ofPred_eq] at hy ⊢
        exact ⟨hK _ (by omega) (by omega), by simpa using hy.1, by omega, by omega⟩
      · intro x hx
        simp only [coe_filter, Set.mem_ofPred_eq] at hx ⊢
        exact ⟨hx.2.1, by omega, by omega⟩
      · intro x _; simp
      · intro x _; simp
    rw [hM, ← card_union_of_disjoint]
    · change (S.filter (fun x => x + p ∈ S ∧ N - K < x + p)).card = _
      congr 1; ext x; simp only [mem_filter, mem_union]
      constructor
      · rintro ⟨hx, h, h'⟩
        by_cases h1 : N - K < x
        · exact Or.inl ⟨hx, h, h1⟩
        · exact Or.inr ⟨hx, h, by omega, by omega⟩
      · rintro (⟨hx, h, h'⟩ | ⟨hx, h, h', _⟩) <;> exact ⟨hx, h, by omega⟩
    · rw [disjoint_left]; intro x h1 h2; simp only [mem_filter] at h1 h2; omega
  have e5 : (S.filter (fun x => N - K < x + p)).card
      = (Ioc (N - K - p) (N - K)).card + (M + (S.filter (fun y => N - K + p < y)).card) := by
    rw [← card_union_of_disjoint (s := S.filter (fun y => N - K < y ∧ y ≤ N - K + p)),
      ← card_union_of_disjoint]
    · congr 1; ext x; simp only [mem_filter, mem_union, mem_Ioc]
      constructor
      · rintro ⟨hx, h⟩
        by_cases h1 : x ≤ N - K
        · exact Or.inl ⟨by omega, h1⟩
        · by_cases h2 : x ≤ N - K + p
          · exact Or.inr (Or.inl ⟨hx, by omega, h2⟩)
          · exact Or.inr (Or.inr ⟨hx, by omega⟩)
      · rintro (⟨h, h'⟩ | ⟨hx, h, _⟩ | ⟨hx, h⟩)
        · exact ⟨hK _ (by omega) (by omega), by omega⟩
        · exact ⟨hx, by omega⟩
        · exact ⟨hx, by omega⟩
    · rw [disjoint_left]; intro x h1 h2
      simp only [mem_filter, mem_union, mem_Ioc] at h1 h2; omega
    · rw [disjoint_left]; intro x h1 h2; simp only [mem_filter] at h1 h2; omega
  have e6 : ((Ioc (N - K - p) (N - K)).card : ℤ) = p := by
    rw [Int.card_Ioc, Int.toNat_of_nonneg (by omega)]; ring
  omega

/-- **Un petit écart, un écart moyen** : le nombre de triplets `{p, q}` est donné par les
distances seules. -/
theorem T_petit (h0 : ∀ x ∈ S, 0 ≤ x ∧ x ≤ N) (hK : ∀ x, K ≤ x → x ≤ N - K → x ∈ S)
    {p q : ℤ} (hp : 0 ≤ p) (hpK : p ≤ K) (hq : K ≤ q) (hq' : q ≤ N - 2 * K) :
    (T S p q + T S q p : ℤ) = 2 * D S (p + q) + D S p - S.card + p := by
  have h1 := perte_gauche h0 hK hp hq hq'
  have h2 := perte_droite h0 hK hp hq hq'
  have h3 := bilan h0 hK hp hpK (by omega)
  omega

/-- **Théorème du bloc plein.** Deux ensembles homométriques de `[0, N]` contenant `[K, N-K]`
ont le même nombre de triplets d'écarts `{p, q}`, sauf peut-être si le plus petit écart est
`< K` et que l'autre est `< K` ou `> N - 2K`. -/
theorem bloc_plein {S S' : Finset ℤ} {N K : ℤ}
    (h0 : ∀ x ∈ S, 0 ≤ x ∧ x ≤ N) (hK : ∀ x, K ≤ x → x ≤ N - K → x ∈ S)
    (h0' : ∀ x ∈ S', 0 ≤ x ∧ x ≤ N) (hK' : ∀ x, K ≤ x → x ≤ N - K → x ∈ S')
    (hom : ∀ d, 0 ≤ d → D S d = D S' d)
    {p q : ℤ} (hp : 0 < p) (hq0 : 0 < q) (hq : K ≤ q) (h : K ≤ p ∨ q ≤ N - 2 * K) :
    T S p q + T S q p = T S' p q + T S' q p := by
  by_cases hpK : K ≤ p
  · rw [T_grand h0 hK hpK hq, T_grand h0 hK hq hpK, T_grand h0' hK' hpK hq,
      T_grand h0' hK' hq hpK]
    rw [hom _ (by omega), hom _ (by omega)]
  · have h1 := T_petit h0 hK hp.le (by omega) hq (by omega)
    have h2 := T_petit h0' hK' hp.le (by omega) hq (by omega)
    have h3 : S.card = S'.card := by simpa [D] using hom 0 le_rfl
    have h4 := hom p hp.le
    have h5 := hom (p + q) (by omega)
    omega

/-! ## Motifs à `k` points -/

/-- Nombre de copies translatées du motif `G` contenues dans `S`, comptées par `x ∈ S`. -/
def C (S G : Finset ℤ) : ℕ := (S.filter (fun x => ∀ g ∈ G, x + g ∈ S)).card

/-- **Points intérieurs libres** : ajouter au motif des points situés à distance `≥ K` de ses
deux extrémités ne change pas le nombre de copies. -/
theorem interieur_libre (h0 : ∀ x ∈ S, 0 ≤ x ∧ x ≤ N) (hK : ∀ x, K ≤ x → x ≤ N - K → x ∈ S)
    {s : ℤ} (G F : Finset ℤ) (hs : s ∈ G) (hF : ∀ f ∈ F, K ≤ f ∧ f ≤ s - K) :
    C S (G ∪ F) = C S G := by
  unfold C
  congr 1
  refine filter_congr (fun x hx => ?_)
  constructor
  · intro h g hg; exact h g (mem_union_left _ hg)
  · intro h g hg
    rcases mem_union.mp hg with hg | hg
    · exact h g hg
    · have h1 := h0 x hx
      have h2 := h0 _ (h s hs)
      have h3 := hF g hg
      exact hK _ (by omega) (by omega)

/-- Motif dont tous les points intérieurs sont loin des bouts : seule compte son étendue. -/
theorem motif_grand (h0 : ∀ x ∈ S, 0 ≤ x ∧ x ≤ N) (hK : ∀ x, K ≤ x → x ≤ N - K → x ∈ S)
    {s : ℤ} (F : Finset ℤ) (hF : ∀ f ∈ F, K ≤ f ∧ f ≤ s - K) : C S ({s} ∪ F) = D S s := by
  rw [interieur_libre h0 hK {s} F (mem_singleton_self s) hF]
  unfold C D; congr 1; exact filter_congr (fun x _ => by simp)

lemma deux_bouts (h0 : ∀ x ∈ S, 0 ≤ x ∧ x ≤ N) (hK : ∀ x, K ≤ x → x ≤ N - K → x ∈ S)
    {p p' s : ℤ} (hp : 0 ≤ p) (hpK : p ≤ K) (hp' : 0 ≤ p') (hpK' : p' ≤ K)
    (hs : 2 * K ≤ s) (hs' : s ≤ N - 2 * K) :
    (C S {p, s - p', s} : ℤ) = D S s - a S K p - b S N K p' := by
  have h1 := perte_gauche h0 hK (p := p) (q := s - p) hp (by omega) (by omega)
  have h2 := perte_droite h0 hK (p := p') (q := s - p') hp' (by omega) (by omega)
  rw [show p + (s - p) = s by ring] at h1
  rw [show p' + (s - p') = s by ring] at h2
  -- inclusion-exclusion : jamais deux pertes à la fois
  have h3 : T S p (s - p) + T S (s - p') p' = D S s + C S {p, s - p', s} := by
    have hU : D S s = ((S.filter (fun x => x + p ∈ S ∧ x + p + (s - p) ∈ S)) ∪
        (S.filter (fun x => x + (s - p') ∈ S ∧ x + (s - p') + p' ∈ S))).card := by
      unfold D; congr 1; ext x
      simp only [mem_filter, mem_union, show x + p + (s - p) = x + s by ring,
        show x + (s - p') + p' = x + s by ring]
      constructor
      · rintro ⟨hx, h⟩
        have e1 := h0 x hx
        have e2 := h0 _ h
        by_cases hc : x + p ∈ S
        · exact Or.inl ⟨hx, hc, h⟩
        · refine Or.inr ⟨hx, ?_, h⟩
          have : x + p < K := by
            by_contra h'
            exact hc (hK _ (by omega) (by omega))
          exact hK _ (by omega) (by omega)
      · tauto
    have hI : C S {p, s - p', s} = ((S.filter (fun x => x + p ∈ S ∧ x + p + (s - p) ∈ S)) ∩
        (S.filter (fun x => x + (s - p') ∈ S ∧ x + (s - p') + p' ∈ S))).card := by
      unfold C; congr 1; ext x
      simp only [mem_filter, mem_inter, mem_insert, mem_singleton, forall_eq_or_imp, forall_eq,
        show x + p + (s - p) = x + s by ring, show x + (s - p') + p' = x + s by ring]
      tauto
    rw [hU, hI, card_union_add_card_inter]; rfl
  omega

/-- **Théorème du bloc plein à `k` points.** Motif `{0, p, …, s-p', s}` dont tous les autres
points sont entre `K` et `s-K` : ses copies, additionnées à celles du motif retourné, sont
données par les distances seules. -/
theorem motif_k (h0 : ∀ x ∈ S, 0 ≤ x ∧ x ≤ N) (hK : ∀ x, K ≤ x → x ≤ N - K → x ∈ S)
    {p p' s : ℤ} (hp : 0 ≤ p) (hpK : p ≤ K) (hp' : 0 ≤ p') (hpK' : p' ≤ K)
    (hK0 : 0 ≤ K) (hs : 2 * K ≤ s) (hs' : s ≤ N - 2 * K)
    (F : Finset ℤ) (hF : ∀ f ∈ F, K ≤ f ∧ f ≤ s - K) :
    (C S ({p, s - p', s} ∪ F) + C S ({p', s - p, s} ∪ F.image (fun f => s - f)) : ℤ)
      = 2 * D S s + D S p + D S p' - 2 * S.card + p + p' := by
  rw [interieur_libre h0 hK (s := s) {p, s - p', s} F (by simp) hF,
    interieur_libre h0 hK (s := s) {p', s - p, s} (F.image (fun f => s - f)) (by simp) (by
      intro f hf
      obtain ⟨g, hg, rfl⟩ := mem_image.mp hf
      have := hF g hg
      omega),
    deux_bouts h0 hK hp hpK hp' hpK' hs hs', deux_bouts h0 hK hp' hpK' hp hpK hs hs']
  have h1 := bilan h0 hK hp hpK (by omega)
  have h2 := bilan h0 hK hp' hpK' (by omega)
  omega

end BlocPlein
#print axioms BlocPlein.T_petit
#print axioms BlocPlein.bloc_plein
#print axioms BlocPlein.interieur_libre
#print axioms BlocPlein.motif_grand
#print axioms BlocPlein.motif_k
