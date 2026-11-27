Last updated 2026-11-26 23:38 by the prior-art check of X46 (Claude Opus 5.5)

# X46 prior-art check: a stratified Cramer rule for the pressure system (AX_p) (R11 I102)

Question (orchestrator and user, 26 Nov; `rounds/R11/IDEAS.md` I102): does M96's stratified Cramer rule S v = L F
(6cde18ab, 75e0c575, 2755f7f2; on s = 0 634ee970, on g = 0 53994033) carry over to (AX_p) (5120c321)? If it does,
(AX_p)'s common zeros would lie in a pressure container, Theorem A_p (190c9e49) would take Theorem 1's container shape
(30948700, 4fdfb117), and the effective parameter count would fall below M100's five (028c727c).

Evidence words: `rules/COMMON.md`. Scripts and outputs: `swarm/X46/prior/` (each output starts with its parameters).
Every run went through `swarm/sw run X46` on cores 12-15, one at a time, each under a minute. Nothing here is
refereed; my checks are internal.

## Answer in brief

**The route is walled for what it was meant to deliver.** A pressure analogue of the identity probably exists. It
cannot produce a container smaller than the parameter space, and so cannot give A_p Theorem 1's shape or lower its
parameter count. This holds at the rule's own stage and at the stage that decides (AX_p). The argument is a count
(heuristic). It rests on measured ranks (CLAIM) and on one hand argument (Sec. 3.1). No new engine is needed to see it.

1. **Pressure adds only even unknowns.** At the crossing the pressure jet system has vacuum's top-level symbol: the
   terms P(psi) u + l(psi) B are of lower order. So the odd kernel coordinates per level, the odd conditions per stage
   and the odd block M = [C | c_P | c_u] have exactly vacuum's shape: 28 x 32 at stage 9 and 44 x 39 at stage 10. The
   profiles enter only through even data:
   - the axis current c0 = p0 + l0 in the 2-jet (hh = h0 + c0/2, M35 Remark 1);
   - the profile Taylor coefficients p_m, l_m (tails), which are sigma-even scalars. They first occur in the line
     system at stage 2m + 4: p1, l1 at 6, p2, l2 at 8, p3, l3 at 10.

   So pressure does **not** enter only above the rule's stage. It enters below it, but only in the even sector.
