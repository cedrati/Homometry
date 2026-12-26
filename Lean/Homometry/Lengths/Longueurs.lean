/-
Jumeaux quand on ne connaît que les longueurs (note 21) : exemples vérifiés entièrement par le noyau de Lean.
Auteur principal et responsable scientifique : Olivier CEDRATI. Co-contributeur IA : Claude (Anthropic).
Aucune bibliothèque n'est nécessaire.
-/
namespace Longueurs

/-- Toutes les façons de choisir `k` éléments d'une liste, dans l'ordre. -/
def choix {α : Type} : Nat → List α → List (List α)
  | 0, _ => [[]]
  | _ + 1, [] => []
  | k + 1, a :: l => (choix k l).map (a :: ·) ++ choix (k + 1) l

def insere {α : Type} (a : α) : List α → List (List α)
  | [] => [[a]]
  | b :: l => (a :: b :: l) :: (insere a l).map (b :: ·)

/-- Tous les ordres d'une liste. -/
def ordres {α : Type} : List α → List (List α)
  | [] => [[]]
  | a :: l => (ordres l).flatMap (insere a)

/-- Les longueurs d'une liste de points, prises deux à deux, écrites en base 100. -/
def code {α : Type} (d : α → α → Nat) : List α → Nat
  | [] => 0
  | a :: l => l.foldl (fun s b => 100 * s + d a b) (code d l)

/-- La forme d'un groupe de points : le plus petit code parmi tous les ordres. -/
def forme {α : Type} (d : α → α → Nat) (l : List α) : Nat :=
  ((ordres l).map (code d)).foldl Nat.min (100 ^ 20)

def range (n : Nat) : List Nat → List Nat
  | [] => [n]
  | m :: l => if n ≤ m then n :: m :: l else m :: range n l

/-- La liste triée des formes de tous les groupes de `k` points. -/
def formes {α : Type} (d : α → α → Nat) (k : Nat) (l : List α) : List Nat :=
  ((choix k l).map (forme d)).foldr range []

/-! ### L'horloge à 18 positions -/

/-- Distance en crans sur une horloge à 18 positions. -/
def cran (a b : Nat) : Nat := Nat.min ((a + 18 - b) % 18) ((b + 18 - a) % 18)
def H₁ : List Nat := [2, 5, 7, 8, 11, 13, 14, 16, 17]
def H₂ : List Nat := [2, 5, 7, 8, 10, 11, 14, 16, 17]

/-- Mêmes distances, mêmes triangles, mais pas les mêmes groupes de 4 points. -/
theorem horloge : formes cran 2 H₁ = formes cran 2 H₂ ∧ formes cran 3 H₁ = formes cran 3 H₂ ∧
    formes cran 4 H₁ ≠ formes cran 4 H₂ := by decide +kernel

/-! ### Le cube 3 × 3 × 3 -/

def ecart (a b : Nat) : Nat := (a - b) + (b - a)
/-- Carré de la distance dans l'espace. -/
def carre (p q : Nat × Nat × Nat) : Nat :=
  ecart p.1 q.1 ^ 2 + ecart p.2.1 q.2.1 ^ 2 + ecart p.2.2 q.2.2 ^ 2
def C₁ : List (Nat × Nat × Nat) := [(0,1,1), (0,2,1), (1,0,2), (1,2,0), (2,0,1), (1,1,0)]
def C₂ : List (Nat × Nat × Nat) := [(0,1,1), (0,2,1), (1,0,2), (1,2,0), (2,0,1), (1,1,2)]

theorem cube : formes carre 2 C₁ = formes carre 2 C₂ ∧ formes carre 3 C₁ = formes carre 3 C₂ ∧
    formes carre 4 C₁ ≠ formes carre 4 C₂ := by decide +kernel

/-! ### Deux réseaux de 8 villes -/

/-- Réseau A : une chaîne de 8 villes. Réseau B : une boucle de 5 villes et une chaîne de 3. -/
def routeA : List (Nat × Nat) := [(0,1), (1,2), (2,3), (3,4), (4,5), (5,6), (6,7)]
def routeB : List (Nat × Nat) := [(0,1), (1,2), (2,3), (3,4), (4,0), (5,6), (6,7)]
/-- Coût 1 s'il y a une route directe, 2 sinon. -/
def cout (r : List (Nat × Nat)) (a b : Nat) : Nat := if r.contains (a, b) || r.contains (b, a) then 1 else 2
def villes : List Nat := [0, 1, 2, 3, 4, 5, 6, 7]

theorem reseaux : ∀ k ∈ [2, 3, 4], formes (cout routeA) k villes = formes (cout routeB) k villes := by
  decide +kernel

/-- Coût d'un trajet qui suit la liste. -/
def trajet (d : Nat → Nat → Nat) : List Nat → Nat
  | a :: b :: l => d a b + trajet d (b :: l)
  | _ => 0

/-- Visiter toutes les villes coûte 7 dans le réseau A, et au moins 8 dans le réseau B (8 est atteint).
Un trajet est donné par sa première ville `a`, la deuxième `b`, puis un ordre `l` des six autres. -/
theorem visite : trajet (cout routeA) villes = 7 ∧ trajet (cout routeB) villes = 8 ∧
    ∀ a ∈ villes, ∀ b ∈ villes.erase a, ∀ l ∈ ordres ((villes.erase a).erase b),
      8 ≤ trajet (cout routeB) (a :: b :: l) := by decide +kernel

end Longueurs
#print axioms Longueurs.horloge
#print axioms Longueurs.cube
#print axioms Longueurs.reseaux
#print axioms Longueurs.visite
