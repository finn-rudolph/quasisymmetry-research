Last updated 2026-11-26 11:47 by the referee of M98 and M99 (Claude Opus 5.5)

# M98 referee: zero torsion g0 = 2h0 (ledger U31 with U34), prior-art check without a lane

Short referee of a prior-art check that launched no lane (`rules/REFEREE.md`, last paragraph of "Referee"; the user,
26 Nov: no lane). Batched with M99 (`swarm/M99/REVIEW.md`).

**What I read:** `PRIOR_ART.md`, `MISSION.md`, every script and log in `prior/`; M52's core (`swarm/M52/core.py`
docstring, `work/core_iia_L10_nr2_top_allow.json`), M83's generator `swarm/M83/work/chart72Q.py`; `swarm/M46/theorem.md`
Sec. 3 (Proposition 1); facts 80e146af, edcba67e, 2126543d; `rounds/R11/IDEAS.md` U31, U34.

**How I ran things:** cores 12-15, every run through `swarm/sw run M98`. My own pipeline `review/ref98_tops.py` does
not use M83's generator: it reads M52's core JSON itself, applies the ratio map on exponents, drops the a5v (stage 9) or
a6v (stage 10) row, eliminates a4v (and a5v) by flint **resultants** (not the generator's Taylor substitution), and
does the analysis in **Singular over Q(h0)[a2v, a3v, s1v, nr2, nr3, g0]** (h0 a parameter, so a3v = -2 a2v^2/(3 h0)
is substituted exactly), plus Singular `minAssGTZ` over Q for the surface ansatz and the dimensions. Wall times: stage 9
8 s, stage 10 9 s. Reruns of M98's own scripts (`review/ref98_reruns.txt`): `top_anal.py 10` (14 s, identical),
`core10_top_dim.py` at three of its six points (22 s, identical components), `lin_tau.py 9` (6 s, identical). Not
rerun: `dom_tau.py` (190 s, 1.4 GB; its log read), the census logs (my own census instead). Review 11:21-11:47.

**Scope word.** "The boundary" in `PRIOR_ART.md` is the common zero set Z of the wt-top forms of the chart's
**generators** in P(2, 4, 1, 1, 2) (wt on a2v, a3v, s1v, nr2, nr3): the boundary that M83's wt-charts see as systems.
It contains the boundary of the closure of the solution set and may be larger (Errors 1). Every verdict below is about Z.

## Verdicts

1. **The 2 x 2 mechanism** (Sec. 0, 4 T1 rows). On (ii-a)'s chart N (rows of M52's split core with s1v -> nr2 s1v,
   nr3 -> nr2 nr3, a4v and at stage 10 a5v eliminated, (h0, g0) symbolic), on nr2 = 0 the top forms of the two
   weight-5 rows c4 and c0 are unit x s1v (3 h0 a3v + 2 a2v^2) and unit x s1v ((4h0 - 5g0) h0 a3v - 2 g0 a2v^2)
   (units: 64 h0 g0^2 (8h0 + g0)^2 and 192 h0 g0 (8h0 + g0)^2); in the basis (s1v a3v, s1v a2v^2) their determinant
   is 4 h0 (g0 - 2h0) = 8 h0 tau, and [c0] + g0 [c4] = -4 h0 tau s1v a3v (tau = g0/2 - h0). Stages 9 and 10.
   **ACCEPTED (exact over Q; two pipelines).** Evidence: my resultant/Singular pipeline gives the same factored forms
   (`review/ref98_tops_9.txt`, `_10.txt`, part A); the 2 x 2 algebra checked by hand from M98's printed coefficients
   (`prior/top_detail_9.txt` rows c0, c4) and by the script. The other weight-5 rows (c7, c10, c22) have forms in the
   same two monomials, so they lie in the span (a 2-dimensional space: true but empty, Errors 3).
2. **Gamma.** Every top form of every row vanishes identically on Gamma = {nr2 = s1v = 0, 3 h0 a3v + 2 a2v^2 = 0},
   for all (h0, g0) with h0 != 0, stages 9 and 10. **ACCEPTED (exact; two pipelines).** Mine: Singular over Q(h0), 10 of
   10 rows (stage 9) and 24 of 24 (stage 10) (part B); M98's `gamma_check.py` (flint). Consistent with M83's
   observation that Z2's triple corner has a3v/a2v^2 = -2/(3t) for every t on g0 = 6: that corner lies on Gamma.