2. **The vacuum rule needs a coincidence that pressure breaks.** M96's 2 x 2 rule lives where the even stage-(L-1)
   cover is finite over the parameters and the odd system is square at the same stage. In vacuum this happens at
   stage 9 and at no other stage (M100 `PRIOR_ART.md` Sec. 3 item 2). Pressure shifts the even sector by the tails
   and leaves the odd sector alone, so the two events fall on different stages:
   - **At stage 9** the odd block is square (vacuum's shape, coker C = 2), but the even cover over a parameter point
     has four more dimensions: the tails p1, l1, p2, l2. These four tails absorb all of stage 10's obstruction space
     (5 -> 4 -> 0 below), and the stage-10 map of (i) is dominant. Any container {v in Pi} then projects onto all five
     parameters. A stage-10 container form of A_p says nothing about the crossing data.
   - **At stage 10** the even cover is finite over the parameters (excess 0, M100), but the odd block is 44 x 37 + 2.
     Its cokernel has dimension at least 7 by shape, and 11 if vacuum's rank holds (M74: rank C10 = 33). The
     container {S10 v = 0, v != 0} therefore has codimension at least 7 (expected 11) on a cover of dimension 5. It is
     expected empty: it coincides with the failure set of (i) at stage 11. With codimension 11 the margin is
     11 - 5 = 6, which is M100's margin for (i). The (ii-a) first target gives 3 - 11 = -8, which is M100's margin 8.
     So the re-centring condition appears to be the whole of stage 11 for these two parts, with no intermediate
     container.
3. **What it would move in A_p: nothing.** For (i) and the (ii-a) first target a stage-11 rule would be an equivalent
   reformulation of the stage-11 statement, possibly a sufficient rank condition (TR)^p_10, never a localisation.
   Chart B and (ii-b) have v = 0 and lie outside the mechanism in vacuum too (M40 Sec. 4). M100's margins 6 and 8 are
   unchanged, and so are the five parameters.

## 1. Closest earlier attempts

| Lane | What it did | What came out | Files |
|---|---|---|---|
| M96 (vacuum) | Cramer rule at invariant stage-9 jets, from (RC) and the level-8 block | 6cde18ab, 75e0c575, 2755f7f2 (exact, ACCEPTED); "F1..F4 = 0 => E_T" | `swarm/M96/theorem.md`, `REVIEW.md` |
| M101, M103 | the same rule on s = 0 and on g = 0 | 634ee970, 53994033 (exact, ACCEPTED) | `swarm/M101/PRIOR_ART.md`, `swarm/M103/PRIOR_ART.md` |
| M74 (vacuum, one stage up) | odd stage-10 block of M40's model | 44 rows, rank C10 = 33, rank M10 = 35, Pi10 = 0 generically; no jet-independent row; "no identity gives (AX)(i) at stage 11" (049269e1, CLAIM; K71) | `swarm/M74/PRIOR_ART.md` |
| M100 | even-sector counts of (AX_p) (pcross over dual numbers); vacuum counts of both sectors in M40's model | (i) dominant up to stage 10, margin 6 at stage 11; (ii-a) margin 8; "the odd system is square at stage 9 and at no other stage" (028c727c, CLAIM; heuristic reading). Odd sector with pressure: no engine, about 1000-1200 lines (Sec. 5) | `swarm/M100/result.md` Sec. 2, 5; `swarm/M100/PRIOR_ART.md` Sec. 2-3 |
| M35, M47 | the pressure line system, Lemma F_p, slices; coordinates (hh, c0) | stage-10 system for (i) square and non-unit (M35 theorem.md Sec. 7); Observation P: pivots depend on (hh, g0) only (M47 theorem.md Sec. 3) | `swarm/M35/theorem.md`, `swarm/M47/theorem.md` |
| M40, M63, X39 | re-centring: Theorem 2 (stage L+1 => v in Pi_L), (RC) at every stage | ae63ff29, d23b8cb5, eaaacfba (ACCEPTED) | `swarm/M40/theorem.md` |
| M32, M37 | remarks: the axis lemma and Lemmas H, C "carry over with pressure" | not carried out | `swarm/M32/result.md` l. 74, `swarm/M37/result.md` l. 77 |

Nobody has built a pressure jet model with an odd sector, written a pressure Lemma 1 (the velocity v), or stated a
pressure Theorem 2 (`knowledge/attempts.md`, (AX_p) section: "The odd sector has no pressure engine").

## 2. What is new

- The observation that pressure leaves the odd sector unchanged (Sec. 3.1). M100 Sec. 5 expected the pressure kernel
  to be "n + 7 per level (vacuum + 2)". That counts the two profiles as free functions on the symmetry line. In the 3D
  jet the kernel stays n + 5. The profiles add even scalars (the tails) every second stage.
- The stage-by-stage account of where the tails absorb the obstructions (Sec. 3.2, measured).
- The container count at stages 10 and 11 (Sec. 3.3), and its agreement with M100's margins 6 and 8.

## 3. The cheapest decisive first test

The test the question proposed was the odd system's level-8 block at an invariant pressure stage-9 jet, and S v = L F
with a profile correction. It cannot be run in an hour: there is no pressure jet model with an odd sector, and M100
priced one at 1-2 lane-days. The question's payoff, a container that lowers the parameter count, does not depend on
the identity's exact form. It depends on the dimensions of the cover and of the odd cokernel. Those I could settle,
partly by hand and partly from the even sector, where pcross exists.

### 3.1 Hand argument: the odd sector with pressure is vacuum's (heuristic-to-proved; a referee should check it)

Write the one-system (M35 theorem.md Sec. 0) in the unknowns (B, u, psi):
- curl B = -P(psi) u - l(psi) B, div B = 0;
- u.B = 1, B x u = grad psi;
- div u = 0 and [u, B] = 0. These follow from the others when P != 0: div u_o = -B.grad D = 0, and
  [u_o, B] = curl(B x u_o) = curl grad p = 0. Vacuum is P = l = 0 with B = grad chi.

Levels as in M40: B and u of degree d at level d + 1, psi of degree d at level d.

1. **Top level.** At level n the top part of the current equation is curl B_(n-1). The terms P u + l B involve only
   levels below n, because psi - psi_c = O(|x|^2). So B_(n-1) = grad h_n + b_(n-1), with h_n harmonic and b_(n-1)
   slaved to lower data.
   - b_(n-1) is determined because curl b = J has a solution exactly when div J = 0. Here div J is a combination of
     div u, u.grad psi = (B x u).u = 0, B.grad psi = 0 and div B.
2. **The kernel is vacuum's.** The remaining top symbol is vacuum's.
   - Put w = u_(n-1) - grad h_n. Then d_z w = 0, div w = 0 and w_z = -2 d_z h_n, so d_z^2 h_n = 0.
   - B x u = grad psi slaves psi_n as the stream function of (w_x, w_y).
   - So the kernel at level n is 4 + (n + 1) = n + 5, with the same parity split as M100 `PRIOR_ART.md` Sec. 2:
     K_e(n) = floor(n/2) + 3, K_o(n) = floor((n+1)/2) + 2.
   - The conditions are the cokernel of the same symbol, so they are the same in number and parity.
3. **The profiles are even.** P(psi) and l(psi) are functions of the even function psi. Their Taylor coefficients
   p_m, l_m are sigma-even scalars, the only new unknowns. They enter the odd block only as coefficients, as the even
   kernel coordinates do in vacuum.

Consequences: the pressure odd block has vacuum's shape at every stage. Generic ranks satisfy
rank C^p >= rank C^vac, because vacuum is the point p = l = 0 of the family and rank is lower semicontinuous. And
rank C10^p <= 37, the number of columns. So:
- coker C9^p <= 2, and it is 2 if M70's proof of rank C <= 26 (bcdabf6c) carries over;
- 7 <= coker C10^p <= 11.

### 3.2 Measured: where the tails go (CLAIM, exact mod 65519 at random points, one engine)

Runs:
- `prior/pr_i_gen_L11_65519.txt`, `prior/vac_i_gen_L11_65519.txt`: M100's `pcounts.py` rerun at a third prime with a
  new seed. They reproduce M100's tables for (i) at stages 5-11. With pressure: S - r_c = 5 at stage 9,
  R = r_c = 28 at stage 10, R - r_c = 11 and R - r_P = 6 at stage 11. In vacuum: 1, 5, 17.
- `prior/lk10.py` (new, about 80 lines on top of M100's dual-number build), output `prior/lk10_65519.txt`. It
  computes the stage-L obstruction space at a point of the stage-(L-1) fibre: the left kernel of the stage-L rows on
  the new unknowns together with the fibre directions ker J_(<L).

| | vacuum | pressure, lower tails fixed | pressure, lower tails free (as in (AX_p)) |
|---|---|---|---|
| stage-9 fibre at fixed parameters | 1 (idle) | 1 (idle) | 5 (idle + p1, l1, p2, l2) |
| stage-10 obstruction space | **5** (= M63's l1..l5, f306189d) | **4** (p3, l3 add one column; the other combination is M100's constant idle direction) | **0** (dominant) |
| stage-10 fibre | 1 | 1 | 2 |
| stage-11 obstruction space | 12 | 12 | **11** (= M100's R - r_c) |

Reading (heuristic):
- At stage 10 the pressure (i) problem is vacuum's with one obstruction absorbed by p3, l3, and the other four absorbed
  by the four lower tails. This is why stage 10 is dominant.
- At stage 11 no tail enters (p4, l4 come at stage 12). The obstruction space is vacuum's, less the second idle
  direction.
- So "pressure = vacuum + one effective unknown per stage" (M100 Sec. 7 item 1) acts entirely through even
  directions.

### 3.3 The container count

Put E_L := {y in the invariant stage-L cover : v(y) in Pi_L(y)}. Its codimension in the cover is
k_L = dim coker C_L when C_L's left kernel gives k_L independent equations S_L v = 0 (rank S_L = 2, v != 0).

| stage of the jets | cover over the parameters (dimension, (i)) | k_L | container E_L | what it localises |
|---|---|---|---|---|
| vacuum, 9 | 3 (finite cover over (h, g, s)) | 2 | a curve (E_T) | (i) at stage 10 to three functions on a curve (M96 Cor. 4) |
| pressure, 9 | 5 + 4 tails = 9 | 2 (if bcdabf6c carries over) | dimension 7, **dominant over the five parameters** | nothing in parameter space: stage-10 jets with s0 != 0 exist over every parameter point (M35 Sec. 7; M100), and they all lie in E_9 by M40's Theorem 2 with pressure (its proof needs only Prop. T and a pressure Lemma 1; not written) |
| pressure, 10 | 5 (excess 0, M100) | 7 to 11 (11 if vacuum's rank) | codim >= 7 > 5: **expected empty** | nothing beyond (i) itself: margin k - 5 = 6 for k = 11, M100's margin |
| pressure, 10, face s0 = 0 with q != 0 | 3 (M100: the (ii-a) first target fails on a hypersurface at stage 10) | 7 to 11 | expected empty | margin 8 for k = 11, M100's margin for the first target |

The agreement in the last two rows is a coincidence of counts, but a suggestive one. With k_10 = 11, the 11 stage-11
conditions of (i) at fixed parameters would be exactly the re-centring condition S10 v = 0, with nothing left over
(vacuum has 12 against 11, one left over, like F5 at stage 10). Then (AX_p)(i) at stage 11 would be equivalent to
"(R_A)^p_10: no stage-10 jet with v != 0 has v in Pi10", wherever the stage-11 L-matrix is invertible. It would be
implied by "(TR)^p_10: rank S10 = 2 on the stage-10 cover", which is expected with margin 5: rank <= 1 of an 11 x 2
matrix has codimension 10. In vacuum, M40's (R) and (TR) fail on H because there S is 2 x 2 (codimension 1). With
pressure the same statements one stage up are expected to hold. That is structure, not a cheaper computation: S10
comes from a 44 x 37 block on the same five-parameter cover.

**What the test did not measure:** the pressure odd ranks themselves (only bounded by shape and semicontinuity), M96's
Lemma 2 along the pressure free family (whether the even idle direction at even stages moves M outside col C, which
would put profile correction terms into the identity), and the pressure velocity v (Lemma 1_p). None of these can
change the dimension count in Sec. 3.3. They decide only the exact form of the identity.

## 4. The question's four items

1. **An analogue of S v = L F.** Probably yes, at stage 9, with the same 2 x 2 shape. (RC) is Euclidean invariance
   (M37 Prop. T) and needs no vacuum. The odd block has vacuum's shape. The stage-10 obstruction space at fixed tails
   is 4-dimensional (one fewer, because of p3, l3), so phi = kappa^T R must lie in a smaller space. That gives either
   one more linear relation among the kappa's or a reduced rule. Not tested: this needs the odd engine.
2. **Correction terms, strata, container, parameter count.** Profile corrections enter through the coefficients of M
   (c0 through hh; the tails through the even data) and possibly through Lemma 2 along the even idle direction. The
   container at stage 9 has dimension 7 over a 5-dimensional parameter space and is dominant. The effective parameter
   count after localisation is still 5. The strata (s = 0, g = 0, h = 0) do not change this: the tails are free on
   each of them.
3. **Obstruction.** Not a rank change and not a broken block structure. It is a count: pressure adds only even
   unknowns, one effective per stage, so the stage where the even cover is finite (10) is not the stage where the odd
   system is square (9). Pressure terms do **not** enter only above the rule's stages. c0 is in the 2-jet; p1, l1 and
   p2, l2 enter at stages 6 and 8.
4. **Which part of A_p moves.** None:
   - (i): margin 6, five parameters; at most an equivalent reformulation at stage 11.
   - (ii-a) first target: margin 8; the same.
   - Chart B and (ii-b): v = 0, so the mechanism is silent.

## 5. Expected failure mode (if a lane were launched as I102 posed it)

The lane would build the pressure odd engine (1-2 days, M100 Sec. 5) and find the identity at stage 9. Then it would
find E_9 dominant over the parameters (from M35's and M100's dominance, already known), go one stage up, and find the
container empty by count. That reproduces Sec. 3.3 at a cost of days. A cheaper failure first: v^p (Lemma 1_p) might
lose vacuum's v_P + v_u = g s0, so that v^p = 0 on a codimension-2 locus with s0 != 0. That locus would be a new
place where re-centring is silent, and it would make (TR)-type statements weaker still.

## 6. Required reading (for any lane on this question)

- Facts, in full (`swarm/sw facts show <id>`): 6cde18ab, 75e0c575, 2755f7f2, 049269e1, d23b8cb5, ae63ff29, 028c727c,
  5120c321, 190c9e49, 992e4afc.
- `swarm/M96/theorem.md` (all); `swarm/M40/theorem.md` Sec. 0-3; `swarm/M35/theorem.md` Sec. 0, 1, 4 (table (iv) and
  Remark 1), 5.
- `swarm/M100/PRIOR_ART.md` Sec. 2-3 (sector counts, "square at stage 9 only"); `swarm/M100/result.md` Sec. 2, 5, 7.
- `swarm/M74/PRIOR_ART.md` (the odd stage-10 block); `swarm/M47/theorem.md` Sec. 1, 3 (hh, c0; Observation P).
- Knowledge: K71, K92, K9, K6; `knowledge/attempts.md`, section "(AX_p)".
- This file, Sec. 3.

## 7. Recommendation

**Do not launch X46 as I102 posed it.** Its stated payoff is walled by the count above: no pressure container smaller
than the parameter space, no Theorem-1 shape for A_p, no fewer parameters. The verdict is heuristic, but it rests on
measured ranks (CLAIM) and a short hand argument, not on guesses about the identity. Record I102 as "walled for its
payoff (count); the identity itself untested".

`MISSION.md` holds a narrowed brief, to be used only if the orchestrator wants one of these: the wall on proved
footing (the hand argument of Sec. 3.1, a pressure Lemma 1 and Theorem 2), the statement "(TR)^p_10 => (AX_p)(i) at
stage 11", or the pressure odd engine (for (AXG_p) later). Odds that it changes A_p's price: below 5%. Price: 1-2
lane-days, workstation only, no cluster job foreseen.

What the brief gave up against the question: the container and the parameter reduction (shown not to exist by count),
and the stage-9 identity as the main deliverable (it localises nothing). It keeps the structural facts that a proof of
A_p would cite whatever route it takes.

## 8. Ideas and observations not followed (for the orchestrator)

- **Profile directions at stage 11.** The real lever on A_p's parameter count is the profile directions, not
  re-centring. Observation P (M47: pivots in (hh, g0) only) and K61 (whole (c0, p0)-planes in 30 s at stage 10) say
  c0 and p0 are cheap at stage 10. Against this, M47's I11c ((i) at stage 11 on a c0-line, native formulation,
  msolve 0.11) gave no answer in 20000 s at 36-103 GB. STRATEGY Sec. 3 prices a fourth direction by transplanting
  M88's cost. Before that transplant is trusted, one probe would tell whether c0 and p0 stay cheap at stage 11 with
  master and weights: a stage-11 (i) (c0, p0)-plane at a generic (hh, g0, s0), against the same plane's (hh, s0)
  twin. This is a pricing question, not a structural one.
- **Unexplained observation:** the stage-11 obstruction space of (i) with pressure (11) equals the vacuum odd
  cokernel at stage 10 (11, M74), and both of M100's stage-11 margins follow from it (Sec. 3.3). In vacuum the two
  differ by one (12 against 11).
- **The tails absorb exactly the stage-10 obstructions** (5 -> 4 -> 0, Sec. 3.2). With the profile fixed to order 2,
  pressure (i) has vacuum's stage-10 structure, with one obstruction fewer, over a nine-dimensional base.
