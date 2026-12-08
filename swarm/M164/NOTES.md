STATUS 21:31 | now: Part 1, writing the elimination certificate (flint + sympy) | since last: cofactor lifts all blow up; found a short elimination proof of (G) via H30 (monic in z) and W31 = (vr-u)*linear | next: certificate scripts, then Part 2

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
