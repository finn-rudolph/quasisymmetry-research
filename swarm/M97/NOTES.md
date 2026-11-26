Last updated 2026-11-26 14:09 by M97 (Claude Opus 5.5)

# M97 notes (target lane: Z_0 mod 65521, 65519)

Status: ENDED 14:09 (stop criterion met). Z_0 `[1]` at 65521 (Z0_w2 and F1F2_w2, two builds) and 65519 (F1F2_w2),
cluster 13:40-13:57; logs checked (input hashes, -g 1 -l 44). result.md written. Pending only: Z0CEN census (15
jobs, extra evidence). Z0C F1 OOM at 128G (not resubmitted). Slice checks after the answer: line h = 3 at 65519
(no zero of F1..F4 at 2311 points; F1F2 [1]); positive control mod 101 h = 11 (runs/posctl_p101_h11.txt).

## RESUME HERE (12:40; superseded by the status above)

Pending requests (`swarm/sw jobs M97`; README sections of the same names):
- **Z0P** (deliverable, DRL): Z0 65521 resubmitted at 380G (30607764). OOM at 128G in weighted degree 18 (matrices to
  2.6M x 3.5M): Z0 65521 (30604473), F1F2 65521 (30604474), Z0 65519 (30604493). F1F2 65519 (30604494) status: see jobs.
- **Z0W** (weighted x2, 30604475/76/95/96 at 128G): at 12:20 at degrees 20-22 with 0.5-1.0M-row matrices (further
  than DRL). My ranking for 380G slots (README "Scheduling"): Z0_w2 and Z0 at 65521, then the 65519 twin of the better
  form, F1F2 forms last.
