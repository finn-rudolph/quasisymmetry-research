Last updated 2026-11-26 08:28 by the prior-art checker of M95 (Claude Opus 5.5)

# M95: decision, and a re-posed brief should the user launch anyway

## Decision of the prior-art check

**Do not launch I27 as posed.** The first test and a dimension count answer it at stage 9: no hidden closure
condition at the non-reduced fibres of B, at the (ii-a) jets on s0 = 0, or at the jets on h0 = 0
(`PRIOR_ART.md` Sec. 2-3, Lemma K). At stage >= 10 the question is vacuous for (AX) as long as no non-symmetric
crossing jet survives the computed stages (Sec. 4).

The findings stay in `PRIOR_ART.md`. Proposed instead:
- a short referee reading of Lemma K and the rank table (Opus, about an hour), for a companion fact to e6dbe69f and a
  rewrite of K72;
- a "reopen if" for I27.

The orchestrator proposed an exploration lane. I agree that exploration is the right kind for anything on this
theme, since nothing here can decide part of (AX). But the question as posed no longer needs a lane.

## Re-posed brief (only if the user wants an explanatory lane on this theme)

**Kind:** exploration lane (`rules/LANE.md` item 7: no required result; the deliverable is an explanation with
evidence levels). **Model:** Fable (explanatory; Opus if Fable is out), effort xhigh. **Cores:** 12-15, every
computation through `swarm/sw run M95` (3 GB default; one heavy process at a time). No time limit; cluster requests
by the usual route (none expected).

**Question: the boundary geometry of the stage-9 cover of (i), and what closure means at stage >= 10.** The
536-sheet cover X -> A^3 of invariant stage-9 crossing jets (M68: monodromy S_536) degenerates in three ways.
Explain each by a local model, at the evidence level reached:
1. **h0 -> 0.** At generic (0, g0, s0) there is no crossing jet: all sheets escape. Over M70's curve C0 there is one
   jet with a seventh free top (k5, h5 instead of g5), lying on the closure of X (`PRIOR_ART.md` Sec. 2).
   Hypothesis (heuristic, from three jets mod 53): near C0, X's closure is an affine chart of the blow-up of the
   parameter space along C0, with an exceptional coordinate like (s0 - c(g0))/h0 among (k5, h5). Exactly one sheet
   blows down onto C0 near each of its points; the others escape.
   - Test it: the projection's rank 2 at the C0 jets; the order of escape of k5, h5 along arcs h0 -> 0 off C0; the
     degree of C0.
   - Relate it to U28's 1/|h| factor in the stage-10 rows on E_T(R) (pass to M94) and to M88's ET0 (fact 344bb284).
2. **s0 -> 0.** 338 sheets end at the (ii-a) jets (total crossing slice smooth there; CLAIM at 4 jets). Where do the
   other 198 go: to the symmetric family L, to infinity (K78's escape regimes), and with which multiplicities?
   - At g0 = 2h0 the 338 become 332 (U31): which six sheets leave, and why zero torsion?
   - Is L (12-dimensional, excess) the a0 = 0 slice of a smooth 13-dimensional family of symmetric jets (the tangent
     counts say so at first order), i.e. are the symmetric crossing jets limits of symmetric regular jets?
3. **B.** Folds: frozen rank 36, total family smooth, a0 a submersion. Is every point of B a simple fold (two sheets,
   one rational double point) or are there cusps? M68 did not measure B's degree on a line (3 GB).
4. **Stage >= 10.** The crossing locus keeps 6 free tops at every stage while the regular family loses about 5
   dimensions per stage, so Lemma K is silent.
   - What does closure of the total stage-10 family impose on a crossing stage-10 jet: only the tops, which higher
     stages fix anyway, or also low data?
   - Test this on the only stage-10 crossing jets that exist, the symmetric ones, and say what it would mean at a
     point of Z if one were ever found.

**What is known (pointers).**
- `PRIOR_ART.md` (all of it, with `prior/`).
- Facts e6dbe69f, d3987f71, 841e645a, dd5bb762, 13abce5a, 5b284e96, 2126543d.
- `swarm/X40/result.md` Sec. 1, 5-7, `closure_audit.md`, `REVIEW.md` verdicts 1-2, 11, 13 and Errors 3.
- `swarm/M68/PRIOR_ART.md` T2-T4.
- `swarm/M70/REVIEW.md` verdict 5.
- `swarm/M52/result.md` Sec. 2; `swarm/M61/review/ref_runs.txt` Sec. 3-4.
- `swarm/M92/PRIOR_ART.md`; K72, K78, K88.
- `swarm/X41/MISSION.md` and `result.md` (the face s0 = 0, Gamma11).
- `rounds/R11/IDEAS.md` I27, I56, U2, U28, U31, U34.

**What is wanted.** Section 1 to 4's answers as statements with evidence levels, written so that a reader sees why
each degeneration has the shape it has (local models, not only ranks). Lemma K written as a proof with its scope.
A section "What this says about the structure". New ideas and unexplained observations for `rounds/R11/IDEAS.md`.

**What we learn.**
- If it works: a picture of the cover's boundary that the edge questions can use (M94 at s0 -> 0 and U28; Route C's
  edges, `swarm/M87/PRIOR_ART.md`; ET0 on h0 = 0), and the precise sense in which the finite stages, through contact
  and not closure, capture an analytic field at the crossing.
- If it fails: the closure line closes, with the reasons recorded.
- Either way it decides no part of (AX).

**Standards.** `rules/COMMON.md`. Every computation mod p is a CLAIM at its points. Say which engine (M25's
`pjet.py`; a second engine for any decisive count: qexp/CORE10 via `qslib.engines`, or M40's model) and which prime.
Frozen and total closure must never be conflated: state the columns of every rank. A failed Jacobian test is not an
exclusion.

**Required reading.** As listed under "What is known"; `PRIOR_ART.md` first.

**Overlap.**
- M94 (I56/U28, the edges of E_T(R)): items 1-2 touch its s0 -> 0 and h0 -> 0 edges. Coordinate through the
  orchestrator; do not compute the stage-10 rows' asymptotics on E_T(R) (M94's question).
- M88 T2 (ET0 on h0 = 0): do not run ET0.
- M93: none.
