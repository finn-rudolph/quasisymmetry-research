Last updated 2026-11-23 08:25 by the prior-art checker of M76 (Claude Opus 5.5)

# M76 prior-art check: the v_s0 = 0 half of J11, exactly (I49, I50)

Question as agreed (orchestrator and user, 23 Nov; `rounds/R10/IDEAS.md` I49, I50; `swarm/M75/REVIEW.md` Open ends 2,
3 and the Addendum): finish the v_s0 = 0 half of J11 exactly. Known: f835a25f (ACCEPTED, exact: injective at every
background off a curve d(r, z) = 0 of X41's chart; `swarm/M75/theorem.md` Prop. 2, method K77); 5dcb6653 (CLAIM, two
primes, every (h0, g0) with g0 != 0, since M75/LEAVES); the five lines g0/h0 = -16, -8, 2, 8 and h0 = 0 (CLAIM, two
primes, X41's line reductions `swarm/X41/runs/guard11_<line>.json.gz`). Wanted: the five lines exactly (Prop. 2's
criterion adapted to each line, then the exceptional parameter values by Singular over Q) and the curve d = 0 (its
components, then a one-parameter problem on each).

## Closest earlier attempts

- **M75** (round 10, Fable; `swarm/M75/theorem.md`, `result.md` Sec. 1, `NOTES.md`; refereed `swarm/M75/REVIEW.md`):
  the linearisation N(r, z, A2) Y = 0 (51 x 29, rank 24 = 21 + 3), Prop. 1 (row-space criterion), Prop. 2 (eight
  fraction-free eliminations with recorded contents, gcds, Gauss and Bezout; `macelim.py`, `generic_verify.py`).
  d is not computed. Over Q also: five rational points, kernels (0, 0, v_nr3), h0 = 0 with v_ni2 = 0 (Singular std,
  seconds). Unfinished over Q: h0 = 0 chart v_ni2 = 1 (1300 s cap), the chart (0, 1, *) (1200 s), the linearised
  system over Q(r, z) (1100 s). The five lines: [1] mod 65521 and 65519 with tau symbolic in 0.1-1.7 s (`guardii2.py`,
  `runs/guardii2_lines.txt`).
- **M75's referee** (`swarm/M75/review/`): own construction of N, Singular module std over Q[A2] at ten rational
  (r, z), among them points of the two common A2-free cylinders r + 4 = 0 and 18 r^2 - 30 r - z + 16 = 0 (so the
  failure set of Prop. 1 has dimension <= 1); on the five lines the criterion holds generically (`line_rank.txt`:
  rank N - rank N_hi = number of low unknowns: 2 on h0 = 0, 3 on -16, -8, 8, 4 on g0 = 2h0); a module std over
  Q[tau, a2] on h0 = 0 gave no answer in 600 s (`line_lin.py`).
- **M75/LEAVES** (cluster; `swarm/M75/REVIEW.md` Addendum): the whole chart with U1 = 1 from the stage <= 10 rows is
  [1] mod 65521 and 65519 in 3-4 min (16 threads, 2.3 GB). CLAIM only; a mod-p [1] does not lift to Q without a
  certificate or properness (K75).
- **X41** (`swarm/X41/guard_reductions.md`): the five line reductions (pivots rational multiples of powers of tau,
  the whole punctured line, 17 s for all five); read by X41's referee in logic only, so results on them are "accepted
  in outline" unless a line reduction is replayed from qexp's J (`swarm/M75/REVIEW.md` Open ends 2). The tail
  -8 e_s7 + e_ni8 on h0 = 0 is an exact identity (`guard_tail_check.py`). X41 turn 1: a left inverse at (1, 6).
- Knowledge: K77 (the method; "sufficient only: the special hypersurface needs other methods"), K75 (finite models
  over Z_(p), properness: how a mod-p statement becomes exact), K65 (one-parameter certificates over Q), K20, K33.
  `knowledge/attempts.md`, (AX)(i), the M75 line. Nobody has computed d, the exceptional values on a line, or the
  components of the curve.

## What is new

The question itself is the open remainder (I49, I50); no earlier attempt at it. New from this check (below): the
size of the exceptional sets depends on the pivot strategy, and with M75's strategy they are large artefacts.

## Cheapest decisive first test (run 07:30-08:25; cores 4-7, at most 1.6 GB; scripts and logs in `prior/`)

