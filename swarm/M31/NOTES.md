# M31 notes: the finite statement (AX) exactly over Q

**Status (17 Nov 10:10 workstation time; final for this session):**
- PROVED over Q (theorem.md Theorems 1, 1'; four straight-line certificates checked by python-flint AND Singular,
  `verify_iib.sh` -> `runs/verify_iib.txt`): (AX)(ii-b) at stage 9 for ALL complex (h0, g0) with g0 (16 h0 + g0) != 0
  [s0 = 0, n_2 = 0 => s_1 = 0, n_3 = 0]; on the line 16 h0 + g0 = 0: s_1 = 0 => n_3 = 0.
- CLAIM: s_1 = 0 on that line at stage 10 ([1] mod 65521 and msolve char 0); certificate = cluster job LD (ASK posted,
  `cluster/README.md`).
- CLAIM (exact slices by pure stage, msolve mod p + char 0): (i): [1] at stage 10 at 150 random rational points; stage 9
  is a cover of degree 536 with drops on the planes h = s, 4h + 5g = 0, g = 2h, 2h + s = 0; on h0 = 0 already [1] at stage
  9. (ii-a): exactly the linear ideal at stage 10 at 79 points; 338 isolated non-symmetric points at stage 9.
- NOT achieved: (i), (ii-a) for all parameters (no parametric certificate, no generic theorem: the two properness tests
  fail); a better msolve formulation for the cluster (the eliminated core is worse than M25's variables).
- Found on the way: msolve 0.11.0 mod p truncates a leading coefficient >= 2^31 (wrong `[1]` reproduced); `scan_ms.py`.
- TOOLS: `qexp.py` (char-0 exporter, seconds), `slp.py` / `slp_verify.py` / `slp2singular.py` (certificates, two
  checkers), `elim_explore.py`, `slices.py` (stage-pure exact slices, memory-capped), `cmp_m27.py`, `check_dict.py`.

**RESUME HERE:** (1) bulletin: answer to the ASK for job LD (expected `EXACT_PARAMETER_IDENTITY_PASS` twice and
`GCD_IS_H0_POWER`); then Theorem 1 covers all (h0, g0): update theorem.md Sec. 4.2 and result.md. (2) (i) / (ii-a):
either the cluster runs of M25's AX / M27's AXP, or structure: the stage-9 cover of degree 536 and its behaviour at
infinity (four planes), M32's det M criterion. A proof of generic validity from one exact slice needs properness of
the stage-9 cover near a point: toric analysis at infinity (mixed volume 628 against 536: 92 roots at toric infinity).
(3) Rules learnt: one heavy process at a time under a cap (`swarm/sw run`, `msrun.sh`); msolve inputs: coefficients
reduced mod p, coefficient first, no parentheses; never `pkill -f` with a pattern that occurs in the own command line.

## Plan
1. (ii-b) over Q, (h, g) symbolic: independent characteristic-0 exporter (real Cartesian series over Q, no sqrt(-1)),
   cross-check against M27's mod-p system (`ax8_lazy.py --L 9 --n2zero 1`), then eliminate by hand / resultants:
   conditions = s_2 x cofactor; show the cofactors have no common zero with s_2 != 0 for real (h, g), g != 0
   (Bezout identity verified by python-flint; guard loci separately).
2. HomotopyContinuation.jl map of the components of (i), (ii-a) at random complex parameters.
3. Exact statements on (i)/(ii-a) beyond slices (open set / lines / local reducedness).
4. Cluster formulations.

## Log
- 07:50 start, reading.
- 07:58 `qexp.py`: real Cartesian Taylor series over Q (python-flint fmpq_mpoly), adapted variables, c_m (m >= 5) jets
  eliminated with pivots rational * g0 only. (ii-b) raw system at stage 9, (h0, g0) symbolic: 0.7 s, 37 conditions
  <= 587 terms in 19 variables (`runs/iib_L9.json`). `cmp_m27.py`: mod 65521 the raw conditions of every stage 5..9 span
  the same F_p-space as M27/M25's engine conditions at numeric (h0, g0) (ranks 1, 2, 8, 8, 18): the two exporters agree.
- 08:05 `elim_explore.py` (fraction-free linear elimination, pivots in Q[h0, g0]): with the order s1, s2, ni3, s3, ni4,
  nr4, s4, ni5, nr5, s5, ni6, nr6 the ONLY guards are g0, h0, 16 h0 + g0 (M27's order had 8 h0 + g0 and C3 too); what is
  left is n * f_i = 0, n := nr3, with 11 cofactors f_i(h, g, a2, a3, a4, n) of 13..153 terms (`runs/iib_L9_elim.pkl`).
  Two cofactors are linear in (a2, n): f_1 = 16 (6h^2 + 2hg - 3) a2 - 1152 h n + A1, f_4 = 16 (18h^2 - 12hg - 1) a2 + 1152 h n + A4,
  so f_1 + f_4 = 32 d a2 + B with d := 12h^2 - 5hg - 2: on a non-symmetric branch a2, n, a3, a4 are rational functions of
  (h, g) (n = R(h,g)/(1152 d)), and the other cofactors give three coprime polynomials Q1, Q2, Q3 in (h, g) (758, 614,
  1938 characters; degrees (13,8), (12,7), (20,12)). Singular: (Q1, Q2, Q3) is zero-dimensional, vdim 24, ONE primary
  component whose radical is {194625 g^6 + 1556269 g^4 - 1305472 g^2 + 29584 = 0, h = ...(g)} (6 points, 4 of them REAL),
  and d = 0, R = 0 at these points. So in the chart g h (16h+g) d != 0 there is no non-symmetric solution (to certify:
  d^N in (Q1, Q2, Q3)).
  Proof tree for (ii-b): A generic chart g h (16h+g) d != 0; B the conic d = 0; C h = 0 (elimination is linear, nothing
  left: trivial); D the line 16h + g = 0 (needs stage 10; 26 conditions <= 284 terms in (h, a2..a6, s1, n) after linear
  elimination, `runs/iib_A_L10_elim.pkl`).
- 08:15 Certificate machinery: `slp.py` (generator: straight-line derivations e_k = (sum m_j e_j)/guards from the raw
  conditions, pseudo-substitution with bookkeeping), `slp_verify.py` (independent python-flint checker: exact
  multiplication, exact division checked by multiplying back, divisors must be products of declared guards, claims
  compared), `iib_cert.py` (charts). VERIFIED so far: chart C (h0 = 0: s1 = nr3 = ni3 = 0; guards g0) and chart B (conic
  d = 0: g^3 h^3 (16h+g)^3 nr3 in I + (d), (16h+g) s1 in I, ni3 in I_loc + (d); final step from Singular liftstd with
  Rabinowitsch on the 11 cofactors, multipliers <= 826 terms). Chart A: Bezout d^N = sum u_j Q_j has 16000-digit
  coefficients (multiplicity 4 at the six points): looking for a lighter final step (Rabinowitsch on the cofactors
  without the guard d: covers A and B at once).
- 08:20 Singular std over Q on the RAW chart-A system (20 variables): no answer in 300 s; on the reduced line-D system
  (26 conditions, 9 variables, target s1): no answer in 600 s.
- 08:37 **msolve caveat found** (posted as TOOL): msolve 0.11.0 in prime characteristic truncates a LEADING coefficient
  >= 2^31 to 32 bits before normalising (non-leading big coefficients are read correctly). It returned a wrong `[1]`
  for {E1, E2, E3 = E2 - 36 s1 h^2 E1, 1 - t s1 h} (correct: 61-element basis, Singular agrees). Always reduce
  coefficients mod p before writing msolve input; char 0 not affected in my tests.
- 08:30 Second checker `slp2singular.py` (redoes every SLP step in Singular): charts B, C verified by both checkers.
- 08:40 Chart A/B: the 4 polys p_j(a2; h, g) left after eliminating n, a3, a4 generate exactly (h, 16 a2 - 9 g) in
  Q[a2, h, g] (Singular std): no solution on the whole chart g h (16h+g) != 0. Flat Bezout for h has 31 MB of
  multipliers; split instead: A (d != 0): d^3 = sum u_j Q_j in Q[h, g] (minimal power 3; ~10^4-digit coefficients,
  several MB), B (d = 0): small Rabinowitsch certificate. A naive tracked Buchberger (gb_slp.py) swells to 10^5 digits:
  not used.
- 08:42 Line D (16h+g = 0), stage 10: with s1 as a guard, a3..a6 are slaved (pivots h^i s1^j); 18 polys in (a2, n, s1; h)
  remain (18..206 terms); mod 65521 (coefficients reduced!) the ideal with s1 h inverted is [1]; stage <= 9 alone is not;
  a minimal subset is 5 polys {E1 (18 terms), E2 (37), F3 (57) of stage 9; F4 (59), F5 (98) of stage 10}; msolve in
  char 0 on all 18: [1] in 3 s (multi-modular: evidence). Singular std over Q / over Q(h): no answer in 6 min.
- 08:45 Raw systems over Q for the other parts (qexp.py): (ii-a) stage 10, (h, g) symbolic: 8.7 s, 55 conditions <= 4383
  terms (`runs/iia_L10.json`); (i) with ALL THREE parameters symbolic: 30 s, 55 conditions <= 12305 terms, 27 variables
  (`runs/i3_L10.json`). Linear elimination of (ii-a) (2 min): guards g, h, 16h+g only; 26 conditions (398..14069 terms)
  in the unknowns (nr2, ni2, nr3) with a2..a6 (`runs/iia_L10_elim.pkl`). Slice (1,6,1) of (i): 19 conditions in 5
  unknowns (s1, s2, nr2, ni2, nr3), degrees 5..13 (1 of stage 8, 6 of stage 9, 12 of stage 10).
- 08:52 Chart A certificate (7.9 MB; d^4 n in the ideal) generated in 270 s; verified by slp_verify.py (python-flint) and
  slp2singular.py (Singular, 60 s). xz-compressed and split into two parts in `cert/` (git limit 2 MB per file).
  `verify_iib.sh`: regenerates the raw dumps (identical), runs both checkers on A, B, C: all verified.
  theorem.md written (Sections 1-4).
- 08:56 (i) with (h, g, s) symbolic: `elim_explore.py runs/i3_L10.json --with-a --high-first` (150 s, < 3 GB): guards
  g, s, h, 16h+g+8s, 32h+g+16s, 48h+g+24s; core = 20 conditions (1 of stage 8: 1895 terms; 6 of stage 9: <= 35775 terms;
  13 of stage 10: <= 111103 terms) in (a2, nr2, ni2, nr3, ni3). Saved as text (`runs/i3_L10_elimA.txt`).

## Properness (idea, to be checked)
E := {p : the system has a solution} is only constructible, so one empty exact slice proves nothing about other p.
But if the x-top forms (weighted) of the core polys at p0 have no common non-trivial zero, the weighted projective
closure has empty fibre over p0, and by properness of the projection E lies in a proper Zariski-closed set avoiding p0:
generic validity (an open dense set of parameters) would follow from ONE exact slice + one top-form computation.
Needs: the symbolic core (to know the generic top degrees), a weight vector for which the top forms are non-degenerate.

## Log (continued)
- 09:02 Properness test for the (i) core (`proper_i.py`, `proper_search.py`): with x = (a2, nr2, ni2, nr3, ni3) the top
  forms are pure powers of nr2 for the standard and the dilation weights, and NO weight vector in {1..4}^5 gives top
  forms with only the trivial zero (mod 32003 dimension test at (1,6,1)). So a single weighted projective closure does
  not show properness; a toric / tropical analysis would be needed (not done). Reason for the nr2 powers: the stage-5
  condition is (16h+g+8s) s1 + 8 s a2 - 32 nr2^2 + (16h+2g+16s) ni2 + ... = 0 (no ni2^2).
- 09:06 Slice (1,6,1) of (i) with the core (`core_ms.py`, msolve with coefficients reduced): stage <= 9: vdim 535 (as M32),
  all stages: [1] mod 65521 and in char 0, 0.1 s each. HC.jl (`hc_i_slice.jl`): polyhedral start 2080 paths, finds only
  396 of the 535 (solutions of norm up to 1e6: badly scaled in these coordinates): for these systems exact slices are
  cheaper and more reliable than homotopy continuation. Mixed volumes of the square subsystems of the stage-9 core:
  332..838, none equal to 535 (`hc_mv.jl`): the BKK bound is not attained, no cheap properness from Bernstein.
- 09:10 Line (h, g, s) = (1, 6, tau) of (i), core with one parameter: 20 polys of 247..4022 terms in 6 variables
  (`core_line.py`); msolve -e 5 (elimination order) exceeded 2.3 GB after 4 min (stopped); Rabinowitsch form running.
- 09:12 Line D of (ii-b): Singular liftstd over Q(h0) on the minimal subset {E1, E2, F3, F4, F5} + (1 - tt s1), two
  variable orders, in the background on cores 4, 5 (`lineD_lift.py`, runs/lineD_{A,B}.out; up to 3.9 h, 3 GB cap).
- 09:18 CORRECTION of stage labels: `elim_explore.py` did not relabel a condition that receives a substitution from a
  higher-stage pivot; fixed (and `slices.py` does stage-pure passes). Pure stage-9 statistics (slices.py, msolve mod
  65521 + Singular on the leading monomials): (i): 5 unknowns (s1, s2, nr2, ni2, nr3), stage 9 is zero-dimensional of
  degree 536 at generic points (535 at (1,6,1) and (1,3,1) [h = s], 534 at points with 2h + s = 0, ...: solutions go to
  infinity on parameter hypersurfaces), stage 10: [1] (mod p and msolve char 0) at every point tried. (ii-a) at (1,6):
  stage 9 = symmetric component + 338 isolated non-symmetric solutions (331, 337 at other points); stage 10: exactly the
  linear ideal (s1, nr2, nr3). Sweeps running: runs/sweep_i_s11.txt, runs/sweep_iia_s12.txt.
  The eliminating polynomial of the 535 points at (1,6,1) (msolve -P 2 over Q, 52 s; coefficients of 5177 digits) is
  irreducible over Q (`param_factor.py`): one Galois orbit, no decomposition to exploit.
- 09:20 Line (1,6,tau) of (i) with the core: all 20 polys: msolve killed at 2.8 GB after 6 min; subset of 7: running.
  M25's own variables did an s-line in 650 MB: the fully eliminated core is NOT a better msolve input.
- 09:22 Line D: the Singular liftstd over Q(h0) ran out of the 3 GB cap after 8 min (both orders): cluster job.
  Chart D2 (line 16h+g = 0 with the hypothesis s1 = 0): h0^5 nr3 and ni3 in the ideal at stage 9: certificate
  `cert/cert_iib_D2.slp` verified by both checkers. So on the line only s1 = 0 (stage 10) is missing.
- 09:27 MEMORY INCIDENT (orchestrator's message): the two sweep processes `slices.py i 150 11` and `slices.py iia 150 12`
  ran outside `swarm/sw` and grew to 4.8 GB and 3.0 GB (a long-lived python-flint process leaks about 40 MB per point).
  Stopped both at once (the (i) sweep had just finished its 150 points; (ii-a) stopped after 79). Rule from now on: one
  heavy process at a time, under a cap (`swarm/sw run`, or an RSS watchdog for msolve). `slices.py` now runs every point
  in a short-lived subprocess capped at 2.5 GB.
- 09:28 Sweep results (pure stages; msolve mod 65521 with reduced coefficients, and msolve char 0):
  (i), 150 random rational (h, g, s) (numerators -12..12, denominators 1..4): stage 10 = [1] at ALL 150 mod p and ALL 150
  in char 0. Stage 9: zero-dimensional of degree 536 at 142 points; the drops are exactly on four planes:
  h = s (-1), 4h + 5g = 0 (-1), g = 2h (-2), 2h + s = 0 (-2), additive at intersections ((-2,-4,-2): 533).
  (ii-a), 79 random rational (h, g): stage 10: the ideal is exactly the linear ideal of the symmetric jets, the part with
  nr2 != 0 is [1] at all 79 (mod p and char 0); stage 9: non-symmetric part zero-dimensional of degree 338 at 75 points,
  337 on g = h (3 points), 331 at (1, 3).  Logs: runs/sweep_i_s11.txt, runs/sweep_iia_s12.txt.
- 09:26 Mixed volume of the pure stage-9 square system of (i) (5 polys of degrees 6, 8, 5, 7, 9 in (s1, s2, nr2, nr3, ni2),
  all with constant terms): 628 > 536 (`hc_mv9.jl`, two points): the BKK bound is not attained, so Bernstein's theorem
  gives no properness; 92 solutions are structurally at toric infinity.
- 09:30 Cluster job LD prepared (`cluster/README.md`, `lineD_gen.py`, `lineD_verify.py`, `lineD_gcd.py`): parameter lift
  over Q(h0) for the line 16h+g = 0, two variable orders, verifier tested on a toy system. ASK to post.
- 09:33 `check_dict.py`: independent exact check of the meaning of the adapted variables (random non-solution data, 5 sets):
  W = 2 k g b^6, b u0.e_perp = +a, b S_u(e_x, e_perp) = +s (the strain identity (E0) is kinematic), u_y + i u_z = m. ALL OK.
- 09:33 `scan_ms.py`: of the 481 msolve inputs in the repository, prime-characteristic inputs with a coefficient >= 2^31
  (possibly hit by the msolve defect if it is a leading coefficient) exist only in X13/runs (5 files, <= 41 bits) and
  X30/runs (17 files, <= 201 bits; X30 found the 2^63 caveat itself). Inputs kept only on the cluster were not scanned.
- 09:38 NEW: on the plane h0 = 0 (umbilic crossing) part (i) is already decided at STAGE 9: slices (0,6,1), (0,-3,5/2),
  (0,2,-7): stage 7: dim 4 degree 9; stage 8: dim 4 degree 62; stage 9: [1] (mod 65521; `stage_unit.py`). (Generic
  points: nothing before stage 9, 536 points at stage 9, [1] at stage 10.) Parametric (g0, s0) system at h0 = 0, stage
  9, over Q: `qexp.py --L 9 --h0 0 --s0 sym` (1.2 s) + `elim_explore.py --with-a --high-first` (2 s): guards g, s, g+8s,
  g+16s, g+24s; 21 conditions (73..6161 terms) in 10 unknowns (a2, a3, nr2..nr5, ni2..ni5); non-parameter pivots are
  32 nr2 + 1, 24 nr2 + 1, nr2 times powers of g + 8s. msolve mod 65521 with the guard (13 variables) running under a
  2.8 GB watchdog (`ms_from_elim.py`, `msrun.sh`).
- 09:40 (times above are workstation times, calibrated against the bulletin.) BUG in my own line test: `core_line.py`
  wrote the Rabinowitsch guard with parentheses, which msolve does not parse (and ORCH/M35 found: a number that is not
  the first factor of a monomial is dropped). The two line runs of 09:10 / 09:20 were therefore invalid inputs; rerun
  with the guard expanded (below). All other msolve inputs of this lane had expanded polynomials with the coefficient
  first. Singular std on the 43 polynomials of the structured line-D reduction (`lineD_struct.py`, Q[n, s1, h0]): no
  answer in 900 s. On h0 = 0 the two 73-term conditions are dependent (C8 = nr2 C7): no linear shortcut there.
- 09:50 Line (1,6,s) of (i) with the eliminated core, correct guard: msolve killed at 2.85 GB after 550 s (conclusion as before).
  Exporter cross-check refined: at numeric (h0, g0) the per-stage spans of qexp and of M27's engine differ (multiples of
  lower-stage conditions) but the IDEALS coincide (mutual membership, Singular mod 65521, (ii-b) stage 9 at (3,5));
  `cmp_self.py`: numeric export = symbolic export specialised. `cmp_m27.py` now compares reduced Groebner bases (msolve).
- 10:00 h0 = 0 again: (ii-a) is ALSO decided at stage 9 there: slices (0, 6), (0, -5/2): non-symmetric part [1] at stage 9.
  One-parameter system ((ii-a), h0 = 0, g0 symbolic, stage 9): 24 conditions <= 625 terms in (s1..s4, nr2..nr6; a2..a5; g0)
  after eliminating the ni_j (pivots powers of g0); msolve with target nr2: killed at 2.9 GB after 4 min; with pivots in
  Q[g0, nr2] (guards nr2, 16nr2+1, 32nr2+1, 40nr2+1): 7 conditions (179..1790 terms) in (a2, nr2, ni2, ni3, ni5; g0):
  msolve running under the watchdog.
- 10:12 The reduced (ii-a) core at h0 = 0 (7 conditions): msolve killed at 2.86 GB after 249 s. No local decision of the
  parametric h0 = 0 systems: added as optional cluster job H9 (stage 9; generators tested, seconds). Final
  `verify_iib.sh` rerun (with chart D2) -> runs/verify_iib.txt.
