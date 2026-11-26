Last updated 2026-11-26 18:38 by the short referee of X42 (Claude Opus 5.5)

# X42 review: the container curve E_T as a route to (AX)(i) in characteristic 0 (prior-art check without a lane)

Refereed: `PRIOR_ART.md` (Sec. 0-7), `MISSION.md` (the brief for this referee) and `prior/` (README.txt, runs/). The
user decided on 26 Nov that X42 launches no lane. Evidence words: `rules/COMMON.md`. My script and log: `review/`.
Every run went through `swarm/sw run X42` on cores 0-3, one at a time, at most 2.6 GB.

Summary: the check's answer stands. Its three arguments hold: step 1 is walled by degree, step 2 is mis-posed, and
step 4's premise fails. I made two of them sharper.
- Step 2's re-posed statement, "E_T ∩ {G1 = G2 = 0} is empty", is the open fact 09dced9c read through 2755f7f2. The
  graph already has it, and it needs no E_T.
- Part of step 4's size count is exact: the ends of E_T at h = ∞, counted with multiplicity, number at least 10219.
The membership claim (Cramer reduction) is a corollary of 2755f7f2 by the Nullstellensatz, and I added it as a note
there. The first test reproduces: the input hashes, one row with identical F4 counts, the Kummer variants checked
against my own substitution, and the jet-weight search, which I widened. Overstatements: Errors 1-5, all minor.
Ideas: the route goes to IDEAS as tried and not to be carried over. The p-adic reading of 319e2825 goes in as a
conditional entry.

## Verdicts

1. **Step 1 is walled by degree, and weights do not move it** (Sec. 0 item 1, Sec. 4). **Accepted in outline.** The
   cited inputs are exact or numerical as cited. The algebra is exact. "Walled" is heuristic.
   - Inputs checked against their sources:
     - E_T has more than 10^4 points over h = 1 (902f1626, exact) and at least 183889 on M65's component (edc3b52d,
       numerical).
     - M70's P43: OUT_OF_MEMORY at 398 GB in F4 degree 36, largest matrix 4.2 M x 21 M (`rounds/R10/JOBS.md` 11-22
       21:05). It ran in an elimination order (`-e 10`, `-G g2`), not in DRL (Errors 2).
     - M70's L31 ran in solve mode and was still in F4 degree 13 at its 80000 s timeout (75 GB; JOBS 11-23 12:09).
     - (i)'s own lines close in 1.7-19 s at stage 11 and 66 s at stage 10, at most 212 MB (`swarm/M60/result.md`
       lines 28-44).
   - The algebra (my own argument):
     - A Kummer substitution x -> x^w of the unknowns multiplies a zero-dimensional ideal's vdim by prod w (K70, with
       controls). A true weighted order (msolve has none) leaves the quotient's dimension unchanged.
     - So a weighting can shorten F4's path to a `[1]`. It cannot shrink a zero-dimensional output. A plane section
       of E_T is such an output, of degree sum_C deg(h|C) > 10^4 in characteristic 0, and the same at good primes.
       Mod p it is the degree of E_T mod p; at least 126 is shown at 43 and 53 (29d8475f).
   - "Walled" is heuristic. A basis of a degree-D ideal has at least D standard monomials, and P43 died at 398 GB.
     The argument rules out weighted F4. It does not rule out methods that list points, such as geometric resolution
     or monodromy mod p. Those would still produce 10^4-2e5 points and then meet step 4. K79 and K88's Reopen clauses
     already record this.
   - "A generic line misses E_T" holds if dim E_T <= 1, which is a CLAIM (`rounds/R10/container_theorem.md`
     Sec. 3).
   - A unit of E_T on a line is not empty of meaning: by dd5bb762 it implies (i) on that line. That is a statement
     (i)'s own lines decide in seconds, so it adds nothing (Errors 1).

