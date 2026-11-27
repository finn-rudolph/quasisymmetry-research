Last updated 2026-11-26 22:21 by the prior-art checker of X45 (Claude Opus 5.5)

# X45 prior art: the p-adic reading of 319e2825 at the g0-edge (R11 I98) and the chain chart (I83)

The question (orchestrator and user, 26 Nov; `rounds/R11/STRATEGY.md` Sec. 2 route 3, Sec. 6 slot 4): is I98 a
sound and feasible route to excluding the g0-edge stratum of (AX)(i) in characteristic 0 at the one prime of the
UNIT, at least on the bounded stratum? What does it cover, and what would a lane deliver? Evidence words as in
`rules/COMMON.md`. Nothing here is refereed. Scripts and logs: `prior/` (`prior/README.txt`).

## 0. The answer in brief

1. **Sound on the bounded stratum, and simpler than posed.** The argument is pointwise at one place v above
   p = 65521 and uses only the ultrametric inequality (Sec. 1). Its inputs at p are Z_0 mod p (98b7cf3a) and the U35
   identities mod p (13108f34), plus integrality and identities that are exact over Q. It needs
   **none** of the following:
   - I83's chain chart;
   - Proposition P's non-degeneracy (N);
   - the real-analytic setting of 319e2825;
   - Z_0 over Q;
   - a Groebner basis over Q (K84's (T2));
   - a coordinate dictionary from M60 to M40. What it needs is that both models describe the same jets over the
     same (h, g, s): 892a2711, 8da8c3b8, and the slice agreement in 176699ef.
2. **First test A (new; exact over Q, one engine, 0.1 s).** Where h s != 0, 319e2825's rank hypothesis is exactly
   kappa_6 != 0.
   - In A_0 (28 x 14, y_lo and h, s symbolic), twelve columns take unit pivots: eleven constants and -4423680 s.
     Rows were divided by h, s and h s on the way.
   - The Schur complement on the last two columns (e6_2, e7_1) is (c kappa_6 e_(9,(4,0,1)), 0), where c is a unit
     away from 2, 3, 5, 7.
   - Hence over any residue field of characteristic > 7, on h s != 0: rank A_0 = 13 iff kappa_6 != 0, and
     rank A_0 = 12 on kappa_6 = 0. Fact 3 of M94 (68342c39 (c)) becomes an identity with its exceptional set.
   - At h = 0 the structure changes. Only nine unit pivots remain, and the columns of e7_1 **and e7_5** vanish in the
     Schur complement. So rank A_0 <= 12 on h = 0 (e7_5 joins the free family there, K45). The h-corner has a chain of
     its own.
3. **What it covers.** The stratum B of algebraic counterexamples with:
   - v(g) > 0;
   - the 14 coordinates of levels 3-5 integral at v;
   - h, s and kappa_6 units;
   - and one of two cases. Either v(g e7_1) >= 0 (excluded by Z_0), or v(g e7_1) < 0 with P5 a unit (excluded by F5
     alone).

   This is 319e2825's stratum without (N), at one prime instead of over R.
   **What it does not cover:**
   - kappa_6 non-unit;
   - v(g e7_1) < 0 with P5 non-unit;
   - a level-3-5 coordinate with a pole (class 3, the "stretches", the corner with x-infinity);
   - h or s non-unit, or with a pole.
   - At h in m, c4630cbc (mod p) closes only the part where the whole stage-9 jet stays integral. Escapes along k0 or
     e7_5 remain open.
4. **First test B (X44's probe; partly run, unfinished at the local limits).**
   - The stage-9 cover over (h, s) = (3, 7) has degree **536** in g mod 65521. This holds both in EC9's core (10 s)
     and in I83's chart, which is 9 equations in 9 unknowns: EC9's core, e5_3, E5 = g e5_1, E6 = g e6_2,
     E7 = g^2 e7_1, all other coordinates eliminated with g-free unit pivots (exact reduction over Z, 6 s).
   - The special fibre at g = 0 did not finish in any form:
     - the closure in EC9's core (Singular `sat`) was stopped by me after 16 min;
     - msolve `-e 1` stopped at 2.6 GB after 20 s;
     - the fibre of the unsaturated EC9 core (`std` finished in under 20 min, but the values were lost to a timeout
       in `radical`; my script's fault);
     - the fibre of I83's chart (`std` not done in 14 min).
   - So whether the chart is regular at g = 0, and how many of the 536 branches leave the bounded stratum at a
     generic (h, s), is not yet measured. That the g = 0 fibres are this much harder than the generic fibre (10 s
     against 15 min or more) suggests non-flat or positive-dimensional fibres (heuristic). It is the lane's first
     item, on the cluster (minutes to hours at 32-64 GB).
5. **I83 is mis-posed as a prerequisite of I98, not as an idea.** The decomposition y_hi = e7_1 k(g) + b, with b
   integral when v(e7_1 g^2) >= 0, follows from test A's unit pivots. I83's coordinates (E5 = g e5_1) matter only
   for the class-3 part of the unbounded stratum, as one chart among several.
6. **Recommendation: launch, as an exploration lane (Astra, xhigh), with a changed centre of gravity.**
   - The bounded-stratum lemma is half a day of writing and cheap checks, not a 20-35 % bet.
   - The lane's value is the residual strata of the g0-edge at 65521, each closed or reduced to a named mod-p
     special-fibre statement.
   - Its other value is whether the same pointwise method (unit pivots + an exact chain + a special-fibre `[1]`)
     replaces K84's (T2) at M93's other edges. That would reprice M93's lift, which now stands at about 5 %.

## 1. The argument on the bounded stratum (for the brief and the referee)

**Setting.**
- p = 65521; K a number field, v a place above p, O its valuation ring, m its maximal ideal, k its residue field.
- x: a K-point of M40's reduced model (M56's Q-model, free coordinates 0) over (h, g, s) with h g s != 0 in K, at
  which F1 = ... = F5 = 0.
- Every algebraic counterexample to (i) at stage 10 or 11 gives such a point. Reasons:
  - qexp's rows are equivalent to the stage-11 conditions where g0 != 0 (8da8c3b8 Fact E);
  - (h, g, s) = (h0, g0, s0) (892a2711);
  - a jet that extends to stage 10 has F1 = ... = F5 = 0 (f306189d, h g s != 0);
  - the F_i do not depend on the free coordinates, which may therefore be set to 0 within the family (K45,
    f306189d).
- Write t := e7_1(x). The chain vector k(g) = k0 - (30 g / kappa_6) k1 + 3 h g e8_3 has e7_1-coefficient 1
  (68342c39). So y_hi = t k(g) + b with b_(e7_1) = 0.

**Hypotheses (B).**
- v(g) > 0;
- y_lo (levels 3-5) in O^14;
- h, s and kappa_6 in O^x.

**Inputs.**
- (I1) Integrality at p.
  - The Q-model's even rows have denominators 2, 3, 5 (test A).
  - k0, k1 have denominator 2 (68342c39).
  - F1..F4 are the rows (1,0,5), (1,1,4), 3 R3 + (1,2,3) and (3,1,2) + (1,3,2) - 12 (h + 2s) R3 (M97 `u35.py`).
  - 2240 h s F5 = 2240 h s l5o - Omega R3, where Omega has integer coefficients in the 3-jet (M63 `result.md` l. 152).
  - Stage-10 rows over Q: their denominators are **to be checked** (expected: primes <= 7).
- (I2) Rank (test A).
  - Over O the 13 columns other than e7_1 have a 13 x 13 minor equal to a unit times h^a s^b kappa_6.
  - This uses h a unit. At h = 0 the minor vanishes (Sec. 0 item 2).
  - So A(g) restricted to them has an integral left inverse L.
- (I3) The chain over Q (68342c39, exact): kappa_6 A(g) k(g) = g^2 M with M integral.
- (I4) The g^0 part over Q (M103 REVIEW verdict 2): kappa_6 dF_i . k(g) = g G_i1 + g^2 G_i2 with no g^0 term,
  for i = 1..5.
- (I5) The g^1 part mod p (13108f34; `swarm/M97/runs/u35_65521.txt`).
  - G_11 = G_21 = 0.
  - G_31 = 1200 P3' and G_41 = c (h + 2s) P3'.
  - For 2240 h s F5: G_51 = 2240 . 3600 h s P5 - 400 Omega P3'.
  - P3' = -E_5(0,1,0)/4 + g X, where E_5(0,1,0) is a stage-5 row (M97 `u35b`). So v(P3'(x)) >= v(g) > 0.

**Decomposition.**
- A b = -F_0 - t g^2 M / kappa_6.
- Hence b = -L(F_0 + t g^2 M / kappa_6), and v(b) >= min(0, v(t g^2)).

**Case (a): v(g t) >= 0.**
- Then t g^2 M / kappa_6 lies in m, and b is integral.
- For i <= 4: v(t dF_i . k) >= v(g t) + min(v(g), v(p)) > 0.
- Reduction gives F_0(y_lo-bar; h-bar, 0, s-bar) + A_0 b-bar = 0. So (y_lo-bar, b-bar) is an (AX0) stage-9 jet over
  k with h-bar s-bar kappa_6-bar != 0, and F_i(y_lo-bar, b-bar) = 0 for i <= 4.
- Z_0 mod 65521 excludes it (98b7cf3a, `[1]`). Its core covers every (AX0) jet on h s kappa_6 != 0, of any rank
  (`swarm/M97/prior/z0lib.py`).

**Case (b): v(g t) < 0 and P5 in O^x.**
- 2240 h s F5(y_lo, b) has valuation >= min(0, v(t g^2)) > v(t g).
- t d(2240 h s F5) . k = t g (G_51 + g G_52) / kappa_6.
  - G_51(x) = 2240 . 3600 h s P5(x) mod m, because P3'(x) and p lie in m.
  - So this term has valuation exactly v(t g).
- So v(F5(x)) = v(t g) < 0, and F5(x) != 0.

**Grade (mine).** Proved as an implication from Z_0 mod p and 13108f34 mod p. That is CLAIM level as
a whole, since its inputs are CLAIMs at two primes, used here at one prime. (I1) for the stage-10 rows over Q is
unchecked.

Case (b) needs no Z_0. Case (a) needs no P5. Neither needs (N): the ultrametric inequality replaces the singular-value
bound. The two cases are 319e2825's two classes, read through v(g e7_1) (class 1: g e7_1 bounded; class 2: not).

## 2. Closest earlier attempts

| Who | What | Outcome | Files |
|---|---|---|---|
| M94 (Fable, exploration) | The wall g -> 0 of E_T(R): shear chain, Lemma L, Proposition P under (N), two classes of ends; proposed chain coordinates as M93's g0 chart (I-c) | Chain exact (68342c39); escape proved in outline under (N) (0d44ccda); classes numerical (b5b9aa4b); Fact 3 at random points only | `swarm/M94/theorem.md`, `result.md` Sec. 1.5, 8-9, `REVIEW.md` |
| M97 (Opus, target) | Z_0 mod p; U35 as identities; I82's reduction | Z_0 `[1]` at 65521, 65519 (98b7cf3a, CLAIM); identities mod p (13108f34); h = 0 has no (AX0) jet (c4630cbc); 319e2825 accepted in outline over R with open strata (a)-(g) | `swarm/M97/result.md`, `REVIEW.md` verdicts 1, 4, 5, 8 |
| M99 (prior-art check) | F5's residue at the wall | Res F5 = 2240 h s rho C; rho = 3600 P5 / kappa_6 (d6cc5cff) | `swarm/M99/REVIEW.md` |
| M103 (prior-art check) | Cramer rule on g = 0 | Z_0 lies in V cup P (53994033); the g^0 part of U35 holds over Q (verdict 2), which (I4) uses | `swarm/M103/REVIEW.md` |
| X42 (prior-art check) | E_T as a route to char 0; proposed I98 | I98 graded heuristic. It names four missing pieces: a p-adic Proposition P (= I83's chart), 13108f34 over Z_(p), 319e2825's open strata, and the M60-M40 match | `swarm/X42/REVIEW.md` verdict 6 |
| M93 (prior-art check + gate) | K84 lift of W11ALL; boundary inventory | The g0-edge at finite M60-core coordinates: a 2-plane, k = 3, unfinished at 380 GB (plain) and at 128 GB (zg^4). M60's core carries g0 in its pivots, so its g0 = 0 fibre is partly an artefact of the elimination | `swarm/M93/PRIOR_ART.md` Sec. 4, 7; `rounds/R11/JOBS.md` M93/GATE |
| M83, M85, M86 | Thick-boundary Nakayama step (T1)/(T2), family form, Lemma R, Propositions K and V | Proved (cec55bc5, 2e47fe33, 0ccb5a02, 0a191581). The pointwise route of Sec. 1 is the special case where the special fibre is understood linearly; no Groebner basis over Q | `knowledge/methods.md` K84 |
| X44 (strategy) | Kappa_6 = 30 g'(x0) exact over Q (unrefereed); I98 priced 20-35 % conditional on a regular chart | First test proposed: I83 at one (h, s) | `rounds/R11/STRATEGY.md` Sec. 2, 5 |

## 3. What is new

1. **The pointwise valuation lemma of Sec. 1.** Earlier write-ups (X42 verdict 6, I98, X44) took the decomposition
   to need a p-adic Proposition P, which they identified with I83's regular chart. Test A makes the decomposition
   elementary: unit pivots give an integral left inverse. The ultrametric inequality also removes (N) and the
   intermediate escape orders.
2. **Test A.** On h s != 0, 319e2825's rank hypothesis rank A_0 = 13 is exactly kappa_6 != 0 (exact over Q, one
   engine). On kappa_6 = 0 the rank is exactly 12, with kernel span(k0, k1). That is the structure the kappa_6 stratum
   needs.
3. **At h = 0 the kernel of A_0 contains e7_5 as well as k0.** So the h-corner of the g0-edge has two escape
   directions. c4630cbc closes only its no-escape part.
4. **I83's role is relocated.** It is not needed for the bounded stratum. It is one candidate chart for class 3
   (e5_1 ~ 1/g), part of the unbounded stratum.
5. **The M60-M40 "dictionary" is not a coordinate problem.** Strata are defined in M40's coordinates of the same
   jet. What the combination with W11ALL needs is the parameter identity and the two models' exactness (Sec. 1,
   Setting).

   What it cannot do is cover M93's g0-edge unit stratum by stratum. M93's unit is a stratum of M60-core
   coordinates, so I98 replaces the whole {v(g0) > 0} part of M93's inventory or nothing. The leftovers then have
   to be done in M40's coordinates too, or matched through M64's dictionary (892a2711), which involves W0 = 2 g0.

