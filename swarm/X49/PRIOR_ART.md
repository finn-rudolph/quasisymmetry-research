Last updated 2026-11-27 12:07 by the prior-art check of X49 (Claude Opus 5.5)

# X49 prior art: the remaining strata of (AX0)(i)'s one-prime lift at 65521 (R11 I107)

The question (the user and the orchestrator, 27 Nov): can the open strata of X47's lift of (AX0)(i) at 65521
(d4dedf66) be closed? That would prove (AX0)(i) over Q on all of piece A and, with piece B (23824c47), Theorem A0's
last input (ea4faafd, 881d8f5d). Price each stratum and the whole. Check run 27 Nov 11:02-12:06 on cores 4-7. Every
computation went through `swarm/sw run X49`, at most two processes, at most 2.5 GB each (one run 4.6 GB).
**Nothing here is refereed.** Scripts, commands and logs are in `prior/` (`prior/README.txt`).

## 0. The answer in brief

1. **The bounded g1-edge: T1 holds at order 3 uniformly over the whole (h, s)-torus (new).**
   - Measured: g1^3 lies in Ibar + (g1^4) with h s inverted, D = 1. The basis has 646 elements (59 s, 1.68 GB); g1^2
     does not reduce to 0 (`prior/runs/g1edge_k3.txt`).
   - So M108's "theta = g1, k = 3" holds on the whole edge: on C_V, on C_13 and on the z-unit part. No curve of the
     edge has a higher order.
   - **C_13 is not an open stratum of the lift.** E_g (d4dedf66) excludes every residue on the sheet
     z = w - h^3 s = g1 = 0 where the normal matrix has rank two, for every (h, s). C_13 is an order jump of the ideal,
     not a rank drop. It matters for M108's circuits, not for the lift.
   - Three pieces of the edge stay open, as X47 listed them:
     - Gamma_V, the curve V = 0. It is the rank drop, and it lies over C_V.
     - The finite set where every cross-product multiplier vanishes.
     - The z-unit part.
   - **T2 through Lemma G'' is walled by size.** The order-3 thick ideal has 646 elements and 26 MB mod p, and
     HREG4FLAT's reconstruction of 466 elements already failed (K84). Two routes need no G'' basis:
     - X47's second-order argument with V evaluated at the drifting base. It needs no T2, and it closed the rank-two
       sheet in seconds.
     - X48's drifting-base pencils.
   - **C_V is X48's curve.** X48's I105 stratum "R = D = 0" (`swarm/X48/strata.md`) lies on the sheet
     e3_3 = 0, e4_4 = h^3 s with s = -32 h^3 (h^2 + 1) / (3 (16 h^2 + 1)). That is exactly C_V. X48's sheet (M40's
     model, (AX)(i)'s g0-edge, stage 11) has the same equations as model J's z = 0, w = h^3 s.
   - Price: hours, workstation only. Odds about 60-70 %.
2. **The corners: the structural reason is found.**
   - All 18 pivots of M48's elimination vanish at h = s = 0: 8 are h, 5 are s, 3 are s g1, 2 are h s g1
     (`prior/runs/struct.txt`, exact over Q). So every core row lies in (h, s), with orders 1-2. The core is identically
     zero on that face, which is the fat corner.
   - At the (h, g1) and (s, g1) corners, 13 and 10 of the pivots vanish.
   - The core's rows have no weight grading at all (rank 6 of 6), so no scaling removes poles.
   - Consequences:
     - Every cone's initial system sees only a common factor in z, such as z^3 (8z - 1)^2 (8z - 3).
     - Each strict transform rebuilds one eliminated raw unknown: X47's a = b/h and r = P/h.
     - The genuine s = 0 (and g1 = 0) families run into the corners, so a first divisor can never be empty there.
   - **In raw coordinates the h-corners are not fat** (`prior/runs/rawcorner.txt`, `rawjac.txt`; mod 65521, CLAIM).
     Raw coordinates are j48.build_raw: 20 unknowns, before the parameter pivots.
     - At h = s = 0 with g1 a unit, the raw residues form an affine-linear sheet L. Its 16 linear equations are
       x = z = w = 0, k3v0 = c g1 and 12 more unknowns zero. Free are g1 and the s-pivot unknowns k4v0..k8v0, plus
       k8v1, which occurs only with a factor h or s.
     - At h = g1 = 0 with s a unit, the residues are again a linear sheet: z = w = 0; x and the g1-pivot unknowns
       are free.
     - At four random points of L, the Jacobian of the 76 raw rows has rank 17 in the 18 normal coordinates (h, s
       and the 16 unknowns that vanish on L). Its kernel has ds = 0 and dh != 0.
     - So near L, to first order, the raw zero set is a smooth germ with h a tangent coordinate and s cut out. That is
       the genuine s = 0 family.
     - If this holds on all of L and that family is an exact graph over Z_(p), K84's graph argument closes the
       raw-integral part of the (h, s) corner: a unit Jacobian and Hensel force s = 0. No fan, no order and no T2 are
       needed. This is how X47 closed the z = 1/24 graph.
   - The raw rows are affine in their top-level unknowns at levels 4-8 (level 3 is quadratic). So raw poles at the
     corner start in an s-pivot unknown, k_l v0 or k8v1, with order bounded by v(s) along the level chain. That is
     X45's affine-chain method (00066630). A raw-coordinate analysis of a corner covers every jet valuation at once,
     so it also absorbs the mixed strata at that corner.
   - Not measured: whether the chain closes. The faces with h symbolic and s = 0 or g1 = 0 did not fit 2.5 GB
     (unfinished).
