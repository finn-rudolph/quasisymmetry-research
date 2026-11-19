Last updated 2026-11-19 03:45 by the prior-art checker of M48 (Claude Opus 5.5)

# M48 prior-art check: (AX0)(i) with (h, s) symbolic

Measured on cores 16-19, mod 65521 unless a prime is named, every run under 10 min and 2 GB. Scripts live in the checker's
scratchpad, not in git. They are rebuilt from `swarm/M34/ax0_par.py` and `parelim.py` with the change in item 3 below.

## Closest earlier attempts
- **M34** (`result.md` Sec. 2, `theorem.md` Sec. 3-4; `swarm/ORCH/referee_round3.md`, section "M34" and cluster addenda 1-3).
  (i) is `[1]` at stage 9 on 34 (h, s) slices: 24 at both primes, 10 more at 65521, two of those with h = 0. Stages 6-8
  do not decide. Over Q, one slice (1, 1, 3) is exact. The engine is model J (X29's (chi, u) exporter, `ax0_par.py`). Model A
  (M35's `pcross`, `ax0_adapted.py`) was used for (ii) on one slice only.
- **Cluster AX0P1 (stage 9) and AX0P1s10 (stage 10), (h, s) symbolic, both primes.** Both timed out in msolve: at 20000 s
  and 26-28 GB, and at 40000 s and 38 GB (`rounds/R1-R7/JOBS.md`, 17 Nov 16:52 and 18 Nov 07:20). The formulation was the
  same both times: model J with `--elim 1`, pivots in (h, s) only, and g_1 kept as a polynomial with the guard T2 g_1 = 1.
  That leaves 22 (stage 9) or 35 (stage 10) equations and four Rabinowitsch variables. Never tried: g_1 as a parameter,
  model A, a census, or lines.
- **Part (ii), same exporter.** Stage 9 is not `[1]` (1554 exceptional h at 32003). Stage 10 is `[1]` at both primes
  (44 min to 2.6 h and at most 35 GB per target). This is K7.
- **(AX)(i), g0 != 0** (M42/M43 core K42, M41 census, M40 mechanism). None of it carries over to g = 0.
  - `core10_sym.py` runs on M31's `qexp`, which divides by g0 (M34 `NOTES.md`, dead ends), and almost every M43 pivot
    contains g0.
  - M40's velocity is (q + 4hs, -q + (g - 4h)s). Its two components sum to g s, so at g = 0 they are dependent, and (R)
    would give only q = -4hs, not s = 0.
  - Nothing else implies (AX0)(i). (AX) is a different stratum and is itself open. Lemma F0 and M34's Lemma 2 assume
    s(x0) = 0. (AX0_2) is the stratum g_1 = 0. **(AX0)(i) for all (h, s) is open.**

## Measurements
1. **Parameters.** The second jet (0, h, 1, h, 2s - h) gives (h, s). g_1 is a jet coordinate, not a parameter:
   - model J: g_1 = -12 k3v0 + (terms in k3v2, k3v3, h, s);
   - model A: g_1 = -4 a2 + ... .
   Both coefficients are constants, so g_1 can replace k3v0 (or a2) with a constant pivot. The resulting core is not
   weighted-homogeneous (the kernel of the exponent differences is trivial). So there are three genuine parameters (h, s,
   g_1), like (h0, g0, s0) in (AX)(i).
2. **Cost in M34's formulation.**
   - Slices: stage 9 takes 3.5 s to generate and 2 s to solve; stage 10 at p = 101 takes about 10 s plus 1 s.
   - Line s = 1, stage 9 (18 equations in 7 unknowns + h): no answer in 540 s (msolve -g 2, 4 threads, 0.94 GB).
   - Lines are not cheap here; an (AX)(i) line in K42 took 60 s.
3. **K42 transfers in model J once g_1 is a parameter.** Stage 9, (h, s, g_1) symbolic, `parelim.lin_eliminate`:
   - every pivot is a constant times a monomial, and the only guards are h, s, g_1;
   - the core is 5 equations (degree 12-34, 171-7676 terms) in 3 unknowns, k3v3, k4v0 and k4v4; 271-305 s, 110 MB;
   - a slice on the core takes 0.3 s, and (1, 1) and (2, 5) give `[1]`, as in the raw model.
   Model A with a2 as the parameter leaves 10 equations in 8 unknowns, with non-monomial guards 2h + s and h + 2s. Use it
   only as the second engine.
4. **Stage 9 is not enough for (i).** A census of the raw stage-9 system on two lines (all h in F_p^*) found:
   - s = 1 mod 101: one hit, h = 91. There is exactly one jet, with g_1 = -1/8 (msolve and Singular `std` both give
     vdim 1). Stage 10 at that point is `[1]`.
   - s = 2 mod 103: one hit, h = 1.
   Random lines meet the exceptional set, so at stage 9 it is very probably a curve in the (h, s)-plane, which slices
   cannot see (5 equations, 3 unknowns, 3 parameters predict dimension 1). This is CLAIM evidence. The stage-9 core on
   s = 1 eliminated to h went over 2 GB in 365 s.
5. **Stage 10.**
   - Core with (h, s) symbolic, same elimination: not finished in 595 s. Five of about 20 eliminations were done and
     the intermediate size was 250,000 terms. `parelim` takes the smallest pivots first and so removes level-3 unknowns
     early; M43 eliminated from the top level down.
   - Core on the line s = 1: 202 s. It has 17 equations (degree up to 32, at most 5778 terms) in 3 unknowns, k3v1,
     k3v3 and k4v4, plus h and g_1; the guards are h and g_1 (monomial pivots). msolve on it with the guard
     T h g_1 = 1 gave no answer in 540 s (1.24 GB).
   - A chart opens. The smallest line-core equation is linear in k3v1, with coefficient g_1 h^3 Q, where Q is quadratic
     in (k3v3, h) and linear in g_1 with a constant coefficient. So the chart Q != 0 removes k3v1, and the chart Q = 0
     fixes g_1 (X37/K43).

## What is new
Promoting g_1 to a parameter gives a 3-unknown core with monomial pivots. M34 never did this, and the cluster runs used
the large formulation. Also new: the stage-10 core and lines on it, X37-type charts on Q, and a census whose positive
control is natural (the stage-9 curve). The brief as written would repeat known failures: the core and lines at
stage 9, lines in M34's formulation, M43's script, and generic validity.

## Expected failure mode
The symbolic stage-10 run in three parameters on a core of degree about 32 is the likely stopping point. On one line it
did not finish in 9 min. The two-parameter run in the old formulation timed out at 11 h and 38 GB, and the
three-parameter (AX)(i) core has never been decided symbolically (K18). A second risk is a finite exceptional set at
stage 10 (K7), which would need stage 11 at those points. Any stage-10 exceptional point lies on the stage-9 curve.

## Cheapest decisive first test (1-2 h)
- (a) Build the stage-10 core with g_1 as a parameter, eliminating from the top level down (port M43's loop to
  `ax0_par.py`'s model), and record the pivots.
- (b) Decide lines on the core (s = 1, s = 2, h = 1), first in the charts Q != 0 and Q = 0, then natively:
  - `[1]` within 30 min and 3 GB makes the full (h, s, g_1) job plausible;
  - a non-unit result gives the exceptional h on that line, and then stage 11 at those points.
- (c) Positive control: the same pipeline at stage 9 on s = 1 mod 101 must find h = 91.

## Recommendation
**Launch with the changes listed**, time-boxed, with these stop rules:
- Gate A, 3 h: the stage-10 core is built and two lines are decided, locally or as one cluster request. Otherwise stop
  the symbolic route.
- At most one symbolic cluster job: the stage-10 core in (h, s, g_1) at both primes, 24 h. If it times out, do not
  resubmit it.
- Fallback: a stage-10 census over F_p^2 on the core (about 0.3 s per point) with the stage-9 curve as the positive
  control, reported as CLAIM (M41's reading).
- Treat h = 0 separately.
- No symbolic stage-9 runs for (i), no work over Q beyond one slice or line, and no use of `qexp`.

## Corrections to the brief
1. g_1 is a guarded jet coordinate, not a parameter. Promote it first: k3v0 -> g_1 with constant pivot -12; on lines with
   s fixed, k3v2 with pivot -8h. The core then has three parameters and no weighted homogeneity.
2. (i) fails at stage 9 on a curve (hits at (91, 1) mod 101 and (1, 2) mod 103). Work at stage 10 from the start; the
   rule "stage + 1 at exceptional values" then means stage 11.
3. M43's `core10_sym.py` cannot be ported as written (`qexp` divides by g0). Port its top-down loop to model J.
4. Lines in M34's exporter are not cheap. Lines on the core are the unit of work, and even they need charts or the
   cluster.
5. Drop "generic validity over Q as M42/M43 did". They did not obtain it: (b9)/(b10) are open and M46 is running.
6. `qslib.engines` has no (AX0) export. The second engine is `ax0_adapted.py` on M35's `pcross`, which takes 5 min per
   symbolic build and has non-monomial guards. Keep a Singular leg (K40).
7. M41's census tool needs g0 != 0. A model-J census needs a new driver of about 15 lines.
8. The only guard locus is h = 0; s != 0 and g_1 != 0 are hypotheses.
