import problem1206.Gap
import problem1206.PrefixDensity
import Lean

-- Check the whole module tables as well, including generated and nested names.
open Lean in
run_cmd do
  let env ← getEnv
  let allowed : Array Name := #[`propext, `Classical.choice, `Quot.sound]
  for modName in #[`problem1206.PrefixDensity, `problem1206.Gap] do
    let some idx := env.getModuleIdx? modName
      | throwError "missing audit module {modName}"
    let names := env.header.moduleData[idx.toNat]!.constNames
    if names.isEmpty then throwError "empty audit module {modName}"
    for name in names do
      Elab.Command.elabCommand (← `(#print axioms $(mkCIdent name)))
      let deps ← collectAxioms name
      for dep in deps do
        unless allowed.contains dep do
          throwError "unexpected dependency {dep} in {name}"
      logInfo m!"checked {name} {deps}"
    logInfo m!"checked {names.size} declarations in {modName}"
-- End #1206 audit
