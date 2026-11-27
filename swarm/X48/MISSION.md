Last updated 2026-11-27 08:55 by the prior-art checker of X48 (Claude Opus 5.5)

# X48: the two residual strata of the g0-edge at 65521 (R11 I105, then I104)

You are lane X48 (Codex). Rules: `rules/COMMON.md`, `rules/LANE.md`.

- Model: Astra (Codex), effort xhigh (proposed; the user chooses).
- Kind: **structural lane**, with required results D1-D3 below.
- Cores 0-3 (`swarm/.state/X48.cores`), 3 GB per process. `SW_MEM_GB` up to 6 for one run at a time, when `free -g`
  allows. At most two heavy processes at once: the workstation is shared.
- No time limit. The stop criterion is below.

Read `PRIOR_ART.md` first. Its first tests changed both questions: the steps proposed in `rounds/R11/IDEAS.md` I104
and I105 are walled as posed, and Sec. 2.4 and 3.2 give the replacements. Build on its scripts in `prior/`; do not
redo them.

## Working style

- Think as long as the problem needs. **Structure first:** an identity, a valuation argument or a better chart that
  decides a point beats a larger computation (`rules/LANE.md`, "Cluster requests").
- Create `NOTES.md` at once, with a status line at its top. Write results (file, evidence word) and dead ends into it
  as they come. A successor must be able to continue from `MISSION.md` and `NOTES.md` alone.
- After each notable result: `swarm/sw sync X48 <TAG> "<one line>"`.
- Every computation goes through `swarm/sw run X48 ...`:
  - msolve through `qslib.msolve.run_msolve`, Singular through `qslib.singular.run`;
  - large inputs, logs and answers go to `scratch/`;
  - commit generators, commands, sha256 and small result files (`.txt`).
- Import from other lanes by path; never write into their directories. Useful code:
  - X45's `audit.py` (`load`, `parts`: rows over Q, kappa_6, P5, k0', k1, the U35 data) and `wall.py`, `double.py`,
    `slope.py`, `core_low.py`, `low_pole_plane.py`, `wzero.py` (W2);
  - M40's `m40_red.reduce_ff`;
  - this check's `prior/i105_first_order.py` (the exact system S, the rank and slice tests, the line test) and
    `prior/i104_line.py`.
- Cluster: as `rules/LANE.md`, "Cluster requests" says. Use it to choose a direction or to settle what must be
  computed, after looking for structure. For an msolve run with two or more symbolic parameters, the weights follow
  `rules/CLUSTER.md`, "Weights" (guard weight g = 4 by default; for a run that decides a statement, try g = 16 on the
  line as well).
- Do not edit X47's or X43's files; they are running.

## The question

**The task.** Lift M88's W11ALL (0ff527cf, `[1]` mod 65521) to characteristic 0 at p = 65521 (M93's programme). At a
place above 65521 with g0 in m, X45 proved:
- the valuation lemma 00066630 (ACCEPTED; uses Z_0 98b7cf3a);
- the residue units 1adf35ab (CLAIM).

Together: with the M40 low jet (levels 3-5) integral and h, s units, a counterexample has kappa_6, W2 in m. Two
strata it left are yours.
- **I105.** kappa_6, W2 in m, with the low jet bounded and h, s units.
- **I104.** e5_1 alone has a pole (v(e5_1) >= -v(g)), with kappa_6, h, s units (X45 `strata.md` R3).

## What is known (details in `PRIOR_ART.md`)

- **The exact system S** (`PRIOR_ART.md` Sec. 2.1; built by `prior/i105_first_order.py`). The unknowns are the lows,
  b, V, U and T. S is polynomial, integral at 65521, and equivalent to stage 9 plus F1..F5 on g != 0. Expand
  S = S0 + g S1 + O(g^2).
- **The residue family F** (measured at (3, 7), (11, -5), (2741, 50133) mod 65521 and at (3, 7) mod 65519):
  - At (3, 7), S0 with kappa_6 = W2 = 0 forces e3_3 = 0, e4_4 = h^3 s and U = V = T = P5 = 0.
  - F is an affine 3-space over each (h, s): a graph over (e8_3, e6_4, e7_0) with constant pivots.
  - V(S0) is smooth along F: rank J = 26 of 29.
  - F consists of native stage-10 jets whose W has a zero of order >= 3 at the crossing. M34's (AX0_3) needs stage
    13 for these (17156c4e), which is why no residue unit at stage 10 or 11 sees them.
- **Order 1 is free, order 2 is obstructed** at every tested point. On three random lines of F at (3, 7), the order-2
  obstruction vanishes only on the pivot artefact (Z2 has codim >= 2 per fibre). F is a thick boundary of order 2.
- **The tool for thick boundaries** is M85's Proposition F (`swarm/M85/theorem.md` l. 29-40; Lemma G'' l. 61 on), as
  X47 now uses it for (AX0)(i): (T1f) theta^k in I + p S locally, (T2f) p a nonzerodivisor on S/(I + theta^k). Here
  theta = g and k = 2.
  - (T1f) is the order-2 obstruction mod 65521.
  - (T2f) means two identities: F lifts to Q (V(S0) smooth over Z_(p) along F), and the first-order deformation
    exists over Z_(p) (J y1 + S1 = 0 identically on F_Q, with p-unit denominators).
  - **Without (T2f) the mod-p order-2 test excludes nothing:** with nonzero coefficients in m, phi(g) has roots in m
    (`PRIOR_ART.md` Sec. 2.4).