2. **Step 2 is mis-posed** (Sec. 0 item 2). The orchestrator's framing was "cut E_T by two of the three residual
   functions to a finite set, then test the third". **ACCEPTED (dimension count; my own argument).** The size of
   E_T ∩ {G1 = 0} is heuristic.
   - Let C be a one-dimensional component of E_T's closure. Every component through a certified point is one: such a
     point is a regular zero of a square system with h as parameter (902f1626).
   - (i) on E_T is three functions (2755f7f2 Corollary 4, where rank L = 2): the two coordinates G1, G2 of (F1..F4)
     in ker L(y), and F5. Globally, use F1..F4 with L F = 0 on E_T.
   - A regular function that is not identically zero on C vanishes at finitely many points. F1..F5 are non-zero at
     both F_p-points of M70's components (M73).
   - Two such functions have a common zero on C only by coincidence. So "C ∩ {G1 = G2 = 0}" is empty in general, and
     testing G3 on it is vacuous. The statement to prove is that emptiness, a condition with margin 1 on a curve.
   - By 2755f7f2, that emptiness on all of E_T is "F1..F4 have no common zero on the stage-9 cover" (09dced9c, open;
     its note already says "on E_T it is two conditions on a curve"). Mod p it is a three-parameter unit like W11ALL.
     Over Q it has M93's lifting problem. It needs no E_T (verdict 4).
   - The finite set is E_T ∩ {G1 = 0}. Whether it is larger than a plane section depends on deg(G1|C) against
     deg(h|C). Neither is known, so this is heuristic, as the check says.
   - Scope: on a two-dimensional component (not excluded, container theorem Sec. 3) two functions do cut a finite
     set. There the orchestrator's count would be the right one.

3. **Step 4's premise fails** (Sec. 0 item 3). The premise is that E_T's ends are few, so that a finite set on E_T
   lifts to Q. **Accepted in outline.** The lifting logic is ACCEPTED. The size has one exact part, which I added.
   The rest of the size is heuristic.
   - The logic (re-derived):
     - Let X be the finite set and p the prime. A Q-bar point of X that is p-integral, with h g s a p-unit, reduces
       into X mod p. So F_p data exclude exactly those points.
     - The other points reduce to X's closure over Z_(p) at the boundary: x-infinity, parameter infinity, or
       h g s ≡ 0 (the guards).
     - Hensel gives one characteristic-0 point per simple mod-p point. That is a lower bound, never the missing upper
       bound.
     - So a lift needs "no escape at p". Properness at p, a known characteristic-0 count, or thick-boundary units
       (K84) can certify it.
   - The size: exact part (new; it rests on 902f1626 and on the theory of curves).
     - Let C be a component through certified points and C~ its smooth projective model. h is non-constant on C
       (transversality), so it has deg(h|C) poles on C~, counted with multiplicity. All of them lie at places outside
       the affine curve, since h is finite on C. These are the ends at parameter infinity.
     - C has at most deg(h|C) points over h = 1. Summed over the components through the 10219 certified points,
       sum_C deg(h|C) >= 10219.
     - So E_T's ends at h = ∞ number at least 10219 counted with pole order.
   - Heuristic part:
     - the number of distinct ends;
     - the ends over s = 0 and g = 0. K88 extrapolates about 5e4 E_A points on M65's component, and b5b9aa4b has 45
       distinct real ends at g = 0 from 49 resolved arcs.
   - "As families they lie over M93's edges": ACCEPTED as a reading. The boundary strata above are B1-B5 of
     `swarm/M93/PRIOR_ART.md` Sec. 5 (M87).

