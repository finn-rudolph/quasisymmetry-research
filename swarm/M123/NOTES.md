STATUS 03:20 | now: exact certificate for M112's ray (restarted with faster digit assembly; entries > 90 kbit) | since last: FAMILIES on the cluster (4 jobs); cost model: rays cheap (D 22), g/s-lines moderate, general lines need D >= 40 in weights (4,3,2,2,1|1) but half weight for t (8,6,4,4,2|1) cuts their excess by ~2.7x | next: certcheck on the ray, probes of (1,g,1) in both weightings, another ray in D_ell, cluster request LINES

# M123 notes

(memory for a fresh agent: brief `BRIEF.md`, the brief writer's test `BRIEF_NOTES.md`; my work below. Scratch data in
`scratch/lane/` (git-ignored). Residuals: `scratch/brief/m119/full_residuals.txt`, sha256 f75c7748...)

## Results so far

1. **Hidden grading** (exact, `lane/grading.py`, output in this file's history): with weights nu = (5,4,3,3,2) on
   w = (A,B,C,Y,Z) (M119's weights + 1) and 1 on h, g, s, every term of numerator i has weight rho_i - 2k,
   rho = (14,12,20,18,22,20,18,26,24,28). So the numerators are the slice eps = 1 of quasi-homogeneous
   P^_i(w; h, g, s, eps), eps of weight 2:  P^_i(lam^nu w; lam p, lam^2 eps) = lam^rho_i P^_i(w; p, eps).
   - Consequence: the parameter space is the weighted projective space P(1,1,1,2); the chart eps = 1 is R^3.
     The zero set at (p, eps), eps != 0, is that of the chart point p/sqrt(eps) (w -> lam^nu w): complex jets
     always, real chart point when eps > 0.
   - Every line P + tQ of the chart meets eps = 0 at t = infinity, at the point (Q : 0).
   - A ray tQ is the eps-line (Q, eps), eps = 1/t^2 (both signs of t). On it the guards hgs are constant.
   - Reading (heuristic, from M119's coordinates, AX_COMPUTATION.md: a_kj = coefficient of x^p y^j z^(n-j)):
     nu(a_kj) = (z-exponent) + 2 (x-exponent), i.e. weights x: -2, y: 0, z: -1 for the coordinates, chi of weight 0.
     The normal form chi = y + xy - hxz + .. then reads chi = y + eps (xy - h xz) + ..: eps is the normalisation of the
     quadratic part, and the grading is the anisotropic scaling (x, y, z) -> (lam^2 x, y, lam z) under which the
     determinant conditions are invariant (any linear change of coordinates multiplies them by a constant).
   - Cost model (lane/param_system.py; joint weights (4,3,2,2,1 | parameter 1)): the generators' weighted degrees on a
     family are  eps-line: 7,6,9,8,10,9,8,11,10,12 (= M119's generic degrees: eps never raises the weight);
     g- or s-line (1,t,1), (1,-2,t), (3,t,2): 7..17; h-line (t,-7,2): 10..24; general line: 12..28 (= rho_i).
     The cone h = s, (1, a, 1, eps): 7..16; the chart h = 1, (1, a, b, eps): 10..23.
2. **eps = 0 is regular** (mod 2^31-1, `lane/pointrank.c`): at (Q, 0) for Q = (-1,2,-1/2), (2,-1,3), (1,1,1) the
   degree-18 matrix has rank 1402 and e_0 in its row span. So the point at infinity of a line with non-guard
   direction is a regular point; the brief writer's lines' cost is not an annihilator at infinity.
3. **The degree-18 family certificate is expensive even where nothing is exceptional** (mod p, `lane/graded_capped.c`):
   - the natural shape is graded: row (i, mu) has degree R = rho_i + nu.mu (12..40), so cofactor degree <= N - R;
     the brief writer's uniform cap K <= 6 is the graded cap N <= 18 at best.
   - On M112's eps-line (Q = (-1,2,-1/2), eps = t), target 1 (no exceptional point anywhere): no certificate up to
     N = 40 (kernel dims 82, 321, 607 at N = 32, 36, 40); N = 44 needs > 3 GB with FLINT's LU (2.9x the matrix).
   - Theory (H^1 on P^1): N* <= max degree of the left kernel's minimal basis - 1; the kernel has 158 generators,
     about 143 of degree <= 40.
4. **The Groebner route in (w, family parameter) jointly is cheap** (mod p, CLAIM):
   - msolve on P^_i(w; (-1,2,-1/2), eps) in (A,B,C,Y,Z,eps): [1] in 1.4 s mod 65521 (F4 degrees <= 9;
     P^_9 of degree 11 never selected). So the whole eps-line, eps = 0 included, has no jet: M112's whole ray.
   - A single Macaulay matrix in (w, eps) needs a high degree: standard degree D <= 11 no; weights (5,4,3,3,2,2)
     D = 30, 32, 34 no (rank deficits 199, 488, 1086).

5. **Exact route that works: a Macaulay matrix in ALL variables (w and the family parameter), weights
   (4,3,2,2,1 | parameter 1)**, mod-p probe and Dixon lifting with M120's `lane/dixon_abcd.c` (`lane/affcert.py`).
   - On M112's eps-line: 1 lies in the row span at D = 22 mod 2^31-1 (rank 15311 of 18513 rows; triangular 5711),
     not at D = 21 (rank 11843 of 13605). Other weightings fail at the sizes tried: standard degree D <= 14;
     (5,4,3,3,2|2) D <= 34; (4,3,2,2,1|2) D = 24; (2,2,1,1,1|1) D = 16; (3,2,2,2,1|1) D = 18.
   - With eps of weight 1 the generators keep M119's generic weighted degrees 7..12: the family costs 4 degrees
     over M119's point certificate (D = 18).
   - Singular std+lift mod 32003 on the same system: no answer in 1100 s (1 GB). msolve: [1] in 1.4 s.

## Tools (lane/)
- `grading.py` (the hidden grading), `curve_matrix.py` (degree-18 matrix along a curve (P + tQ, E(t)), with .deg),
  `pointrank.c`, `graded_capped.c` (graded capped certificate mod p, LU in place, solution checked on all equations),
  `curve_system.py`, `param_system.py` (the system on any polynomial family; msolve input with guards),
  `macaulay.py` (Macaulay matrices in all variables), `singular_lift.py` (Singular std + lift),
  `affcert.py` (probe + Dixon + exact check; --tvar t --tmax K for targets t^k), `certcheck.py` (independent checker,
  standard library only), `gen_cluster.sh` (cluster generator: residuals + msolve inputs of planes/charts).

## Pitfall met
- `pgrep -f`/`pkill -f` with a pattern that also occurs in the calling shell's command line kills that shell (exit
  144). Kill only by explicit PID.

## Dead ends
- The degree-18 Macaulay family certificate (the brief's form) on rays: graded degree > 40 even with no exceptional
  point (item 3). Not pursued further: the joint Groebner route is far cheaper.
