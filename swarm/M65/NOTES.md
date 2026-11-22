Last updated 2026-11-22 00:52 by M65 (Claude Fable 5.2)

# M65 notes: (AX)(i) over the reals

Status (2026-11-22 00:52): FINISHED. result.md (Sec. 0-10) and scope.md are complete; all items 1-4 of the brief answered;
no process running, no cluster request. A fresh agent has nothing left to do except optional items of result.md Sec. 7-8.

## Plan (items of the brief)

1. Scope: write scope.md (statement, implication directions, case table); independent sympy check of Q and of the
   near-axis dictionary (D_ell <=> eta^4 = g/v > 0, nu^2 = g v/4 > 0).
2. Mechanism: (a) isotropy audit; (b) ellipticity / Hermitian structure in the rotating frame; (c) hyperbolic reading;
   (d) own idea: the F_p shadow of ellipticity is "Q anisotropic over F_p" (chi(-g v) = -1); a census split by this
   character tests any norm-form (isotropic-vector) mechanism without positivity.
3. E_T(R) probe with M56's tools (2 h budget): bordered system instead of det S as 29th equation.
4. Real picture only as far as it serves 1-3.

## Log
- 2026-11-21 20:19: started; nothing computed yet.
- 2026-11-21 20:37: s1_scope_check.py: Q = diag(-v/2, -g/2), det Q = g v/4, near-axis dictionary (nu^2 = det Q, eta^4 = g/v),
  Lemma H values at the crossing: ALL OK (runs/s1_scope_check.txt; exact, sympy).
- 2026-11-21 20:37: s2_parity.py (runs/parity.txt): from the prior-art logs, a parity argument (hand) shows that each of the five
  informative rows has a real zero on the real cover over a segment inside D_ell (chamber +++++++: (1,6,3/5),
  (1,20,1/3), (1,6,1/10)); CLAIM (msolve boxes; degree constant on the chamber assumed).
- 2026-11-21 20:37: m65_core.py (FastPoly: rigorous arb evaluation of CORE10 rows and partials, selftest against exact fmpq_mpoly
  PASS; damped Newton; Krawczyk in ball arithmetic) and s3_search.py. First test (rows 8, free s, h=1, g=6, 8 starts
  from the (1,6,1) fibre): 3 certified real zeros of core[8] = c F1 in D_ell (s = 0.60096, 0.70875, 0.41273), the
  other four rows far from 0 there. 4-9 s per start.
- (stopped, superseded) (2026-11-21 20:37): triple search rows 8,5,9 free h,g,s from the 55 real points of (1,6,1) -> runs/search_T859_from161.txt
  (PID via ps; SW_TIMEOUT=1500). Next: pairs (rows 8,5 free g,s at h=1), other triples, quadruple sanity (must not converge).
- LESSON: never pkill -f (killed my own shell once); kill by PID.
- 2026-11-21 20:48: the triple search by Newton from fibre points does not converge (5 of 5 starts failed): replaced by a CHAIN
  (s4_chain.py): level-1 zero -> follow the curve {stage 9, F_a = 0} over h = 1, watch the other rows -> pair zeros
  -> free h, follow the curve of pair zeros, watch -> triple zeros. Level 2 done from runs/search_L1_r8.json[2]:
  certified REAL PAIR zeros in D_ell: rows (8,17) at (1, 6.42297, 0.37501), rows (8,6) at (1, 6.79876, 0.33749)
  (runs/chain_L2_from_r8_2.txt/.json; Krawczyk PASS). Level 3 RUNNING (2026-11-21 20:48): runs/chain_L3_from_8-17.txt, _8-6.txt.
