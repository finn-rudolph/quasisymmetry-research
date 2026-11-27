Last updated 2026-11-27 14:46 by the prior-art checker of X51 (Claude Opus 5.5)

# X51: the rest of W11ALL's g0-edge above 65521, and its transfer into M93's lift (R11 I108)

You are lane X51 (Codex). Rules: `rules/COMMON.md`, `rules/LANE.md`.

- Model: Astra (Codex), effort xhigh (proposed; the user chooses).
- Kind: **structural lane**, with required results D0-D2 and a pricing note D3 (below).
- Cores 0-3 (`swarm/.state/X51.cores`), 3 GB per process. `SW_MEM_GB` up to 6 for one run at a time, when `free -g`
  allows. At most two heavy processes at once: the workstation is shared (X49 runs on cores 4-7).
- No time limit. The stop criterion is below.

Read `PRIOR_ART.md` first. Its first tests changed the question: the transfer needs a map between the two cores (found
by a fit, Sec. 4.1), and the core poles are x-infinity's corner, not a g0-edge problem (Sec. 4.2). Build on its
scripts in `prior/`; do not redo them.

## Working style

- Think as long as the problem needs. **Structure first** (`rules/LANE.md`, "Cluster requests", read it closely): an
  identity, a valuation argument, a better chart or quotient coordinates that decide a point beat a larger
  computation. Use the cluster to choose a direction or to settle what must be computed, after looking for structure.
  For an msolve run with two or more symbolic parameters, the weights follow `rules/CLUSTER.md`, "Weights" (guard
  weight g = 4 by default; for a run that decides a statement, try g = 16 on the line as well). Requests of tens of GB
  are cheap: write them rather than fitting a computation into the workstation.
- Create `NOTES.md` at once, with a status line at its top. Write results (file, evidence word) and dead ends into it
  as they come. A successor must be able to continue from `MISSION.md` and `NOTES.md` alone.
- After each notable result: `swarm/sw sync X51 <TAG> "<one line>"`.
- Every computation goes through `swarm/sw run X51 ...`:
  - msolve through `qslib.msolve.run_msolve`, Singular through `qslib.singular.run`;
  - large inputs, logs and answers go to `scratch/`;
  - commit generators, commands, sha256 and small result files (`.txt`).
- Import from other lanes by path; never write into their directories. Do not edit X49's or X43's files. Useful code:
  - X45: `rows_q.py` (cache `swarm/X45/scratch/rowsQ.pkl`), `audit.py` (`load`, `parts`), `wall.py`, `double.py`,
    `slope.py`, `core_low.py`, `corner.py`, `corner_rank.py`, `corner_wall.py`, `hsmall.py`, `wzero.py` (W2);
  - X48: `i105_exact.py` (the graph F, the pivots), `i105_order2.py`, `i104_sigma.py`, `i104_solve.py`, `k0.md`,
    `rank.md`;
  - this check: `prior/dict_probe.py`, `prior/dict_fit.py` (the map), `prior/corepole_scan.py`;
  - EC9 over Q: `swarm/M79/scratch/tmp/evencore_q.pkl`; M60's core mod p: `swarm/M88/scratch/gen3/core3_65521.pkl`.

## The question

M93 prices the lift of M88's W11ALL (0ff527cf, `[1]` mod 65521 on h g s != 0) to characteristic 0 at p = 65521.
At a place above 65521 with g in m, the following are proved as implications (one prime):
- **Bounded low jet.** No counterexample with h, s units and an integral M40 low jet (levels 3-5): 00066630,
  00f9e6e1 (a), given Z_0 (98b7cf3a) and the residue units 1adf35ab and d5eeb896.
- **The single pole.** No counterexample whose only low pole is e5_1 with h, s, kappa_6 units: 00f9e6e1 (b), given
  d5eeb896.
- **The ordinary h-corner.** h in m, low jet integral, s kappa_6 (24 e3_3 - 1)(32 e3_3 - 1)(4 e3_3 s - 3 e3_0) a
  unit: 00066630 (d).

What is left is listed in `PRIOR_ART.md` Sec. 2. Your strata are A and C1, with C2a if time allows. The transfer comes
first.

## What is known (details in `PRIOR_ART.md`)