1. **K77 on a line** (`prior/linelim.py`: N over Q[tau, A2] from X41's line reduction, s0 dropped; M75's
   eliminations; content factors; exact gcds over Q; candidate exceptional tau mod 65521 as the union over the factors
   phi of elimination 1 of gcd_k prod_psi Res_A2(phi, psi); at each F_p-point common to all eliminations, Prop. 1 by
   ranks). g0 = -16 h0, M75's pivot rule (seeds 0, 11, 12, 13, two U-orders, three u_m: 24 eliminations, 0.2-0.4 s
   each): every last row is e_u, no common factor at all (neither tau-only nor A2-dependent), so injectivity at every
   background for all but finitely many tau (exact, relative to X41's line reduction). But the candidate exceptional
   set is large: degree **3322** in tau (squarefree, mod p), with **32 F_p-points (tau, A2) common to all eliminations**
   over 20 F_p-rational tau; at **all 32, Prop. 1 holds** (rank N = 24, rank N_hi = 21, every e_u in the row space)
   (`prior/linelim_g_m16.txt`, 28 s). So these are common zeros of the pivot contents, not failures.
2. **Random pivot rows** (seeds 101-104: random row among all candidates; 24-70 s per elimination): on the same line
   for u_m = nr2 the candidate exceptional set drops to **degree 8** (F_p-factor degrees 1, 1, 1, 1, 1, 1, 2) and
   **no F_p-point is common to all eight eliminations** (`prior/linelim_g_m16_rand.txt`; the run stopped at my 600 s
   cap during u_m = nr3). The artefacts come from M75's rule "pivot = one of the 3-6 smallest candidate rows", which
   all of M75's eliminations share.
3. **The chart's curve, mod p** (`prior/curve_slice.py`, `prior/curve_points.py`, `prior/contents.py`): for U1 and
   M75's eight eliminations, the common bad set outside the two cylinders has a one-dimensional part: on random
   slices r = r0 one component projects to a z-polynomial of degree **54** (irreducible over F_65521 on one slice),
   plus pieces inside A2-free cylinders. It persists with 16 further eliminations of the same pivot rule (24 in all).
   At all 120 F_p-points found on it (four slices), Prop. 1 holds (rank 24 / 21, all e_Um in the row space)
   (`prior/curvepts_m1_p65521.txt`, `prior/curvepts_m1_all_p65521.txt`). With random pivot rows on the chart
   (`prior/macelim_rand.py`, seeds 101-104) one elimination takes 2.5-3 min instead of 3 s and leaves 47-51 content
   factors (up to 43 with A2, total degree up to 59, A2-degree up to 16); my run stopped at its 1000 s cap after six of
   eight eliminations, so whether random pivots remove the degree-54 curve is **not measured** (unfinished;
   `prior/contents_m1_rand.txt`). Practical note: two U-orders with the same seed gave the same content profile (number
   and degrees of the factors) in every case here; diversity comes from the seeds, not from the U-orders.
4. **Module membership directly** (`prior/line_lin_p.py`, the referee's `line_lin.py` mod 65521): Singular module std
   over F_p[tau, a2] on g0 = -16 h0 gave no answer in 600 s (`prior/line_lin_p_g_m16.txt`; over Q on h0 = 0 the
   referee's run also stopped at 600 s). Not the cheap route.
5. **h0 = 0 with random pivots** (`prior/linelim_hzero_rand.txt`): both eliminations for u_m = ni2 end in e_u (40
   content factors each, tau-degree <= 32, A2-degree <= 16; 17 s and 216 s); the mod-p candidate analysis did not
   finish within my 900 s cap (the script then ran each elimination twice, since the two U-orders coincide on a
   two-column line; fixed in `linelim.py`). Unfinished: nothing is known yet about the exceptional set on h0 = 0.
Not run: g0/h0 = -8, 2, 8; the exact (over Q) version of any candidate set.

## Expected failure mode

- The brief's plan "exceptional values by Singular over Q, then a one-parameter problem on each curve component" is
  mis-posed with M75's pivot rule: the exceptional sets are artefacts of that rule and large (degree ~3300 in tau on a
  line; a curve of degree >= 54 on the chart). Pointwise Singular over number fields of that degree, or a nonlinear
  problem over the function field of a degree-54 curve, would not finish. With random pivots the line case shrinks to
  a handful of tau (degree 8 for one u_m on one line); the lane must make that exact.
- Exactness of the exceptional set: the mod-p union-of-gcds is a measurement, not a proof. Over Q the pairwise
  resultants Res_A2(phi, psi) have tau-degree up to ~2 x 74 x 19 and there are about 40 x 40 pairs per pair of
  eliminations; computing them all exactly may be too slow. Ways around: few eliminations (the smallest whose
  candidate set is already small mod p), pairs dropped as soon as their resultant is coprime to the running gcd;
  or, independent of K77, K65's certificate D(tau) = sum C_i F_i for the nonlinear line system (per chart of u, two
  column orders), whose gcd gives the exceptional tau directly.
- Random pivots make contents bigger (38-45 factors with tau-degree up to 74, against 14-26 and 45) and eliminations
  about 100 times slower (24-70 s on g0 = -16 h0, up to 216 s on h0 = 0; 2.5-3 min on the chart). The chart may
  need a better rule than "random" (e.g. random among rows of the newest stage, or pivots chosen to avoid the
  degree-54 curve) and may not finish in one session.
- Footing: X41's line reductions are "read in logic only"; without a replay from qexp's J the line results stay
  "accepted in outline" at best.
- Not in scope and not touched: escape along L (K78, I52), I48, stage 10 (b1f6d4ba: K77 fails there, rank difference 2).

## Required reading

- `swarm/M75/theorem.md` (all), `swarm/M75/REVIEW.md` (Verdicts 1-6, Open ends, Addendum), `swarm/M75/result.md`
  Sec. 1; scripts `swarm/M75/m75lib.py`, `mac.py`, `macelim.py`, `generic_verify.py`, `guardii2.py`, `iiscaled.py`,
  `review/indep_N.py`, `review/line_rank.py`, `review/line_lin.py`.
- `swarm/X41/guard_reductions.md` (all), `swarm/X41/REVIEW.md` Verdicts 1-2 and 13-14 (the half, the tail),
  `swarm/X41/reduce.py` (the chart reduction, ACCEPTED), X41's line reducer (`guard_reduce.py`, as named in
  `guard_reductions.md`).
