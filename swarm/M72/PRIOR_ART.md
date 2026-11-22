Last updated 2026-11-22 14:46 by the prior-art checker of M72 (Claude Opus 5.5)

# M72 prior-art check: the (ii-a) first target at stage 10 exactly over Q, by K67

Question (orchestrator and user, 22 Nov): make the first target of (AX)(ii-a) (s0 = 0: no stage-10 jet with
nr2 != 0; fact f55883cb) exact over Q by K67's pipeline (three bivariate certificates, exact local intersection bounds
(Lemma C), one resultant gcd mod p), as M57 did for the second target and M59 for (AX0_2)(i): charts L' = 0 (B) and
L' != 0 (AN) of M52's split core on h0 g0 (8h0 + g0) != 0, and the guard lines h0 = 0, 8h0 + g0 = 0 by K65.
Measure the certificate sizes first.

Measured on cores 12-15, every process under 3 GB, mod p = 2^31 - 1 (one prime: these are sizes, not evidence for the
graph). Scripts, raw outputs and the mod-p denominators: `prior/` (`README.txt` has the commands; `measurements.txt`
the raw logs). Line l1 = (h0, g0) = (1234 + 567t, 891 + 2345t) (M61's generic line).

## Closest earlier attempts

| Lane | What it did | What came out | Files |
|---|---|---|---|
| M57 (round 8) | K67 on the SECOND target: X37's chart B (21 rows, 6 unknowns) | three certificates, square 210, D total degree 161-223 (bidegree up to (227, 177)), 0.27-0.92e6 coefficients of <= 538-745 bits, 64-90 primes, about 4 core-h; Lemma C; exact, ACCEPTED (fact dc3f3ff7) | `swarm/M57/theorem.md`, `REVIEW.md`, `PRIOR_ART.md` |
| M59 (round 8) | K67 on (AX0_2)(i) | square 422, D'' total 225-252, 1.6-2.1e6 coefficients of <= 1060 bits, 47-60 primes, about 6 core-h; a curve C7 shared by all degree-ascending orders stripped and closed by six line certificates; exact | `swarm/M59/result.md`, `theorem.md` |
| X38 (round 9) | K67 in mod-p form for (AX)(i) on the plane h0 = 3 | line certificate n = 4577, d = 3805 (dp; stage 11 in wp: 1206 columns, d = 1583); plane decided mod two primes from line identities, about 100 core-h; over Q at that size not tried | `swarm/X38/PRIOR_ART.md`, `REVIEW.md`; K67 |
| M53, M55 (round 8) | K65 line certificates | up to 981 x 981 locally; M55's first link (about 7000 unknowns, 1.4e6 coefficients) on the cluster. M53 measured the first target on h0 = 0 in X37's first chart: Singular point lift out of memory at 2.5 GB after 8 min | `swarm/M53/result.md` "What did not fit"; `swarm/M55/` |
| M52 (round 8) | split core, charts B / AN mod p | plane chart B `[1]` mod 65521, 65519 (84 GB); plane chart AN no answer; generic fibre of chart AN: V9 with 338 points; stage-11 core over Q needs more than 2 GB (mod p 1.88 GB) | `swarm/M52/result.md`, `REVIEW.md`, `PRIOR_ART.md` |
| M61 (round 9, paused) | weighted F4 on chart AN | plane `[1]` at 65521 (23 h, 111 GB; unrefereed), 65519 pending; I11 (generic-fibre RUR) dead: t-degree >= 675 on l1, special curve of degree about 4000 | `swarm/M61/PRIOR_ART.md`, `result.md`; `rounds/R10/JOBS.md` 11-22 13:49 |

Over Q the first target has M31's 79 rational slices and nothing else (`knowledge/attempts.md`, "(AX)(ii-a) first
target", last line: "K67 on M52's charts B and AN (measure D first); K65 on h0 = 0 and 8h0 + g0 = 0" was the plan; D
was never measured).

## What is new

