Last updated 2026-11-25 22:39 by M86 (Claude Fable 5.2)

# M86 result: the class t = 3 mod v on the line g0 = 6 closes at 65521; Lemma R with lengths

The lane stops because its brief is answered (`rules/LANE.md` item 7(a)). Evidence words of `rules/COMMON.md`.
**Nothing here is refereed**; "closed" means CLAIM: the mod-p halves at 65521, the decisive ones also at 65519, one
engine pair per step (msolve 0.11.0 + Singular 4.4.1, python-flint for Lemma S), the lemmas of `theorem.md`
unrefereed. (ii-a) is NOT proved and no fact changes by this file alone. Lemmas: `theorem.md`. Memory: `NOTES.md`.
Scripts `work/`, cluster driver `cluster/job.sh`, logs `runs/` and `rounds/R11/cluster_out/M86_*/`.

## 0. Summary

- **Item 3 is answered: yes.** *For every algebraic t, integral at a place v above 65521 with t = 3 mod v, the rows
  of chart N over (t, 6) have no non-integral zero with nr2 != 0* (stratum (a) of M83's skeleton on the class t = 3;
  CLAIM). All ten units of M83's cover are closed there (table of Sec. 1). No obstruction was met: the genuine
  special class costs more than a generic one, but no new kind of object (no blow-up of the base, no lane of its own).
- **Of the nine cluster answers M85 asked for, three were needed** (FRECON3 utT, FRECON2 a2vwt, FRECON2 Z2). The
  other six were replaced by lemmas plus computations of minutes:
  - cut and cvt (CERTP, RADP): Proposition K (`theorem.md` Sec. 3). With theta = T, (T1f) fails at exactly 4 (cut)
    and 8 (cvt) corner points over t0 = 3; there theta = T U closes the unit without any reducedness hypothesis.
  - nr2wt (FRECON, whose Singular check over Q did not finish in 80000 s): Corollary V0 (`theorem.md` Sec. 4).
  - nr3wt (FRECON2, still running when this was written): Proposition V; two small cluster jobs (VERT, VERT2).
- **Lemma R with lengths (I66) holds and is written in general form** (`theorem.md` Sec. 1-2): Lemma L1 (the
  p-power torsion of a module is seen at the associated primes of its special fibre), Lemma L2 (at a minimal prime
  the length of the special fibre is the characteristic-0 multiplicity plus the length of the p-torsion), Theorem L,
  and the transfer form (Corollary T), which is what the applications use. Its "first test" on this line is Sec. 2.
- A by-product: a (T2f) statement at a residue t0 does not need a Groebner basis over Q with t a variable when the
  boundary family modulo p is flat over the t-line at t0, or when its vertical associated primes have order 1:
  M83's bases over Q(t), which are cheap and already verified, suffice (Proposition V).

## 1. Item 3 per unit (class t = 3 mod v, p = 65521)

| unit | theta, k | (T1f) at t0 = 3 | (T2f) at t0 = 3 | state |
|---|---|---|---|---|
| a3vwt | tau, 1 | D = 1 (M83) | basis over Q, t a variable (M85) | closed; M85 REVIEW verdict 3 (ACCEPTED) |
| crt | T, 1 | D(3) != 0, both primes (M83, M85) | basis over Q (M85) | closed; M85 REVIEW verdict 3 (ACCEPTED) |
| Bs | n, 1 | D = 1 (cluster 30349430) | Lemma E (M85) | closed; M85 REVIEW verdict 5 (ACCEPTED at t0 = 3) |
| Bn | n, 1 | void over t0 = 3 | - | M85 REVIEW verdict 6 (ACCEPTED) |
| a2vwt | tau, 4 (order 1 at yn2 = 0) | D = 1 localised (M83; 65519 M85) | **FRECON2 30372107**: HOLDS at both primes | closed (CLAIM) |
| Z2 | T, 1 at the triple corner | D(3) = 49 != 0 (cluster 30349452; 65521 only) | **FRECON2 30370917**: HOLDS at both primes | closed (CLAIM) |
| cut | T, 1 off BB; T U at the 4 points of BB | Lemma B (exact); (K1) at BB, both primes | **FRECON3 30380457** for I + T; Proposition K at BB | closed (CLAIM) |
| cvt | T, 1 off BB; T W at the 8 points of BB | Lemma B; (K1) at BB, both primes | M85's basis of I + T (verdict 2); Proposition K at BB | closed (CLAIM) |
| nr2wt | tau, 4 | D = 1 (cluster 30349426; 65521 only) | Corollary V0: no (t - 3)-torsion, both primes; M83's basis over Q(t) | closed (CLAIM) |
| nr3wt | tau, 5 | D = 1 (cluster 30349429; 65521 only) | Proposition V: (V1) M83's basis over Q(t), (V2) VERT2 at both primes, (V3) Lemma W from a3vwt | closed (CLAIM) |

