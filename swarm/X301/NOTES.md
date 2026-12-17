STATUS 07:41 | now: CLUSTER REQUEST rows2 8219824 | since last: found missing t clearing in lowTest | next: cache and final audit

ORCH, please run 8219824, same cached pressure build
`lake build QS.Proofs.ConstantTiltExampleCheck` and return matching cache.
One core 32 GiB 1h. The failed Boolean at b72b442 is small 3 lowTest.num.
The constant coefficient after scaling by n³ is -3n² H/(64t)
where H is the Q3[0] residual in X151/cone_cert.txt. Its 12800 n⁴
term gives a nonzero t⁻¹, slot 4, outside the three root variables.
I now multiply the adjusted Q3 by n³ t. Both n and t are nonzero.
The three scalar tests have degrees 5, 10 and 10. Symbolic pilot
on original row inputs passes the residual and contraction checks.

Code 1b2e28f, including the final assembly and swarm/X301/audit.lean.
The formal work is complete except checking the finite calculation in
QS.Proofs.ConstantTiltExampleCheck on the cluster at 8219824 and using
that compiled module in QS.Proofs.ParticularPlaces_witness. Its source
has not changed. All other modules through ConstantTiltExamplePlaces
build. The assembly in lean-pressure/scratch/assembly.lean checks against
the frozen witness with only ConstantTiltExample.checked as a hypothesis.
Its axiom list is just the three standard axioms, as are X300's first half,
the specialization, pressure identities, analytic arc and place proofs.

After receiving the matching cache, run
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X301 lake build QS.Proofs.ParticularPlaces_witness QS.Tests.ParticularInterfaces
and likewise lake lean scratch/audit.lean (copied from swarm/X301/audit.lean).
Do not build the large direct calculation locally.

X300's modules are in b3d6dbf. Use HalfSpeedExample.places as first
conjunct. For P4 use ParticularAlg.Rows.{q_identity,c_identity,q3_identity}
with auxData and both corrections. Work Laurent in k,n,t with
p² = g k² - t². All profiles and the three tests come directly from
the frozen rows. Use a Newton box in I₂,n,t. For the analytic germ
use p = a tan (a l/2), a² = 3t²/4+n². Algebraicity via
ParticularAlg.lower_of_three. Pull back p² = g k² - t², Y = t and
x = p/2 + np/(t k²) to the same germ field at zero. At each pole of k,
p has a pole and x and p-x are p times local units with residue 1/2.

On ORCH handoff follow AGENTS.md, swarm/ORCH/WORKING_MEM.md, repository
rules and both full Lean guides including the user's current decisions.
