#!/usr/bin/env bash
# Joint application with the arithmetic predicates of X273 and X274 as hypotheses.
set -euo pipefail
mkdir -p lean-pressure/scratch
{
  cat <<'LEAN'
module
public import QS.Lib.ClockProfileShared
public import QS.Lib.ClockSylvesterSound
LEAN
  git show 47f5d04:lean-pressure/QS/Lib/ClockProfileReuse.lean | sed '/^module$/d; /^public import /d'
  cat <<'LEAN'
namespace QS.ClockProfile
open QS.ClockCurve.Curve.Mixed

theorem fast_join {candidates : Candidates}
    (a : Kind.fast.Agrees) (b : Kind.fast.Cached)
    (test : Kind.fast.tests Kind.fast.cachedRow candidates)
    {g D W E F R c : ℂ} (hg : QS.ClockCurve.Curve.fastEq g = 0)
    (hj : Jet.Eight (Jet.fast g D W E F c) R) : False := by
  obtain ⟨hc, hp⟩ := a.apply_both b (Kind.tests.projection test)
  exact Kind.fast_exclusion hc hp hg hj

theorem linear_join {candidates : Candidates}
    (a : Kind.linear.Agrees) (b : Kind.linear.Cached)
    (test : Kind.linear.tests Kind.linear.cachedRow candidates)
    {g D W E F R c : ℂ} (hg : QS.ClockCurve.Curve.linearEq g = 0)
    (hj : Jet.Eight (Jet.linear g D W E F c) R) : False := by
  obtain ⟨hc, hp⟩ := a.apply_both b (Kind.tests.projection test)
  exact Kind.linear_exclusion hc hp hg hj

#print axioms fast_join
#print axioms linear_join
end QS.ClockProfile
LEAN
} > lean-pressure/scratch/X274joint.lean
SW_MEM_GB=5 swarm/sw lean-pressure X274 lake lean scratch/X274joint.lean
