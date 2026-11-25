Last updated 2026-11-25 09:27 by the short referee of M87's prior-art check (Claude Opus 5.5)

# Review of M87's prior-art check (Route C for (AX)(i); lane not launched)

Input: `swarm/M87/PRIOR_ART.md`, `swarm/M87/prior/trop_scan.py`, `trop_scan_results.txt`, the unlaunched brief
`swarm/M87/MISSION.md`; 97c10cc1, K78, K84, `rounds/R10/STRATEGY_i.md` Route C, `rounds/R10/panel/answer_fable.md`
Sec. 5-6. A short review (`rules/ORCH.md`, "A lane's life", step 2), about 50 minutes. Reruns:
`swarm/M87/review/rerun.txt` (the plane core rebuilt at h0 = 3 and h0 = 5, 35 torus tests, two small scripts in
`swarm/M87/review/`). The builds and the scan ran before the rule of d38977e, in a 6 GB systemd scope on cores
12-15. The two scripts ran through `swarm/sw run M87`.

## Verdicts

1. **The mechanism.** Accepted in outline. Heuristic where marked.
   - "No component of the closure of Z dominates the h0-axis" means the same as "the generic plane, over the
     algebraic closure of F_p(h0), carries no failing jet". Z is constructible, and a component dominates exactly when
     its generic fibre is non-empty. This is correct.
   - 97c10cc1 decides the whole plane for g0 s0 != 0, with no further guard (g0 = 6 and -12 are closed by the lines).
     So I + (h0 - 3) is the unit ideal in the ring with g0 and s0 inverted, and 1 - (h0 - 3) r lies in I.
   - From this, a failing jet over the closure of F_p(h0) has a coordinate among g0, 1/g0, s0, 1/s0 and the core
     unknowns with negative valuation at every place above h0 = 3. This is correct, and it is K84's Lemma V with the
     uniformiser h0 - 3.
   - Three planes, one transverse to each axis, are enough. Every positive-dimensional component dominates some axis.
     This is correct.
   - "Route C can run entirely mod p" is heuristic, and right only with one precision the file does not state:
     - in equal characteristic, the half (T1) of K84 holds automatically on the plane at some order k (Errors 3);
     - the content is (T2): h0 - 3 is a nonzerodivisor on the thick boundary ideal I + theta^k at the boundary point;
     - this is a computation with h0 a ring variable near the boundary, at each boundary stratum. The plane alone does
       not give it.
   - The generic-flatness remark (mod p against Q) is acceptable as a CLAIM-level statement.
2. **The strata B1-B5.** Accepted in outline. Complete for the plane, with two corrections:
   - The valuation argument gives B1-B4 directly, with the corners as intersections. No compactification is needed.
     The blow-up remark is imprecise (Errors 1).
   - B5 is right. Neither STRATEGY_i nor the agreed question had it. On g0 = c and s0 = c, h0 -> 0 is a boundary,
     because h0 is a guard of the core.
   - The cost of B5 is understated (Errors 2): the points of C0 cover the limits with bounded raw jets, and jets that
     escape as h0 -> 0 are a further edge analysis.
   - B3's "exact solution of the limit system" is open: Fable's field solves the system at h = k = 0 (hand check,
     unrefereed, W = 0). Whether it is a limit of the plane family in some chart is exactly the open question.
3. **The first test.** The computation is reproduced (CLAIM mod 65521, one prime). Its reading is rejected: the
   torus zeros do not measure the edges.
   - **What reproduced:**
     - the monomial pre-scan gives the same counts in all ten regions;
     - 30 sampled rays (3 per region) match the reported proportions;
     - the three named rays give the same answers;
     - on inf_bounded the initial forms are x-free; on dil_inf they involve only nr2.
   - **What the test is:** a generator-level prevariety of the plane core alone.
     - The plane's ideal is the unit ideal in the torus (97c10cc1), so its initial ideal contains 1 for every weight.
       Every torus zero of a plane initial system is a generator-level artefact: "120 of 120 rays to infinity active"
       and the 9, 3, 58 and 80 survivors elsewhere say nothing about any edge.
     - The object that matters is the family over the place h0 = 3. Its generator-level initial forms are the plane's
       ones: the row supports at h0 = 3 and h0 = 5 agree up to 11 of 435081 monomials (rerun.txt item 4).
     - So the scan's exclusions are genuine generator-level exclusions of failing branches in those directions. They
       hold for sampled rays, branches in the torus (a core unknown that vanishes identically is not covered), and
       except where one of the 11 monomials is w-minimal.
     - Its non-exclusions are uninformative, as K78 says. Ideal level, with h0 - 3 kept as a variable, is needed.
   - **Is the activity at infinity a core artefact, as the checker suspects?**
     - Yes in the general sense above, which holds as much in raw coordinates.
     - "Pivot inflation" is not shown. On inf_bounded the 50 x-free top forms share the factor
       s0^3 (s0 + g0/4)(s0 + g0/2)^2, so only two special directions survive there.
     - These are the directions of g0 + 4s0 and g0 + 2s0. A heuristic match: D_ell's boundary v0 = g0 - 4h0 + 4s0,
       and M46's minor 2h0 - g0 - 2s0.
     - New: with bounded core unknowns, g0 -> infinity alone and s0 -> infinity alone are excluded at generator level.
