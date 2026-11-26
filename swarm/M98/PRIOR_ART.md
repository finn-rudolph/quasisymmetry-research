Last updated 2026-11-26 10:53 by the prior-art check of M98 (Claude Opus 5.5)

# M98 prior art: why is zero torsion g0 = 2h0 special? (ledger U31 with U34, `rounds/R11/IDEAS.md`)

Evidence words of `rules/COMMON.md`. Nothing here is refereed. Scripts and logs: `swarm/M98/prior/` (all runs through
`swarm/sw run M98`, cores 12-15, under 0.3 GB except where said).

## 0. The answer in brief

- **(ii-a): one mechanism, exact over Q.** The two lowest rows of (ii-a)'s chart N (stage 9, M52's core rows c0 and
  c4) have wt-top forms that, on the boundary stratum {nr2 = 0}, are s1v times two linear forms in (a3v, a2v^2).
  Their 2 x 2 determinant is 4 h0 (g0 - 2h0) = 8 h0 tau. In a basis of the span (the forms without their guard
  factors h0 g0^k (8h0 + g0)^2):
  - [c4] = s1v (3 h0 a3v + 2 a2v^2), for every (h0, g0);
  - [c0] + g0 [c4] = -4 h0 tau s1v a3v.
  - Every top form of every row (stages 9 and 10) vanishes on the curve Gamma = {nr2 = s1v = 0,
    3 h0 a3v + 2 a2v^2 = 0}, for every (h0, g0).
  - On the surface S = {nr2 = 0, 3 h0 a3v + 2 a2v^2 = 0} every top form is tau s1v times a polynomial (up to guard
    factors).
  - On tau = 0, S lies in the boundary. Off the guards, a surface of this shape exists only there (Sec. 4, T1).
  - A census mod 101, 103 and 1009 on two lines (CLAIM) finds no other dimension jump of the boundary off the guards.
- **U34 is answered.** The relation is 3 h0 a3v + 2 a2v^2 = 0 at every (h0, g0): it is c4's top form on nr2 = 0. g0
  does not enter it. g0 enters only through tau, in the second row, which kills the surface unless tau = 0. On
  tau = 0 the relation can also be written a3v = -4 a2v^2/(3 g0). This fits M83's observation that Z2's triple
  corner has a3v/a2v^2 = -2/(3t) for every t on g0 = 6.
- **(i): an event of the same family, not shown to be the same.**
  - M46's boundary point C4 of (i)'s stage-9 system at infinity depends on (h0, g0) only through q = g0 - 2h0 = 2 tau
    (and on s0). This is exact, from M46 Proposition 1.
  - At tau = 0, C4 is absorbed into the boundary curve C1 = {nr2 = nr3 = 0, s1v + ni2 = 0} (exact over Q at three
    points on the plane and three off it; T4).
  - Unlike (ii-a), the projective dimension stays 1.
  - That the two escaping sheets of (i) (536 -> 534) are this absorption is not tested.
- **The other roles are weaker.**
  - M78's 13 failure monomials on g0 = 2h0 (edcba67e) are background x s0 terms whose coefficient carries 2h0 - g0.
  - The same raw coefficients give the lines c h0 - g0 for c = 3, 4, 6, 20/3, 40/7, ... (T3), so M78's g0 = 2h0
    is one line of a generic family. It is not shown to be the (ii-a) event.
  - X41's guard, CORE10's core[14] = (2h0 - g0) core[2] and X38's certificate root were not tested.
- **Physics: not found.** The determinant h0 tau vanishes exactly on the two fixed lines (h0 = 0 and tau = 0) of S1's
  first-order involution iota_1 restricted to s0 = 0 (there g/h = c -> 4 - c). This is a hypothesis, not tested.
  S1 found that iota_1 is not a symmetry of (i)'s escape cone D.