4. **The Cramer reduction needs E_T only through membership** (Sec. 0 item 4, Sec. 1). **ACCEPTED (proved: a
   corollary of 2755f7f2 by the Nullstellensatz).**
   - The precise statement. Work over Q, or any field of characteristic 0.
     - Take any polynomial in the coordinates of M40's model and (h, g, s) that vanishes on E_T. For instance, the
       27-minors of [C | v_P c_P + v_u c_u]: they vanish where v is in Pi, and wherever rank C < 26.
     - Such a polynomial lies in rad(J : (h g s)^∞), where J is generated by the invariant stage-9 conditions and F1,
       ..., F4. F5 is not needed.
     - Hence it also lies in the radical of (i)'s ideal at stage 10 (J + F5), and of its stage-11 ideal (by
       dd5bb762).
     - Proof: 2755f7f2 puts V(J) ∩ {h g s != 0} inside E_T, with no rank assumption (x in col C iff kappa.x = 0 for
       every kappa in the left kernel). Radical membership over Q-bar is the same as over Q.
   - Mod p it needs the model and the identity over Z_(p). M96's referee found the proof's own constants to be units
     for p >= 11. The model's pivots were not checked here, and nothing here uses the mod-p version.
   - In M60's coordinates (W11ALL, M93's units), E_T's conditions exist only through the dictionary nr2 = -e3_3 - 2hs,
     ni2 = -e3_1, a CLAIM at 14 slices (176699ef).
   - Reading. "No (i) computation needs E_T as input" holds for the answer of a unit computation, since the radical
     is unchanged. It does not hold for the cost of a run, nor for thick ideals: I + theta^k changes when radical
     members are added. The check's own idea 2 rests on exactly that.

5. **First test** (Sec. 5; claim 5). The claim: E_T's s-line (3, 7, t) mod 65521 in M70's kernel form did not close
   under seven weightings at 2.6 GB, nor under three at 4.5 GB with `-m 300`. No jet weighting in 1..4 covers every
   unknown. **CLAIM (measurements mod 65521, one engine); reproduced** (`review/reruns.txt`).
   - Inputs regenerated by the README's commands, 1.7 s each:
     - L31.ms has sha256 61732ae3..., equal to M70's L31 in `swarm/M70/cluster/README.md` and in its job log
       `rounds/R10/cluster_out/M70_ET_LINES/L31_30083788.txt`. So the cached cores are M70's.
     - ls_65521.ms has sha256 5a34e4e2..., as in the README.
   - Row k = 2, g = 4, and with it k = 2, g = 1, at 2.6 GB, 94 s in all:
     - the same variant hashes (86aa4cc1..., a351e561...);
     - the same F4 counts: degree 20, 3413 zero reductions, 120 rounds; and degree 19, 3978, 72;
     - wall 43.5 s against 42.6 s;
     - both stopped by the memory cap.
   - Both Kummer variants agree with my own substitution (unknowns squared, z -> z^4 or z), done by
     `review/kummer_check.py`. It has its own parser, uses no qslib or cal104 code, and compares 12 polynomials and
     11686 terms: EQUAL.
   - `--wsearch 4` reproduces: no jet vector in 1..4 covers every unknown. I widened it to w0..w3 = 3, 4, 6, 8: still
     none, with w0, w1, w3 and e3_1 uncovered. M70's wider search (w individually) had found none either.
   - The runs are reported as unfinished, not as results (`rules/COMMON.md`), and the check says what they do not
     show. On the "21k pairs" figure, see Errors 3.
   - Scope: one s-line, M70's kernel form, one prime. Planes argued, not run.

6. **The three ideas** (Sec. 7). **Heuristic.**
   - (a) **The p-adic reading of 319e2825 at M93's g0-edge: plausible.**
     - 319e2825's argument is algebraic in g. Write y_hi = t v + b. F_i is affine in y_hi. The chain identities give
       t dF_i.v = O(t g^2) for i <= 4, and F5 gains 2240 h s rho (t g).
     - Read with v_p, and suppose 2240 h s rho is a unit and the rest integral. If v_p(t g) < 0, then v_p(F5) < 0,
       which contradicts F5 = 0. Otherwise the point reduces to an (AX0) jet mod p with F1..F4 = 0, which Z_0 mod p
       excludes (98b7cf3a, `[1]` at two primes, CLAIM).
     - What is missing:
       - a p-adic counterpart of Proposition P (0d44ccda, analytic), which gives the decomposition; this is I83's
         chain chart, regular over Z_(p);
       - 13108f34's identities over Z_(p) (they are CLAIM mod p);
       - 319e2825's open strata;
       - M60's stage-11 core matched to M40's model over Z_(p).
     - It also concerns the corner g0 x x-infinity (the jet escapes along k0), which a unit at finite coordinates
       does not cover. So it may matter even if 30636367 answers. Not checked.
   - (b) **An E_T-restricted boundary unit: sound** in characteristic 0 by verdict 4, once E_T's conditions are exact
     in the unit's coordinates. Today the dictionary is a CLAIM. Low prior: on a line E_T's forms cost more than
     (i)'s by over 10x in memory (verdict 5).
   - (c) **I92's first test** is `rounds/R11/IDEAS.md` I92 already. Nothing new.
   - The odds for the route as posed, below 1 %, are heuristic and consistent with verdicts 1-3.

