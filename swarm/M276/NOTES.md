STATUS 04:47 | now: deciding the last experiment (complex/periodic controls for the P5 exclusion) before the write-up | since last: raw-curl structure of the rows (rawcurl.py, PASS); null-conic test done: the first pair dies at P5 there too, by X165's three residues 36-37v, 36-7v, 36+38v (nullelim.py) | next: one more structural probe until about 06:10, then result.md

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
- **Where the rows come from** (`rawcurl.py`, exact, all checks PASS): at step m the rows `C_mi`, i >= 2, are the
  raw curl coefficients and do not contain the free binormal term; `Q_m = (m-1) n c0 + (D - 2p) c1` (m = 2,3,4).
  In the raw m = 2 coefficients the first pair enters as `c1 = (4/3) G' - a/3 + ...`, `c0 = b/3 + ...`
  (G = p^2 + Y^2).

## Dead ends (with the reason)

- Killing momenta `B.xi` on closed lines: `oint xi.grad P dt = 0` is `oint d(B.xi) = 0`; true for every field with
  closed lines once the force holds, and at Taylor order j+1 it involves the shape of order j+2, so it never closes
  at finite order.
- Index form / Jacobi pairings (`oint K.K'' = -oint |K'|^2` and pairings with Killing fields): integration by parts
  of the Jacobi equation; no new content.
- Commutator identities (`K(Delta P) = -div(h_K grad P)`, `L_B h_K = L_K h_B`): need the unknown entries of `h_K`.
- Hopf argument on a flux torus for the conformal metric `|B|^2 g_T` (field lines are its geodesics,
  `|B|^2 g_T = (H dl + I dTheta)^2 + dTheta^2/|grad psi|^2`): returns Gauss-Bonnet only.
- Complex null conic (G = p^2+Y^2 = 0, Y = j p, K = 1 + xi, D xi = j n xi, one-sided pairs; `nullconic.py`,
  `nullelim.py`, outputs `nullconic_raw.txt`, `nullelim_P4.txt`, `nullelim_P5.txt`; exact). At P4 a curve of
  solutions with al != 0 remains (`Q3[2]`: 1087 n^4/16 + 61 n^2 pp/4 + 7 pp^2/4 = 14 n^2; al from `C32[0]`); it
  contains the A = 1 limit of X165's first-pair family (n^2 = 56/243, pp = -28/243, v = -81/247, checked by hand).
  At P5 the three top equations C43[4], C42[4], Q4[4] become, with v = al/(j n),
  `-j n^3 (36-37v)/30`, `-n^3 (36-7v)/10`, `n^4 (36+38v)/5`: X165's three residues, verbatim. So no first pair on
  the null conic: the hoped-for complex control does not exist in this ansatz. Reading: on the conic class the
  P5 obstruction is three linear conditions on one amplitude with rational coefficients; it does not see reality
  or signature. The ansatz is restricted (one exponential, one-sided pairs).
- `nullsolve.py` (general Groebner basis in Singular of the same 43 equations): UNFINISHED, stopped by its 780 s
  limit; replaced by the triangular elimination `nullelim.py` (0.3 s after the rows are built).

## Tool note

One compound Bash command (script write + `mkdir scratch` + `sed -i` + run) was denied by the permission mode. I did
not repeat it: scripts are written with the Write tool into `swarm/M276/` only, runs go through plain
`swarm/sw run M276 <script>`, nothing is written to `scratch/`.