4. **The conclusion "Route C walled at the edges".** Heuristic, a fair judgement once the reason is changed.
   - The cost list is right as an order of magnitude:
     - two planes;
     - B5;
     - about ten ideal-level edge analyses, each (T2) with h0 symbolic near the boundary;
     - lifting, only for exactness.
   - The payoff is right: a CLAIM that decides no point of D_ell.
   - B3 is a genuinely non-trivial edge if Fable's field is a limit there.
   - "The gate fails at leading order" is not a reason: a leading-order test on the decided plane could neither pass
     nor fail (verdict 3).
   - Scope of the stop: Route C in its plane form. Not measured: any edge at the ideal level.
   - The user's drop stands on cost and payoff, and the ledger records it so.

## Errors and overstatements

1. PRIOR_ART "What is new" item 2, first bullet:
   - "P^1_h x (compactified (g0, s0)-plane) x jets ... is the blow-up of P^3 along Fable's line" is imprecise. The
     blow-up is a P^2-bundle over P^1_(h:k), not a product.
   - The two agree over the affine h0-line, which is all the argument at h0 = 3 uses.
   - The jets are not compactified; B4 takes their place.
2. Item 2, B5: "B5 costs the finitely many points of C0 ∩ {g0 = c} and C0 ∩ {s0 = c}" covers the limits with bounded
   raw jets only. Escape of raw jets as h0 -> 0 on g0 = c or s0 = c is one more edge analysis per transverse plane. The
   core cannot be used there, because h0 is its guard.
3. Not stated, and it changes the cost reading of item 1:
   - in equal characteristic, (T1) on the plane is automatic at some order: the plane is unit off the boundary, so
     theta^N lies in I_3 near a boundary point;
   - all of an edge's content is the order k and (T2), with h0 symbolic.
4. "Cheapest decisive first test", the reading, and the recommendation's first bullet:
   - "every sampled ray to infinity is active" and the region table are read as measuring the edges. They do not
     (verdict 3).
   - "Every torus zero is evidence of non-exclusion" holds at generator level only. At the ideal level of the plane,
     every weight is excluded.
5. MISSION.md (unlaunched): "So M60's core is the wrong object at infinity" should read "a plane-only leading-order
   test is uninformative at any edge". The raw conditions would have the same defect unless h0 - 3 is a variable.

## Graph changes

None. Nothing here is proved and graded by this review.

## Knowledge changes

- **K86** (new, `knowledge/methods.md`, index line under Methods): leading-order tests on a decided plane are
  uninformative at its edges. Keep the transverse parameter as a variable. In equal characteristic, (T1) is automatic
  and (T2) carries the content.
- **`knowledge/attempts.md`**, (AX)(i):
  - new line "M87 (round 11 prior-art check; no lane)": Route C, where it stopped, its scope and pointers;
  - the "Not tried" paragraph: R11 I76 added to the open ideas.
- **`knowledge/review_log.md`**: section "Short referee of M87's prior-art check (25 Nov)", one row per entry touched.

## Ideas and unexplained observations

- **I76** (new, `rounds/R11/IDEAS.md`), the checker's proposal made concrete:
  - first, the boundary at infinity of the h0 = 3 family in raw coordinates: is Fable's field a limit of stage-11
    jets with k != 0 at h/k = 3?
  - second, the edge g0 -> 0 (U28, real fields);
  - the first test keeps h0 - 3 as a variable.
- **I67:** its first test was "worth it only if Route C is taken up". Its state now points here, since Route C was
  dropped on 25 Nov and needs no lifting for a mod-p CLAIM.
- **Not entered** (one observation, heuristic): the two special directions at infinity on inf_bounded. They belong
  to the generators, not to (i).

## Open ends

- None pending. If Route C is reopened, start from I76 and K86, not from the plane scan.