- **Recommendation (Sec. 7).** U34 needs no lane: the findings go to a short referee. U31 narrows to (i)'s roles and
  to "where tau enters at the raw level". This is optional for an exploration lane (Fable); `MISSION.md` is written
  for that case. It is low priority:
  - for (ii) the line g0 = 2h0 lies outside D_ell (g (g - 4h) = -4 h^2 there);
  - in family form the class t = 3 closes like any other (M85 REVIEW, Open ends 3; closed by M86, CLAIM).

## 1. The question, checked

- U31 lists five roles of g0 = 2h0. U34 says that at t = h0 = 3 on g0 = 6 everything special lies on
  3 h0 a3v + 2 a2v^2 = 0, and that how g0 enters is not known.
- The candidates of the question were:
  - a degeneration at tau = 0;
  - a symmetry;
  - a factor of a discriminant, resultant or pivot;
  - the physics.
- The search shows the "pivot" candidate is ruled out for (ii-a): M52's core has no pivot with the factor g0 - 2h0
  (its pivots are monomials times powers of 8h0 + g0: `swarm/M52/work/core_iia_L10_nr2_top_allow.json`, key
  `elim`).
- So the jump must sit in the system at infinity. Test T1 looked there.
- Premise checked: tau = g0/2 - h0 is exact for every jet (2126543d (a); S1 D1; M40 Lemma 1). It does not depend on
  s0, so a plane g0 = 2h0 of (i) for all s0 is a plane tau = 0. By contrast qexp's own first-order data
  a1 = g0/2 - 2h0 + 2s0 and Im m'(0) = -(tau + 2 s0) depend on s0.

## 2. Closest earlier attempts