3. **S.** On S = {nr2 = 0, 3 h0 a3v + 2 a2v^2 = 0} every top form is tau s1v times a polynomial over Q(h0): 4 of 10
   rows (stage 9: c3, c4, c5, c8) and 10 of 24 (stage 10: c3, c4, c5, c6, c8, c13, c15, c19, c20, c23) vanish on S
   identically, the others vanish on S at g0 = 2h0 and at s1v = 0. **ACCEPTED (exact; two pipelines)** (part C; M98's
   `top_anal.py` part 2: 41 of 54 coefficients zero, 13 with the factor 2h0 - g0, rerun identical).
4. **The surface ansatz.** Off h0 g0 (8h0 + g0) = 0 a surface {nr2 = 0, a3v = c a2v^2} lies in Z iff g0 = 2h0, and
   then c = -4/(3 g0) = -2/(3 h0): the coefficient ideal in Q[c, h0, g0] has the minimal primes h0, g0, 8h0 + g0 and
   (2h0 - g0, 3 c g0 + 4), eliminant h0 g0^2 (2h0 - g0)(8h0 + g0)^2, at stages 9 (17 coefficients in my pipeline) and
   10 (55; M98: 54, row c7 kept in mine). **ACCEPTED (exact over Q; two pipelines)** (part D). At (3, 6), (5, 10),
   (-1, -2) the only top-dimensional component of Z is S (projective dimension 2; stage 9, and stage 10 at (3, 6));
   at (3, 7), (1, -3), (6, 6) Z has projective dimension 1 (part E; exact at these points).
5. **The census: off the guards g0 = 2h0 is the only dimension jump of Z.** **CLAIM** (mod p).
   - New, exact: the top forms are jointly quasi-homogeneous with h0 and g0 of weight 1 (weights (1, 1, 0, 1, 0, 1, 1)
     on (a2v, a3v, s1v, nr2, nr3, h0, g0); part G, stages 9 and 10). So the dimension of Z is constant on lines
     through the origin of the (h0, g0)-plane, and one line h0 = H per prime covers every slope g0/h0 in F_p. M98's
     "a cone, as for (i)'s D" was an observation; now it is a fact about the top forms.
   - My census (part F; Singular reads the rational top forms in characteristic p): stage 9 on h0 = 3 mod 101 and
     h0 = 5 mod 103, stage 10 on h0 = 1 mod 103 and h0 = 2 mod 101: projective dimension 1 except at g0 = 2h0 (2) and
     g0 = -8h0 (3), as M98 found mod 101, 103, 1009. With the weighting, every slope in F_101, F_103 (both stages)
     and F_1009 (M98) is covered.
   - Missing for exact: a slope that is irrational over Q, or rational with a denominator divisible by the primes,
     is invisible; an exact one-parameter computation on h0 = 1 over Q (M98's `top_slice.py` on h0 = 1 was killed
     after 7 min) would decide it.
6. **U34 explained** (Sec. 0 "U34 is answered"). The relation 3 h0 a3v + 2 a2v^2 = 0 is c4's top form on nr2 = 0 and
   does not contain g0; g0 enters only through tau, in the second row c0 + g0 c4, which cuts S unless tau = 0; on
   tau = 0, S is the 2-dimensional component of Z. At h0 = 3 it reads a3v = -(2/9) a2v^2, U34's locus.
   **Accepted in outline** (the boundary-level mechanism is exact, verdicts 1-4). What is not re-derived: that each of
   M86's objects at t = 3 (the two-dimensional fibre components of a3vwt, utT, vtT, the bad corner points of cut and
   cvt, nr3wt's torsion surface) is S or a piece of it chart by chart. It is consistent (the wt-charts' boundary is
   Z) but read, not checked. That the 6 sheets escaping on g0 = 2h0 (338 -> 332, M61's referee) go to S is not tested.
7. **(i): C4 depends on tau alone and is absorbed into C1 at tau = 0** (Sec. 0, T4). M46's Proposition 1 gives
   C4 = (-8 (5q + 8 s0)/q^2, 64 (15q + 32 s0)/q^4, 16/(3 q^2), 4 (9q + 16 s0)/q^2) in the chart nr2 = 1 with
   q = g0 - 2h0 = 2 tau: (h0, g0) enter only through q (checked by hand: 5g0 - 10h0 = 5q etc.). Scaling by q in
   P(B), B = (2, 4, 1, 3, 2), the limit q -> 0 is [-64 s0 : 2048 s0 : 0 : 0 : 64 s0], which satisfies nr2 = nr3 = 0,
   s1v + ni2 = 0: a point of C1, for every s0 != 0. **ACCEPTED (exact; from M46 Proposition 1 by a limit, and the
   point runs reproduced at (3, 6, 1), (3, 7, 1), (1, 2, 7): `review/ref98_reruns.txt`).** That (i)'s two escaping
   sheets (536 -> 534) are this absorption: not tested (M98 says so).
8. **M78's 13 monomials and the generic family** (T2, T3). T2: the 13 monomials of edcba67e on g0 = 2h0 are
   background x s0^2 (and one x s0 nr2) terms whose s0-linear dominators carry 2h0 - g0: **accepted in outline**
   (exact, one engine, log read: `prior/dom_tau_11.txt`; not rerun). T3: the raw s0-linear coefficients carry
   c h0 - g0 with c = 2, 3, 4, 6, 20/3, ...: **ACCEPTED (exact; rerun identical)**. "M78's g0 = 2h0 is one line of a
   generic family, so that role is weak": heuristic, accepted as a reading (edcba67e itself lists g0 = 4h0, 8h0, 6h0,
   3h0, -8h0, -6h0 on Z_D). Not shown either way: whether this line is the same event as verdicts 1-4.
