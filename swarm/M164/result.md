# M164 result: (G) without the census; entry A stays off t = 0

7 Dec 2026, lane M164 (S3-6 of `rounds/R18/strategy/strategy.tex`). Files are in `swarm/M164/`.

## 1. Results (most important first)

1. **(G) is proved by a short elimination, with no census, no Bezout bound and no cofactor lift.** Evidence:
   **exact, three engines, internally checked** (not yet refereed). Text for the merge: `G_proof.md`. It replaces
   X84 `algebraic_centre.md` l. 28-30.
   - Only H30, W30, W31, H41 are used. So the same certificate covers the eight-row set (X84) and M160's set without
     H40 (Wanted items 1 and 2 at once). The census of `swarm/M160/dom/census9.py` can go too.
   - **The proof.** H30 has z-leading coefficient -16/3 (r^2-1)^2, a unit, so every row reduces modulo H30 to
     A z + B with A, B in Q[r,u,v]. After this division W31 becomes (r^2-1)^3 (rv - u)(A'z + B'), where
     A' = 1024(5ru - (3r^2+2)v - 7r(r^2-1)) is linear. So a common zero has u = rv or A'z + B' = 0.
     - u = rv: two univariate eliminants have gcd w(v) = v^2 - 4rv + 2(r^2+1) over Q(r), and z is unique.
     - A'z + B' = 0: two resultants in a = u - rv (a-degrees 46 and 34) are coprime over Q(r), so this branch is
       empty.
     - Coprimality over Q(r) is certified by one specialization (r = 5) with a nonvanishing leading coefficient.
   - **Certificate.**
     - `cert/G_cert.py` (python-flint, 2 s; with `--x84` it regenerates the rows from X84's
       `position_samples.inputs()` and compares them term by term). Transcript `cert/G_cert.txt`: 34 checks, ALL
       PASS.
     - `cert/G_check_sympy.py`: sympy from the rows on, 8 s. It covers the conic, the pseudo-remainders, the
       factor rv - u, the plane polynomials (equal to flint's), branch u = rv, and the resultants and gcd at r = 5.
       `cert/G_check_sympy.txt`, ALL PASS.
     - `cert/G_check_singular.py`: the generic resultants equal flint's; a-degrees 46 and 34; lc_a(R_A)(5) != 0;
       the generic gcd has a-degree 0. 28 s, `cert/G_check_singular.txt`, ALL PASS.
     - Regenerable data: `scratch/M164/RA.txt`, `RB.txt` and their r = 5 specializations. The sha256 values are in
       `cert/G_cert.txt`.
2. **Part 2: entry A should stay where it is** (`part2.md`). Evidence: reading of ACCEPTED texts plus hand algebra.
   No computation was run.
   - The natural replacement prime is the generic prime of the (t, s) projection over a place P of Gamma over t = 0.
     There the loss is read from Dt/t = 2(s - x) and Ds, and the four cases are:
   - **R_s** (D-regular, X finite): closes by ACCEPTED texts. Contrary to the brief's expectation it does **not**
     bring back the about 210 constant-X lines. At this prime L = 2(X - S) and the residue S of c + d are
     transcendental, while the faces force them constant:
     - w <= 0: X75's proposition;
     - 0 < w < 1: `subwall.md`'s face (L - 2X)(3L - 4X);
     - w = 1: C8 section 1 only;
     - 1 < w <= 2: X78 R.3, already in the route.
   - **T_inf** (x has a pole and Dt/t dominates): closes as a transverse divisor by [b400eeac], in 3 lines.
   - **Lo_s** (Ds carries the loss, X finite) and **III_s** (x has a pole, Ds at least as singular as Dt/t): open
     and new. Each is a layer analysis in at least three parameters (pole order lambda of Ds, Puiseux exponent q of
     x at P, the split X^2 = h_F). Each is at least as large as `slope_projection.md`'s Lo section.
   - So the case list is visibly longer than entry A's after Part 1: 4 closed leaves in about 55 lines, against
     2 open leaves plus C8 section 1. The stop rule applied.

## 2. What this says about the structure (graded)

- **(G) is a two-line structure, not a fibre count** (exact). H30 is monic in z, and W31 modulo H30 contains the
  first conic generator rv - u as a factor. The census and the Groebner bases never used this. It also explains why
  every pair or triple of rows leaves extra points while 4 rows suffice: the branch A'z + B' = 0 needs two further
  rows to be cut away.
- **Tracked cofactors are the wrong certificate format here** (exact, measured). Every Buchberger-with-tracking run
  blew up, even mod p, while the canonical objects (remainders, resultants, gcds) are small. For zero-dimensional
  statements over Q(r) with a low-degree variable, an elimination certificate with one specialization of a
  nonvanishing leading coefficient is the cheap format. This may help other censuses in the project (heuristic).
- **S1 is S4 read on surfaces** (heuristic, argued in `part2.md`). x is algebraic over C(t) if and only if no
  prime of S over t = 0 has a moving centre residue. Entry A is the minimal route's way of doing the constant-centre
  branch for surfaces: it leaves t = 0 for s = infinity, where the whole curve Gamma lives in the residue field and
  the rows become ODEs in t that pin Gamma down. At t = 0 the same information collapses to "X is constant", and the
  exclusion must face two surface-only configurations, Lo_s and III_s, that the (t, x) chart never meets.
- **The generic (t, s) prime mirrors the generic (t, x) prime** (reading). At the (t, x) prime X moves and the faces
  force S = 0. At the (t, s) prime S moves, X is frozen, and the same faces force S constant. So D-regular primes over
  t = 0 are cheap on both charts. The cost of a t = 0 version lies entirely in the irregular configurations.

## 3. What failed, with exact scope

- **Cofactor lifts** (Singular 4.4.1, workstation, cap 1.6 GB). Every attempt was stopped by a limit, so none of
  these is a result:
  - liftstd of all eight rows, block order (dp(3),dp(1)) over Q: memory cap reached at 364 s;
  - liftstd of {H30,W30,W31,H41}, block order: over Q, memory cap at 463 s; mod 32003, memory cap at 51 s;
  - lift of the three conic generators by {H30,W30,W31,H41} over F_32003(r): timeout at 300 s, 0.21 GB.
  - Scripts: `cert/liftstd_block.py`, `cert/probe.py`, `cert/lift_param.py`.
  - Scope: plain Buchberger tracking in Singular. A cluster run might finish, but its output would be far larger
    than the elimination certificate. The route was dropped, not refuted.
- **Part 2** was not attempted computationally. Lo_s and III_s are open, not shown to fail.

## 4. Unfinished runs, cluster requests

None. Nothing is running, and no cluster request was made.

## 5. Ideas not pursued, and next steps

- **Lo_s by row layers** (decides Part 2). Compute the layers of C3, W11, H30, W30, H40 at the generic (t, s)
  prime, with symbolic lambda, q and the split X^2 = h_F, from X78's raw rows (as `spin_certificate.py` does for
  Lo). If a single minimal layer per row gives a contradiction for every (lambda, q), Lo_s is about 30 lines, and with
  III_s the t = 0 version becomes a uniformity option, though not a shortening. Estimate: 2-3 h, one lane,
  workstation.
- **The threefold paragraph** of `algebraic_centre.md` (l. 65) cites the same conic computation. `G_proof.md`
  covers it (r transcendental), so no census is left there either.
- **Simplicity** of the two points is not needed for (G). It is available from the brief's Jacobian rank-3 check
  (`brief/jacobian.py`) if a referee wants it.
- For the merge: a referee should rerun the three certificate scripts and read `G_proof.md` (about 25 lines).
  Then X84 `position_samples.py`'s census loop and `position_samples.txt` can be retired. Keep `inputs()`.
