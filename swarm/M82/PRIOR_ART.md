Last updated 2026-11-23 18:07 by the prior-art checker of M82 (Claude Opus 5.5)

# M82 prior-art check: the (ii-a) first target exact over Q by K67 at stage 11 (the certificate-degree gate)

Question (orchestrator and user, 23 Nov; source `rounds/R10/STRATEGY_i.md` Part II, Secs. 6-8): can the first
target of (AX)(ii-a) (fact f55883cb: no jet with s0 = 0 and nr2 != 0, all (h0, g0) with g0 != 0) be made exact over
Q by K67's two-parameter certificates, as M57 did for the second target, if the certificates are taken at stage 11?
Gate: the degree of chart N's certificate at stage 11 on M72's line l1, mod p. About 1000: the certificates become a
cluster job of about 1.5e4 core-h (heuristic); near 2700 (stage 10): closed.

Measured on cores 4-7, mod p = 2^31 - 1, one engine (M31's qexp -> M52's core builder -> M52/M61/M72's chart N ->
M53's fixed-support certificate tool); sizes, not evidence for the graph. Every process under a 3 GB resident cap
(the stage-12 core builds and the stage-11 core over Q under 6 GB; the last peaked at 2.23 GB). About 50 min of
compute. Scripts, commands and raw logs: `prior/` (`README.txt`, `measurements.txt`, denominators in `prior/D/`); the
built cores in `scratch/` (git-ignored).

## The gate: what it measured

Chart N (M52's chart without the split; ratio form; 23 rows at stage 10, 52 at stage 11, 80 at stage 12). Rows only:
the Rabinowitsch row zt nr2 h0 g0 (8h0 + g0) - 1 gets cofactor 0 in every lift below, as M72 found at stage 10.
l1 = (h0, g0) = (1234 + 567t, 891 + 2345t); l2 = (-713 + 1999t, 4021 - 877t). deg D = degree of the common
denominator of the canonical solution: lcm of the Pade denominators of three independent random projections, all
"certain". Column order degasc unless named.

| Stage, lift order (a2v, a3v, [a7v or a8v,] s1v, nr2, nr3, zt) | support | square n | non-zero unknowns | deg D on l1 | bits at (3,5), (2,-3) |
|---|---|---|---|---|---|
| 10, wp(2,4,1,1,2,8) (M72's) | 1767 | 1503 | 1394 | **2648** (M72: 2723 degasc_rev, 2795 degasc_r1) | 14806, 13899 (M72) |
| 10, wp(2,4,1,2,2,8) | 2706 | 2318 | - | **2638** | - |
| 10, wp(2,5,1,1,2,8), wp(3,6,1,1,3,12) | 2060, 2310 | 1695, 1991 | - | 2721, 2916 | - |
| 11, wp(3,7,6,1,1,3,12) | 1972 | 1364 | - | **1493** | - |
| 11, wp(3,6,6,1,1,3,12) | 1559 | 1225 | 777 | **1517** | 8943, 8463 |
| 11, wp(2,4,4,1,2,2,8) | 1315 | 1104 | 814 | 1672 (l2: 1672) | 9731, 9188 |
| 11, wp(2,4,4,1,1,2,8) (smallest support) | 1147 | 920 | 814 | 1764 degasc, degasc_rev, degasc_r1; 1815 nat (l2: 1764) | 10327, 9816 |
| 11, fifteen other weightings | 1298-2931 | 1010-1712 | - | 1566-2075 | - |
| 12, wp(3,6,6,1,1,3,12) / wp(2,4,4,1,2,2,8) / wp(2,4,4,1,1,2,8) | 2354 / 1425 / 3506 | 1474 / 1147 / 1999 | - | 1490 / 1718 / 2172 | - |

- **The degree fell by a factor 0.57-0.67, to about 1500; it did not fall to about 1000 and did not stay near
  2700.** Best against best: 1493 / 2638 = 0.57; the same weighting: 1764 / 2648 = 0.67, 1672 / 2638 = 0.63. The
  bits of the exact solution at small points fell in proportion (0.6-0.7); the non-zero unknowns from 1394 to 777-814.
- **Stage 12 does not continue the trend**: the same three weightings give 1490, 1718, 2172 against 1517, 1672, 1764
  at stage 11, with larger systems (n 1147-1999, entries of t-degree up to 41). The plateau is about 1500.
- l2 gives the same degrees as l1 (1764, 1672): these are the total degrees of the plane certificates (M57/M59's
  rule, heuristic). On the vertical line h0 = 1234 the g0-degree is 1468-1553; on g0 = 891 the line certificates are
  slightly larger (1686-1781): special lines have their own structure.
- At stage 11 the lift's weighting moves deg D by 40% (1493-2075 over 19 weightings), and the support size does not
  predict it (1147 columns give 1764, 1559 give 1517). The search is not exhausted.
- Shared factors of the three degree-ascending orders of the 1147-column support on l1: degree 26 =
  h0^8 g0^5 (8h0 + g0)^8 and the lines g0 = 2h0 (multiplicity 3), g0 = 4h0, g0 = 8h0 through the origin; nothing
  else. (Stage 10, M72: guards and g0 = 2h0, g0 = 20h0.) g0 = 4h0 is the edge of D_ell at s0 = 0 (g0 (g0 - 4h0) > 0);
  not examined.
- Controls: M72's stage-10 value 2648 reproduced exactly with the fixed Pade tool (X38's constant-projection bug did
  not affect M72's numbers: the constant and the random projections agree in both runs where both were taken). The stage-11 core over
  Q reduced mod p equals the mod-p core row by row (56 of 56, constants and guard powers included; `cmpcores82.py`).
  The chart N line system is byte-identical whether built under `ulimit -v` or the cgroup cap.

## Does "stage 11 halves the degree" transfer from (i)?

The source is X38's NOTES ("Historical measurements", comparison line (3, -7 + 2t, 2 + 11t)): stage 10 is CORE10
with ONE weighted lift (wp(2,4,1,3,2,1): 2888 columns, d = 3376 at one prime; dp: 6585 columns, d >= 3805), stage 11
is M60's 52-row core with the best of 13 weightings (wp(2,1,3,2,5,1): 1206 columns, d = 1583 at two primes). X38's
referee reproduced the stage-11 numbers and accepted the stage-10 ones "as measured, not rerun" (`swarm/X38/REVIEW.md`
verdict 1). So the factor 0.47 compares two different cores and an unsearched stage 10 with a searched stage 11.
Here, with the same pipeline at both stages and several weightings each, the factor is 0.57-0.67: the effect
transfers in part.

## Reading: the price of K67 over Q at stage 11 (heuristic)

M72's scaling rules (from M57, M59): plane D of total degree d = the line degree; about d^2/6 coefficients per
non-zero unknown; largest coefficient 0.65-0.85 of the bits at small points (M72's reading); primes =
1.45-3.7 x bits / 31; per prime and column order about d vertical lines of 2d + 12 series steps. Step times of
`cert72.py series` measured here: 9-14 ms at n = 920-1104, 12.5 ms at stage 10's n = 1503 (M72 had 23 ms on a loaded
machine), up to 23 ms at n = 1225 with three jobs on the four cores.

| | stage 10 (M72's chart N) | stage 11, d = 1500 | stage 11, d = 1672 |
|---|---|---|---|
| coefficients per certificate | 1394 x 1.2e6 = 1.7e9 | ~780 x 3.8e5 = 3.0e8 | 814 x 4.7e5 = 3.8e8 |
| largest coefficient | 9-14 kbit | 5.5-7.5 kbit | 6-8 kbit |
| one certificate | 2-3 TB | 0.2-0.3 TB | 0.3-0.4 TB |
| primes | 400-1700 | 260-900 | 280-950 |
| per prime per order | 50-90 h | 13-32 h | 16-39 h |
| three orders | 6e4-4.6e5 core-h | 1e4-9e4 core-h | 1.3e4-1.1e5 core-h |
| Lemma C resultants mod p | degree ~7e6 | ~2.3e6 (X38: 2.2e6 in 2 h, 1.9 GB) | ~2.8e6 |

Central estimate at d = 1500 (about 500 primes, 20 h per prime and order): about 3e4 core-h and 0.7-1 TB for the three
certificates: an order of magnitude below stage 10, about twice the strategy's go price. The largest exact certificate
built in the project has about 2e6 coefficients of at most 1060 bits (M59); this is 150-200 times as many, of about 7
times the bits. Engaging's preemptable partition (1024 cores per user; restart-safe sampling tasks, one vertical line
and one prime each) could run the sampling in days; the reconstruction must stream per unknown (K65's
`recon_fast.py` pattern; about 4e5 coefficients x 500 primes per unknown), and the exact check needs K65's streaming
evaluation checker (about 1.5 min per 1e6 coefficients of 1e4 bits: 5-8 h per certificate on one core).

What the plane certificates would not cover, and must be added for the statement:
- the guard lines h0 = 0 and 8h0 + g0 = 0 (chart N's pivots are guarded there): K65 at stage 11 needs a line
  formulation first; M72 found X37's first chart 50-100 times too large at stage 10; at stage 11 X37's chart decided
  8h0 + g0 = 0 mod p in 125 s (against 662-771 s at stage 10), so stage 11 may help there too (unmeasured);
- the lines through the origin shared by the orders (g0 = 2h0, 4h0, 8h0 for the 1764 family; other families not
  checked): strip exactly and close by line certificates (K67, M59's C7), each at about n = 1000 (local scale);
- Lemma C at the shared boundary points: the origin (guard multiplicities 8, 5, 8 on a line) and infinity.
- The statement proved is stage 11, not f55883cb's stage 10: it is the (ii-a) part of 71997388 ("(AX) at finite
  stages"), which is what Theorem 1 uses; f55883cb itself stays open. Theorem 1 stays conditional on (i) either way.

## Closest earlier attempts

| Lane | What it did | What came out | Files |
|---|---|---|---|
| M72 (prior-art check, 22 Nov; no lane) | K67 for the first target at stage 10: certificate sizes on l1 for charts B, AN, N | chart N/AN walled (d = 2648-2795, 1.7e9 coefficients, 1e5-1e6 core-h); chart B liftable (~1e2 core-h, no change of status); guard lines need a formulation; stage 11 "not measurable over Q in 3 GB" | `swarm/M72/PRIOR_ART.md`, `prior/` |
| M57 (round 8) | K67 on the second target (X37's chart B) | exact, ACCEPTED (dc3f3ff7): d = 161-223, 0.3-0.9e6 coefficients, about 4 core-h, three orders, Lemma C | `swarm/M57/theorem.md`, `REVIEW.md` |
| M59 (round 8) | K67 on (AX0_2)(i) | exact: square 422, 1.6-2.1e6 coefficients of <= 1060 bits, about 6 core-h; shared curve C7 stripped | `swarm/M59/result.md`, `theorem.md` |
| X38 (round 9) | (i) on h0 = 3 at stage 11, mod p from line certificates | plane CLAIM mod two primes, about 100 core-h; the 3376 -> 1583 comparison above | `swarm/X38/NOTES.md`, `REVIEW.md` |
| M52 (round 8) | split core, charts B / AN mod p | chart B plane `[1]` at two primes; stage-11 core mod p 1.88 GB | `swarm/M52/result.md`, `PRIOR_ART.md` |
| M61 (round 9, paused) | weighted F4 on chart AN | plane UNIT at 65521 (23 h, 111 GB; unrefereed); 65519 no answer at 84000 s, running again (30237132, 48 h) | `rounds/R10/JOBS.md` |
| M53, M55 (round 8) | K65 lines; cluster reconstruction | 1.4e6 coefficients from 239 primes, 16 min, 12.6 GB | `swarm/M55/` |
| X37 (round 8) | chart split on r2 != 0, stages 10 and 11 | 8h0 + g0 = 0 at stage 11 in 125 s mod p; AX11R (plane, stage 11) no answer | `swarm/X37/REVIEW.md` |
| M83 (running) | prior-art check of Route IIa-2: the mod-p UNIT made a proof (proper model, escape strata) | pending | `swarm/M83/` |

The ledger (`knowledge/attempts.md`, "(AX)(ii-a) first target") ends "Over Q: nothing yet"; M72's check is not in it.

## What is new

- The stage-11 and stage-12 certificate degrees of the first target (above). Never measured.
- **The stage-11 core over Q fits in 3 GB**: 198 s, 2.23 GB resident (`core82q.py 11 nr2`). M52's "needs more than
  2 GB" is right; M72's "fails at 3 GB (FLINT allocation at 121 s)" was an address-space failure under `ulimit -v`,
  not a memory shortage: these python-flint processes reserve 4-9 times their resident memory as address space (8.6 GB
  at 1.9 GB resident at stage 11; 31 GB at 6 GB at stage 12), and the mod-p build failed the same way at 0.8 GB
  resident under a 3 GB `ulimit -v` and at 1.3 GB under 6 GB. With a cgroup cap on resident memory
  (`prior/run_cg.sh`) both builds run. `swarm/sw run` sets `ulimit -v`, so every lane's FLINT-heavy core build is
  capped far below its real limit (lighter FLINT jobs, such as the chart build here, are not affected). The same may
  hold for (i)'s "stage-12 plane export exceeds 3 GB" (STRATEGY_i.md Sec. 3; not checked). A candidate tool pitfall
  (K31); a rule change (cgroup instead of `ulimit -v` in `swarm/sw run`) is the orchestrator's call.
- **The stage-12 core mod p fits in 6 GB** once the builder returns freed memory (`malloc_trim`) and streams its JSON
  (`core_modp82s.py`: 521 s, 3.6 GB peak; the plain copy was OOM-killed at 6 GB after its last elimination).
- The lift's weighting matters more at stage 11 than at stage 10, and support size does not predict deg D.

## Expected failure mode

Size and engineering, not mathematics: 3-4e8 coefficients per certificate, 0.7-1 TB in all, 150-200 times the largest
exact certificate built here, with the per-prime sampling in Python at 13-39 h per prime and order; and the closure
(Lemma C at the origin and at infinity with high multiplicities; lines through the origin shared by all orders of a
family, as M59's C7 and X38's conic; the guard lines without a formulation). The mathematics of K67 is refereed
(M57, M59); nothing measured here suggests a failure of the method, only of its price.

## Cheapest decisive first test

Run (above): the gate itself, on l1 and l2, at stages 10, 11 and 12, with 4, 19 and 3 weightings. Neither branch of
the question fires: the degree did not fall to about 1000 and did not stay near 2700; it fell to about 1500 and stays
there at stage 12. The price that follows (about 3e4 core-h, range 1e4-1e5) is neither the go price nor a wall.

## Required reading (for a lane, if launched)

K65, K67, K59, K64, K19, K70, K18 in full, K31; `knowledge/attempts.md` "(AX)(ii-a) first target"; facts f55883cb,
71997388, 80ed3538, dc3f3ff7; `swarm/M72/PRIOR_ART.md` and this file with `prior/`; `swarm/M57/theorem.md`,
`REVIEW.md`, `rerun.sh`, `biv_cert.py`, `recon_biv.py`, `verify_flint.py`, `exact_geom.py`; `swarm/M59/theorem.md`;
`swarm/M55/recon_fast.py`, `swarm/M55/referee/ref_evalcert.py`; `swarm/X38/REVIEW.md` verdicts 1-3; `swarm/M52/result.md`
Secs. 1-2; `rounds/R10/STRATEGY_i.md` Secs. 6-8.

## Recommendation

**Do not launch now.** The gate is not passed: the best degree found at stage 11 is 1493 (strategy's planning
threshold: at most about 1200), stage 12 does not lower it, and the price that follows is about 3e4 core-h (range
1e4-1e5) and 0.7-1 TB, i.e. 150-200 times the largest exact certificate the project has built, for a result that
leaves Theorem 1 conditional on (i). The question is not closed either: the price is an order of magnitude below
stage 10's, within reach of Engaging, and the weighting search is not exhausted.

Launch (as `MISSION.md`, phase 1 only: shrink and price, no plane certificate, 150 min) if one of these holds:
- M83's check finds Route IIa-2 blocked (a stratum where a failing jet can hide from every prime and no finite check
  closes it), and the user wants (ii-a) exact at a campaign of about 3e4 core-h; or
- further weightings or orders bring d to about 1200 or below (price about 1.5e4 core-h by the same rules).
If M83 reaches a proof skeleton with only finite checks left, park this route.

Changes against the question: (1) the certificates are of the stage-11 statement, which is the finite-stage (ii-a)
of 71997388 that Theorem 1 uses, not f55883cb at stage 10; (2) the brief is phase 1 only (shrink and price, the
pieces outside chart N, the cluster plan), because the measured price is in neither branch of the gate and the
campaign is the user's decision; (3) the guard lines and the shared lines through the origin are added as named
deliverables, since the plane certificates do not cover them; (4) stage 12 is dropped (measured: no gain).