9. **Physics (iota_1)**: h0 tau vanishes on the two fixed lines of S1's iota_1 at s0 = 0 (c -> 4 - c fixes c = 2 and
   h0 = 0): true as arithmetic, a hypothesis as a reason. **Heuristic, untested.**
10. **Unfinished runs** (`top_plane.py`, `top_slice.py`): reported as unfinished, correctly; no conclusion drawn.

## Errors and overstatements

1. `PRIOR_ART.md` Sec. 0 and 4 (and the ledger wording "lies at infinity"): Z is the zero set of the generators' top
   forms, not the boundary of the closure of the solution set. Correct statement: "S lies in the common zero set of all
   top forms (the boundary of every wt-chart) iff g0 = 2h0". Whether solutions reach S is open (verdict 6).
2. Sec. 4 T1 census: "The jump points scale with h0 (...): a cone" was an observation on two points; it is exact for the
   top forms (verdict 5). Not an error; the census's coverage is larger than M98 claimed.
3. Sec. 4 T1: "c22 (stage 10) lies in their span" carries no information: every weight-5 form on nr2 = 0 lies in the
   2-dimensional span of s1v a3v and s1v a2v^2. Harmless.
4. My pipeline keeps row c7 (10 rows at stage 9, 24 at stage 10; M98: 9 and 23). c7 = c2 + 24 h0^2 g0 c0 (80e146af),
   so after the elimination of a4v it is a multiple of c0, and the generator's deduplication removed it. No effect.

## Graph changes

- New fact **71ee0c04 "Zero torsion on the wt-boundary of (ii-a)'s chart N: a 2 x 2 determinant 8 h0 tau (M98)"**
  (lemma, group (AX)(ii-a), status proved): statements (a)-(e) = verdicts 1-4 and the quasi-homogeneity of verdict 5;
  evidence exact, ACCEPTED (verdicts 1-5); depends on M52's split core, python-flint, Singular. Notes: the census
  (CLAIM), U34's reading, the (i)-side C4 (verdict 7), the scope word. Placed in `layout.toml` after 0a191581.
- No status change elsewhere. edcba67e, 80e146af, the M46 facts: unchanged (verdicts 7-8 add readings, not evidence).
- `swarm/sw facts check` passes.

## Knowledge changes

- No K-entry. The lesson would be "ask which rows' top forms vanish together, as a determinant in the parameters,
  before scanning lines" — but the swarm decides nothing on g0 = 2h0 (outside D_ell for (ii); in (i) a known plane of
  D), so no future decision changes.
- `knowledge/attempts.md`, (AX)(ii-a) section: one line (M98: what was asked, the exact mechanism, where it stopped,
  scope).
- `knowledge/review_log.md`: one section "Short referee of M98 and M99 (26 Nov)".

## Ideas and unexplained observations

- `rounds/R11/IDEAS.md`: **U34** set to "explained by M98 (exact; this review)", not to be carried over. **U31** set to
  "narrowed by M98"; what is left: the link to (i) (do (i)'s two escaping sheets go to C4's limit in C1, and is the
  s0 -> 0 limit of (i)'s event (ii-a)'s S?), the raw origin of tau (where tau enters c0 + g0 c4 at the level of qexp's
  conditions), X41's guard, CORE10's core[14] = (2h0 - g0) core[2], X38's root; low priority; not to be carried over.
- No new idea: the census over Q on one line (verdict 5) is in U31's remainder, not a separate entry.

## Open ends

- Smallest next steps, only if U31 is reopened: (a) one Puiseux count at a point of g0 = 2h0 for (i) and (ii-a)
  (where do the escaping sheets go; about an hour, M98 Sec. 7); (b) the census over Q on h0 = 1 with g0 symbolic (one
  parameter; enough by verdict 5).
- No cluster request; nothing pending.
