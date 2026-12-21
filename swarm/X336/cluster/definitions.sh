#!/usr/bin/env bash
# Compare the elaborated project definitions without running the large reduction.
set -euo pipefail
export SW_MEM_GB=4 LEAN_NUM_THREADS=1 LC_ALL=C
base=258c29327aab11d1539d7085d245d966472bcb54
out=lean-pressure/scratch
mkdir -p "$out"
cat > "$out/X336defs.inc" <<'LEAN'
open Lean

-- The old source is loaded as a scratch module. Strip the module-specific
-- macro scopes on bound variable names only. Keep the constants and indices.
private def cleanBinders : Expr → Expr
  | .app f x => .app (cleanBinders f) (cleanBinders x)
  | .lam n t b i => .lam n.eraseMacroScopes (cleanBinders t) (cleanBinders b) i
  | .forallE n t b i => .forallE n.eraseMacroScopes (cleanBinders t) (cleanBinders b) i
  | .letE n t v b d => .letE n.eraseMacroScopes (cleanBinders t) (cleanBinders v) (cleanBinders b) d
  | .mdata m e => .mdata m (cleanBinders e)
  | .proj n i e => .proj n i (cleanBinders e)
  | e => e

private def dumpExpr (e : Expr) := (reprStr (cleanBinders e)).replace "\n" " "

run_cmd do
  let env ← getEnv
  let mut seen : NameSet := {}
  let mut queue := [`QS.ClockQuadraticExample.check]
  for _ in [:5000] do
    let name :: tail := queue | break
    queue := tail
    if seen.contains name then continue
    seen := seen.insert name
    let some info := env.find? name | throwError "absent {name}"
    if let some val := info.value? then
      IO.println s!"RED {name} {dumpExpr info.type} {dumpExpr val}"
      for dep in val.getUsedConstants do
        if `QS |>.isPrefixOf dep then queue := dep :: queue
    else
      IO.println s!"OTHER {name} {dumpExpr info.type}"
  unless queue.isEmpty do throwError "too many constants"
LEAN
{
    echo module
    echo 'public import QS.Data.ClockQuadraticExample'
    echo 'import Lean'
    git show "$base:lean-pressure/QS/Proofs/QuarticRigidityChart.lean" | tail -n +2
    git show "$base:lean-pressure/QS/Lib/ClockQuadraticExample.lean" | tail -n +5
    cat "$out/X336defs.inc"
} > "$out/X336prior.lean"
{
    echo module
    echo 'public import QS.Lib.ClockQuadraticExample'
    echo 'import Lean'
    cat "$out/X336defs.inc"
} > "$out/X336now.lean"
for tag in prior now; do
    f=X336$tag
    swarm/sw lean-pressure X336 lake lean "scratch/$f.lean" > "$out/$f.log" ||
        { tail -30 "$out/$f.log" | cut -c1-160; exit 1; }
    grep -E '^(RED|OTHER) ' "$out/$f.log" | sort > "$out/$f.txt"
    grep -q '^RED QS.ClockQuadraticExample.check ' "$out/$f.txt"
    wc -lc "$out/$f.txt"
    sha256sum "$out/$f.txt"
done
cmp "$out/X336prior.txt" "$out/X336now.txt"
grep -E '^(OTHER |RED QS\.(Quartic\.Ellipse\.|ClockQuadraticExample\.check ))' "$out/X336now.txt" | cut -d' ' -f1,2
echo 'Same project names, types and bodies after stripping macro scopes on binders.'
