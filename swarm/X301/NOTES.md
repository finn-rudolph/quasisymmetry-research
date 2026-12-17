STATUS 07:21 | now: construct P4 row substitution | since last: read X300 handoff, found full arbitrary shear identities | next: solve profiles from Laurent coefficients, Newton in I₂,n,t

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
