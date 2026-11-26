Last updated 2026-11-26 08:20 by the prior-art checker of M94 (Claude Opus 5.5)

# M94 prior art: why the stage-10 rows on E_T(R) are small near g = 0 (I56 with U28)

The question is in `rounds/R11/LANES.md` (M94) and in R11 I56 and U28: by the container theorem (30948700, dd5bb762),
(AX)(i) in D_ell is a statement on the real curve E_T(R). On M81's certified points and arcs the normalised stage-10
rows are small only near g = 0 (and s, h = 0), with a fitted trend log10 N = -8.8 + 2.0 log10|g| - 0.2 log10|s| - 1.0
log10|h|. Why? What happens to each row at the edges?

Evidence words follow `rules/COMMON.md`. Nothing in this file has been refereed. Scripts and records are in
`swarm/M94/prior/`. All numbers below are numerical (float64), from M81's cluster arcs (`swarm/M81/scratch/cl/
arcs_all_sd0.jsonl`, 2004 half-arcs, 3.9e5 kept points) and from re-tracking 70 of those half-arcs with M81's own
tracker, unless a line says otherwise.

## Closest earlier attempts

- **M81 (round 10) and its referee** (`swarm/M81/result.md` Sec. 2-3, 8-9; `REVIEW.md` verdicts 6-7, C3-C4).
  - M81 measured N = max_i |row_i| / f_abs_i, where f_abs_i is the sum of |terms| of CORE10's row i (M65's scale).
    It read the trend "N ~ g^2" as "the five rows degenerate together at g = 0 in CORE10's chart".
  - The referee rejected that reading (verdict 7; Errors 3). On the stage-9 cover off E_T (h = 1, s fixed, arb at
    256 bits, `review/ref81_gscan.txt`), three branches reach |g| < 1e-6: there core[8], core[5], core[9], core[6]
    fall like |g| and core[17] tends to a non-zero value. So on the cover the behaviour is branch-dependent.
  - M81's own cover scan (`gscan.txt`) shows the same bulk trend off E_T (slope 2-3 between g = -5 and -0.09).
  - The cluster check (C4) refitted on 3.9e5 points: log10 N = -8.81 + 1.98 log10|g| - 0.23 log10|s| - 0.98
    log10|h|, scatter 1.73 decades. That is U28. Nobody measured orders along single branches at the edge.
- **M65 (round 9)** (`result.md` Sec. 4.4, O4). On the non-rigid surface H one linear combination of F1..F5 (the left
  null vector of M_0) vanishes identically, and E_T is a curve in H. O4: rows on E_T are smaller than on the generic
  cover. Not examined further.
- **M63 (round 9)** (`result.md` Sec. 4-5; f306189d, c6e4bc52). The five functionals F_i = l_i(Phi_6) and their
  pivots. The minor that gives rank 7 is (2240 h s)(6720 h)(336 . 13440 g s): it contains g. core[8] and core[5] are
  constant multiples of l1(Phi_6) and l2(Phi_6). F5 carries Omega/(2240 h s), which depends on the 3-jet.
- **M64 (round 9)** (`result.md` Sec. 1.1). The line model (CORE10's coordinates) is the jet model in the gauge
  u = N/W, with W^2 [u, B] = T A' and W^2 div u = -D. At the crossing W = 2 g0.
- **M34 (round 5)** (`theorem.md` Sec. 0-2). At a zero of g the line system stays regular, but it forgets the
  pointwise regularity of u = N/W there ("what (L13) forgets at a zero of g"). (AX0)'s normal form is (AX)'s normal
  form at g = 0, with g_1 = g'(x0) a parameter.
- **M48 (round 8)** (REVIEW verdict 8; 6aa2ca0d). (AX0)(i) fails at stage 9 only on an exceptional curve in (h, s)
  (CLAIM, census). So bounded (AX0) stage-9 jets with s != 0 exist only over that curve.
- **M92 (round 10 check)** (`PRIOR_ART.md` T2-T3; `REVIEW.md` verdict 3). This is the same method at the edge s -> 0.
  `ea_jetsize.py` lifts E_T points to the full jet. Some branches have bounded jets (E_A points, q -> q* != 0), others
  escape. I reused its lift.
- **M87 (round 11 check)** and its referee. Route C's edge B2 (g0 -> 0) on the plane h0 = 3, stage 11, at generator
  level: 111 of 120 rays to g0 -> 0 are excluded. K86 says leading-order systems of a decided plane say nothing
  about its edges.
- **Fable's panel answer** (`rounds/R10/panel/answer_fable.md` Sec. 5-6): "g -> 0, where the (AX0) family with its own
  parameter takes over". The test below says this is not what happens on E_T(R): the jets do not converge to (AX0)
  jets.

So the scaling is not explained anywhere. U28 itself is a population fit, not a statement about any approach to an
edge.

## What is new

The first test (next section) changes the question:
- the local orders at the edge g -> 0 are 1, not 2;
- the edge has two kinds of branch, which differ in one row;
- the "g^2" is a bulk property of the cover in CORE10's normalisation;
- the "/|h|" is not stable.

## Cheapest decisive first test (run; numerical)

I did not re-track arcs in arb as I56 proposes. The float64 arc records already resolve the rows down to about
1e-15 of their term scale, and the orders were visible there. The cheaper and more decisive question was what the
full stage-9 jet does at the edge, and that needs only float64 plus M92's lift.

**(a) Orders along the arcs** (`prior/gedge_mine.py`, `gedge_mine_cl.txt`; `gedge_mine2.py`, `gedge_mine2_cl.txt`).
- On the cluster arcs there are 106 stretches on which |g| falls 30-fold or more to below 0.02 with |s|, |h| > 0.05.
- Along them s and h converge (slopes 0.01-0.02), and the M70 kernel-form point X stays bounded on 78 of them.
  So E_T, in kernel coordinates, meets the plane g = 0 at finite (h*, s*). The arcs stop there only because of
  the tracker's |g| < 1e-7 rule, and the data are consistent with a transversal crossing.
- On the 78 bounded stretches the row slopes d log|rho_i| / d log|g| have these medians:

  | row | core[8] | core[5] | core[9] | core[6] | core[17] |
  |---|---|---|---|---|---|
  | median slope | 1.02 | 0.91 | 0.97 | 1.01 | 0.11 (bimodal) |

- On the 28 stretches where X grows, the slopes are about 2, as the X scale enters f_abs.
- At the s -> 0 edge (181 stretches) the row slopes are bimodal, 0 or 1 (medians 0.4-0.5; core[17] 0.04), and
  N's slope is 0.15. At h -> 0 there are only 4 stretches.

**(b) The full jet at the edge** (`prior/gedge_jet.py`, `gedge_jet_a.txt`, `gedge_jet_b.txt`; M92's lift
`swarm/M79/review/ref_et56.py`).
- I re-tracked 11 half-arcs to g -> 0, lifted the points to the 28 even stage-9 coordinates and polished them in M65's
  raw 56 x 56 system 'ET' at fixed h (residual 1e-16 to 1e-11).
- On every one, X stays bounded, but the full jet escapes: |y| ~ |g|^-1 or |g|^-2. The coordinates that blow up are
  e7_1 and e8_3 (levels 7-8), then e6_2 and e7_2.
- CORE10's point (line coordinates, M81's `arcs.core_at`) converges to a finite point on the four arcs checked, two
  of each class below, with |x| = 0.5-9 at the end (`prior/gedge_core.py`, `gedge_core.txt`).
- Example, arc 75293 minus: |y| = 1.8e5, 2.8e7, 2.0e9 at g = 3.4e-4, 2.8e-5, 3.3e-6, while (h, s) -> (0.2989, 0.2000)
  and |X| = 0.57.
- So the limits at g = 0 are not (AX0) jets. They are bounded points of the line model in the gauge u = N/W, where u
  has a pole. This is consistent with M48's exceptional curve: generic (h*, s*) carry no bounded (AX0) stage-9 jet.

**(c) The dichotomy** (`prior/gedge_classify.py`, `gedge_classify_cl.txt`; tally `gedge_tally.py`,
`gedge_tally.txt`). All 70 half-arcs with a bounded g -> 0 stretch, re-tracked. Fitted: the escape exponent a of |y|
over |g| in [1e-6, 1e-2], and the row slopes.

| escape exponent | half-arcs | core[17] slope | slopes of the other four rows |
|---|---|---|---|
| a >= 1.6 (pole of order ~2) | 31 | -0.50 .. 0.19, one 0.85 (a from 3 points) | median 1.00 |
| 0.75 <= a <= 1.3 (pole of order ~1) | 16 | 0.70 .. 2.65 (14 of 16 in 0.7-1.4) | median 1.00 |
| unresolved or slower | 23 | 5 with a < 0.75 have slope 0.8-1.9 (asymptotic regime later, e.g. 61748 plus) | |

- **Pole of order 2:** F1..F4 are O(g) and core[17] tends to a non-zero limit. For example 75293 minus: core[17] =
  1e-8.66 constant while the other four fall from 1e-9 to 1e-13.7.
- **Pole of order 1:** all five rows are O(g). For example 61748 plus: all five fall 2.9 decades over 2.9 decades of
  g, to 1e-14.2 .. 1e-15.0.
- No parameter-level criterion separates the two. Branches with v -> 0 occur in both.
- On pole-1 ends N ~ |g| times the rescaled limit. M81's smallest certified values have all five rows small
  together: 47336 plus, with rows 1e-16.2 .. 1e-19.8 at g = -0.0017 (`swarm/M81/result.md` Sec. 4). That looks like a
  pole-1 end, but its class was not tested.

**(d) The cross-section** (`gedge_mine2_cl.txt`, 3.5e5 points with N > 1e-13.5).
- **The bulk.** The fit reproduces U28: log10 N = -8.73 + 1.76 lg - 0.29 ls - 0.92 lh. On a grid of |g| and
  |p| = max(|h|, |g|, |s|), the median of log10 N falls about 1.5-2 decades per decade of |g| for 0.03 < |g| < 30.
  It barely moves below |g| ~ 0.01; part of that is the 1e-13.5 cut.
- **Robustness.** The |h| and |s| exponents are not robust. An earlier run of this check used by mistake only the
  9351 points at which all five signed rows are positive, and its fit gave lh = -2.26, ls = +0.22 (lg +2.07). In
  dilation-invariant form the fit on all points is N ~ |p|^0.45 (g/p)^1.85 (s/p)^-0.26 (h/p)^-0.60.
- **Reading (heuristic).** "g^2" describes the bulk of the cover in CORE10's normalisation. M81's gscan finds it off
  E_T too. It is not an order at the edge, and "/|h|" is not a law.

**(e) The flat limit of CORE10's cover at g0 = 0, at the ideal level** (`prior/g0_limit.py`, `g0_limit_7_3.txt`;
Singular, mod 65521, (h0, s0) = (7, 3)).
- The naive fibre <core[0..4]> + <g0> has dimension 2. CORE10 itself degenerates at g0 = 0 (its cleared pivots).
- The saturation by g0 would give the bounded limits and the orders of the rows at the ideal level. It did not
  finish in the 1600 s limit (Singular 4.4.1 `sat`, peak 0.68 GB, killed at the timeout). This run is unfinished, not
  a result. Two other routes:
  - the saturation as the elimination of t from I + <1 - t g0> (msolve `-e`; K44: `-S` does not saturate reliably);
  - numerically: all real fibre points at one rational (h, g0 = 10^-20, s), by msolve real solving (minutes, as M65
    and M81's referee did at other points), then the rows in arb on the bounded ones.

## What explanation looks most likely (graded)

1. **The edge g -> 0 is a pole of the witness, not a closeness of E_T to a stage-10 jet.**
   - (numerical) E_T's kernel-form curve runs into g = 0 at finite (h*, s*) (70 arcs), and so does CORE10's point
     (4 arcs checked).
   - (numerical, 70 arcs) The jet (chi, u) has a pole of order 1 or 2 there.
   - (numerical, 70 arcs) In the line model F1..F4 are O(g). F5 is O(1) on pole-2 branches and O(g) on pole-1
     branches.
   - (heuristic) The reading: the pole is that of the gauge u = N/W with W = 2g0 at the crossing (M64).
2. (heuristic) Why F1..F4 = O(g): each candidate is a heuristic lead, untested.
   - M63's rank-7 minor contains 13440 g s.
   - The line model's equations carry W^2 (M64 (1)).
   - What is not explained is which row survives and why the pole order selects it. On E_T subset H, M65 Sec. 4.4's
     identically vanishing combination of F1..F5 is a candidate reason that F5 must vanish on one class.
3. (heuristic) **Near-failures and the edge.** Near the edge (i) is decided by the rescaled rows:
   - on pole-2 ends: (F1/g, ..., F4/g, F5);
   - on pole-1 ends: F/g.
   A near-failure concentrates at the edge only if the rescaled vector vanishes at a limit point. That is five
   conditions at a point of a finite set, so it is not expected. The limit points are E_T's trace on g = 0, a plane
   section, so they cannot be listed exactly (K88's wall); they can be sampled.
4. (heuristic) The bulk "g^2" belongs to the stage-9 cover in CORE10's normalisation. It is not a property of E_T.

## Expected failure mode

- **Two charts.** The rows are bounded and vanish in the line model, while the jets blow up. The natural limit object
  (a line-model point at W = 0) is not a jet, so (AX0)'s results do not apply to it directly.
- **Statements stay at sampled level.** The limit points on g = 0 are a plane section of E_T (K88). So "no
  near-failure at the edge" stays sampled or heuristic unless the edge is closed at the ideal level, which is
  K86's warning and M87's cost.
- **Cost of the ideal level.** The ideal-level orders on the cover (test (e)) may need the cluster.
- **Floating point.** Pole-1 rows at |g| < 1e-5 sit at float64's floor. Orders below that need arb (M81's `refine.py`
  chain, 30 s a point).

## Required reading

- `rounds/R11/IDEAS.md` I56, U28, U31; `rounds/R10/STRATEGY_i.md` Sec. 1-3 (Route B); `rounds/R10/container_theorem.md`
  Sec. 1, 3.
- `swarm/M81/result.md` Sec. 1-4, 8-9; `swarm/M81/REVIEW.md` verdicts 6-7, Errors 3, C3-C4; `swarm/M81/review/
  ref81_gscan.py` and `.txt`; `swarm/M81/gscan.txt`; `swarm/M81/arcs.py`, `refine.py`, `c10.py`.
- `swarm/M65/result.md` Sec. 4 (4.4 in particular), O4-O5; `swarm/M63/result.md` Sec. 4-5; `swarm/M64/result.md`
  Sec. 1.1; `swarm/M34/theorem.md` Sec. 0-2; `swarm/M48/REVIEW.md` verdicts 8-10.
- `swarm/M92/PRIOR_ART.md` (T2-T3) and `REVIEW.md` (the s -> 0 analogue); `swarm/M87/PRIOR_ART.md`, `REVIEW.md`
  verdicts 1-3; `rounds/R10/panel/answer_fable.md` Sec. 5-6.
- Facts (`swarm/sw facts show`): 30948700, dd5bb762, f306189d, c6e4bc52, b439afee, 9afce359, 13aaadad, d3459ac5,
  ea4faafd, 6aa2ca0d, e6dbe69f.
- Knowledge: K66, K71, K45, K46, K47, K72, K86, K88; the "Reading jets" and "Numerics" pitfalls of
  `knowledge/INDEX.md`.
- This check: `swarm/M94/prior/` (all `.txt` records and scripts).

## Recommendation

**Launch, as an exploration lane (I agree with the orchestrator's proposal), on Fable** (an explanatory lane:
`rules/ORCH.md`, "Models"; Opus as the fallback).
- The first test already gives the phenomenon a shape: a pole of the jet at W = 0 (heuristically the gauge
  u = N/W), two branch classes, and orders 1 and 0. There is a concrete leading-order question behind it that can be answered by hand with checks.
- It decides no point of D_ell. Its value is understanding, and it gives Route B's "uniform bound away from the
  edges" the right normalisation (rows over g near the edge).

**What the brief changes against the question:**
- **"Why g^2/|h|" is dropped as the main question.** At the edge the orders are 1. The g^2 is a bulk property of the
  cover in CORE10's normalisation, and "/|h|" is not stable. That trend becomes a side question: say what it is or
  say that it is not a law.
- **New main question:** the structure at the edge g -> 0.
  - What the limit objects are: line-model points at W = 0, with the jet's pole order 1 or 2.
  - Why F1..F4 = O(g).
  - Why F5 survives exactly on pole-2 branches.
  - Which rescaled system governs (i) near the edge.
- **The other edges come second, and only the parts no other lane owns.**
  - s -> 0 (rows bimodal, order 0 or 1) builds on M92/E_A.
  - h -> 0 is left to M95, which owns h0 = 0 as a singular crossing fibre.
  - Parameter infinity is the dilation and Fable's line (M87 B3, I76).
- **I56's first test (re-track in arb) is kept as a tool, not as the first step.** Arb is needed only where the
  rows go below the float64 floor.

**Overlap with running checks:**
- **M93** (lifting (i)'s mod-p UNIT via the boundary at infinity of a chart). No overlap in method. The g0 -> 0
  stratum is a boundary of every chart in g0 (M87's B2): M94's finding that E_T's jets escape there with poles of
  order 1-2 is input that M93's boundary list may need. M94 must not work on lifting.
- **M95** (I27, full-jet closure at singular crossing fibres: h0 = 0, the non-reduced fibres of B, s0 = 0). This is
  related in spirit: limits of jets at degenerate fibres, bounded continuation (e6dbe69f) against escape. g0 = 0 is
  not on M95's list. h0 = 0 is M95's, so M94 leaves it.
- **M96** (U2/U5): no overlap.

**Usage of this check:** 07:43-08:22 wall. Computation, all through `swarm/sw run M94` on cores 8-11:
- about 15 min of Python (arc mining; re-tracking 85 half-arcs with lifts or CORE10 points), each within the default
  3 GB cap (not measured singly);
- one Singular run of 1600 s (peak 0.68 GB, unfinished).
No cluster jobs.
