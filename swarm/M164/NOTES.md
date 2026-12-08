STATUS 22:12 | DONE: result.md written | since last: Part 1 certificate (3 engines), Part 2 verdict | next: none (lane ended)

# M164 notes

## Part 1 (certificate of (G))
- Certificate format chosen: three elements h1,h2,h3 of I (explicit cofactors over Q[r]) whose leading forms over
  Q(r) (dp, u>v>z) are u, v, z^2 with leading coefficients nonzero in Q[r]. Then V(h1,h2,h3) has at most 2 points
  over closure of C(r) (solve h2 for v, h1 for u, h3 is then a quadratic in z with nonzero top coefficient), and
  the conic (1) gives 2 distinct points of V(I) (discriminant 8(r^2-1) != 0). Hence V(I) = conic. No Groebner
  theory needed by the referee: expansion of three identities + substitution of (1).
- liftstd, all eight rows, block order (dp(3),dp(1)) over Q: killed at 1.6 GB after 364 s (cert/liftstd_block.py).
- Subset {H30,W30,W31,H41}: in both the 8-row and M160's 7-row set. Block std over Q: 31 s, 24 elements, vdim 2,
  equals the conic over Q(r) (cert/probe.py). Mod p screening (brief/subsets.txt) also has {H30,W30,W31,H40},
  {H30,W30,W31,H43} giving the conic; {H30,W30,W31,H42}, {..,H44}: vdim 8.
- liftstd of {H30,W30,W31,H41}: char 0 block killed at 1.6 GB (463 s); char 32003 block killed at 1.6 GB (51 s);
  lift over F_32003(r) timeout 300 s. Tracked cofactors are huge: the cofactor route is dropped.
- NEW ROUTE (works, 21:30): elimination by canonical objects, no cofactors from a GB engine.
  H30 has z-leading coefficient alpha = -16/3 (r^2-1)^2 (a unit over Q(r)); every row reduces mod H30 to A z + B.
  W31 reduces to (r^2-1)^3 (vr-u) (A' z + B') with A' LINEAR in (u,v). So V(I) splits:
  * u = rv: N30 = Res_z(H30,Q30), N41 restricted to u = rv have gcd (r^2-1)^12 w(v), w = v^2-4rv+2(r^2+1);
    z unique via Q30.
  * L31 = A'z+B' = 0: plane polynomials N31 = Res_z(H30,L31), N30, M31_41 = A'B41 - A41 B'; in (a,v), a = u-rv,
    Res_v(N31,N30) (a-deg 46, r-deg 270) and Res_v(N31,M31_41) (a-deg 34, r-deg 206) are coprime over Q(r)
    (generic gcd has a-degree 0, flint). So this branch is empty.
  Uses only {H30,W30,W31,H41}: one certificate for the 8-row and the 7-row (no H40) set. (cert/explore2.py, explore3.py)
- DONE 21:42: certificate of (G) for {H30,W30,W31,H41} (so for 8 rows and M160's 7 rows):
  cert/G_cert.py (flint, 2 s, --x84 regenerates the rows from X84's generator; ALL PASS, cert/G_cert.txt),
  cert/G_check_sympy.py (sympy from the rows; 8 s; ALL PASS), cert/G_check_singular.py (generic resultants; 28 s;
  ALL PASS). Text for the merge: G_proof.md (replaces algebraic_centre.md l. 28-30). Evidence: exact, three engines,
  internally checked.
- scratch/M164/RA.txt, RB.txt (generic resultants, regenerable by G_cert.py; sha256 in cert/G_cert.txt).

## Part 2 (entry A over t = 0) -- started 21:43, timebox to ~22:25
- 22:05 Part 2 verdict (part2.md): no shortening. Prime = generic (t,s) prime over a place P of Gamma over t=0
  (loss read from Dt/t and Ds). Case map: R_s (D-regular, X finite) CLOSES by ACCEPTED texts because L = 2(X - S)
  and S = res(c+d) are transcendental there (X75 prop for w<=0, subwall face for 0<w<1, C8 section 1 for w=1,
  X78 R.3 for 1<w<=2) -- only C8 section 1 re-imported, not wall_exceptional / bounded_speed_divisor; T_inf
  (x-pole, Dt/t dominant) closes by [b400eeac]; Lo_s (Ds pole, X finite) and III_s (x-pole, Ds >= Dt/t) are OPEN
  and new (layer analyses with parameters lambda, q, X^2 = h_F). Stop rule applied. Evidence: reading, no computation.

## End (22:12)
- result.md written. Exploration scripts kept for the record: cert/plane.py, explore2.py, explore3.py (they found
  the structure); the certificate is G_cert.py + the two re-checks.
