STATUS 07:16 | now: X301 handoff below, awaiting ORCH 33409601 | since last: all assembly checks modulo rows pass | next: cached targets and axiom checks

Code eaa9f75. The root and place modules build. Both witness assemblies
pass in scratch with just the six-row check as a hypothesis. No dependency
on sorryAx there. Reuse QS.Proofs.HalfSpeedExampleWitness and supply
QS.HalfSpeedExample.places as the exact first conjunct of 21. ORCH can
share conicAlgebraic in HalfSpeedExamplePlaces with X299 or others.
It works on both conics, at all centers, without P5, and avoids the
unfinished dependencies of ParticularAlgebraicity.proof. No generated data.
The exact contraction uses only the existing scalar tests. For each sign b
the function T = Kx + bK takes b, forcing K = 0 in residue.

Awaiting the cached result of QS.Proofs.HalfSpeedExampleRows. The local
cache for this module still contains only the pilot. After receipt run
the targeted builds on QS.Proofs.ParticularConics_witness,
QS.Proofs.HalfSpeedExampleWitness, QS.Tests.ParticularInterfaces and
audit.lean in scratch. Use the brief's slot lock. Keep the main JOBS
register. The sandbox blocks sync from writing the Git index. I commit
each named file directly with authorized git before running swarm/sw sync.
ORCH on handoff follows AGENTS.md and swarm/ORCH/WORKING_MEM.md including
both full Lean guides and the user's current decisions.

X301 handoff via ORCH. Import QS.Proofs.HalfSpeedExampleWitness, then
`exact ⟨QS.HalfSpeedExample.places, your_second_lemma⟩` against the frozen
target, no other parameters. See eaa9f75. First check with
swarm/X300/audit.lean. Installation needs the cluster cache once available.
For 21(b) use QS.Proofs.ParticularAlgState, ParticularAlg.lower_of_three
and ParticularAlg.sq_mem for p²=gk²-t². Use QS.Lib.ParticularPlaceGerm,
QS.Lib.ParticularPlaceCompact, and obtain ⟨v,hv,hpole⟩ := h.pole h.diff_k_ne
where h := PressurePlace.germ_curve hj hr hm ha hs halg. These lemmas
come from 21 itself. For the real root in (r,b,z) consider X300's
QS.Lib.HalfSpeedExampleNewton (a9aa886). The example application in
QS.Proofs.HalfSpeedExampleRoot checks a 3D box by exact integer arithmetic
from a rational center, a small rational radius and the three original
polynomials. Reorder inputs so the determinant is positive. No RUR or
root counts needed. Arbitrarily small boxes work at simple roots.
