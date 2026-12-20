STATUS 04:22 | now: looking for structure in the raw degree-1 curl (the source of Q2) and in the pair content of the P5 rows | since last: read brief + statements + X312 controls; engine runs (rows4.py, pairparts.py); several global identities derived, all so far tautological or equivalent to the rows | next: raw curl in the complex strain variable; then decide between an integral identity and a written negative

# M276 notes

Start 03:52 EST 20 Dec; deadline 07:52.

## Done so far

- **Engine.** `swarm/sw run M276 swarm/M276/rows4.py` rebuilds the six P5 rows from X162's `cartesian.py` in 2.4 s
  (term counts 48, 1319, 402, 17527, 7693, 3576, as in `X162/plateau.txt`).
- **Pair content of the rows** (`pairparts.py`, exact): Q2 and C32 are linear in the first pair (a,b); Q3 has one
  a^2 term; the P5 rows are quadratic. The quadratic part of C43 is exactly `-(1/5) a (n b + (x+p) a)`; of C42 it is
  `-(7/30) n b^2 - (22/15)(x+p) a b + (...) a^2`.
- **Newton form (elementary, exact).** `(B.grad)B = grad P`, `P = p + |B|^2/2`: field lines in magnetic time are
  Newton orbits in the potential `-P`; `K` is a periodic Jacobi field along each closed line and `K.grad P = 0`
  (already M275 O4.1 for the general statement).
- **First pair as a Laplacian (elementary, exact; hand derivation).** On the axis (|B|=1, grad p=0):
  `Delta B = -(lambda^2 + Delta p) t - (d_b lambda) n + (d_n lambda) b`, hence
  `chi = B.(grad F x grad lambda) = 2 kappa d_b lambda = -2 grad P . Delta B = 2 div(J x grad P)`.
  Item 1 is the statement "Delta B has no principal-normal component on the axis".
- **Exact identity on the whole solid** (from `J = -f K - (D_0+h) B` only):
  `F K(h) = f B(|K|^2) - grad Psi . Delta B`. Multiplying by `K h` and integrating gives a tautology.

## Dead ends (with the reason)

- Killing momenta `B.xi` on closed lines: `oint xi.grad P dt = 0` is `oint d(B.xi) = 0`; true for every field with
  closed lines once the force holds, and at Taylor order j+1 it involves the shape of order j+2, so it never closes
  at finite order.
- Index form / Jacobi pairings (`oint K.K'' = -oint |K'|^2` and pairings with Killing fields): integration by parts
  of the Jacobi equation; no new content.
- Commutator identities (`K(Delta P) = -div(h_K grad P)`, `L_B h_K = L_K h_B`): need the unknown entries of `h_K`.
- Hopf argument on a flux torus for the conformal metric `|B|^2 g_T` (field lines are its geodesics,
  `|B|^2 g_T = (H dl + I dTheta)^2 + dTheta^2/|grad psi|^2`): returns Gauss-Bonnet only.
- Lorentzian/complex null-strain branch (G=0 with p = +-Y_L): not run; the null conics are exponential, not
  periodic, so they would not be controls for periodic-integral arguments.

## Tool note

One compound Bash command (script write + `mkdir scratch` + `sed -i` + run) was denied by the permission mode. I did
not repeat it: scripts are written with the Write tool into `swarm/M276/` only, runs go through plain
`swarm/sw run M276 <script>`, nothing is written to `scratch/`.