| lane | what it did on g0 = 2h0 | files |
|---|---|---|
| S1 | tau = g0/2 - h0. On s0 = 0 the tau = 0 symmetric jets are rotation (axisymmetric) jets with g v = -4 h^2 < 0. "No physical explanation found" for the other lines. iota_1 is not a symmetry of D (CLAIM, 6 points per plane). | `swarm/S1/result.md` table l. 99, Sec. on loci l. 147-183, `involution_planes.txt`; REVIEW verdict 13 |
| M31, M40 | g0 = 2h0 is a degree-drop plane of (i)'s stage-9 cover (534 of 536). | `swarm/M31/theorem.md` l. 185-193 |
| M42, M46 | (i)'s stage-9 system at infinity, B = (2, 4, 1, 3, 2): the point C4 with q = g0 - 2h0 in every denominator; it leaves the chart nr2 = 1 on g0 = 2h0. C4's minor has the factor (2h0 - g0)^4. | `swarm/M46/theorem.md` Sec. 3 (Proposition 1), Proposition 4 |
| M68 | Escape cone D of (i): six rational planes, g0 = 2h0 (drop 2) among them. Why D is a cone: a hidden grading of the B-top layer. "The planes themselves are still not derived." | `swarm/M68/PRIOR_ART.md` T2 |
| M51, M62 | core[14] = (2h0 - g0) core[2], exact. | `swarm/M51/result.md` row 4; `swarm/M62/REVIEW.md` |
| X38 | The certificate gcd on h0 = 3 has a root on g0 = 2h0. It is not caused by core[14]: dropping core[14] keeps the root. "Likely escaping solutions (guess)". | `swarm/X38/PRIOR_ART.md` l. 71-80 |
| M78 | Z_D: 13 monomials on g0 = 2h0, not identified. g0 = 4h0 is explained (a1 loses its O(1) part). | edcba67e; `swarm/M78/PRIOR_ART.md` item 2 |
| X41 | Guard g0 - 2h0 of the F/G chart; full fibre length 8 instead of 9 at (4, 8) (referee, CLAIM). | `swarm/X41/REVIEW.md` verdict 9 |
| M61 referee | (ii-a) stage 9 with the nr2 target: vdim 332 on g0 = 2h0 (4 points mod 65521, 2 mod 65519), 338 next to it. | `swarm/M61/review/ref_runs.txt` Sec. 3-4 |
| M83, M85, M86 | t = 3 on g0 = 6 is a genuine jump. Over Q at t = 3 the fibre of J_1 has dimension 2 for a3vwt, utT, vtT (M85 REVIEW verdict 8). It lies on a3v = -(2/9) a2v^2 (M86 Sec. 6; referee's `review/logs/ref_t3fib_*.txt`). Z2's triple corner has a3v/a2v^2 = -2/(3t) for every t (M83 result Sec. 8). | as cited |

- Nobody computed the boundary with (h0, g0) symbolic. Nobody proposed a mechanism for any role.
- `knowledge/attempts.md` has no entry on U31 or U34.

## 3. What is new

- The boundary of (ii-a)'s chart N, with (h0, g0) symbolic and exact.
- The 2 x 2 mechanism.
- The g0-free form of U34's relation.
- The (i)-side picture: C4 depends only on tau and is absorbed into C1.
- The identification of M78's 13 monomials.

## 4. Cheapest decisive first test (run; about 10 min of finished compute, 45 min of unfinished plane runs)

**Setup.**
- Rows: M83's exact generator `swarm/M83/work/chart72Q.py`, run in-process with `--spec plane --chart N --ratio 1
  --stage 9|10`. These are the same rows as M83's on g0 = 6, here with (h0, g0) symbolic over Q.
- Generation takes 8 s. The msolve input has sha256 20b38cd5... (stage 10, in the CHART line of the logs).
- wt = (2, 4, 1, 1, 2) on (a2v, a3v, s1v, nr2, nr3): M72's weights, the boundary of M83's wt-charts.
- The top form of a row is its part of maximal wt-weight.

**T1. The surface ansatz with (h0, g0) symbolic.**
- Script `top_anal.py`; logs `top_anal_9.txt`, `top_anal_10.txt`. flint and Singular over Q, 14 s.
- Substitute nr2 = 0 and a3v = c a2v^2 into all top forms and ask that every coefficient in (a2v, s1v, nr3) vanish.
- The ideal in Q[c, h0, g0] has the minimal primes h0, g0, 8h0 + g0 (the guards) and **(2h0 - g0, 3 c g0 + 4)**.
  The eliminant is -h0 g0^2 (g0 - 2h0)(g0 + 8h0)^2.
- The result is the same at stage 9 (9 rows) and stage 10 (23 rows).
- Off the guards a surface of this shape exists iff g0 = 2h0, and then c = -4/(3 g0) = -2/(3 h0).
- At c = -2/(3 h0), 41 of the 54 coefficient polynomials (stage 10) vanish identically in (h0, g0). The other 13
  each have the factor 2h0 - g0.

**T1, the rows.**
- Script `top_detail.py`; logs `top_detail_9.txt`, `top_detail_10.txt`.
- The top forms of the four rows of lowest wt-degree (5), restricted to nr2 = 0:
  - c4 = s1v (3 h0 a3v + 2 a2v^2) h0 g0^2 (8h0 + g0)^2 / 30720;
  - c0 = s1v ((4h0 - 5g0) h0 a3v - 2 g0 a2v^2) h0 g0 (8h0 + g0)^2 / 1024;
  - c10 = (20h0 - g0) times c0's form;
  - c22 (stage 10) lies in their span.
- Hence [c0-form] + g0 [c4-form] = 2 h0 (2h0 - g0) a3v = -4 h0 tau a3v, and the determinant is 4 h0 (g0 - 2h0).
- At c = -2/(3h0) the rows c3, c4, c5, c6, c8, c13, c15, c19, c20, c23 vanish identically in (h0, g0). The rest
  are multiples of 2h0 - g0.

**T1, control at points.**
- Script `top_dim.py`; logs `top_dim_9.txt`, `top_dim_10.txt`. Singular over Q, minimal primes.
- On g0 = 2h0 at (3, 6), (5, 10) and (-1, -2), the projective dimension of the boundary is 2, and its unique
  top-dimensional component is {nr2 = 0, 2 a2v^2 + 3 h0 a3v = 0}.
- Off the line, at (3, 7), (1, -3), and at M85's genuine special values t = 6, 27/5, 2/3 on g0 = 6: dimension 1.
- At every one of these points the curve Gamma = {nr2 = s1v = 0, 3 h0 a3v + 2 a2v^2 = 0} is a component.
- Gamma lies in the boundary for every (h0, g0): every top form of both stages vanishes on it identically
  (`gamma_check.py`; logs `gamma_check_9.txt`, `gamma_check_10.txt`; exact).
- So on nr2 = 0, modulo 3 h0 a3v + 2 a2v^2, every top form is tau s1v times a polynomial (up to guard factors). At
  tau = 0, Gamma thickens in the s1v direction into S.
- Stage 10 (four points) gives the same components as stage 9.

**T1, census of all dimension jumps (CLAIM).**
- Script `top_scan.py`; logs `top_scan_*.txt`. Top forms mod p, Singular, 1-6 s per line.
- Every g0 in F_p^* on the lines h0 = 1 (p = 101, 103, 1009; stage 9, and stage 10 at 1009) and h0 = 2 (1009).
- The boundary has projective dimension 1 except at g0 = 2h0 (dimension 2) and on the guard g0 = -8h0
  (dimension 3).
- So, mod these primes on these lines, tau = 0 is the only boundary-dimension jump of (ii-a)'s chart N off the
  guards. The jump points scale with h0 (g0 = 4 and -16 at h0 = 2): a cone, as for (i)'s D (M68).
- The exact plane forms did not finish; these are unfinished runs, not results:
  - `top_plane.py`, minimal primes over Q[h0, g0, x]: killed by me after 18 min (`top_plane_9.txt`);
  - `top_slice.py`, a sliced elimination: no answer in 1200 s (`top_slice_9_s1.txt`), and on h0 = 1 killed by me
    after 7 min (`top_slice_9_s1_h1.txt`).

**T2. M78's 13 monomials.**
- Script `dom_tau.py`; log `dom_tau_11.txt`. qexp over Q, 190 s, 1.4 GB.
- They are top-background x s0^2 terms, plus one x s0 nr2, in T[0,0,5] (stage 9) and in 12 stage-11 conditions:
  a5 s0^2, a2 a6 s0^2, a2^5 s0^2 (five times), a2^3 a3 s0^2, a2^3 a3 s0^3, a2^3 a3 s0 nr2, a2^2 a4 s0^2,
  a3 a5 s0^2, a7 s0^2.
- Each has dominators background x s0 (and x nr2) whose coefficients carry 2h0 - g0. For example T[0,0,5]:
  7680 g0 a5 ((2h0 - g0) s0 + nr2) - 38400 g0 a5 s0^2 + ...

**T3. Raw coefficients of the top background, linear in the normals.**
- Script `lin_tau.py`; log `lin_tau_9.txt`. qexp, stages 5-9, 6 s.
- They have the form g0 ((c h0 - g0) s0 + k nr2 [+ s1v, ni2 terms]) with c = 2 (T[0,0,5]), 3, 4, 6, 20/3, 40/7, and
  others.
- So lines through the origin arise generically in M78's sense, and g0 = 2h0 there is one of them.

**T4. (i)'s boundary.**
- Script `core10_top_dim.py`; log `core10_top_dim.txt`. CORE10's stage-9 core through `swarm/M46/m46lib.py`
  (sha256-pinned); B-top forms; Singular over Q; 1 min.
- Points on g0 = 2h0: (3, 6, 1), (3, 6, 5), (1, 2, 7). Points off it: (3, 7, 1), (3, 5, 2), (2, 9, 3).
- Projective dimension 1 everywhere.
- Off the line there is an isolated point 25 s1v + 26 ni2 = 0, ... at (3, 7, 1) (23 s1v + 22 ni2 at (3, 5, 2),
  93 s1v + 98 ni2 at (2, 9, 3)). This is exactly M46's C4: S1/I2 = -2 (5q + 8 s0) / (9q + 16 s0), q = g0 - 2h0.
- On the line that point is gone. C4's limit at q -> 0 in P(B) is [-64 s0 : 2048 s0 : 0 : 0 : 64 s0], a point of
  C1 = {nr2 = nr3 = 0, s1v + ni2 = 0}, which is a component at every point.

**What T1-T4 do not show.**
- That the 6 sheets of (ii-a) and the 2 of (i) that escape on g0 = 2h0 go to S and to C4's limit (expected, not
  tested).
- Why the combination c0 + g0 c4 has the coefficient tau. The rows are outputs of M52's elimination: where tau enters
  at the level of qexp's raw conditions is not traced.
- Whether X41's guard, core[14]'s content and X38's root are the same event.

## 5. Expected failure mode (for a lane on the rest)

- Tracing tau through M52's top-down elimination may dissolve into bookkeeping: the core rows are combinations of
  many raw conditions, and "where tau enters" may have no single answer.
- The cheap side test of a hypothesis like "tau enters as -Im m'(0) - 2 s0" needs qexp with an extra free first-order
  parameter. That changes the system, so a positive answer is a reading, not a proof.
- The (i)-(ii-a) link (s0 -> 0 of C4 against S) crosses two different eliminations (CORE10 has no a-variables). It may
  stay a heuristic.

## 6. Required reading (for a lane)

- This file and `swarm/M98/prior/`.
- Facts 2126543d, 5cedd853, edcba67e.
- K55, K71, K78; the pitfalls of `knowledge/INDEX.md` (Reading jets; Sampling).
- `swarm/S1/result.md` (dictionary table, the loci section, iota_1).
- `swarm/M46/theorem.md` Sec. 3 and Proposition 4.
- `swarm/M68/PRIOR_ART.md` T2.
- `swarm/M83/theorem.md` Sec. 0, 8.3, 9.1; `swarm/M83/result.md` Sec. 7-8.
- `swarm/M86/result.md` Sec. 6; `swarm/M85/REVIEW.md` verdict 8 and Open ends 4.
- `swarm/M31/qexp.py` docstring (a1, p, (E0)).
- `swarm/M52/core.py` docstring.

## 7. Recommendation

- **U34: no lane.**
  - The first test answers it: the relation is c4's top form, g0-free, and tau = 0 is where the second row stops
    cutting the surface (exact over Q).
  - Suggested ledger state, after a short referee: explained.
  - The referee should rerun T1 (14 s) and T1 at points, and check the 2 x 2 algebra by hand: six lines.
- **U31: narrowed, optional lane.**
  - What stays open:
    - (a) the (i) roles: whether the 534 drop is C4's absorption into C1, and whether the s0 -> 0 limit of (i)'s event
      is (ii-a)'s S;
    - (b) where tau enters at the raw level (or the iota_1 reading);
    - (c) X41's guard, core[14], X38's root.
  - None of this changes a plane program's list.
    - (ii-a) must expect g0 = 2h0 as its only boundary-dimension jump off the guards (T1: exact for the surface
      shape; the census for all jumps is CLAIM).
      Its other genuine special values (t = 6, 27/5, 2/3) are of another kind (points leaving charts,
      multiplicities; M85 REVIEW verdict 8).
    - (i) must expect g0 = 2h0 as a plane of D, as known.
  - The value is understanding only. For (ii) the line is outside D_ell, and M85's family form already handles
    t = 3.
- **The orchestrator's proposal of an exploration lane.**
  - I agree with "exploration", not with "now". If the user wants the raw-level "why tau" and the (i) link, a short
    Fable exploration lane on `MISSION.md`'s questions fits.
  - Otherwise carry U31, narrowed as above, and test (a) in a later check: one Puiseux count at a point of
    g0 = 2h0, about an hour.
- **Model if launched:** Fable, effort xhigh (Opus as the fallback). Explanatory lanes are Fable's (`rules/ORCH.md`).
- **What the brief changed against the question.**
  - The "one reason" is answered for (ii-a), by a determinant and not by a symmetry or the physics.
  - U34's "how g0 enters" is answered: it does not enter the relation.
  - The lane, if any, gets only the residual (i) link and the raw-level origin.
  - "Which special lines must the plane programs expect" is answered for (ii-a)'s boundary by T1.
  - The physics candidate is kept only as hypothesis H3 of `MISSION.md`.