## Errors and overstatements

1. `MISSION.md` line 8, "On a line, E_T's ideal is a unit and says nothing about (i)", and `PRIOR_ART.md` line 26,
   "a unit test of E_T, not of (i)". A unit of E_T on a line implies (i) on that line (dd5bb762). Correct: "it implies
   only (i) on that line, which (i)'s own lines decide in seconds".
2. `PRIOR_ART.md` line 138, "P43 already died at 398 GB in DRL". P43 ran in an elimination order (`-e 10`, `-G g2`;
   JOBS 11-22 21:05). Sec. 2's row says "-e 10" correctly.
3. `PRIOR_ART.md` line 169, "21k pairs, matrices about 1e5 x 2e5". That is the g = 1 run (20140 pairs, 105733 x
   207414). At g = 2 and 4 the list grew to about 30k pairs, with largest matrices 5.4e4 x 1.4e5 and 2.9e4 x 1.2e5
   (`review/reruns.txt` item 5). The reading, that the list was still growing, holds.
4. `PRIOR_ART.md` line 30 (step 2). Two things are missing:
   - The re-posed statement is the open fact 09dced9c (through 2755f7f2), which the check does not name.
   - The count holds on one-dimensional components only (verdict 2, Scope).
5. `PRIOR_ART.md` line 40, "heuristically 1e4-1e5 points". It is exact with multiplicity for the ends at h = ∞
   (>= 10219, verdict 3). The rest is heuristic, as stated. A sharpening, not an error.

## Graph changes

- 2755f7f2 (Common zeros of F1..F4 on the stage-9 cover lie in E_T (M96)): one note bullet, the radical-membership
  consequence and its reading (verdict 4); `updated`. No new facts, no evidence entries, no status changes.
- `swarm/sw facts check`: passes (0 errors; one warning, on 0e3b3ff8, not from this review).

## Knowledge changes

- K63 (`knowledge/mathematics.md`):
  - in the Lesson, the E_T sentence extended: no help under weights or as a route to characteristic 0;
  - in the Scope, X42's weighted line;
  - Source;
  - index line.
- `knowledge/attempts.md`, (AX)(i): a new line for X42 (walled at step 1, mis-posed at step 2, step 4's ends of
  plane-section size; scope).
- `knowledge/review_log.md`: a section with one row per entry touched.

## Ideas and unexplained observations

Added to `rounds/R11/IDEAS.md`:
- **I97**, the route itself. Tried by X42's check: did not work. Not to be carried over. The low-prior remainder
  (idea b) is recorded there as one line.
- **I98**, the p-adic reading of 319e2825 at M93's g0-edge (idea a). Open and conditional: it matters if the gate's
  g0-edge unit (30636367, 380G) does not answer. It may also matter for the corners g0 x x-infinity (verdict 6).
  Its first test is I83's.
- Idea c is I92, unchanged. The check tried no existing IDEAS entry.

## Open ends

- M93/GATE 30636367 (the g0-edge unit at 380G). Its outcome decides whether I98 matters for that edge.
- Nothing to run for X42.

Usage: 18:24-18:38 wall. About 2 minutes of runs through `swarm/sw run X42` on cores 0-3, all at most 2.6 GB:
- the generators, twice;
- one cal104 row pair, 94 s;
- six jet-weight searches, about 2 s each;
- two Kummer comparisons.
No cluster jobs; the cluster was not accessed.
