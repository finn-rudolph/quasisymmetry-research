Last updated 2026-11-23 18:20 by the prior-art checker of M83 (Claude Opus 5.5)

# M83 prior-art check: the mod-p UNIT of the (ii-a) first target as a proof

Question (orchestrator and user, 11-23): can the mod-p UNITs of the (ii-a) first target (fact f55883cb: no stage-10
jet with s0 = 0, nr2 != 0, for all (h0, g0) with g0 != 0) be turned into a proof? A UNIT mod p excludes every
characteristic-0 jet that is p-integral, over a p-integral parameter point with unit guards; a failing jet must hide
in (1) p-adic escape, (2) reduction into the symmetric family L, (3) bad reduction of (h0, g0). Wanted: the strata
and what closes each, the integrality lemma for a referee, where the escaping sheets go; and what the strategy
assessment's T5 (the 338-sheeted cover is not finite over the plane) means for stratum 1.

Measured here: cores 12-15, every process under 3 GB, mod 65521 on the line g0 = 6, one engine chain (qexp, M52's
core, M72's `chart72.py`, msolve / Singular / python-flint). These are measurements (CLAIM, one prime, one line,
unrefereed), not evidence for the graph. Scripts, logs, commands: `prior/README.txt`, `prior/runs/`.

## 1. Closest earlier attempts

| Lane / file | What it did | What came out |
|---|---|---|
| Panel, Fable route 1 (`rounds/R10/panel/answer_fable.md` Sec. 1); filter `SHORTLIST.md` R5 | integrality lemma: CORE10's five stage-9 rows (5 equations, 5 unknowns, a complete intersection) with the same length mod p and in characteristic 0 at P make every characteristic-0 zero over P p-integral; a `[1]` mod p then excludes stage 10 at P | applied at one point of (i), (1, 6, 3/5); set aside as a lane ("rigour at rational points, one referee hour"); never refereed, never applied to (ii-a) |
| Strategy assessment, Part II (`rounds/R10/STRATEGY_i.md` Sec. 6-8; tests T3-T5 in `rounds/R10/strategy/`) | named the three strata; T3: the raw stage-10 core is the ideal (s1v, nr2, nr3) at five points; T4: top forms vanish on L and seven more components; T5: fibre drops at 10-13 of ~100 points per line mod 101/103 | Route IIa-2 proposed; its first test was "where do the missing sheets go, then the embedded lengths there (K53): 0 or 1?" (answered below) |
| M46, M49 (K53, K56) | escape to infinity for (i) at ONE parameter point over Q: Lemma E (embedded length L0 at a boundary point; L0 = 0 settles it outright, L0 >= 1 needs a generic lower bound by exact identities) | all of infinity over (1, -2, 3/2) cleared; it took M42-M50 |
| X41 (K75) | finite models over Z_(p) from exact rational resultants with p-unit coefficients; closed fibre empty => generic fibre empty (Nakayama) | guard lines of Gamma11 at stage 11; needs exact characteristic-0 data (W over Q) |
| M80 (K80) | rank at a point >= rank at its reduction (Lemma P); l-adic integrality by Newton polygons of exact factors (Lemma V) | the finite set F of 5dcb6653; needs an exact finite container over Q, which for the first target is the walled certificate (M72) |
| M75, M76, M80 | rigidity along L: the v_s0 = 0 half of J11 injective, every (h0, g0), every background (5dcb6653, exact); J10 on X41's chart mod 65521, 65519 (b1f6d4ba, CLAIM); stage 9 fails on a curve (a2ecf21b) | the local half of (ii); not yet a mod-p statement at 65521 on the five lines (stage 10) |
| M52, M61 | the UNITs: chart B on the plane at 65521 and 65519; chart AN on the plane at 65521 (22 h 59, 111 GB; M61, unrefereed); 65519 resubmitted 11-23 15:02 (30237132) | the input this question starts from |
| M72 | K67 over Q: chart N's line certificate has degree 2648-2795; plane certificates ~1.7e9 coefficients | exactness by certificates walled at stage 10; M82 now measures stage 11 |

## 2. What is new

Turning a mod-p UNIT on a whole parameter plane into a characteristic-0 statement through a p-adic model was never
tried: the panel's lemma is pointwise (one P), X41's models need exact rational data, K53 works in parameter families
over Q. New here: the destinations of the escaping sheets, and a mod-p closure test for them (M46's Lemma E with
L0 = 0, read over the mixed-characteristic base Z_(p)[h0, g0]), which succeeds at most escape places measured.

## 3. Cheapest decisive first test (run; about 30 min of wall time on cores 12-15)

