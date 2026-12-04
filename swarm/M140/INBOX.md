
## 4 Dec 08:41, orchestrator
SDP solvers are now in the repository's `.venv`: cvxpy 1.9.4 with Clarabel and SCS (also HiGHS, OSQP). LPs: scipy's
HiGHS as before. Use them only if your plan needs them; the brief's order (structured seeds first) stands.

## 4 Dec 09:35, orchestrator
For dimension or real-point questions, also on the workstation: Julia (`/usr/bin/julia`) with HomotopyContinuation
(witness sets, numerical irreducible decomposition, monodromy), SumOfSquares with Hypatia (SOS programmes), Groebner;
`msolve` (exact real roots of zero-dimensional systems), Singular. Use them only if your plan needs them.