- **Z0C**: F1 at 65521 (30604499; solve mode, then eval_s1.py: F2..F4 on S1 = C n {F1 = 0}; a complete second route).
  L 65521 done (vdim 3605). L/F1 at 65519 and V at both primes wait for the orchestrator (after M93's gate).
- **Z0CEN** (15 census jobs, p = 101..173, 30608614-23, 30608630-34; 2-5 h each): every h0 in F_p, s over the closure.

What each answer changes / what to do:
- `[1]` for Z0 or Z0_w2 (or F1F2 forms) at BOTH primes: Z_0 mod p on h s kappa_6 != 0 (CLAIM; with h = 0 vacuous,
  runs/h0.txt). Then write result.md (deliverable met; the implication to (AX0)(i) stage 10 on h s g_1 != 0), sync
  CLAIM, stop. One prime only: ask for the twin at once.
- Z0C F1 finishes: eval_s1.py's last lines in the job log. "all four: 0" = Z_0 at 65521 by the zero-dimensional
  route; then request F1 at 65519 (README Z0C) if the planes are still open. A point with F1 = F2 = F3 = F4 = 0:
  candidate; verify it in a second engine (model J for the jet: modelJ_line.py at its h; jetF if real), check F5.
- Census: "all four: 0" at all 15 primes = K54 evidence; single zeros at the expected rate are the control.
- Planes and F1 all fail at 380G: record sizes (degree reached, matrix sizes, memory) as the K-entry; next
  formulations in result.md Next steps (trace/line certificate route K67; chart splitting).

## Done (evidence; files)
- core_struct.py: the 6-equation core (e3_1, e3_2, e3_3, e4_2, e4_4, hh, ss) has no weighted grading. Guard h s is
  needed (runs/guard_test.txt: the divided core has positive-dimensional spurious components on h = 0 and s = 0).
- Inputs: gen_z0.py (byte-identical to the prior check's; hashes cluster/z0_inputs.sha256; cluster Z0GEN all OK),
  eval_s1.py, z0_census.py (agrees with the prior's orbit-based z0_lines.py at p = 101, runs/census_test_p101.txt).
- Line calibration (runs/calib_line_h3.txt): h = 3 line [1] in 14 s/1 GB (DRL), 8 s/1.5 GB (x2); x3, x4 and M61's
  wsearch vectors no better than x2.
- **h = 0** (runs/h0.txt, z0_h0.py; CLAIM mod 65521 and 65519): no (AX0) stage-9 jet with h = 0, s kappa_6 != 0 in
  M40's model (e3_3 promoted: guard loci e3_3 = 0, 1/8 (kappa_6 = 0), 1/24, 1/32; all charts [1], exact -l 2;
  controls without guards positive-dimensional; all 100 fibres mod 101 empty). Z_0 on h = 0 holds vacuously.
- **U35** (u35.py, u35b.py; runs/u35_*.txt, runs/u35b_*.txt; exact identities mod 65521 and 65519 with the same
  small integer coefficients): M40's stage-10 rows are affine in levels 6-8 and free of level 9; with kappa_6 k(g) =
  kappa_6 k0 - 30 g k1 + 3 h g kappa_6 e8_3:
    kappa_6 d_k(g) R = O(g^2) for R = x z^5, x y z^4, x y^2 z^3, x^3 y z^2, x y^3 z^2, x y^4 z;
    kappa_6 d_k(g) [x^3 z^3] = 400 g P3 + O(g^2), P3 = -(1/4) E_5(0,1,0)|g=0, and on the variety
      P3 = g (e3_1 h + 5 e3_2 h - 18 e3_0 s - e3_3 - g s) (from E_5(0,1,0) = -4 P3 + 4 g (...), exact);
    kappa_6 d_k(g) [x^3 y^2 z] = 3600 g P5 + O(g^2), P5 = (h - s) L^2 + 2 (3 e3_0 - e3_2) L - h L - e4_0 + e4_1,
      L = 2 e3_3 + h^2 (P5 != 0 at all 2311 points of the curve over h = 3);
    kappa_6 d_k(g) [x^5 z] = (7/5) kappa_6^2 + O(g) (SB's row, read by no l_i).
  So kappa_6 dF_i . k(g) = O(g^2) on the stage-9 variety for i = 1..4 (F1, F2 identically; F3, F4 through P3), and
  M99's rho = 3600 P5 / kappa_6 at g = 0 (U36's "why one row" and rho's closed form).
- **kappa_6 at the ends** (kap6_ends.py, runs/kap6_ends.txt; numerical float64): the class-3 end 36387- has
  kappa_6 -> 37.64 (relative size 0.16; e5_1 ~ 1/g): the hypothesis "class 3 = kappa_6 -> 0" is FALSE there; its
  small sigma_13/sigma_1 comes from |e5_1| ~ 6e4 in sigma_1. The two stalled class-1 half-arcs 45067-, 42487- (one
  wall point (0.7065, 0.4711), two sides) have kappa_6 = 25.52 g to 4 digits on |g| in [1.86, 2.0]e-3: kappa_6 -> 0
  there, so they are (AX0_2) ends, outside Z_0. 46991+: kappa_6 ~ -230 g (-> 0); 24883-, 79466-: kappa_6 falls like
  g^0.6 with s drifting (inconclusive); 36907-: kappa_6 crosses 0 near |g| = 5e-4; 35028+, 70716+: no trend.
- **Second engines.** Curve: M48's model J on h = 3 and h = 7 mod 65521: 2311 points each, and the eliminants in s
  equal M40's exactly (runs/modelJ_lines.txt). Functions: at 14 Krawczyk-certified real (AX0) jets (13 new from
  ax0cert.py on class-1 ends, runs/ax0/; 4 ends failed Krawczyk), F1..F4 of M40's engine (over Q, g = 0) = M94's
  jetF to <= 3.7e-9 relative; kappa_6 = 30 g'(x0) to 10 digits at all 14 (runs/ax0_qcheck.txt).
- Cluster L control 65521: vdim 3605 (points of the curve on a generic line), 807 s, 74 GB at 16 threads.

## Observations to carry
- rho = 41.3638 at 40863- and 41.3619 at 73837- (different (h, s)): agreement 5e-5, unexplained (coincidence?).
- q + 4hs = -1.0e-5 at 50437- and 2.8e-5 at 73837- (near M96's V = {q + 4hs = 0}); U37.
- The generic-line control cost 74 GB where an h-line costs 3.7 GB: the h-direction cover (2311 sheets) is the cheap
  one; any plane formulation should keep s with the unknowns.