## 4. Cheapest decisive first test

**Test A (decisive for soundness; run).**
- Command: `swarm/sw run X45 swarm/X45/prior/rank_a0.py 65521` (0.1 s); log `prior/rank_a0_65521.txt`.
- Measured: as in Sec. 0 item 2.
- Control at g = 7/3: 14 unit pivots (rank 14), as 68342c39 (c) says.
- The same with h = 0 substituted first (`X45_H0=1`, log `prior/rank_a0_h0_65521.txt`): 9 unit pivots, and the
  columns e7_1 and e7_5 vanish in the Schur complement. Its other entries carry (24 e3_3 - 1), (32 e3_3 - 1) and
  kappa_6-like forms, the special values c4630cbc's charts met.
- Exact over Q, one engine (python-flint on M56's Q-model). A second engine (M63's or M103's definition engines at
  g = 0) is a lane item.

**Test B (X44's probe; partly run; unfinished at the local limits).** At (h, s) = (3, 7) mod 65521, g symbolic, on
M70's even core EC9 (176699ef; the pickle M94 used):
- the degree of the cover at a random g: **536** (Singular, 10 s);
- the special fibre at g = 0 of the closure in the five core unknowns, and with e5_1 added (all 14 low coordinates):
  - Singular `sat(C, g)`: unfinished (stopped after 16 min, 0.6 GB);
  - msolve master `-e 1` on C + (z g - 1): unfinished (killed at 2.6 GB after 20 s);
  - the unsaturated EC9 core at g = 0 (`core_g0.py`): `std` done within 20 min, values lost (see `prior/README.txt`);
- I83's chart as posed (`chain_chart.py`): 19 g-free unit pivots, leaving 9 equations in EC9's core, e5_3 and the
  chain. e5_3 loses its pivot when e5_1 is kept.
  - In the chart (E5, E6, E7), the degree at a random g is again **536** (Singular, about 3 min).
  - std at g = 0: unfinished after 14 min (timeout 900 s).

What it would tell:
- 536 minus the bounded count = branches that leave the bounded stratum at a generic (h, s);
- the core-only count minus the full count = class-3 branches (e5_1 ~ 1/g).

At a generic (h, s) no (AX0) jet exists (the (AX0) jets form a curve over the (h, s)-plane: M97's 2311 points over
h = 3), so every bounded limit there is of class 2, and kappa_6 = 0 and P5 = 0 should be absent. The run tests that
too.

Logs: `prior/chart_fibre_h3_s7_65521.txt`, `prior/chart_fibre_ms_core_h3_s7_65521.txt`,
`prior/core_g0_h3_s7_65521.txt`, `prior/chain_chart_h3_s7_65521.txt`. On the cluster this is a job of minutes to
hours: msolve `-e 1` for the saturation (EC9's core and I83's chart), 16 cores, 32-64 GB. The brief gives it to the
lane as its first cluster request.

Why X44's probe is not the decisive test: it measures the size of what Sec. 1 leaves over, not the soundness of
Sec. 1.

## 5. Expected failure mode

- **The unbounded stratum.** Some level-3-5 coordinate has a pole at v. This is where the g0-edge meets M93's
  x-infinity charts (three-parameter K84 units that did not fit 3.5 GB, and some not 128 GB). If test B shows that a
  sizable share of the 536 branches leaves the bounded region at a generic (h, s), the g0-edge is as hard as
  x-infinity, and the lane closes only part of it.
- **The kappa_6 stratum.** Rank 12, a two-link chain. The mild case reduces mod p to an (AX0) jet with kappa_6 = 0
  (a double zero of g on the line). (AX0_2) is exact over Q in X29's model (946b76e8), not in M40's, and not stated
  mod 65521 in M40's model. So it needs either a model match or its own `[1]` at 65521 (cheap: one plane).
- **Case (b) on {P5 in m}.** A special-fibre system on S0 cap {P5 = 0} (with C = (g^2 e7_1)-bar as an unknown) plus
  F1..F4. It is expected empty by count (dimension -2) and testable like Z_0 (hours, 125 GB at x2 weights). It may
  need the next order of 13108f34 (the g^2 coefficients, mod p).
- **The h-corner** (h in m). A second free direction e7_5 joins at h = 0 (test A), so this is a two-parameter chain
  (g and h). It is part of M93's h0-edge as much as of the g0-edge.
- **Corners** s in m (the s0-edge) and parameter infinity: probably their own edges, not this lane's.

## 6. Required reading (for the lane)

- Facts: 319e2825, 0d44ccda, 68342c39, 13108f34, 98b7cf3a, c4630cbc, 53994033, d6cc5cff, b5b9aa4b, f306189d, 176699ef,
  892a2711, 8da8c3b8, 946b76e8 (`swarm/sw facts show <id>`); topic: `swarm/sw facts render --topic` for (AX)(i).
- K91 (`knowledge/mathematics.md`), K45, K84, K86, K70 (`knowledge/methods.md`).
- `swarm/M94/theorem.md` (all), `swarm/M94/result.md` Sec. 1.5, 8-10.
- `swarm/M97/REVIEW.md` verdicts 1, 4, 5, 8; `swarm/M97/u35.py`, `u35b.py`, `runs/u35_65521.txt`,
  `swarm/M97/prior/z0lib.py`, `z0_build.py`.
- `swarm/M103/REVIEW.md` verdicts 1-2, 5.
- `swarm/X42/REVIEW.md` verdict 6; `rounds/R11/IDEAS.md` I82, I83, I98, I99; `rounds/R11/STRATEGY.md` Sec. 2-6.
- `swarm/M93/PRIOR_ART.md` Sec. 1, 4, 7 (the lift's framing and the strata at a place above p).
- This file and `prior/`.

## 7. Recommendation

**Launch X45 as an exploration lane, Astra (Codex) at xhigh, cores 0-3** (the kind and model are the user's choice).
- Deliverables, a stop and limits: `MISSION.md`.
- **Odds (heuristic):**
  - the bounded-stratum lemma as a refereed implication: about 85 %, in half a day;
  - every residual stratum of {v(g0) > 0} at 65521 closed or reduced to a named mod-p statement with its test run:
    15-30 %, in 2-5 lane-days plus a few cluster jobs of Z_0's size (hours, 64-128 GB);
  - a credible transfer of the method to a second M93 edge: 20-40 %.
- **Price:** 2-5 lane-days; local work on four cores; cluster jobs of hours at 32-128 GB.

**What changed against the question.**
- The p-adic argument needs less than posed: no regular chart, no (N), no Z_0 over Q. Test A replaces the chart test
  as the decisive first test.
- X44's probe (test B) was run only partly. Its saturation did not finish locally; it becomes the lane's first
  cluster request.
- The brief moves the lane's centre from "prove the bounded stratum" (done here in outline) to the residual strata
  and the method's reuse.
- The dictionary item is reduced to the parameter identity, with one caveat: the statement covers {v(g0) > 0} in
  M40's coordinates, not M93's g0-edge unit as such.