3. **Parameter poles and mixed jet infinity are open-ended with the present tools.**
   - Outside the all-positive orthant, 36 cones of the triple fan and 8 of the pair fans are occupied. The 18
     one-parameter mixed fans keep divisors. The two- and three-parameter mixed fans are not enumerated.
   - X47's fans are unrefereed (verdict 8: CLAIM).
   - The only structure seen is the balance v(s) + v(g1) = 4 v(h). No uniform argument is known.
4. **The whole lift.**
   - The core-coordinate fan approach is open-ended at the corners and the poles: no known sufficient order, and
     dimension-3 residue ideals after seven precision degrees at the (h, s) corner (X47).
   - Raw coordinates give a concrete uniform candidate for the corners, untested beyond first order.
   - Odds for the full lift, hence Theorem A0 over Q: **about 10-15 %**, over several lane sessions.
   - What a lane can deliver with good odds:
     - the bounded g1-edge, which completes the bounded single-parameter edges at 65521;
     - a decisive verdict on the raw corner route.
5. **Recommendation: launch a gated Astra lane** (Sec. 7; `MISSION.md`).
   - Stage A first: the raw-coordinate gate on the (h, s) corner. It decides whether the lift is realistic.
   - Stage B next: the bounded g1-edge.
   - The rest only if the gate passes.

## 1. Closest earlier attempts