**3.1 The fibre-length claim (T5) is right; M52's remark is a misreading.** M52's own control run already had it
with a second engine: M41's census code on the raw core (12 rows, 6 unknowns) at every point of g0 = 6 mod 101 gives
lengths 337, 331, 332, 337, 337, 337, 335, 337, 337, 337 at h0 = 1, 2, 3, 6, 15, 25, 53, 63, 65, 77 and 338
elsewhere (`swarm/M52/runs/ctrl9p22_census_p101.txt`), point for point T5's list. M52's NOTES (l. 65-66) call the drops
"multiplicity"; vdim counts multiplicity, so a drop is a sheet that left the chart. `swarm/M52/result.md` Sec. 2
("vdim stays 338") overstates; no fact rests on it. The 338-sheeted cover V9 is quasi-finite, not finite, over the
plane: it has an escape curve Delta (char 0), and mod p a drop locus Delta_p that contains the reduction of Delta.

**3.2 Where the escaping sheets go** (`dest_sample.py`, `recon.py`; `prior/runs/recon_top_g6_p65521.txt`). At 1400
random t on g0 = 6 (h0 = t) mod 65521: characteristic polynomials of a2v, a3v, nr2 and of the ratio coordinates
s1v/nr2, nr3/nr2 on V9; their top 24 coefficients reconstructed as rational functions of t (checked at 40 held-out
points); at every root of the denominators the Newton polygon gives the sheets with a pole and their orders. (Forms
with 1/nr2 or a4v, and the bottom coefficients, have degree > 680 and need ~2800 points: not done.) Escape places:

| place (h0 on g0 = 6) | line | sheets | pole orders (a2v, a3v, s1v/nr2, nr2, nr3/nr2) | destination |
|---|---|---|---|---|
| 3 | g0 = 2h0 | 6 | (2, 4, 1, <= 0, 2) | raw infinity |
| 2 | g0 = 3h0 | 7 | 2 sheets (1, 2, 1, <= 0, 1); 5 sheets (<= 0, <= 0, 1, ., 1) | 2 raw infinity, 5 raw-finite with nr2 -> 0 |
| 6 | g0 = h0 | 1 | (1, 2, 1, <= 0, 1) | raw infinity |
| 5/2 | 5g0 = 12h0 | 3 | 2 sheets (6, 11, 3, 3, 4), 1 sheet (2, 3, 1, 1, 1) | raw infinity |
| 16089, 17766, 30594 | - | 1 each | (2, 4, 1, 1, 2) (M72's F4 weights) | raw infinity |
| 31962 / 42376 / 31325 | - | 1 each | (4, 6, 2, 2, 2) / (3, 6, 2, 1, 3) / (1, 2, <= 0, <= 0, 1) | raw infinity |
| 11923, 54288 | - | 1 each | (<= 0, <= 0, 1, ., 1) | raw-finite, nr2 -> 0 |
| 14 places of degree 2-19 over F_p | - | 1 each | a2v, a3v poles | raw infinity |
| places of degree 13, 20, 127, 164 | - | | only s1v/nr2, nr3/nr2 | raw-finite, nr2 -> 0 |

The counts on the four rational lines (6, 7, 1, 3) equal T5's drops at p = 101 (332, 331, 337, 335), and the same
lengths hold at three further points of each line (h0 = 7, 12, 1007 on g0 = 2h0, 3h0, h0; three points of 5g0 = 12h0)
mod 65521 (`prior/runs/droplines_p65521.txt`): g0 = h0, 2h0, 3h0 and 5g0 = 12h0 are drop lines (CLAIM, two primes),
so every prime sees them. T5's drop at (1, 6) mod 101 is not one (no escape at h0 = 1 mod 65521). One random point hit 5g0 = 12h0 (length 335): a control.
**So stratum 1 is not empty and does not reduce to stratum 2: most escaping sheets go to raw infinity** (a2v, a3v,
often nr2 -> oo), along rational lines and along curves of higher degree; the rest tend to nr2 = 0 with finite raw
coordinates. (`<= 0`: no pole, the exact order not measured; `.`: not measured. "Raw-finite": a2v, a3v and the
raw form 3 a2v + 5 a3v + 7 s1v + 11 nr2 + 13 nr3 (raw s1v, nr3) have no pole there; a4v was not measured.)

**3.3 Do the stage-10 rows exclude them there?** (`initial_forms.py`, `lengthE.py`, `s1chart.py`;
`prior/runs/local_tests_g6_p65521.txt`.)
- Top-form test (the strategy's T2/T4 kind): at h0 = 2, 6 and 31325 the stage-10 initial forms (weights = the
  measured pole orders) have no common zero in the torus: excluded. At h0 = 3, 16089, 17766, 31962, 42376 they vanish
  on the same 2- to 4-dimensional set as the stage-9 ones (the solutions at infinity of T2/T4): this test says nothing.
- Lemma E with L0 = 0 (M46 Sec. 2), in the weighted chart at infinity x_i = y_i tau^(-w_i): with I the stage-10 rows
  and c = rad(I + (tau)), the set where L0 > 0 is V(I : c) n V(c). It is **empty on the torus** at h0 = 16089, 17766,
  30594 (weights (2, 4, 1, 1, 2)), 42376 and 3 (g0 = 2h0), and in the blow-up chart s1v of L at the raw-finite places
  11923, 54288 (boundary n = 0). It is **2-dimensional on the torus at h0 = 31962** (weights (4, 6, 2, 2, 2)): not
  closed there.
- Lemma E over the mixed-characteristic base (my reading, unrefereed): M = CC/II is coherent over N x W with N a
  neighbourhood of (p, h0 - hbar, g0 - gbar) in Spec Z_(p)[h0, g0]; if O/CC is flat over N, M at the closed point is
  c/I mod p, and L0 = 0 there gives M = 0 near it (Nakayama), so tau lies in the ideal of the stage-10 rows locally and
  no characteristic-0 jet over nearby parameters reduces to that boundary point. L0 = 0 is an open condition, so one
  computation covers a neighbourhood. Its hypothesis is the flatness over Z_(p)[h0, g0] of the boundary family c (the
  radical of the top forms): a check on the top forms alone, not done here.

**3.4 The integrality lemma does not apply to (ii-a) as stated.** Chart N's stage-9 system is 9 rows plus the inverse
row in 6 unknowns, not a complete intersection, and for such systems equal lengths do not give integrality:
A = Z_(p)[x]/(x(px - 1), p(px - 1)) has length 1 over Q (x = 1/p, not integral) and length 1 over F_p (x = 0). The
panel's proof needs the CI (flatness from Cohen-Macaulayness). Fixes: a CI subsystem (5 rows of the chart, or generic
integer combinations, plus the inverse row) whose length is preserved mod p (its extra sheets add their own drop
locus, removed by a second choice); or a Groebner lucky-prime check at a point (pointwise only).

