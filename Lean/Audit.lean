/- Checks every theorem of the library at once: which axioms does it use? Anything beyond the three standard ones is an error. -/
import Homometry
import Lean

open Lean Elab Command

run_cmd do
  let env ← getEnv
  let mut total := 0
  let mut lines := #[]
  for (m, data) in env.header.moduleNames.zip env.header.moduleData do
    unless m.getRoot == `Homometry do continue
    let mut k := 0
    for (n, c) in data.constNames.zip data.constants do
      unless c.isTheorem do continue
      for a in ← liftCoreM (collectAxioms n) do
        unless a == ``propext || a == ``Classical.choice || a == ``Quot.sound do throwError "{n} uses the axiom {a}"
      unless n.isInternal do k := k + 1
    total := total + k
    if k > 0 then lines := lines.push s!"{m}: {k}"
  logInfo (s!"{lines.size} files with theorems, {total} theorems (some written by Lean itself).\n" ++ "\n".intercalate lines.toList
    ++ "\nThey only use propext, Classical.choice and Quot.sound.")