- Facts: f835a25f, 5dcb6653, b1f6d4ba, a2ecf21b, a43ac028 (`swarm/sw facts show <id>`).
- Knowledge: K77, K75, K65, K20, K33 in full; `knowledge/attempts.md`, (AX)(i), the M75 line.
- This check: `prior/linelim.py`, `prior/macelim_rand.py`, `prior/contents.py`, `prior/curve_points.py` and the logs.

## Recommendation

**Launch, changed.** The question is open and the lines look reachable: K77 holds on a line exactly off a finite set
within seconds, and random pivot rows shrink that set from degree ~3300 to degree 8 (one u_m, one line, mod p). What
the brief had to change against the question as agreed, and why:
- "Then the exceptional parameter values by Singular over Q" comes only after the exceptional set has been made small
  and exact (random pivots, an exact gcd/resultant step or K65 certificates): with M75's pivot rule the set is a
  degree-~3300 artefact on which Prop. 1 holds, and pointwise work on it would not finish.
- "Compute the curve d = 0's components, then a one-parameter problem on each" is moved to Part B and made
  conditional on Part A: with M75's rule the curve has a component of projected degree 54 that is an artefact (Prop.
  1 holds on it at every F_p-point found); its components are not the right objects until a pivot rule is found that
  removes it (whether random pivots do is not yet measured: item 3, and Part B step 1 of the brief).
- The five lines come first: two parameters instead of three, five finite problems, and an accepted one-parameter
  certificate tool (K65, fact 8f6ac40d) as a fallback. Expect Part A to fill most of the 150 minutes; Part B may end
  as a measurement.
- The footing of the line results (X41's line reductions, read in logic only) needs a replay from qexp's J for
  ACCEPTED; it is item A4 of the brief (minutes).
What a success buys: the line part of 5dcb6653 exact (today CLAIM at two primes), a calibrated way to close K77's
exceptional sets, and with Part B the whole of 5dcb6653 within reach. It concerns the edge s0 = 0 of the symmetric
family only (the first-order local statement near L), never the interior of D_ell.