**3.5 Caveats.** One line, one prime, one engine; the destination of the escapes with nr2 -> 0 into L or off L is read
from one chart (s1v) only, and the five raw-finite sheets at h0 = 2 are not in that chart; the weights of coordinates
without a pole were taken as 0 (at h0 = 2, 3, 6 a positive valuation of nr2 would change the chart); the t-adic
(along the line) and p-adic escapes need not land at the same boundary points where the boundary fibre is
positive-dimensional, which is why the test asks for L0 = 0 on the whole torus of the chart, not at one limit point.

## 4. The strata, and what closes each

A characteristic-0 failing jet x over P, v a place above p, P̄ the reduction. With the plane UNIT at p (charts B and
AN, on h0 g0 (8h0 + g0) != 0) and the line UNITs:

| stratum | where the jet hides | what closes it | status after this check |
|---|---|---|---|
| (a0) | P good, P̄ off Delta_p, x not integral | integrality lemma (needs the CI form, Sec. 3.4) | open as a lemma; the remedy is standard |
| (a1) | P̄ on Delta_p, x escapes to raw infinity | Lemma E, L0 = 0, on the torus of the chart of each escape direction, over each component of Delta_p (open condition: generic point plus finitely many special points) | measured: closed at 8 of the 9 places tested (3 by the top-form test, 5 by L0 = 0); open at h0 = 31962 (L0 > 0 on a 2-dimensional set); 5g0 = 12h0, the 14 non-rational places and the full set of escape directions not tested |
| (a2) | P̄ on Delta_p, x raw-finite with nr2 -> 0 | off L: Lemma E in a blow-up chart of L; into L: (b) | measured: off L at 11923, 54288, closed there (L0 = 0); h0 = 2's five sheets and the places of degree 13-164 not resolved |
| (b) | x integral, x̄ in L | rigidity mod p: X equals L formally at x̄ when the linearisation along L is injective at x̄ mod p (tangent-space argument) | J10 on X41's chart mod 65521, 65519: CLAIM (b1f6d4ba); the five lines g0 = -16h0, -8h0, 2h0, 8h0, h0 = 0 at stage 10 untested; J11 exact over Q (5dcb6653), its reduction mod 65521 unchecked (M75/M76/M80's content factors must be units there, or a direct rank test) |
| (b') | x integral, nr2(x̄) = 0, x̄ off L | T3's identity I10 = (s1v, nr2, nr3) mod p, on the plane | five points only (strategy T3) |
| (c1) | P not integral (parameter infinity) | a chart at infinity of the parameter plane (X41's z = 1/h0^2 -> 0; the weights of (h0, g0) are not settled) with its own boundary test | not analysed |
| (c2) | g0 = 0 mod v | a rescaled model near g0 = 0 (outside (AX); M52's core divides by g0) | not analysed |
| (c3) | h0 or 8h0 + g0 = 0 mod v | the line UNITs (CEN3; AXP2b and X37's chart), for raw-integral jets, if their coordinates are compatible with qexp's raw ones | UNITs exist (CLAIM); compatibility unchecked; escapes there as in (a) |
| (c4) | L' = 0 mod v (M52's chart split) | charts B and AN cover; chart N needs no split | closed |

Two remarks. (i) The strata must be closed at ONE prime (65521, where the plane UNIT exists): a point can reduce badly
at both primes, so the second prime's UNIT does not cover what the first leaves open. (ii) Without (a1)-(c), the UNIT and a correct integrality
lemma give only: every positive-dimensional component of the failure set Z reduces into Delta_p, the guard lines or
infinity at every place above p. Z is expected finite (M40 Cor. 2.1 (b), heuristic), so that is little.

## 5. Expected failure mode

- **(a1) at directions where L0 > 0** (one of the nine places measured, h0 = 31962): Lemma E then needs a generic lower bound of
  the length by exact identities in (h0, g0) (K53, K56), i.e. characteristic-0 work along a curve, the M46-M49 step for
  (i) at one point, now along a component of Delta. If such directions are rare and sit on few components, they are
  finite checks; if they are generic on a component of high degree, the route stops there.
- **Completeness of the escape directions**: the proof needs every direction in which a p-adic sheet can escape over
  every point of Delta_p (a fan of charts, the tropical variety of V9 near the boundary), not the ones met on one
  line. K41 (a toric fan for (i)) was removed as blocked; here the fan is over a 2-parameter base.
- **(c1), (c2)**: never looked at; g0 = 0 is outside (AX) and the system may degenerate there.
- Flatness of the boundary families (the hypothesis of Lemma E) could fail at special points of Delta.

## 6. Required reading

`rules/COMMON.md`, `rules/LANE.md`; this file and `prior/README.txt`; `rounds/R10/STRATEGY_i.md` Part II (Sec. 6-8,
9 T2-T5) and `rounds/R10/strategy/` (T5 scripts); `rounds/R10/panel/answer_fable.md` Sec. 1 (the lemma);
`swarm/M46/theorem.md` Sec. 1-2 (Lemma E), `swarm/M49/REVIEW.md` (verdicts 1-4); K53, K56, K75, K77, K78, K80, K7, K20,
K54 in full; facts f55883cb, b9112a7a, ae723db4, 5dcb6653, b1f6d4ba, eae5508f, a2ecf21b, ae63ff29
(`swarm/sw facts show <id>`); `swarm/M52/result.md` Sec. 1-2 and `NOTES.md` l. 53-70; `swarm/M61/result.md`;
`swarm/M72/PRIOR_ART.md` (chart N and its weights); `swarm/X41/guard_zero_finite.md` (a finite model over Z_(p));
`swarm/M80/theorem.md` Sec. 1 (Lemmas P, V); `knowledge/attempts.md` "(AX)(ii-a) first target".

## 7. Recommendation

**Launch, re-aimed** (`MISSION.md`). The test answers the question's third deliverable on one line and most of the
first: stratum 1 is real (raw infinity along the drop lines g0 = h0, 2h0, 3h0, 5g0 = 12h0 and along curves of higher
degree), and it is not closed by rigidity. But it is not walled at the first look either: with a mod-p local length test
(Lemma E with L0 = 0, open in the parameters) eight of the nine raw-infinity places measured are closed (the top-form
test alone closed three), and both raw-finite places tested. Whether the route ends in a proof skeleton with finite checks or at one stratum depends on things
an hour cannot see: the L0 > 0 direction at h0 = 31962, the full set of escape directions, the flatness hypothesis,
and the parameter strata (c1), (c2). That is a structural lane's work, and its negative outcome (the blocking stratum,
named) is worth having too.

Changes against the question: (1) "Where the escaping sheets go" is answered here for one line (Sec. 3.2); the lane
extends it, it does not start it. (2) The integrality lemma cannot be written as the panel stated it: the lane writes
it with a CI subsystem (Sec. 3.4) and writes Lemma E over the mixed-characteristic base next to it. (3) The lane's
first deliverable is no longer the list of strata (Sec. 4 is that list) but the decisive local question: is the
L0 > 0 direction at h0 = 31962 a real obstruction (actual escaping sheet in the L0 > 0 set; another chart; ideal level),
and is the set of escape directions finite and listable. (4) Stratum (b) at stage 10 on the five lines and the mod-p
form of 5dcb6653 are finite checks, scheduled after the gate. (5) Two primes are not asked for: one prime (65521)
carries a proof; 65519 stays the CLAIM baseline. Not in the lane: certificates over Q (M82), stage-11 runs on the plane,
(i).