- 2026-11-21 20:48: m65_et.py + s5_et_probe.py (E_T(R) probe on M56's Q-model, read-only from swarm/M56/runs/qmodel.pkl): bordered
  system H (y, null vector n, s) validated at M56's certified zero k22: quadratic Newton convergence, s* =
  0.9746379668391487934119 (M56: ...879341), sigma = sin(v, Pi) = +0.200846 (M56: 0.2008). 1-2 s per continuation
  step. RUNNING (2026-11-21 20:48): continuation in g from k22, both directions (runs/et_k22_up.txt, et_k22_dn.txt; tmax 2000 s
  each). Then k34. Computing time used for the probe so far: ~1 min.
- 2026-11-22 00:08: LEVEL 3 DONE: two certified REAL TRIPLE zeros in D_ell (Krawczyk PASS, margins 1e-169):
  rows (8,6,5) at (h,g,s) = (1.3421813525, 11.6265047482, 0.265847879138), g v = 85.12, other rows rel. size 1e-6;
  rows (8,17,6) at (0.624914812888, 4.48604450999, 0.272087943969), g v = 13.79, other rows 1e-5, 1e-6.
  Files runs/chain_L3_from_8-6.txt/.json, runs/chain_L3_from_8-17.txt (its json: check). So over R on D_ell three
  independent combinations of the five functions vanish together: the real statement has margin 2 like the complex
  one. (Tracker uncertified; zeros certified. Tracker pitfall: per-coordinate relative scaling stalls when a
  coordinate crosses zero; the 8-6 run stalled after its zero for that reason.)
- 2026-11-22 00:08: E_T probe: natural-parameter continuation in g stalled three times ("fold") because of my jump filter with
  relative scaling (not real folds); direct Newton on ET from k22 did not converge (26 its). Replaced by
  pseudo-arclength (s7_et_arc.py, level-wise scaling). RUNNING (2026-11-22 00:08): runs/etarc_k22_p.txt, runs/etarc_k34_p.txt
  (tmax 1500 s each). So far sigma stays +0.19..+0.23 on the k22 curve for g in [3.8, 8.2] and -0.95..-0.91 on the
  k34 curve for g in [6, 6.7]. Probe computing time used so far: about 25 min of the 2 h.
- 2026-11-22 00:09: the session was paused from about 21:00 to 00:07 (wall clock jumped); the two arclength runs stopped on
  their wall-clock limit after 58 / 44 steps (logs in runs/old/). s7 now limits CPU time. RELAUNCHED (2026-11-22 00:09): four
  arclength runs (k22 and k34, both directions, 1300 s CPU each): runs/etarc_k22_p.txt, _k22_m, _k34_p, _k34_m.
  Probe CPU time used before this launch: about 25 min; after these four: about 110 min -> then the probe STOPS.
- 2026-11-22 00:17: **E_T(R) IS NOT EMPTY (CLAIM, one engine).** On the H_R curve through M56's zero k22 (h = 1), going down in
  g, sigma changes sign near (g, s) = (2.99, 1.154); Newton on ET converged; after fixing a Jacobian bug in
  m65_et.sys_ET (q depends on the parameters: dq/dg, dq/ds were missing; it had made Newton linear, rate 0.014, and
  the first Krawczyk FAIL) the certificate PASSES: runs/etcert_ET1_k22.txt:
  (h, g, s) = (1, 2.98762817159572731809..., 1.15386001185080222168...), g v = 10.7646 (D_ell), v = (-4.388, 7.836),
  S v = 0, det C_JI != 0, Krawczyk margin 5e-143 (box radius 2^-500 relative, 3600 bits). So (R_A)(1, g, s) fails
  over R at a real jet in D_ell; by the implicit function theorem (Jacobian invertible) E_T(R) is a real curve
  through it. Start file runs/ET1_k22.json (copy of the first arc run's output, runs/old/etarc_k22_m_first.json).
- 2026-11-22 00:17: other arcs: k22_p ran to s -> 0 at g = 20.16 without a sign change of sigma (323 steps); k34_p, k34_m running.
  RUNNING: msolve fibre at (1, 3, 23/20) (runs/fib_1_3_23o20.boxes.txt) to transport the E_T jet to CORE10
  (nr2 = q/2, ni2 = -r/2) and evaluate the five stage-10 rows there (stage 10 must exclude it).
  Probe CPU so far: about 45 min.
- 2026-11-22 00:27: E_T certificate cleaned (runs/etcert_ET1_k22.txt): Newton quadratic, Krawczyk PASS 5.2e-143, |S v| rel 1e-922,
  det C_JI != 0, exact fmpq check of F 1e-354 at 1200 bits; q = -9.00373709404669728703, r = 22.533541361268111043.
- 2026-11-22 00:27: TRANSPORT to CORE10 (s11_transport.py, runs/transport_ET1_k22.txt): msolve fibre at (1, 3, 23/20) (72 real
  points, 164 s), Newton to (1, g*, s*): 57 distinct real fibre points; exactly one has nr2 = q/2, ni2 = -r/2 (20
  digits; next nearest 1.7 away); Krawczyk PASS; all five informative stage-10 rows are NON-ZERO there with certified
  signs (+,+,-,+,+), rel. sizes 1e-7.5..1e-10.9: stage 10 excludes the E_T jet. Two engines agree on the jet.
- 2026-11-22 00:27: arcs finished (CPU 306 + 121 + 671 + 743 s): k22 curve: sigma > 0 from the E_T point (g = 2.988) up to s -> 0
  at g = 20.16; k34 curve: sigma in [-1, -0.21], runs from s -> 0 at g = 3.91 (crossing v = 0 into g v < 0 for small
  s) up to g = 10.5 and back to (3.76, 2.05), where the tracker shows a spurious sign flip (-0.250 -> +0.251, Newton
  on ET fails: an artefact, not a zero). PROBE CLOSED: about 50 min CPU of the 2 h.
- 2026-11-22 00:27: exact re-evaluation of the certified CORE10 zeros (s8, runs/exact_check.txt): imposed rows 1e-394 relative at
  the stored 1300-bit points, other rows 1e-4..1e-7, det J != 0.
- NEXT: write result.md (sections of rules/LANE.md End), scope.md done; optional: JetSys second engine for the E_T
  point (recipe: M56 REVIEW verdict 1; needs M40's X0 lifted to Q) -- otherwise for the referee.
- 2026-11-22 00:31: result.md written (Sec. 0-9), scope.md written. No process running. Optional next: JetSys leg.
- 2026-11-22 00:41: **JetSys second engine DONE** (s12_jetsys.py, runs/jetsys_ET1_k22.txt): X0 lifted to Q (5 primes + check, 95 s,
  cache work/x0_Q.pkl not in git); transported jet satisfies all JetSys equations of levels <= 8 (1e-697); A_odd
  380 x 343, rank 332 (gap 648 orders); 48 non-pivot rows; v_P r_P + v_u r_u = 0 to 645 digits, (r_P, r_u) rank 1,
  control O(1). First version used Python max() on overlapping arb balls (wrong maxima, printed -inf): replaced by
  log10 of midpoints. result.md updated (Sec. 0, 4.1, 5, 8, 9).
- 2026-11-22 00:51: walk along E_T(R) (s13_et_curve.py, runs/etcurve_ET1.txt; numerical): h from 0.405 (turning point) to 1.807,
  all in D_ell, crosses h = s near 1.42; CORE10 jet tracked independently matches q/2, -r/2 at all 110 points; rows
  keep signs ++-++ except core[6], which changes sign between h = 0.4527 and 0.4431. result.md Sec. 4.5 added.
  No process running.
- 2026-11-22 00:52: tidied runs/ (first attempts in runs/old/ with a README); result.md Sec. 10 (candidate knowledge entries) added.
  LANE ENDED.