Cluster-result checks (mine; internal): FRECON3 utT, FRECON2 a2vwt, FRECON2 Z2: input 1ac4ce6cdf43872d, exact rows
248c1ead32914174, checkouts 7e66195a / 1d479b1f / 1d479b1f, 75 / 31 / 75 primes, none dropped, hold-outs 65521, 65519,
1000003, failures 0, no denominator divisible by either prime, G0 1, G2 0 of 25, G1 equal both ways, (G'3) clean at
both primes, the HOLDS line (Z2: 150 elements, 517 bits, Singular over Q 23449 s; two preemptions, families kept).
VERT (30489653, 30489655) and VERT2 (30492525, 30492526): inputs 1ac4ce6cdf43872d / 0f09dbe751965591, msolve 0.11.0,
checkouts 9fe1779 and bb7d868 (the VERT2 log says "+dirty": the worktree had uncommitted files; the scripts it ran
are the committed `work/vert2.py`, `cluster/job.sh`: the referee should compare).

What rests on one prime or one run: the D-certificates of nr2wt, nr3wt, Bs, Z2 (65521; M83's and M85's referees:
accepted in outline or ACCEPTED). M83's bases over Q(t) for nr2wt and nr3wt: accepted in outline by M83's referee
(verdict 9); here they are used through Lemma G_Lambda, which asks less of them than M83 did.

**If FRECON2 nr3wt (30370912, running) disagrees.** HOLDS: a second method for nr3wt, nothing changes. A failed
reconstruction or a time-out: unfinished, nothing changes. "65521 dropped" or a (G'3) failure: 65521 would be a bad
prime of the basis of nr3wt's J_5 somewhere on the line; that contradicts the row nr3wt above only if the torsion
sits over t0 = 3, and it would then mean an error in Proposition V, in its inputs (M83's basis over Q(t), VERT2) or
in Lemma W; the row nr3wt and the summary sentence would have to be withdrawn until it is found.

## 2. What was computed here (all modulo p; logs `runs/`)

**cut and cvt** (`theorem.md` Sec. 3; O = the local ring of the chart modulo p at a corner point q).
- BB := V((Ibar + (T^2, T U)) : T) is the exact set where (T1f) fails for theta = T (Lemma B). It is
  zero-dimensional: degree 16 (cut), 32 (cvt) over the whole line; over t0 = 3: 4 points for cut (R = 0, V = -2/9,
  Q^2 = -4278 or -20080 at 65521; one quartic at 65519), 8 for cvt (R = 0, Up^2 = -9/2, two orbits of the deck
  group). `runs/badpts.txt`, both primes. They lie on the corner curve over t = 3 (a line and three points:
  `work/fib3.py`).
- (B1) BB is reduced at each of these points: `runs/badpts.txt`, both primes.
- (B2) a sheet of the e-divisor passes through each (Lemma S): the coordinates of the corner chart that are
  invariant under its deck group are integral over F_p[t] at t0 = 3 on the 20-point boundary family of B_s, and the
  values at the bad points are exactly the values at the two places that leave B_s. `runs/sheet_summary.txt`
  (logs `runs/sheet2c_*.txt`), both primes, both units. Cross-checks: `runs/sheet_utT_65521.txt` (minimal polynomials
  by elimination; three of four functions agree, the fourth unfinished) and two earlier forms of the script.
- (K1) T U lies in Ibar at each bad point: by Corollary M'' this is the one membership T U in
  Ibar + (T^2) + T U pZ, i.e. K'' = J2: `runs/k1c.txt`, both primes, both units; second form
  ((Ibar + T^2) : T U) + pZ = (1): `runs/k1b.txt` (cut, 65521).
- (K2) (T2f) of I + T: FRECON3 (cut), M85 (cvt). (K3) the family of B_s at the generic point of a sheet: M85's
  Lemma E' data, M85 REVIEW verdict 5.
- Not needed, measured: (alpha) U is a nonzerodivisor modulo Ibar + T at every corner point over t0 = 3 except
  isolated corner points with Q = 0, R != 0 (not in BB): `runs/alpha.txt`, both primes, both units. So at the bad
  points every associated prime of the boundary scheme modulo p is the sheet or a prime of Ibar + T off U = 0:
  Theorem L applies there in its transfer form. Whether Ibar + T has embedded primes there ((L1)) is not known.
- Sanity check (evidence only): on thickenings s^m = 0 the local length at the four bad points of cut grows like
  4 (m - 1), m <= 7 (`runs/thickn.txt`).

**nr2wt** (`theorem.md` Sec. 4). (Jbar_4 : (t - 3)) = Jbar_4 on the whole chart at 65521 and 65519
(`runs/vert_nr2wt_65521.txt`, `runs/vert_nr2wt_65519.txt`; basis 189 elements, 132 s, 1.35 GB; Singular 29 s). The
order-4 point Pb is not an isolated boundary point (`work/pbloc.py`: local dimension 1 at every t0 tested), so no
constant-length argument applies; none is needed.

**nr3wt.** VERT (`rounds/R11/cluster_out/M86_VERT/`): Jbar_5 (120 elements, dim 2, mult 62; 672 s, 4.9 GB) has
(t - 3)-torsion, supported on the surface W = {t = 3, tau = 0, yn2 = 0, y2^2 = -(9/2) y3}, which contains the axis
over t0 = 3 (order 5). VERT2 (`rounds/R11/cluster_out/M86_VERT2/`): Sat = (Jbar_5 : (t - 3)), exponent 1; the test of
Lemma V2 holds and y2 is a nonzerodivisor on the torsion, at both primes: no associated prime of the torsion lies in
the axis.

**Beyond item 3** (cut at 65521 only): at t0 = 6 and t0 = 19300 the same route works ((B1) `runs/badpts_other.txt`,
Lemma S `runs/sheet2b_utT_65521.txt`, (K1) `runs/k1c_other.txt`): cut is closed at these classes too. At t0 = 27/5
(a double root of D) the fibre of the bad set is a double point: (B1) fails and Lemma D does not apply as written.

## 3. What failed or is unfinished (none of these is a result)

- `work/locpi.py` (the chart ideal in the semi-local ring along {t = 3, T = U = R = 0}, full rows, mixed order):
  no answer in 600 s. Local standard bases at the triple corner of Z2 (fibre, full rows): no answer in 200 s each.
- msolve bases with t a variable of Ibar + (U) for utT (12 min, 2.6 GB), of the same with T inverted (100 s), of the
  elimination in B_s coordinates (170 s, 2 GB): unfinished; replaced by Lemma S over F_p(t).
- `work/sheet.py` (Singular's eliminate over F_p(t)): 2-40 min per function, Q^2 unfinished after 3300 s; replaced
  by `work/sheet2.py` (coordinate multiplication matrices, 1 min, then exact characteristic polynomials).
- nr3wt's torsion test on the workstation: degrevlex basis above 3.5 GB after 10 min (stopped), block order: basis in
  21 s but Singular's quotient not done in 900 s. Done on the cluster (degrevlex).
- Corollary V0 fails for nr3wt (torsion exists); Proposition V was needed.
- The constant-length criterion (I61) at Pb of nr2wt: not applicable (Pb is not isolated in its fibre).
- Z2: no route lighter than FRECON2 was found (no basis over Q(t) exists for it).
- Not addressed: the classes of the other roots of the D's (except cut at 6 and 19300), t0 = 27/5, residues of
  degree > 1; the guard classes; t not integral; the plane.

## 4. Cluster requests

- M86/VERT (4 jobs; 2 answered, the 2 block-order jobs cancelled as duplicates) and M86/VERT2 (2 jobs, answered):
  `cluster/README.md`. Nothing of M86 is pending.
- M85's: FRECON2 nr3wt 30370912 is running: a cross-check now (Sec. 1). CERTP and RADP were cancelled by the
  orchestrator as no longer needed; they never answered (CERTP: out of memory at 128 GB, 100-196 GB when cancelled).

## 5. Costs (what item 3 needed)

- Units whose boundary jumps at t = 3 or that have no basis over Q(t) (a3vwt, utT, vtT, a2vwt, Z2): one Groebner
  basis over Q with t a variable each: 3 s to 6.5 h of Singular over Q; Z2 20 h in all (72 families, 23449 s).
- cut, cvt at the bad points: per unit and prime 35 s (basis of J2), 60-90 s (K''), 1 min Singular + 2-4 min
  python-flint (Lemma S); under 0.5 GB. CERTP for the same statement did not finish in 128 GB.
- nr2wt: 3 min, 1.35 GB. nr3wt: 12 min and 5 GB on the cluster, then 30 s.

## 6. What this says about the structure (heuristic unless marked)

- p-torsion of a boundary scheme is decided at the associated primes of its special fibre (Lemma L1, proved here).
  On this line they are of three kinds: dominating primes (a statement over the DVR A_(p): bases over Q(t), small),
  vertical primes of order 1 (transfer from the order-1 unit of a neighbouring chart), and the rest. In the class
  t = 3 "the rest" was empty in every thick or corner unit tested (CLAIM, two primes).
- Everything special found here at t = 3 lies on a3v = -(2/9) a2v^2: the bad points of cut and cvt (V = -2/9,
  Up^2 = -9/2) and the vertical surface W of nr3wt (y2^2 = -(9/2) y3); presumably also the two-dimensional fibre
  components of a3vwt, utT, vtT that M85 found (not checked). Z2's triple corner has V = -2/(3t) for every t: at t = 3
  it is the same ratio. So the jump at g0 = 2h0 looks like one event: the relation 3 h0 a3v + 2 a2v^2 = 0 (its form
  on g0 = 6; how g0 enters is not known), which holds at one boundary point for generic h0, holds on a surface there.
- The two sheets of the e-divisor that leave B_s at t = 3 land at corner points lying in both u~ and v~ (Lemma S,
  CLAIM), simply ((B1)) and, by `runs/thickn.txt`, transversally to T = 0; the "order jump" of theta = T is exactly
  their arrival. At 27/5 the arrival is
  a double point (not explained).
- A root of a leading coefficient of a basis over Q(t) is not a sign of torsion (nr2wt at 3: flat modulo p).

## 7. New ideas, observations not explained

- (tool, I66/I67) Theorem L in transfer form is a general way to lift a mod-p statement: (T2f) holds at q as soon as
  each associated prime of the special fibre at q lies in a chart or stratum where p-regularity is known. For (i)'s
  Route C: `theorem.md` Sec. 2 item 5.
- (idea) Proposition V on the plane: stratify the associated primes of the special fibre by their image in the
  parameter plane modulo p: dominating (basis over Q(h0, g0), as M83's over Q(t)), over a curve (a line problem of
  the kind solved here), over a point. A certificate polynomial for (T2f) (`theorem.md` Sec. 4 Remark 3) would list
  the curves.
- (idea, I68) Lemma S treats the e-divisor as one scheme across B_s and the corner charts: characteristic
  polynomials over F_p(t) of chart-invariant functions show where its sheets go at every t0 at once.
- (observation) At t0 = 27/5 the bad set of cut is a double point; Lemma D needs a version with O/b of length 2
  (probably the sheet is tangent to T = 0).
- (observation) (alpha) fails at isolated corner points with Q = 0, R != 0 over t0 = 3: Ibar + T has an associated
  prime inside U = 0 there. Harmless here (theta = T works at these points); not explained.
- (observation) The relation 3 h0 a3v + 2 a2v^2 = 0 of Sec. 6; U31 (g0 = 2h0 in several roles) may be this.

## Next steps

1. Referee: `theorem.md` (Sec. 1: an hour; Sec. 3-4: two hours), own transform for `badpts`, `k1c`, `vert`, `vert2`
   (minutes each; `vert` for nr3wt needs 5 GB), a second engine for Lemma S (e.g. Singular's charpoly on the
   matrices, or `work/sheet.py` with a longer limit for Q^2).
2. The remaining classes of the line at 65521, by the same route: cut and cvt at the roots of D other than 3
   (6, 19300 done for cut; 27/5 needs Lemma D for a double point; the two quadratic factors need Lemma S at a place
   of degree 2: a small change of `work/sheet2.py`), crt with theta = T Z at the roots of its D (chart rtT is in
   `sheet2.py`), Z2 at the two roots of its D. A day, workstation. Then the certificate polynomial of (T2f) for
   nr2wt, nr3wt, a2vwt (which t0 have vertical torsion): one saturation each, cluster for nr3wt (5 GB).
3. The three plane probes of `swarm/M85/REVIEW.md` Open ends 3, with what item 3 suggests about their cost:
   - (T1f) of a3vwt with (h0, g0) as variables modulo p: on the line the certificate basis took seconds to a minute
     and Lemma B's quotient a second; expect minutes to hours and tens of GB on the plane (cluster, one job per
     prime). Read it as Lemma B: the bad set is a curve in the plane, not a list of residues.
   - I60's scaling check for one order-1 wt-unit: minutes, workstation.
   - B_s over Q(h0, g0) with a global mod-p test: the basis over Q(t) took 6 s; over Q(h0, g0) one Singular run,
     hours at most (cluster if the coefficients grow). For the global test use Lemma S's form: the multiplication
     matrices over F_p(h0, g0) of the corner charts' invariant coordinates (1 min on the line), whose
     characteristic polynomials give the curves in the plane along which sheets leave B_s and where they land.
   What the line says for the plane: bases over Q with the parameters as variables are needed only where the
   boundary jumps modulo p and no neighbouring chart covers the vertical primes; everywhere else function-field
   bases and mod-p quotients do. I expect the plane's cost to be set by the mod-p family bases with two parameters
   (5 GB and 10 min for nr3wt on the line; M85's referee expects 10-100 times that), not by characteristic 0.
