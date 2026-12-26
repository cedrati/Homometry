import Lake
open Lake DSL

package «homometrie» where

require mathlib from git "https://github.com/leanprover-community/mathlib4" @ "b19a33db3379b26e9dd8e640ee93c4f0548fca0a"

@[default_target]
lean_lib Homometry where
  srcDir := "Lean"