- The certificate sizes of the first target, measured on a generic line for both charts (below). Never done.
- **The inverse row is not needed.** In M52's ratio form the 23 chart rows alone are the unit ideal at a generic
  point (Singular std mod 2^31 - 1 at points of l1, of g0 = 2h0 and of g0 = 20h0: dim -1, without the row
  zt * target - 1). A Singular lift in a weighted order with a heavy weight on zt (wp(2,4,1,1,2,w), w >= 8) then
  does not use the inverse row at all, and the supports shrink by factors 5-20. The certificate stays sound: the
  rows are necessary conditions for a jet with nr2 != 0 on the region (M52 REVIEW verdict 2), so D(h0, g0) != 0
  excludes every such jet; where D = 0 another argument is needed anyway. This is K65's remark ("the support, not a
  rescaling, sets the size") in a new form: the support depends on the lift's order, and the Rabinowitsch variable's
  weight is the knob. It also means chart N (M52's 23 rows, no split) covers charts B and AN in one certificate.

## Cheapest decisive first test (run: about 40 min of compute)

Supports from one Singular lift at t0 = 288545019 on l1; pivot structure by `cert72.py struct` (= M53's
`cert_line.py`); denominator degree deg D by series and Pade (`padedeg72.py`, X38's; "certain" in every case below);
non-zero unknowns from the series; heights from the exact canonical solution at a plane point (`heights72.py`,
chart rebuilt over Q by `chartq72.py`; M57's prior art found such point values within about 15 % of the
certificate's largest coefficient at points (1, 1), (2, 1); at my points (3, 5), (2, -3), (-3, 7) the evaluation adds
up to deg D x log2(7) bits, so the heights below are a range).

| System on l1 | lift order | support | square n | deg D (orders) | non-zero unknowns | bits at points |
|---|---|---|---|---|---|---|
| chart B with M52's inverse row | dp | 1789 | 1252 | 919 degasc, 870 degasc_rev | 398 | - |
| chart B, rows only (zt unused) | wp(2,4,1,2,8) | 330 | 264 | **647 degasc, 661 degasc_rev, 631 degasc_r1**, 829 nat | 226 | 2713-3471 |
| chart AN with the inverse | dp / wp(4,8,2,2,4,1) / wp(2,4,1,1,2,1) | 38881 / 19132 / 15735 | no struct in 3 GB | - | - | - |
| chart AN with the inverse | wp(2,4,1,1,2,4) | 2133 | 1817 | 2648 (the same polynomial as chart N degasc) | - | - |
| chart N = AN's rows only (zt unused) | wp(2,4,1,1,2,8) | 1767 | 1503 | **2648 degasc, 2723 degasc_rev, 2795 degasc_r1**, > 3244 nat | 1394 | 13899-16506 |
| chart N, a5v kept | wp(2,4,4,1,1,2,16) | 1915 | 1642 | 2661 | - | - |
| chart N, larger support | wp(1,1,1,1,1,8) | 3954 | 2721 | 3261 | - | - |
| chart A (a3v substituted), N (zt weight 1) | wp | 21269, 13451 | - | - | - | - |

Shared factors on l1 (gcd of the D's, mod p): chart B rows-only, four orders: degree 20 = h0, g0 (multiplicity 9 each)
and the points of l1 on g0 = 2h0 and g0 = 20h0; chart N, three orders: degree 28 = h0, g0, 8h0 + g0, g0 = 2h0,
g0 = 20h0. All other factors (about 610 of 631-661 degrees for B, 2620 of 2650-2800 for N) depend on the order. At
points of g0 = 2h0 and g0 = 20h0 the rows alone are the unit ideal, so these two lines are artefacts of the pivot
family (as K65's shared factors), not loci of jets; on g0 = 2h0 two chart rows coincide (21 rows instead of 23).
Consistency: chart B rebuilt over Q reproduces the mod-p support, pivot structure and D (identical polynomial).

Guard lines, K65 (formulation available today: X37's first chart, converted by `swarm/M53/mkline_x37.py`):
- 8h0 + g0 = 0 (t = h0; 22 rows in 6 unknowns + tt): point-lift support 52,156 (dp, 141 s) and 110,749 (tt weight 8;
  here the guard row stays in use). That means a square system of several 10^4: beyond K65's local scale (981) and
  beyond M55's cluster link (about 7000).
- h0 = 0 (t = g0; 34 rows in 12 unknowns + tt): the point lift exceeded 2.8 GB after about 15 min (M53: out of memory
  at 2.5 GB after 8 min).
- Stage-11 core (for a later reformulation): over Q it fails at 3 GB (FLINT allocation at 121 s), as M52's prior art
  said (> 2 GB); mod p it fits (1.88 GB, M52).

### Reading: the plane certificates (estimates from the line measurements; heuristic where stated)

Scaling rules from M57 and M59 (measured there): a plane certificate's D has total degree = deg D on a generic line;
each non-zero unknown's numerator has about d^2 / 6 terms (M57: 4975 per unknown at d = 174; M59: 9944 at d ~ 245);
primes = 1.45-3.7 x (largest coefficient bits) / 31 (M59 with its LLL post-pass; M57 without). Per-prime cost from
this check's series timing on l1 (one vertical line = one inverse + 2 deg_g series steps).

| | chart B, rows only | chart AN / N |
|---|---|---|
| D, total degree | 631-661 (three best orders) | 2648-2795 |
| numerators | 226 x ~7e4 = **~1.7e7 coefficients** | 1394 x ~1.2e6 = **~1.7e9 coefficients** |
| largest coefficient (heuristic) | ~1.7-2.7 kbit | ~9-14 kbit |
| size of one certificate | ~5 GB | ~2-3 TB |
| primes | ~80-320 | ~400-1700 |
| per prime per order | ~670 vertical lines x ~2.5 s = ~30 min (one core; 1.6 ms per series step measured) | ~2700 lines x 5400 steps x 23 ms = ~90 h |
| three orders | **~10^2 core-h** (50-450), a few hours on the cluster | **~10^5-10^6 core-h** |
| Lemma C resultants | degree ~4.3e5 in g0, tens of minutes mod p | degree ~7e6 |
| against M57 | ~20x coefficients, ~4x bits | ~2000x coefficients, ~20x bits |

- Chart B (fact ae723db4) can be lifted to Q: a scale-up of M57 by about 20x in data, with the zt-free support, three
  degree-ascending orders, Lemma C, and the shared lines g0 = 2h0, g0 = 20h0 stripped exactly and closed by line
  certificates (chart B restricted to each line: n about 264, local).
- Chart AN is walled for K67, by three orders of magnitude, whatever presentation I tried: weights (M61's and others),
  the inverse row in or out, no split (chart N), a5v kept, larger supports. The certificate degree stays at 2650-2800
  on a line, four times chart B's. Why (heuristic): chart AN carries the generic 338-point fibre V9 over every point,
  chart B only a curve (C_B); M61 found V9's RUR of t-degree >= 675 on the same line. No split removes the generic
  fibre from one chart (M52 result.md Sec. 7.2-7.3).
- A single LINE certificate in chart N would be cluster-sized but feasible (~1394 x 2700 = 3.8e6 coefficients of
  ~10^4 bits, ~1000 primes x 139 s: ~40 core-h): K65 for the guard lines is plausible once a line formulation as
  small as chart N exists there; X37's first chart is not one.

## Expected failure mode

- For the question as posed: chart AN's plane certificates (measured above). Not a matter of engineering: the data
  alone would be terabytes.
- For a reduced lane (chart B only): engineering at 20x M57 (streaming reconstruction, exact checks of 1.7e7
  coefficients, Lemma C at degree ~650 with shared lines through the origin, the guard factors h0^9 g0^9); and more
  shared curves on the plane than the two lines seen on one line (K67: two orders left 29,110 common points in M57;
  M59 needed C7). Cost and time are predictable (tasks of minutes, restart-safe).
- For the guard lines: the formulation (X37's chart is 50-100x too large for K65).

## Answers to the three questions

1. **D first.** Chart B: deg D = 631-661 on a generic line (rows only; 870-919 with M52's inverse row), n = 264;
   plane estimate ~1.7e7 coefficients, ~10^2 core-h. Chart AN: deg D = 2648-2795, n = 1503, plane estimate ~1.7e9
   coefficients of ~10^4 bits: walled. M61's weights do not shrink chart AN's certificate (they shrink the lift's
   support from 38881 to 15735, but D stays 2648); the weight that matters is the inverse variable's, and it shrinks
   supports, not D. No split helps (chart N = chart AN in D).
2. **Guard lines by K65.** Not with X37's first chart (supports 5e4-1.1e5 on 8h0 + g0 = 0; out of memory on h0 = 0).
   Needs a line formulation first (a split core built on the line, or I22's second core, which contains 8h0 + g0 = 0;
   for h0 = 0, CEN3's u = g0^2 chart). Expected size, if chart N's line numbers transfer: ~40 core-h per line on the
   cluster.
3. **Plan.** In `MISSION.md` (reduced lane, if the user wants it). If 65519 disagrees with 65521: nothing in the
   reduced lane depends on chart AN mod p; read a non-unit with `-l 2` before believing it; if it stands, locate the
   F_65519-points (eliminant) and test them at a third prime and with pcross; an exact chart B certificate is
   prime-independent.

## Ideas found on the way (for the orchestrator; not tried)

- Mod p: chart N's rows with only the guard factors inverted (zt h0 g0 (8h0 + g0) - 1, no nr2, no L') may be a
  cheaper F4 input for chart AN's plane at 65519 or a third prime: at generic points the rows alone are already
  `[1]`, and on l1 the certificates' shared zeros are only guards and two artefact lines. Untested on the plane.
- Line certificates: put a heavy weight on the Rabinowitsch variable before taking the lift (supports 5-20x smaller
  here); worth a line in K65 if a referee confirms it on another system.

## Required reading

K65, K67, K19, K59, K64, K18, K70, K55 in full; `knowledge/attempts.md` "(AX)(ii-a) first target"; facts f55883cb,
80ed3538, ae723db4, b9112a7a, 80e146af (`swarm/sw facts show <id>`); `swarm/M57/theorem.md`, `REVIEW.md`, `rerun.sh`,
`biv_cert.py`, `recon_biv.py`, `verify_flint.py`, `verify_sing.py`, `closure_check.py`, `exact_geom.py`,
`origin_exact.py`; `swarm/M59/result.md`, `theorem.md` (C7 stripping, `biv59.py`, `recon59.py`, `verify59_*.py`,
`lemmac59*.py`); `swarm/M52/result.md` Secs. 1-2, `REVIEW.md` verdicts 1-2; this file and `prior/`.

## Recommendation

**Do not launch the question as posed.** The first target cannot be made exact over Q by K67 on M52's charts: chart
AN's plane certificates are about three orders of magnitude beyond anything run (measured degree 2650-2800 on a
generic line, ~1.7e9 coefficients of ~10^4 bits per certificate, ~10^5-10^6 core-h), in every presentation tried.
The guard lines also need a new line formulation before K65.

What can be lifted: chart B (fact ae723db4), at about 10^2 core-h, in the rows-only form found here. That is a piece
of the first target, not the target: (ii-a) would stay CLAIM mod p, and Theorem 1's status would not change.
`MISSION.md` is written as that reduced lane (chart B exact over Q, plus one bounded attempt at a smaller chart AN
presentation at stage 11), for the user to take or leave. Changes against the question: chart AN and the guard lines
are dropped as deliverables (walled / no formulation); chart B is done rows-only, without M52's inverse row; a
stage-11 gate for chart AN is added (the one presentation not measurable here in 3 GB over Q).
