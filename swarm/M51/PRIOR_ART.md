Last updated 2026-11-19 07:41 by the prior-art checker of M51 (Claude Opus 5.5)

# M51 prior-art check: (AX)(i) at stage 10 for all parameters, from the symbolic core

How I measured:
- cores 16-19, 4 threads, mod 65521;
- msolve 0.11 `-g 2 -l 44 -m 300`; each run under 10 min and 2 GB;
- core read by `m46lib.load_core` (hash-checked), inputs written by `qslib.msolve.write_input` and linted;
- scripts are in the checker's scratchpad.

## Closest earlier attempts
- **Round 7: (h0, g0, s0) symbolic, but never on this core.** None of these runs answered, and all had stopped by
  19 Nov (`rounds/R1-R7/JOBS.md`, `rounds/R8/JOBS.md`).
  - M25 AX: M25's 9-variable form, 380 GB, F4 degree 21 after 20 h.
  - M27 AXP1: constant pivots, 24 h.
  - AXm2h: 22 h. AXh0: 22 h, 70 GB.
- **CORE10** was used only at or near p0: by M43, M46, M49 and M50. None of them ran it as a unit test with a parameter
  symbolic, on a line or in full (I searched their NOTES, result and REVIEW files and both JOBS files).
- **M41's census** decided the same core mod p at every point of F_p^3 with g0 s0 != 0, at 11 primes 31-73. No hit.
- **M48 ((AX0)(i))** ran this plan on a core one third this size (3 unknowns).
  - With 2 parameters symbolic: chart B 12 s, chart AN 721 s.
  - In full: chart B `[1]` in 46 min / 15 GB on 32 cores; chart AN is still running.

## What is new
No one has run the global unit test of CORE10. The core's only pivot factors are h0, g0 and s0, so the test also covers
s0 = -2h0, 8h0 = g0 and 16h0 + g0 = 0.

## Is "core + guard [1]" the same as (i) off h0 g0 s0 = 0? Yes
Checked in `swarm/M43/cluster/core10_sym.py`.
- **Pivots.** The 18 pivot rows are each linear in their unknown. The coefficients are constants times h0^a g0^b s0^e,
  and the constants have prime factors 2, 3, 5, 7 only.
- **Other rows.** They are multiplied by powers of these coefficients. Afterwards only h0, g0, s0 and rational contents
  are divided out, and zero or duplicate rows are dropped. The content 8h0 - g0 of row D[0,3,0] (M50) is kept.
- **Lift.** For p > 7 and h0 g0 s0 != 0, the raw ideal is (pivot rows) + (core). The pivots are triangular, with s5v
  last; s6v is free. So core points and raw stage-10 jets correspond. Hence `[1]` mod p means exactly: (i) holds over
  the closure of F_p for all h0 g0 s0 != 0.
- **Raw rows.** They are qexp's rows after its c-jet elimination with pivots rational * g0^k (allowed, since g0 != 0).
  M50's independent exporter agrees.
- **`-l 44`.** A unit answer is sound, because every row msolve computes lies in the ideal.

## Measurements (mod 65521)
| System | Result |
|---|---|
| s-line (h0, g0) = (1, -2) | core `[1]` 331 s / 0.67 GB |
| | chart B (core + Q) `[1]` 18 s |
| | chart AN (guard t Q) no answer in 600 s, 1.0 GB |
| random line (3+5t, -7+2t, 2+11t) | core: 2 GB at 348 s (F4 degree 17) |
| | chart B `[1]` 206 s / 1.4 GB |
| plane h0 = 1 | chart B: no answer in 600 s, 1.3 GB (degree 14) |
| full (h0, g0, s0), 5.9 MB input | chart B: 2 GB at 392 s (degree 17, matrix 132k x 352k) |
| control: stage-9 core + core[14] on the s-line | 2 GB at 287 s |

What these runs show about the core's structure:
- **Smallest equation.** core[2] (783 terms) is linear in s2v with coefficient 32 h0 g0 s0 Q. Q is linear in s1v and in
  ni2, each with coefficient -4h0.
- **Redundancy.** core[18] = c core[4] + c' h0^2 g0 s0 core[3] exactly.
- **Symmetry and grading.** Every polynomial has a definite sign parity (K55). There is no weighted homogeneity,
  including on h0 = 0.

## Census prediction and controls
- **Prediction.** The census found no F_p-point of E_10, so E_10 has no curve and no surface. Every line and plane
  should therefore be `[1]`; such runs only probe cost. The census would have seen a finite E_10 with a typical Galois
  orbit with probability >= 99.6 %. Orbits that rarely have an F_p-point stay possible (K54).
- **The stage-9 core is no control.** It has solutions at every generic parameter (X9 -> A^3 has degree 536). It can
  only catch a false `[1]`.
- **Calibrated controls:**
  - (a) Lines: the stage-9 core plus one stage-10 polynomial has finitely many t. Run it in chart B or at slices; on the
    cheapest line the full system exceeded 2 GB.
  - (b) Planes: the stage-9 core plus two stage-10 polynomials, or a planted point.
  - (c) h0 = 0: stage 9 fails on a curve there (M41, K7).

## Expected failure mode
- **Cost in chart AN or in the unsplit core (K18).** On lines, AN loses to the unsplit core, which itself needs more than
  2 GB on a generic line.
- **Chart B in full is plausible.** Its early F4 profile matches M48's local probe (degree 18, 138k x 238k), and that run
  finished on the cluster. But its plane did not finish in 10 min, where M48's took 12 s.
- **A non-unit answer** (unlikely after the census) would be larger again. It needs `-e`, and stage 11 needs a new export.

## Cheapest decisive first test (1 h)
Run the unsplit core and chart B on two planes, h0 = 1 and a random plane through p0, with 3 GB and 1 h each.
- Request the full chart B only if chart B decides both planes; the same rule applies to the unsplit core.
- Otherwise reformulate first. Candidates:
  - the sign-symmetry chart (divide h0, g0, s1v, s2v, ni2 by s0; sigma = s0^2);
  - unit subsets of the 19 polynomials, with the exact redundancies dropped;
  - chart B with s1v substituted (s-line: 26 s).
- h0 = 0 is the size of a plane: measure it in the same hour.

## Recommendation
**Launch with the changes below.** The formulation is correct and has not been tried; the risk is cost.

## Corrections to the brief
1. **Control.** Delete "the stage-9 core is known to fail at exceptional points". Use controls (a)-(c) above.
2. **Item 3.** The pivot factors are exactly h0, g0, s0 (core10.log, M50).
   - g0 = 0 is excluded by the hypothesis W(0) = 2g != 0 (`reports/guide.tex`, st:AX), and qexp divides by g0.
   - s0 = 0 belongs to (ii).
   - This leaves h0 = 0, with 2 parameters and its own core (M41 `census.py --sub h0=0`).
   - `result.md` should state that s0 = -2h0, 8h0 = g0 and 16h0 + g0 = 0 are covered.
3. **Item 2.** Gate on planes, not on "lines `[1]` in minutes".
4. **Charts.** Run the unsplit core and chart B, not B + AN, unless a plane shows AN to be cheaper.
5. **Second engine (K40, K57).** Rerun one decided line or plane with M50's symbolic core. It is local only, at
   `swarm/M50/runs/elim_sym.core.out`, and valid off h0 g0 s0 (8h0 - g0). Also run Singular `std` on one chart-B line.
6. **Census wording.** "every point with g0 s0 != 0 of F_p^3, 11 primes 31-73".
7. **Item 4.** Stage 11 at exceptional points needs a qexp export at L = 11, never run for (i).
