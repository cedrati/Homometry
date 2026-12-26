/- Lecture de l'arbre (trois.json) ; chaque morceau est un théorème contrôlé par le noyau (Eq.refl), sans native_decide. -/
import Homometry.AtLeastFour.Trois0
import Lean
open Lean Meta Elab Command
namespace Trois.Charge
def nat (n : Nat) : Expr := mkRawNatLit n
def int (z : Int) : Expr := match z with
  | .ofNat n => mkApp (mkConst ``Int.ofNat) (nat n)
  | .negSucc n => mkApp (mkConst ``Int.negSucc) (nat n)
def list (ty : Expr) (l : List Expr) : Expr :=
  l.foldr (fun a b => mkApp3 (mkConst ``List.cons [0]) ty a b) (mkApp (mkConst ``List.nil [0]) ty)
def tI := mkConst ``Int
def tN := mkConst ``Nat
def tF := mkApp (mkConst ``List [0]) tI
def tLF := mkApp (mkConst ``List [0]) tF
def prod (a b : Expr) := mkApp2 (mkConst ``Prod [0,0]) a b
def pair (ta tb a b : Expr) := mkApp4 (mkConst ``Prod.mk [0,0]) ta tb a b
def tIL := prod tI tF
def tPr := prod tN tIL
abbrev J := Lean.Json
def arr (j : J) : List J := match j with | .arr a => a.toList | _ => []
def gi (j : J) : Int := match j.getInt? with | .ok z => z | _ => panic! "int"
def gn (j : J) : Nat := (gi j).toNat
def form (j : J) : Expr := list tI ((arr j).map fun z => int (gi z))
def forms (j : J) : Expr := list tF ((arr j).map form)
def nats (j : J) : Expr := list tN ((arr j).map fun z => nat (gn z))
def pr (j : J) : Expr := list tPr ((arr j).map fun g => match arr g with
  | [i,k,l] => pair tN tIL (nat (gn i)) (pair tI tF (int (gi k)) (form l))
  | _ => panic! "pr")
def bool (n : Nat) : Expr := mkConst (if n == 1 then ``Bool.true else ``Bool.false)
partial def tree (j : J) : Expr :=
  let kids (k : J) := (arr k).foldr (fun a b => mkApp2 (mkConst ``T.cons) (tree a) b) (mkConst ``T.nil)
  match arr j with
  | [.str "inf", l, a, b] => mkApp3 (mkConst ``T.inf) (form l) (nats a) (nats b)
  | [.str "com", c, a, b] => match arr a, arr b with
    | [k,l], [k',l'] => mkAppN (mkConst ``T.com) #[nat (gn c), int (gi k), form l, int (gi k'), form l']
    | _, _ => panic! "com"
  | [.str "side", d, a, x, y, k] => mkAppN (mkConst ``T.side) #[bool (gn d), nat (gn a), pr x, pr y, kids k]
  | [.str "par", a, x, k] => mkApp3 (mkConst ``T.par) (nat (gn a)) (pr x) (kids k)
  | [.str "ref", n] => mkApp (mkConst ``T.ref) (nat (gn n))
  | _ => panic! "tree"
def dd (j : J) : Expr :=
  let p2 := prod tF tF
  list (prod p2 p2) ((arr j).map fun c => match (arr c).map form with
    | [a,b,c,d] => pair p2 p2 (pair tF tF a b) (pair tF tF c d)
    | _ => panic! "D")
def fld (j : J) (s : String) : J := match j.getObjVal? s with | .ok v => v | _ => panic! s
elab "charge" f:str n:num : command => liftTermElabM do
  let j ← match Json.parse (← IO.FS.readFile f.getString) with | .ok j => pure j | .error e => throwError e
  let dat := mkConst `Trois.dat
  let v := mkAppN (mkConst ``Dat.mk) #[forms (fld j "SA"), forms (fld j "SB"), forms (fld j "V"), forms (fld j "N"), forms (fld j "P"), dd (fld j "D")]
  addDecl (Declaration.defnDecl (mkDefinitionValEx `Trois.dat [] (mkConst ``Dat) v ReducibilityHints.abbrev DefinitionSafety.safe [`Trois.dat]))
  let ch := (arr (fld j "C")).toArray
  let nm (i : Nat) := Name.mkStr `Trois s!"c{i}"
  let E (i : Nat) := forms (arr ch[i]!)[0]!
  let t0 ← IO.monoMsNow
  for i in [0:min n.getNat ch.size] do
    let [_, t, l] := arr ch[i]! | throwError "morceau"
    let refs := (arr l).map gn
    let tab := list tLF (refs.map E)
    let mut ht := mkConst ``True.intro
    let mut ls : List Expr := []
    for r in refs.reverse do
      let ty := mkApp2 (mkConst ``Imp) dat (E r)
      ht := mkApp4 (mkConst ``And.intro) ty (mkApp2 (mkConst ``Tous) dat (list tLF ls)) (mkConst (nm r)) ht
      ls := E r :: ls
    let tr := tree t
    let h := mkApp2 (mkConst ``Eq.refl [1]) (mkConst ``Bool) (mkConst ``Bool.true)
    let thm : TheoremVal := {
      name := nm i
      levelParams := []
      type := mkApp2 (mkConst ``Imp) dat (E i)
      value := mkAppN (mkConst ``imp_of_chk) #[dat, tab, ht, tr, E i, h] }
    addDecl (Declaration.thmDecl thm)
    if i < 5 || i % 20 == 0 then IO.eprintln s!"{i}/{ch.size} {(← IO.monoMsNow) - t0} ms"
end Trois.Charge