- **The map between the two cores** (Sec. 0 item 1, Sec. 4.1; CLAIM, fitted mod 65521 and 65519, the same rationals):
  - It is affine triangular with diagonal (1, -1, -1, -1, -1/3) and coefficients in Z[1/6][h, g, s].
  - Hence M60's core is integral exactly when M40's EC9 core is, for every (h, g, s) in O^3.
  - M93's finite g0-edge unit (out of memory at 380 GB; I100) is then M40's "h, s units, core bounded", which is
    closed except A.
  - M40's core poles are M93's corner of the g0-edge with x-infinity.
- **Core poles have no leading-order exclusion** (Sec. 4.2):
  - M40 stage 9: dimension >= 2 for all 7501 weights at g = 0, and 1 at a unit g;
  - M60 stage 11 at g0 = 0: a 2-dimensional boundary in all five of M93's charts.
- **The I105 family F reaches A** (Sec. 4.3):
  - On X48's exact graph F, kappa_6 = 0 identically, e5_1 is free and the other low coordinates do not depend on it.
  - Every residue equation vanishes on F, and X48's order-two coefficients have degree 2-3 in e5_1.
  - So F's end e5_1 -> infinity lies in A.
- **The residue systems of A (argued in Sec. 4.3, not built).** Write z = e5_1. The 14-pivot solve gives
  (b, V, U) = B0 + z B1 with B0, B1 integral (X45 R3), and B1's U-entry is -kappa_6/30 + O(g). The slopes satisfy
  c1 = u P5 + g c11, so z P5 is integral. There are two subcases:
  - **A2**, Zbar = res(g z) = 0: X45's bounded residue system at e5_1 = 0, with kappa_6 = 0 and P5 = 0, and rows
    (9,041) and F4 combined through Pi' = res(z P5);
  - **A1**, Zbar != 0: the Sigma-type forms c0 + Zbar c11 (+ u Pi'), and the fifth row's z-slope H_{1,0} = 0.
- **A2 measured** (Sec. 4.3; `prior/a2_probe.py`, `prior/a2_plane.py`). A weaker necessary form of A2 has both u-rows
  dropped instead of combined. With h s W2 guarded it is `[1]` on the whole (h, s) plane (3 s, `-l 44`). Unguarded, at
  three (h, s), it is exactly F's slice: e3_3 = 0, e4_4 = h^3 s, e3_1 free. A1 is untested.

## What is wanted

**D0. The transfer** (`theorem.md`, first section).
- (a) **The map, exact over Q.** Derive it from the definitions: M60's core coordinates are raw qexp coordinates,
  line Taylor coefficients of the same jet (M64's dictionary 892a2711, qexp 8da8c3b8, M70's `crosscheck.py`).
  Alternatively, prove that its five relations hold on the stage-9 jets over Q[h^+-1, g^+-1, s^+-1] by another exact
  argument. A second prime for the fit is not a proof; at most it is a cross-check.
- (b) **The partition.** Write the partition of {v(g0) > 0} (`PRIOR_ART.md` Sec. 2) as one lemma: the strata, the
  facts that close each, and what is open. State which M93 item each stratum is under the map.
  - In particular: M93's finite g0-edge unit is covered except A.
  - B, C2b, D and E are M93's corners g0 x x-infinity, g0 x h0 x x-infinity, g0 x s0 and g0 x parameter infinity.
- This is the "integration check" X48 proposed. Budget 1-3 hours.

**D1. A: kappa_6 in m with an e5_1 pole** (h, s units, core bounded).
- **Quotient coordinates first** (X49, 1fe0eca7; K84 bullet "A free top-level direction"). The rows see z only
  through B0 + z B1 and the slopes. If combinations such as g z, z P5 or z kappa_6 serve as integral coordinates in
  which the rows are polynomial, the pole may cost nothing, and A reduces to bounded systems already closed or to a
  small new one.
- **Otherwise check and complete the residue systems.**
  - Check the derivation of A1 and A2 in writing. Start from X48's Sigma construction (`i104_sigma.py`) without the
    kappa_6 guard, and re-derive the fifth row and the P5 bookkeeping for kappa_6 in m.
  - Then: rerun the A2 plane in exact form, build and test A1 (W2 guarded and unguarded, minutes each locally), and
    run the unguarded A2 plane to see whether the vertical graphs over 4h^2 + 1 = 0 also appear.
  - Expect units off F (A2 with W2 a unit already is one), and F's slice to survive.
- **On F, rerun X48's order-two step in the pole chart.** The parameter is g, 1/z or g z, whichever gives the regular
  solve. X48's exact tangent (n*, R) and its rank divisor R do not involve e5_1. The order-two coefficients are
  polynomials of degree 2-3 in it.
- Result: closed at 65521 (CLAIM through the finite tests), or reduced to named finite statements with their tests
  run or requested and priced.

**D2. C1: the h-corner's exceptional loci** (h, g in m, s a unit, low jet in O).
- At the residue, kappa_6 s = -60 e3_3 (8 e3_3 - 1) (X45 R4). The loci are therefore e3_3 in {0, 1/8, 1/24, 1/32}
  and 4 e3_3 s = 3 e3_0, with their intersections and the relative orders of h, g and kappa_6.
- At h = 0, e7_5 joins the free family (X45's direction q). Divide it out first, as in X49.
- Tools: K84's "Walls where a pivot vanishes" (integral ratios, relative (T1)); X45's `corner_rank.py` minors; c4630cbc
  for the bounded native part.
- Then C2a if time allows: low poles through the h-denominators of e4_0, e4_1, e4_3, e5_* with the core bounded (X49's
  first-pole charts are the model).

**D3. Pricing note, no closure attempt** (`pricing.md`, at most two hours). For B, C2b, D and E at the g0 corner:
- the leading structure at one point: dimension and components of the leading boundary, in M40's model and in M93's
  M60 charts;
- the M93 item each belongs to;
- what a closure would need there.
For B: is F's e3_1-end an isolated component of the leading boundary? Is there any chart whose leading system has a
unit divided minor? That is the question that would reprice M93's x-infinity.

## What we learn

- **If it works.** M93's finite g0-edge unit is replaced by a pointwise argument at 65521. I100's 380 GB run and that
  unit's (T2) over Q become unnecessary. The g0-edge is then closed up to its corners with x-infinity, the s0-edge and
  parameter infinity, which M93 must do anyway. With 20033f92, two of the three parameter edges have pointwise
  closures of their interiors. M93's odds move from about 5 % to about 6-8 % (`PRIOR_ART.md` Sec. 7).
- **If A fails.** Its residue family and the order where the obstruction stops are the price. That price also says
  what the pointwise route will cost at the other edges' families. If the map fails over Q (a vertical component), the
  transfer is all or nothing again, and the brief's D0 (b) must say so.

## Required reading

`PRIOR_ART.md` Sec. 8 lists it in full. The core:
- X45's `theorem.md`, `strata.md` (R3, R4) and `REVIEW.md` (verdicts 3, 4, 9, 10);
- X48's `theorem.md`, `k0.md`, `rank.md`, `REVIEW.md`;
- X49's `REVIEW.md` verdicts 1-4;
- facts 00066630, 1adf35ab, 00f9e6e1, d5eeb896, 176699ef, 1fe0eca7, c4630cbc, 029cccaf;
- K84 in full.

## Standards

- Evidence words of `rules/COMMON.md`. A `[1]` at 65521 is a CLAIM. The map (D0 a) and every identity that carries a
  valuation step must be exact over Q, by a second engine or written proof.
- A decisive claim gets a cross-check by an independently written engine on at least one slice before the bulletin
  calls it closed, for example Singular against msolve. Read every non-unit you rely on from an exact run (`-l 2`);
  use `-l 44` only for an expected `[1]`.
- Report unfinished runs as unfinished, never as `DEAD` or "no answer".

## Stop criterion

Stop when:
- D0 is written;
- D1 has an answer (closed, or reduced to named statements with their tests run or requested, and priced);
- D2 lists every exceptional locus with a status;
- D3 is written.

Stop earlier, and write the price, if A's residue family survives order two on F with no unit in sight after one
round of cluster requests. Write `result.md` and stop; new questions go to its Next steps. Do not try to close B,
C2b, D or E, and do not move to M93's other edges.