- **I104: X45's test (EC9 at g = 0, P5 = 0, h s kappa_6 != 0) is a curve over the plane**, not `[1]`: 344 points on
  h = 3 and 710 on a generic line. The (3, 7) unit was a generic point.
  - The sub-class Zbar = res(g e5_1) = 0 reduces to WALLPK's system at e5_1 = 0, which is empty (1adf35ab).
  - The simple pole v(e5_1) = -v(g) needs the full residue system Sigma (`PRIOR_ART.md` Sec. 3.2):
    - the 14 complementary stage-9 rows and F1..F4, each c0 + Zbar c1';
    - Zbar (u Pibar + c1'') on the three P5 rows, with Pibar = res(P5/g);
    - Zbar = res(N) / (-768 h^2 s^2).
  - It needs c1' = c1/g, the first-order footprint of the e5_1 link (the third link of the shear chain).

## What is wanted

**D1. I105, the generic part: a theorem at 65521** (`theorem.md`).
- (a) **F over Q.**
  - The residue set of the stratum is F on the whole (h, s) plane: the guard tests (e3_3, e4_4 - h^3 s, U, P5, V, T)
    with h, s symbolic, or an argument.
  - F_Q is a component of V(S0)_Q: the graph over a chart, the remaining equations vanishing identically over Q,
    pivots p-units off a named locus.
- (b) **The first-order identity over Q:** an explicit first-order deformation y1 on F_Q with J y1 + S1 = 0 exactly.
  Its denominators must be p-units off a named locus. Prove it symbolically, or with a degree bound and enough
  points.
  - Look for the reason: a symmetry of S, or a reparametrisation that moves W(0). It would prove it, and say what F
    is.
- (c) **(T1f):** the order-2 obstruction mod 65521 as an explicit function on F (symbolic in the chart and h, s), and
  its zero set Z2.
- (d) **The statement:** Proposition F, or the direct slice argument of `PRIOR_ART.md` Sec. 2.4. It excludes every
  point of the stratum whose residue lies on F off Z2, off the rank-drop locus of J and off the pivot loci. Say what
  is proved, what is exact, and what rests on which CLAIM.

**D2. I105, what remains:** Z2, the rank-drop locus, the pivot loci in (h, s) and on F. Measure each.
- Close each by the same step one order up where it is cheap: relative (T1f) at order 3, (T2f) by the graded pieces,
  as X47's walls.
- Otherwise reduce it to a named finite statement with a price.
- Say whether Z2 is related to the next coefficient of W on the line (W3, level 6).

**D3. I104: the simple pole.**
- Write the WALLPK reduction for Zbar = 0 as a lemma.
- Build Sigma: c1' from M_S^(-1) to first order in g. Use Bareiss truncated mod g^2, or bordered minors over
  det M_S, at fixed (h, s) mod p first.
- Solve it with guards h s kappa_6 Zbar at 65521. Or find an identity, for the third link's first-order
  footprints, that reduces it.
- A `[1]` closes the single-pole class at 65521, as a CLAIM. A non-unit: find where it lives (curves in (h, s)?) and
  price the next order there.

## What we learn

- **If it works:** the bounded-low part of the g0-edge is closed at 65521 up to named loci, and one pole class with
  it. The pointwise route then has a second tool: thick boundaries by an exact first-order identity plus a mod-p
  order-2 obstruction, which is K84's (T2) in pointwise form. That reprices the other edges of M93 where residue
  families appear.
- **If it fails:**
  - If (T2f) fails over Z_(p), that is a reason the pointwise route cannot finish the g0-edge with mod-p data alone.
  - If the exceptional loci cascade, their sizes and orders are the price.
  - Either is worth knowing before anyone attempts the core poles or the h-corner exceptions.

## Required reading

`PRIOR_ART.md` Sec. 6 lists it in full. The core:
- X45's `theorem.md` and `strata.md` (R1, R3) and `REVIEW.md` (verdicts 3-9);
- facts 00066630, 1adf35ab, 13108f34, 68342c39, b5b9aa4b, 17156c4e;
- `swarm/M85/theorem.md` l. 1-110 (Proposition F, Lemma G'');
- `swarm/X47/theorem.md`, the order-k sections, read only;
- K84.

## Standards

- Evidence words of `rules/COMMON.md`. A `[1]` at one prime is a CLAIM. The identities of D1 (a) and (b) must be exact
  over Q, by a second engine or written proof, before they carry (T2f).
- A decisive claim gets a cross-check by an independently written engine on at least one slice, before the bulletin
  calls it closed. Examples: Singular against msolve; a second construction of S, say from M40's native engine at two
  primes.
- Report unfinished runs as unfinished.

## Stop criterion

Stop when:
- D1 is written;
- D2 lists every exceptional locus with a status (closed; reduced to a named statement with its test run or
  requested; or out of reach with the reason and a price);
- D3 has an answer (closed, or reduced and priced).

Also stop if (T2f) is shown to fail. Write `result.md` and stop; new questions go to its Next steps. Core poles,
kappa_6 in m with a pole, the h-corner's exceptional loci, s in m and parameter infinity are not yours.
