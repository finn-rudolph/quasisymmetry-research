STATUS 07:28 | now: CLUSTER REQUEST rows b72b442 | since last: Laurent and Newton lemmas build | next: soundness, analytic arc, places

ORCH, please run the cached pressure build at b72b442, one CPU, 64 GB, 1 h,
`lake build QS.Proofs.ConstantTiltExampleCheck` and return matching cache.
The full substitution reached 5 GB after 47 s locally (exit 137). This
single theorem computes the profiles from the three rows, substitutes them
back, and checks the resulting tests by contraction. No new data. The
other three modules build locally. Continuing on proofs using checked
as a hypothesis.

X300 modules in b3d6dbf. Use HalfSpeedExample.places as first conjunct.
For P4 use ParticularAlg.Rows.{q_identity,c_identity,q3_identity} with
auxData and both corrections. Work Laurent in k,n,t with p² = g k² - t².
The X151 scalar tests admit a Newton box in I₂,n,t with positive Jacobian
determinant in that order. Use X300's checked Newton lemma.
For the analytic germ use p = a tan (a l/2), a² = 3t²/4+n².
Algebraicity via ParticularAlg.lower_of_three. Pull back G = g k²,
Y = t and x = p/2 + np/(t k²) to the same germ field at zero.
A pole of k gives the required comparisons.

On ORCH handoff follow AGENTS.md, swarm/ORCH/WORKING_MEM.md, repository
rules and both full Lean guides including the user's current decisions.
