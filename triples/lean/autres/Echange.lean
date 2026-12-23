/-
Un seul cliché parfait sépare les jumeaux — étape 4 (argument d'échange des racines).
Auteur principal et responsable scientifique : Olivier CEDRATI.
Co-contributeurs IA : Claude (Anthropic), ChatGPT (OpenAI).
Portée : SEULE l'étape 4 est formalisée. Les étapes 1 à 3 (racines, prolongement analytique,
monodromie) ne le sont pas ; elles servent à fournir l'hypothèse `H` ci-dessous.
-/
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Algebra.Polynomial.Monic
import Mathlib.Tactic.LinearCombination

open Polynomial Finset

namespace Echange

variable {K ι κ : Type*} [CommRing K] [IsDomain K]

/-- Polynôme unitaire dont les racines sont les `x i` (`i ∈ I`) et les `y j` (`j ∈ J`). -/
noncomputable def champ (x : ι → K) (y : κ → K) (I : Finset ι) (J : Finset κ) : K[X] :=
  (∏ i ∈ I, (X - C (x i))) * ∏ j ∈ J, (X - C (y j))

omit [IsDomain K] in
theorem champ_monic (x : ι → K) (y : κ → K) (I : Finset ι) (J : Finset κ) :
    (champ x y I J).Monic :=
  (monic_prod_of_monic _ _ fun i _ => monic_X_sub_C (x i)).mul
    (monic_prod_of_monic _ _ fun j _ => monic_X_sub_C (y j))

theorem champ_natDegree (x : ι → K) (y : κ → K) (I : Finset ι) (J : Finset κ) :
    (champ x y I J).natDegree = I.card + J.card := by
  unfold champ
  rw [Monic.natDegree_mul (monic_prod_of_monic _ _ fun i _ => monic_X_sub_C (x i))
    (monic_prod_of_monic _ _ fun j _ => monic_X_sub_C (y j)),
    natDegree_prod_of_monic _ _ fun i _ => monic_X_sub_C (x i),
    natDegree_prod_of_monic _ _ fun j _ => monic_X_sub_C (y j)]
  simp

/-- Échanger une racine `a` contre une racine `b ≠ a` sans fermer le trou `m`
    oblige le reste du produit à avoir le même trou. -/
theorem trou_du_reste {a b : K} (hab : a ≠ b) (P : K[X]) (m : ℕ)
    (ha : ((X - C a) * P).coeff m = 0) (hb : ((X - C b) * P).coeff m = 0) :
    P.coeff m = 0 := by
  have h : (a - b) * P.coeff m = 0 := by
    simp only [sub_mul, coeff_sub, coeff_C_mul] at ha hb
    linear_combination hb - ha
  exact (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr hab)

omit [IsDomain K] in
theorem champ_symm (x : ι → K) (y : κ → K) (I : Finset ι) (J : Finset κ) :
    champ x y I J = champ y x J I := mul_comm _ _

variable [Fintype ι] [Fintype κ]

omit [Fintype κ] in
/-- Le trou descend quand on retire une racine de la première famille. -/
theorem descente {x : ι → K} (hx : Function.Injective x) (y : κ → K) {i m : ℕ}
    (hi : i + 1 < Fintype.card ι) (J : Finset κ)
    (H : ∀ I : Finset ι, I.card = i + 1 → (champ x y I J).coeff m = 0)
    (I : Finset ι) (hI : I.card = i) : (champ x y I J).coeff m = 0 := by
  classical
  have hc : 1 < (Iᶜ).card := by rw [card_compl]; omega
  obtain ⟨a, ha, b, hb, hab⟩ := one_lt_card.mp hc
  have key : ∀ c ∈ Iᶜ, ((X - C (x c)) * champ x y I J).coeff m = 0 := by
    intro c hc
    have hcI : c ∉ I := mem_compl.mp hc
    have := H (insert c I) (by rw [card_insert_of_notMem hcI, hI])
    rwa [champ, prod_insert hcI, mul_assoc] at this
  exact trou_du_reste (hx.ne hab) _ m (key a ha) (key b hb)

/-- **Étape 4.** Racines deux à deux distinctes dans chaque famille, `i` racines prises dans la
    première et `j` dans la seconde, aucune des deux familles n'étant prise en entier :
    aucune place `m ≤ i + j` ne peut être un trou pour TOUS les choix. -/
theorem pas_de_trou_permanent {x : ι → K} {y : κ → K}
    (hx : Function.Injective x) (hy : Function.Injective y) (i j m : ℕ)
    (hi : i < Fintype.card ι) (hj : j < Fintype.card κ) (hm : m ≤ i + j) :
    ¬ ∀ (I : Finset ι) (J : Finset κ), I.card = i → J.card = j →
        (champ x y I J).coeff m = 0 := by
  induction i with
  | succ i ih =>
    intro H
    by_cases h : m ≤ i + j
    · exact ih (by omega) h fun I J hI hJ =>
        descente hx y hi J (fun I' hI' => H I' J hI' hJ) I hI
    · obtain ⟨I, -, hI⟩ := exists_subset_card_eq (n := i + 1) (s := (univ : Finset ι)) (by rw [card_univ]; exact hi.le)
      obtain ⟨J, -, hJ⟩ := exists_subset_card_eq (n := j) (s := (univ : Finset κ)) (by rw [card_univ]; exact hj.le)
      have h1 := (champ_monic x y I J).coeff_natDegree
      rw [champ_natDegree, hI, hJ, show i + 1 + j = m by omega, H I J hI hJ] at h1
      exact zero_ne_one h1
  | zero =>
    induction j with
    | succ j ih =>
      intro H
      by_cases h : m ≤ 0 + j
      · refine ih (by omega) h fun I J hI hJ => ?_
        rw [champ_symm]
        exact descente hy x hj I
          (fun J' hJ' => by rw [champ_symm]; exact H I J' hI hJ') J hJ
      · obtain ⟨J, -, hJ⟩ := exists_subset_card_eq (n := j + 1) (s := (univ : Finset κ)) (by rw [card_univ]; exact hj.le)
        have h1 := (champ_monic x y ∅ J).coeff_natDegree
        rw [champ_natDegree, hJ, card_empty, show 0 + (j + 1) = m by omega,
          H ∅ J card_empty hJ] at h1
        exact zero_ne_one h1
    | zero =>
      intro H
      have h1 := H ∅ ∅ card_empty card_empty
      obtain rfl : m = 0 := by omega
      simp [champ] at h1

/-- Forme utilisée dans la note : `D` racines de chaque côté, `k` prises d'un côté et `D - k` de
    l'autre, avec `0 < k < D`. Aucun trou `m ≤ D` ne survit à tous les échanges. -/
theorem etape4 {D k m : ℕ} {x y : Fin D → K}
    (hx : Function.Injective x) (hy : Function.Injective y)
    (h0 : 0 < k) (hk : k < D) (hm : m ≤ D) :
    ∃ I J : Finset (Fin D), I.card = k ∧ J.card = D - k ∧ (champ x y I J).coeff m ≠ 0 := by
  by_contra h
  push Not at h
  exact pas_de_trou_permanent hx hy k (D - k) m (by simpa using hk) (by simp; omega) (by omega) h

end Echange

#print axioms Echange.etape4