| Who | What | Outcome | Files |
|---|---|---|---|
| X47 + referee | the lift of piece A at 65521 in M48's core | torus jet infinity, s-edge, h-edge (walls, graph), g1-edge rank-two sheet: ACCEPTED (exact at 65521); fans for corners, poles, mixed: CLAIM (unrerun); open strata listed | `swarm/X47/result.md`, `theorem.md`, `REVIEW.md` v. 4-8, 10; d4dedf66 |
| M107 | priced the lift (orders, faces) | g1-edge k = 2 not uniform (646 elements); corners and h-edge over 2 GB symbolic; faces: h = s = 0 is the whole (x, z, w, g1)-space | `swarm/M107/PRIOR_ART.md` Sec. 4 (T4-T6), 5 |
| M108 | the circuit route I106 | walled; E_k on lines: g1^2 jumps on C_V and C_13, g1^3 in the line ideal off s = 0 | `swarm/M108/PRIOR_ART.md` Sec. 3, 8 |
| X45 | valuation lemma at (AX)(i)'s g0-edge (00066630) | an affine chain with unit divided minors: no T2, residue systems mod p; stops on a residue family | `swarm/X45/theorem.md`; K84 |
| X48 (running) | I105 on the sheet e3_3 = 0, e4_4 = h^3 s (M40's model, stage 11) | drifting-base second-order tests; walls A1, A2, K1, d = 1/8, 3/8 closed (CLAIM); R = D = 0 (= C_V) priced, open | `swarm/X48/strata.md`, `theorem.md`, `k0.md` |

## 2. What is new

- T1 at order 3 over the whole (h, s)-torus on the bounded g1-edge (M107 had order 2 failing; M108 had two lines).
- C_13 is removed from the lift's list, and C_V is identified with X48's D = 0.
- The cause of the corners' surviving divisors: every pivot vanishes at h = s = 0. The raw model's residues there are
  linear sheets, and the s = 0 family is smooth with h tangent (first order, random points).
- The raw rows are affine by level (levels 4-8): the frame for X45's method at the corners.

## 3. The first test (measured; mod 65521 unless said; `prior/runs/`)

- **T1. g1-edge order** (`g1edge_k3.txt`; M107's `unit107.py --edge g1 --k 3 --wk 3,2,4 --gw 4`, input 36a5fc03).
  - msolve gives a 646-element basis in 59 s and 1.68 GB.
  - Singular: g1^3 reduces to 0 (D = 1 over the torus h s != 0). The least such k is 3, and dim 3.
  - By Lemma C' (2e47fe33), T1f holds with k = 3 at every point of the bounded g1-edge.
- **T2. Core structure** (`struct.txt`, exact over Q). The 17 rows:
  - have no homogeneity weight (rank 6 of 6);
  - have (h, s)-order 2, 1, 1, 1, 2, 2, 2, 1, 1, 1, 2, 2, 1, 2, 2, 2, 2;
  - never vanish on h = 0, s = 0 or g1 = 0 alone. Rows 4, 10, 11, 13, 14 vanish on h = g1 = 0, and row 4 on
    s = g1 = 0.
  - Exponents: e_g1 - e_s is at most 4. The pivots: 8 h, 5 s, 3 s g1, 2 h s g1 (coreq.pkl's list).
- **T3. Raw faces** (`rawcorner.txt`; j48.build_raw(10), msolve -l 44, so the bases are probabilistic).

  | face | raw unknowns | basis | residue set |
  |---|---|---|---|
  | h = s = 0, g1 a unit | 20 | 17 linear elements | the linear sheet L above |
  | h = g1 = 0, s a unit | 22 | 17 elements | 14 unknowns zero (incl. z, w); x and the g1-pivot unknowns k4v2, k5v1, k6v2, k7v1 free; k8v0, k8v1, k8v6 linked by two equations |
  | h = s = g1 = 0 | 20 | 51 elements | not analysed |
  | h symbolic, s = 0 or g1 = 0 | | unfinished at 2.5 GB | |
- **T4. Raw Jacobian along L** (`rawjac.txt`, 10 s; build_raw with h, s symbolic: 76 rows, 43725 terms).
  - At 4 random points of L: rank 17 of 18 normal coordinates.
  - The kernel is 1-dimensional, with s-component 0 and h-component nonzero (and a k8v6 component).
  - Not tested: the symbolic minor ideal on L (where the rank drops), and whether the s = 0 family is an exact
    smooth graph through L.
- **T5. The g1 = 0 face K0 near the sheet** (`gface.txt`): Singular std plus a colon by (z, w - h^3 s) with h, s
  symbolic. Unfinished at 900 s (0.69 GB), not a result.

## 4. Strata, odds and prices

| stratum | state | route | price | odds |
|---|---|---|---|---|
| g1-edge, Gamma_V (rank drop over C_V; C_V rational, s = -32h^3(h^2+1)/(3(16h^2+1))) | first normal schemes dim 2 (X47) | drifting-base second order with a jet-coordinate or h - h(C_V) parameter (X48's R2D0 design); fallback Prop. F, k = 3, T2 by graded pieces | 2-5 h local | 60-70 % |
| g1-edge, multiplier-zero finite set | dim 1 schemes (X47) | the same, at finitely many points (exact points over a number field) | 1-2 h | 70 % |
| g1-edge, z unit | base dim <= 1 (greduce); h = 1, 2, 3 empty | T1 at order 2 (gpure; z unit); T2 by graded pieces R/(I + g1), ((I + g1^2) : g1), or first locate the base (it may be empty) | 2-4 h | 60 % |
| (h, s) corner, raw-integral | linear residue sheet L, Jacobian rank 17 (T4) | K84's graph argument: exact s = 0 graph through L, unit minors on L symbolically | 2-4 h (maybe one cluster run for the s = 0 family with h symbolic) | 55-65 % |
| (h, s) corner, raw poles | not measured | X45's level chain: poles start in k_l v0 / k8v1, orders bounded by v(s); weighted charts per first pole level | 3-8 h | 35-45 % |
| (h, g1) corner | linear residue sheet (T3) | as (h, s) | as (h, s) | 35-45 % given (h, s) |
| (s, g1), (h, s, g1) corners | both boundaries genuine; raw face with h symbolic > 2.5 GB | raw chain plus thick boundary in s and g1 | unpriced | 25-35 % given the above |
| parameter poles (pairs, triples) | 44 occupied cones (CLAIM) | parameter charts at infinity (h' = 1/h, ...), weighted by the balance v(s) + v(g1) = 4 v(h); then as corners | unpriced | 25-35 % given the corners |
| mixed jet infinity | 18 fans with divisors; 2-3 moving parameters not enumerated | absorbed by raw-coordinate analysis at corners; at single edges, raw chain or core charts | unpriced | tied to the corners |
| whole lift | | | several sessions; cluster for raw faces | **10-15 %** |

## 5. Expected failure mode

- **Raw poles at the corners.**
  - X47's h-edge closure was, in raw terms, a pole analysis: the native h = 0 system is UNIT, so raw-integral
    h-edge zeros do not exist.
  - It needed walls, a graph and two flatness pieces. The corners stack two such chains.
  - The level chain bounds the pole orders but not the number of walls.
- **The s = 0 family through L.** It may not be smooth everywhere on L. Where the 17-minors vanish, there is a rank
  drop of the raw Jacobian, a new exceptional locus.
- **Size of the raw model.** It has 20 unknowns and 76 rows, and symbolic h at s = 0 already exceeded 2.5 GB. Raw
  faces with two symbolic quantities will need the cluster (weights per `rules/CLUSTER.md`).
- **The g1-edge rank drop.** At V = 0 the kernel is two-dimensional and the base drifts transversally to a curve
  (codimension 2 in the base). X48's analogous stratum R = D = 0 is still open after a day. The z-unit part's base
  is not located.
- **Parameter infinity.** No structure beyond the balance is known; it may need its own model.

## 6. Required reading (for the lane)

- `swarm/X47/result.md`; `swarm/X47/theorem.md`, sections "Cover at this checkpoint", "The finite g-edge",
  "Rank-two closure on the finite g-edge sheet", "Pair fans", "Three-parameter and mixed jet fans", "Refined finite
  h,s corner", "Exact closure of the remaining first normal graph at z=1/24"; `swarm/X47/REVIEW.md` verdicts 6-8, 10.
- K84 (`knowledge/methods.md`); facts d4dedf66, 2e47fe33, cec55bc5, 0ccb5a02, 0a191581, 00066630, ea4faafd.
- `swarm/X45/theorem.md` (the affine chain, "Integral rows, slopes and rank", "The two-link coordinates").
- `swarm/X48/strata.md`, `swarm/X48/theorem.md` (the I105 sections) and `k0.md`: the same sheet and curve in M40's
  model. Read only.
- `swarm/M108/PRIOR_ART.md` Sec. 3 (T1) and 8; `swarm/M107/PRIOR_ART.md` Sec. 4-5.
- This file and `prior/` (`README.txt`).

## 7. Recommendation

**Launch one gated Astra (Codex) lane, effort xhigh, cores 4-7** (`MISSION.md`). Why:
- The cheap part (the g1-edge) is real, but alone it does not give Theorem A0.
- The decisive part (the corners) now has a concrete structural route that costs hours to test.
- Without that test, the lift stays open-ended at the corners and poles.

Stage order and stop rule:
- **A. The (h, s) corner in raw coordinates** (the gate, at most about 6 h):
  - the raw-integral part by the graph argument;
  - the raw-pole part measured by the level chain: which first-pole charts are occupied mod p.
  - **Pass**: the raw-integral part closes (symbolic minors on L, the s = 0 graph exact), and the raw poles reduce
    to a finite list of charts, each closed or with an empty or finite residue.
  - **Fail**: then write `result.md` with the measured obstruction. Do stage B, then stop.
- **B. The bounded g1-edge**: Gamma_V, the finite set, the z-unit part.
- **C. Only after a pass**: the (h, g1) corner, then (s, g1) and (h, s, g1), then parameter poles, then the mixed
  strata that stage A does not absorb. Rerun X47's `faces.py`, `triple.py` and `mixed.py` before relying on any fan
  closure.

What the brief changed against the question:
- C_13 is dropped (covered by E_g).
- Theta = g1, k = 3 is confirmed for the whole edge, but the brief prefers the second-order residue route: T2 by a G''
  basis is walled by size.
- The corners are re-posed in raw coordinates, with X45's level chain and K84's graph argument, instead of the
  core's fans.
- The full lift is not promised: it is gated after stage A.
- The lane must not duplicate X48: C_V is the curve of X48's open R = D = 0 stratum. Coordinate through the bulletin
  (read X48's files, never write them). Whichever lane closes that curve first, the other reuses its method.
