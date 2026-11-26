Last updated 2026-11-26 10:53 by the prior-art check of M98 (Claude Opus 5.5)

# M98: zero torsion g0 = 2h0 at infinity: where tau enters, and the (i) side (ledger U31; U34 explained)

**Kind: awaits the user's choice.**
- Recommended: no lane now (`PRIOR_ART.md` Sec. 7). The first test explains U34, and the check goes to a short
  referee.
- If the user wants the rest explained, run an exploration lane (`rules/LANE.md` item 7) on the questions below. It
  has no required result.
- A target lane does not fit: nothing here decides a statement.

**Model:** Fable, effort xhigh (Opus as the fallback). **Cores:** the orchestrator's block (12-15 for this check).
**No time limit.**

Rules: `rules/COMMON.md`, `rules/LANE.md`. Read `swarm/M98/PRIOR_ART.md` first: its Sec. 0 and 4 are the starting
point.

## The question

Why does zero axis torsion, tau = g0/2 - h0 = 0, make the stage-9 system at infinity degenerate, in (ii-a) and in (i)?

## What is known (do not redo; pointers)

- **(ii-a), exact over Q** (`PRIOR_ART.md` Sec. 4, T1). On the stratum {nr2 = 0} the wt-top forms of chart N's two
  lowest rows (stage 9, M52's core c0 and c4) are s1v times two linear forms in (a3v, a2v^2):
  - c4: 3 h0 a3v + 2 a2v^2;
  - the combination [c0] + g0 [c4] (the forms without their guard factors): -4 h0 tau a3v.
  - Their determinant is 8 h0 tau.
  - On S = {nr2 = 0, 3 h0 a3v + 2 a2v^2 = 0} every top form of every row (stages 9, 10) is tau s1v times a
    polynomial. So S lies in the boundary iff tau = 0 (off the guards).
  - Gamma = S ∩ {s1v = 0} lies in the boundary at every (h0, g0).
  - Off tau = 0 the boundary is curves at the points tested. A census mod 101, 103 and 1009 on h0 = 1, 2 (CLAIM)
    finds no other dimension jump off the guards.
  - So U34's relation is g0-free, and g0 enters only through tau.
- **(i), exact.**
  - M46's boundary point C4 depends on (h0, g0) only through q = g0 - 2h0 = 2 tau (and on s0).
  - At tau = 0 it is absorbed into the boundary curve C1 = {nr2 = nr3 = 0, s1v + ni2 = 0} (T4, at points).
  - The projective dimension does not jump.
- **M78's 13 monomials on g0 = 2h0** (edcba67e) are background x s0 coefficients of the kind
  (c h0 - g0) s0 + k nr2. The same kind gives many other lines (T2, T3).
- **S1.** tau is exact and s0-independent (2126543d). S1's first-order involution iota_1 is not a symmetry of D. On
  s0 = 0 it maps g/h = c to 4 - c, with the fixed lines h0 = 0 and tau = 0.
- **Not useful.** Pivots: M52's core has no pivot with the factor g0 - 2h0. CORE10's core[14] content does not cause
  X38's root (X38).

## What is wanted (questions, in this order of value)

1. **Where tau enters.** Trace the nr2 = 0 top forms of c0 and c4 to qexp's raw conditions (stage, label) through M52's
   elimination (`swarm/M52/core.py`), and find the term that carries tau. Hypotheses to test:
   - (H1) tau enters through Im m'(0) = -(tau + 2 s0) (`swarm/M31/qexp.py`: p = m'(0)), i.e. through the frame
     rotation J in M_B = h K + tau J (2126543d (b)). A test: give qexp's p and a1 independent symbols.
   - (H2) a hidden grading of the top forms in which tau, not g0, is the natural parameter (compare M68's grading for
     (i)).
   - (H3) the determinant h0 tau is odd under iota_1 restricted to s0 = 0; test whether the top-form system is
     iota_1-covariant.
2. **The (i) event.**
   - Is the drop 536 -> 534 on g0 = 2h0 the absorption of C4 into C1? Count the escaping sheets near a point of the
     plane, e.g. (3, 6 + eps, 1), by a Puiseux or local-length computation.
   - Does the s0 -> 0 limit of this event meet (ii-a)'s surface S? CORE10 has no a-variables; work in qexp's raw
     coordinates or in the (ii-a) core at s0 != 0.
3. **(ii-a)'s escape count.** Do the 6 sheets lost on g0 = 2h0 (338 -> 332, M61 referee) go to S, and why 6?
4. **The other roles.** Are X41's guard g0 - 2h0 (fibre 8 of 9), core[14] = (2h0 - g0) core[2] and X38's root the
   same event as 2.? One sentence each with its evidence, or "not the same".
5. **Meaning.** Read S, and C4's limit, as jets: the weights wt make a = eps phi(X/eps) and s = sigma(X/eps) a
   boundary layer along the symmetry line. Say whether tau = 0 frees a symmetry or a scaling of the layer's leading
   equations. A heuristic is acceptable; say so.

## Stop

- Stop when 1 and 2 are answered or walled, with the reason.
- Stop earlier if 1 shows that tau has no single origin. Then say so and give the bookkeeping that shows it.
- A local limit is an unfinished run, never a result.

## What we learn

**If it works:**
- one sentence that explains U31's roles at the level of the equations;
- a rule for which special lines a plane program meets at infinity, read off the low rows instead of measured.

**If it fails:**
- U31 is recorded as "an algebraic coincidence of two low rows", which is still an explanation of U34;
- the plane programs lose nothing.

## Standards

- `rules/COMMON.md`: evidence words; every computation through `swarm/sw run`; at most 3 GB by default; one heavy
  process at a time.
- Singular through `qslib.singular.run`; msolve inputs through `qslib.msolve.write_input` and linted.
- A structural claim needs an exact identity over Q (symbolic in the parameters) or is called heuristic.
- A statement at points is a statement at those points (K20).

## Required reading

`swarm/M98/PRIOR_ART.md` Sec. 6 (the full list). In short:
- `swarm/M98/prior/`;
- facts 2126543d, 5cedd853, edcba67e;
- K55, K71, K78;
- `swarm/S1/result.md`;
- `swarm/M46/theorem.md` Sec. 3;
- `swarm/M68/PRIOR_ART.md` T2;
- `swarm/M83/theorem.md` Sec. 8.3-9.1;
- `swarm/M86/result.md` Sec. 6;
- `swarm/M31/qexp.py`, `swarm/M52/core.py`.
