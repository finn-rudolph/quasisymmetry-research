Last updated 2026-11-23 16:33 by the strategy assessor of round 10 (Claude Fable 5.2)

# Round 10: what it takes to settle (AX)(i), and the (ii-a) first target

A step back, asked for by the user on 23 Nov. Part I: (AX)(i) on D_ell. Part II: the (ii-a) first target (added by
the orchestrator during the assessment). Evidence words as in `rules/COMMON.md`. **[checked]** marks a small test run
for this file (Sec. 9: scripts and logs in `rounds/R10/strategy/`; points mod p, one engine, unrefereed, so CLAIM
level). Facts by id (`swarm/sw facts show <id>`), lessons K.., ideas I.., ledger U.. (`rounds/R10/IDEAS.md`). Nothing
here is refereed. I47 is left out, as asked.

## 0. The answer in brief

1. **(i) is a statement without a known mechanism.** It says that five functions have no common zero on a 3-fold
   (the 536-sheeted stage-9 cover): empty in the expected dimension, with margin 2 (heuristic count, M64). If it
   fails, it fails at finitely many algebraic points (heuristic). So no collection of lines, planes, edges, censuses
   and local theorems adds up to (i). A proof is one of three things: a three-parameter elimination, an identity, or
   a complete certified real atlas of the container E_T(R).
2. **None of the three is within reach.** The elimination: every measured size is set by the cover (certificate
   degree about 1600 per parameter direction, CLAIM), so three parameters cost at least 1e5 core-h per prime for a
   CLAIM and have no route to exactness (Sec. 4). The identity: no ledger entry points to one (Sec. 3). The atlas:
   no completeness argument (Route B).
3. **What is reachable for (i)** is a different statement: (i) holds off the explicit real set pi(E_T(R)) (proved
   already, dd5bb762), which M81 is testing point by point. I recommend stating Theorem 1 in that form, letting M81
   finish, and starting no new lane on (i).
4. **The (ii-a) first target is the better place for work.** It has two parameters, its container is a finite set
   (expected), its local half is proved (5dcb6653), and one short test prices an exact proof over Q (the certificate
   degree at stage 11). A mod-p UNIT can be turned into exact statements, but not yet on the whole plane: three
   strata where a failing jet can hide from a prime are named in Sec. 7, and one of them is closed by 5dcb6653.

# Part I. (AX)(i)

## 1. The state of (i) in one page

**Proved** (refereed):
- Theorem 1 follows from (AX) at finite stages, with (i) only on D_ell = {g s != 0, g (g - 4h + 4s) > 0}
  [c288533e, 6394de0d; proved, ACCEPTED].
- Generic validity: (i) at stage 10 holds off a proper closed Z in A^3 over Q; Z is not explicit [fc3ae9bc; exact,
  ACCEPTED].
- The container: a stage-10 jet's truncation lies in E_T, so (i) holds at every (h, g, s) over which E_T has no jet
  [dd5bb762; proved]. E_T is two rank conditions on the cover, with exact cores [e5f61417, 176699ef, bcdabf6c].
- The obstruction is explicit: stage 10 over a stage-9 jet is five functionals F1..F5, and it is the re-centring
  (prolongation) condition [f306189d, d23b8cb5; proved, exact].
- One exact point of (i): (1, -2, 3/2), which lies outside D_ell [73f54d5f; exact].
- At the edge s0 = 0, first order, stage 11: the linearisation along the symmetric jets L is injective without the
  s0-column for every (h0, g0) [5dcb6653; exact, proved today by M75, M76, M80], and with it off a finite set Gamma11
  [a43ac028; accepted in outline], with the full germ symmetric at the 1612 constructed points [812095de]. This is
  local in jet space: it decides no point of D_ell.
- Over R: E_T(R) is not empty; at least 1127 points over h = 1, 434 in D_ell [b86eef18; exact]; stage 10 excludes the
  first of them [13aaadad; exact]. No sign statement exists [1c454826, d3459ac5; exact].

**CLAIM only:**
- Seven lines mod two primes [0ffe66e9, 1de2d8ff, 7773d0ac]; one plane, h0 = 3, at stage 11 mod two 31-bit primes
  [97c10cc1]; 184 slices; no F_p-point of F1..F4 on the cover at 21 primes [09dced9c].
- M81 (today 15:59, unrefereed): stage 10 excludes all 1127 certified real E_T points over h = 1, all five rows with
  certified signs (`swarm/M81/points_summary.txt`). The smallest rows, 1e-14 to 1e-17 of their term scale, sit at
  |g| < 0.04, most of them at small |s| as well.
- E_T's component through M65's jet has at least 183889 points over h = 1 [edc3b52d; numerical].

**Open:** (i) at any point of D_ell beyond the pointwise filters; Z; the guard plane h0 = 0 [344bb284] (ET0 gave
no answer at 65521: 22 h, 130 GB, F4 degree 11; `rounds/R10/JOBS.md` 11-23 12:10).

**Where each route stopped** (ledger: `knowledge/attempts.md`, "(AX)(i)"):

| Route | Where it stopped | Why | Pointer |
|---|---|---|---|
| Direct F4, three parameters | no answer in 22-24 h at 380 GB (unreduced forms); a plane never in 3 GB in any form; lines in seconds | the cost is the second parameter, not the order | K63, K18, M51, M60 |
| Certificates over the parameters | one plane at stage 11, about 100 core-h mod p; degree about 1600 in h, so about 1600 planes for F_p(h0) | the support (the cover) sets the degree; three parameters have no common-zero step | K65, K67, X38, M69 |
| Stage-9 criteria: (TR), (R) | fail on a curve, also over R inside D_ell | they see only the 2-jet part of the re-centring vector | K28, 45dd7b17 |
| The container E_T | more than 1e4 points over h = 1 (exact), about 2e5 (numerical); no F4 form computes it: lines L31, L43 no answer in 22 h at 75-92 GB, plane P43 out of memory at 398 GB | two conditions on a 536-sheeted cover | M70, M79, K79; JOBS 11-23 |
| Structure of the obstruction | five functionals, the tower at every stage, closure off the crossing, the odd block one stage up: explicit, no identity | (i) stays "five functions on a 3-fold" | K71, M63, X39, X40, M74 |
| Geometry of the cover | monodromy S_536: nothing splits; escape and branch loci do not carry Z | | M68 |
| Reality | det S changes sign; triples of rows have real common zeros; no support for a Positivstellensatz | reality enters only through D_ell | K66, M56, M65 |
| Near the symmetric jets | first order closed at stage 11; escape with a2..a5 lowest open | local: no point of D_ell | X41, M75-M80, K78 |
| Norms over the cover | t-degree about 6000 on the cheapest line | 536 sheets times the degree of a row | `swarm/M60/PRIOR_ART.md` |
| Generic validity | proved; Z not explicit | one exact slice plus infinity cleared over it | K53, K56 |
| Rank transfer (new) | the weighted Macaulay matrix of CORE10 never has full column rank: the top forms of all 19 rows vanish on a set of dimension 2 for the best of 991 weightings **[checked]** | the stage-10 rows keep stage 9's solutions at infinity | Sec. 9, T1 |

## 2. Routes for (i), ranked

### Route A. State the container theorem: Theorem 1 off an explicit real set

- **Statement.** For real (h, g, s) in D_ell outside pi(E_T(R)), no invariant stage-10 jet exists. pi(E_T(R)) is the
  projection of an explicit system (M65's 56 x 56 system; M70's cores). It does not suffice for Theorem 1; it gives
  Theorem 1 for every field whose crossing data avoid that set at one crossing (with (ii) for s = 0).
- **Mechanism.** M40 Theorem 2 [dd5bb762; proved]. Nothing new has to be proved for the statement. What is missing
  is the size of the set: E_T is a smooth curve at every certified point [902f1626; exact], and a curve on plane
  censuses (CLAIM); that every component has dimension at most 1 is not proved, and the cluster runs meant to show
  it mod p (M70/ET_LINES) gave no answer.
- **Main obstacle.** It is a restatement, and it decides no new point. Its value is that it names what is left: a
  real algebraic curve of crossing data (heuristic for "curve"). Earlier attempts do not rule it out: they tried to
  compute E_T, which this does not need.
- **Cheapest first test.** For the statement: one referee hour for the implication as a statement about fields. For
  the size, exactly: one point of the cover mod p with rank M = 28 (M40's slice test, seconds) makes the non-rigid
  set H a proper closed subset of the irreducible cover [13abce5a], so the exceptional set lies in pi(H), a proper
  closed set with explicit equations: already more than generic validity's Z gives.
- **Cost.** Hours; no new cluster job.
- **If it fails.** A component of E_T of dimension 2 would be the first place where the count model is wrong, and
  the first place to look for a failure of (i).

### Route B. The real atlas of E_T(R) over D_ell (the panel's route 2; M81 is its first step)

- **Statement.** (i) at stage 10 over R at every point of D_ell. It suffices for Theorem 1's (i), if the atlas is
  complete.
- **Mechanism.** By the container, only E_T(R) matters: a real curve. Certified arcs (parametric Krawczyk), certified
  signs of a row on each arc. M81 has done the 1127 points over h = 1 (CLAIM, unrefereed) and is following the arcs
  (M81/ARCS).
- **Main obstacle.** Completeness. Arcs that do not cross h = 1, and the ends of arcs at the boundary of D_ell, are
  not covered by any count: the complex section has no upper bound (M79), and no real root count exists for a system
  of this size. Without completeness the atlas is evidence. This is the wall the panel named (SHORTLIST R2); nothing
  since has removed it.
- **Cheapest first test.** M81/ARCS itself (running): do the arcs end at the boundary, and where; how small do the
  rows get along them. First reading of the points: the near-failures are at g -> 0, often with s -> 0, not at
  s -> 0 alone (numerical; `swarm/M81/points_summary.txt`: correlation of the row size with |g s| 0.58, with |g v|
  0.65, with |s| 0.18).
- **Cost.** M81: hours. A complete atlas: more than 1e3 core-h and an argument that does not exist.
- **If it fails.** A real arc on which all five rows vanish at a point is a candidate failure of (i) inside D_ell
  (then stage 11 there). Otherwise: which edge of D_ell matters. Today's s0-edge results would then not be the
  relevant ones; the edge g0 -> 0 (the (AX0) regime) would be.

### Route C. Z is finite: three planes and the edges

- **Statement.** The failure set Z of stage 11 is a finite set of algebraic points (mod p: CLAIM level). It does not
  suffice; it would sharpen generic validity from dimension at most 2 to dimension 0, and Theorem 1 would hold off
  finitely many crossing data.
- **Mechanism.** If one plane h0 = c carries no jet and no failing jet escapes to the boundary of that plane, then no
  component of Z dominates the h0-axis, so Z lies in finitely many planes h0 = c_i. The same for g0 and s0 gives
  finiteness. The plane h0 = 3 is decided at stage 11 [97c10cc1; CLAIM]. This is the one place where the edge results
  (5dcb6653, Gamma11) enter (i): as the properness input of such an argument, never alone.
- **Main obstacle.** The edges: s0 -> 0 needs the escape regimes a2..a5 (K78, open) and the first target on the edge;
  g0 -> 0 and infinity are not analysed (I45). The user closed further planes on 22 Nov because Z was not known to
  lie in finitely many planes; this argument is what would make it so, and it was not on the table then.
- **Cheapest first test.** On the decided plane h0 = 3: the leading-order systems of stage 11 along rays to
  g0 -> 0 and to infinity (I45's test, Kummer-weighted lines, K70), one hour.
- **Cost.** Two planes by X38's pipeline (about 200 core-h) and one or two edge lanes.
- **If it fails.** An edge where failing jets can accumulate: a concrete family to examine at stage 12.

### Route D. Three parameters by brute force

- **Statement.** (i) at stage 10 or 11 for all complex (h0, g0, s0) off h0 g0 s0 = 0, mod p: a CLAIM, not a proof.
  With the guard plane it would cover what Theorem 1 needs, at CLAIM level.
- **Mechanism.** Weighted F4 (K70) on CORE10 or on M60's stage-11 core.
- **Main obstacle.** Size (heuristic, one calibration pair from another system): for (ii-a)'s chart AN the step from
  a line to the plane cost a factor 490 in time and 56 in memory (169 s and 2.0 GB against 22 h 59 and 111 GB,
  16 threads; `rounds/R10/JOBS.md`). With the same factors a plane of (i) is about 10 h and 11 GB, and three
  parameters about 200 days on one node at 600 GB. msolve is shared-memory and cannot checkpoint, and the cluster's
  limit is 48 h. By certificates: about 1600 planes, 1.6e5 core-h per prime (M69), and then no method to show that
  four trivariate certificates of degree 1600 have no common zero (K67). The runs of rounds 4-7 do not rule the
  weighted form out; they were unreduced.
- **Cheapest first test.** Not an hour: one weighted plane of the stage-11 core on a 380 GB node (closing degree,
  memory, time). It prices the route and nothing else.
- **Cost.** 1e5 to 1e6 core-h for a CLAIM (AWS scale), with a solver that does not exist in the needed form.
- **If it fails.** Nothing beyond the price. I do not recommend the first test unless the user wants that campaign.

### Route E. A global statement on a closed axis (I53; Q8 with stellarator symmetry)

- **Statement.** For fields with a regular near-axis expansion on a closed stellarator-symmetric axis:
  sigma' = 0 at the symmetric points. With (ii) and Lemma F this gives Theorem 1 under the extra hypothesis
  "Boozer coordinates regular at the axis".
- **Mechanism.** Periodic orbits of M23's third-order flow, reversible under the half-turn.
- **Main obstacle.** It is another theorem: first and second order solve for every axis, so the constraint is the
  same order-5 algebra, now along a closed curve (M23: a local decision needs Taylor order 15-20).
- **First test, cost, lesson.** As in I53 (half a day). Set aside by the user on 23 Nov; I agree.

## 3. Reformulations and the ledger

**Reformulations** (what each buys for (i)):

| Reformulation | Verdict |
|---|---|
| The analytic version | Implied by finite (i) at each point. It adds a handle only for an argument that is not jet by jet; none is known. X40: it must use the total family with a != 0 and moving parameters, which has four parameters (the statement (P_G)). |
| Another stage | Stage 11 halves the certificate degree (1583 against 3376 on a line; CLAIM) and is the first stage at which first order decides near L (X41). Stage 12: the plane export exceeds 3 GB. No stage changes the three-parameter nature. The freedom "a stage per point" helps only once Z is small. |
| Boozer coordinates regular at the axis | A reading of D_ell (g v = 4 (2 pi (iota - N)/(kappa L))^2, 5cedd853), no new equation at the crossing. It matters only for Route E. |
| Global instead of pointwise | Route E. |
| Over R: Positivstellensatz | No sign structure and no evidence of small support (rows of total degree 12-27; real common zeros of triples, d3459ac5). A negative search decides nothing. |
| Over R: the atlas of E_T(R) | Route B: evidence without completeness. |
| Generic validity plus the exceptional set | The realistic frame: Z lies in pi(E_T) (Route A), and is finite if Route C works. |

**Ledger.** No entry, if explained, promises a proof mechanism (heuristic judgement):
- U2 with U12 (stage 9 is square in both sectors, stage 10 is the first with excess and is empty) are the only
  entries about the emptiness itself. An explanation gives the count, which is known. A mechanism would show as a
  certificate with a monomial denominator and small support; the measured supports (844-1206 columns, denominators
  of degree about 1600) say there is none of small size.
- U11 with I26, I27 (off the crossing the obstruction quotient tends to the zero-strain one) is the only entry that
  could add a necessary condition not contained in the stages at the crossing. X40 found none at smooth fibres.
- U14 with I28 (rows tiny on H and on E_T(R)) measures how close (i) comes to failing; M81's arcs will show it.
- U5, U19 are consistent with Z empty, or finite with Galois orbits that rarely have F_p-points. U20, U26 are the
  price list of the container. U10, U13, U17, U18, U21-U25, U27 concern the computations or the neighbourhood of L.

New, from the tests of Sec. 9 (CLAIM; heuristic reading): the solutions at infinity of the top forms are
backgrounds in geometric progression (the relations a3 a5 = c a4^2, a4 a6 = c' a5^2 of a rational normal curve).
So "escape" is a singularity of the line functions moving into the crossing; the escape cone D of (i) and the
seven components at infinity of (ii) are leading-order systems of that kind.

## 4. Is (i) at a finite stage decidable within reach?

In principle yes: it is a finite statement over Q. In practice no, by two to three orders of magnitude, and at
CLAIM level only:

| Method | Price | Result |
|---|---|---|
| Weighted F4, three parameters | about 200 days on one node, 600 GB (heuristic, Route D) | CLAIM mod p |
| Plane certificates over F_p(h0) | about 1.6e5 core-h per prime (M69) | no step for the common zeros of trivariate certificates (K67) |
| Lifting one section of E_T | 2e4-9e4 core-h per component (M79) | CLAIM mod p; other components unknown |
| Certified boxes of D_ell | three dimensions, about 60 real sheets, rows with 1e-8 cancellation | compact parts only |
| Exactness from mod p | no all-parameter mod-p input to transfer; rank transfer blocked at infinity **[checked]** | none |

A workstation, a 1.5 TB node and a moderate AWS budget do not change this. The evidence points to a different
statement for now (Route A, then perhaps C), and to keeping (i) itself as the open core.

## 5. Stop doing (for (i))

- More lines, slices and census primes: the evidence of that kind is saturated (K20, K54).
- Single planes, by certificates or by F4, except as part of Route C or as the pricing run of Route D.
- Anything that needs a complete plane section of E_T mod p (panel route 1; M70/ET_PLANES P31 cannot be expected to
  finish, M79).
- More first-order work at the edge s0 = 0 as an end in itself (I51, I57, the escape regimes): it decides no point
  of D_ell. It is worth doing only as the properness input of Route C, or for Part II.
- Stage-9 criteria, sign statements, row subsets (I17), elimination weights (I18), the frozen tower, closure at
  smooth fibres, identities in the odd block: each was measured and is closed (K28, K66, K71).
- Certified boxes of D_ell (I29) and Positivstellensatz searches.
- Exactness upgrades for (i) at points or on lines: they move no boundary of what Theorem 1 has.
- The physical dictionary beyond what S1 delivered, and I53 (the user's decisions).

# Part II. The (ii-a) first target

## 6. State

- **Statement** [f55883cb]: for all (h0, g0) with g0 != 0, no stage-10 jet with s0 = 0 and nr2 != 0. Theorem 1 needs
  it for real (h0, g0) with g0 (g0 - 4h0) > 0, at some finite stage per point.
- **Mod p:** every piece is decided at 65521, the plane chart AN included (UNIT in 22 h 59, 111 GB; CLAIM, one prime,
  lane M61 unrefereed). At 65519 the plane chart AN ran into the 84000 s cap at F4 degree 30 and is running again
  with a 48 h cap; chart B, the line h0 = 1 and the guard lines have two or three primes.
- **Over Q:** nothing beyond M31's slices. The second target and (ii-b) are exact [dc3f3ff7, cefabb8d].
- **K67 over Q is walled at stage 10** (M72's check; CLAIM, one prime, unrefereed): chart N (M52's 23 rows, no split,
  no inverse row) has certificate degree 2648-2795 on a generic line; a plane certificate would have about 1.7e9
  coefficients of about 1e4 bits, 1e5-1e6 core-h. Chart B alone could be lifted (about 1e2 core-h) and would not
  change the status.
- **The local half is proved.** In reduced coordinates (ii) says that the stage-L jets with s0 = 0 are the symmetric
  family L. Near L this is the injectivity of the linearisation along L, which is 5dcb6653 at stage 11 (exact, every
  (h0, g0), every background); at stage 10 it holds mod 65521 and 65519 on X41's chart (M75/LEAVES; CLAIM, b1f6d4ba)
  and exactly at five points.
- **[checked]** In M52's stage-10 core (27 rows in a2v..a6v, s1v, nr2, nr3; guards h0, g0, 8h0 + g0 only; nr2 not
  inverted, no ratio coordinates) the ideal of the rows is exactly (s1v, nr2, nr3), reduced, of dimension 5, at five
  parameter points mod three primes; at stage 9 it is not. So at these points all of (ii) at stage 10 is one ideal
  identity I(h0, g0) = I_L (Sec. 9, T3).
- **[checked]** The same core has solutions at infinity: for the best weighting found the top forms vanish on L and
  on seven more components of dimension 1 or 2 (T4); in M72's ratio chart the top forms vanish on a set of dimension
  2 for the best of 991 weightings (T2).
- **[checked]** The 338-sheeted non-symmetric stage-9 cover is not finite over the plane: on three lines, 10 to 13
  of about 100 points mod 101 or 103 (guards excluded) have a fibre of length 330-337, most of them 337 (T5). Two of
  the drops on g0 = 6 lie on g0 = 2h0 and 5g0 = 12h0, the traces at s0 = 0 of two drop planes of (i)'s cover (M68,
  U8). At the eight points examined the rows of the ratio chart have no zero on nr2 = 0, so the missing sheets
  leave the ratio chart at infinity.

## 7. The three questions

**1. What would make the first target exact, or proved by an argument? Does a mod-p UNIT plus integrality or escape
give it?**

A UNIT mod p proves exactly this (elementary; not refereed): if 1 lies in the ideal mod p, then 1 - p r lies in the
ideal over Z_(p), so no common zero in characteristic 0 has all coordinates integral at a place above p, the
parameters and the inverted guards included. Hence a failing jet over (h0, g0) must, at every place above p, hide in
one of three ways:

- (a) **the jet escapes**: a jet coordinate is not p-integral. Closed where the stage-9 fibre has the same length
  mod p and in characteristic 0 (the integrality lemma of the Fable panelist, `rounds/R10/panel/answer_fable.md`
  Sec. 1; unrefereed, one referee hour). Not closed on the locus where sheets escape, which is a curve of the plane
  with about a dozen F_p-points on a line at p near 100 (T5): there one needs the embedded lengths at the solutions
  at infinity (K53), and those exist (T4).
- (b) **the jet reduces into the symmetric family**: nr2 = 0 mod p. Closed by rigidity along L mod p: where the
  linearisation along L is injective mod p, the scheme equals L near that point over Z_(p) (tangent-space argument),
  so a jet reducing into L lies in L. The mod-p input is M75/LEAVES for the chart (65521, 65519); for the five lines
  outside the chart the statement must be checked at these primes (M76's exact result over Q names no prime).
- (c) **the parameter point has bad reduction**: h0 or g0 not integral, or a guard vanishes mod p. The parameter
  space is the weighted projective plane of (h : k : g), weights (1, 1, 2), with k = 1 the normal form (heuristic:
  the weights are the dilation weights, not checked against qexp). Non-integral (h0, g0) reduce to k = 0, small g0 to
  g = 0. Neither stratum is analysed. (A jet reducing onto the split locus L' = 0 of M52's charts lands in chart B,
  which is UNIT at both primes; one reducing onto h0 = 0 or 8h0 + g0 = 0 lands on a guard line with its own UNIT,
  if the jet is read in raw coordinates.)

So the answer is: yes in principle, and today it gives the first target exactly at every algebraic (h0, g0) with
good reduction at 65521 (integral parameters, unit guards, a stage-9 fibre of the same length at the reduction: a
p-adically open, Zariski-dense set), once the lemma is refereed. It does not give the plane: a failure set all of
whose points have bad reduction at every prime tested is not excluded. Two further remarks.

- K80 (M80) does not transfer as it stands. It needs an exact finite container over Q given by explicit polynomials,
  and a pure rank criterion with an exact generic rank. Here the exact container is the common zero set of three
  bivariate certificates, which is the walled object. The plain rank criterion (full column rank of a weighted
  Macaulay matrix) fails because of the solutions at infinity **[checked]**.
- What does transfer is M80's pair of lemmas on a line. With one exact denominator D(t) over Z of a line
  certificate (K65; M72 estimates about 40 core-h for a line in chart N), Lemma V makes every root of D integral
  where its leading coefficient is a unit, the plane UNIT decides every reduction, and (a), (b) lift. Each such
  line becomes exact. Lines do not add up to the plane.

**By an argument:** M40's Corollary 2.1 (b) [ae63ff29; proved] says that the first target can fail only at stage-9
jets y with (1, -1) in Pi(y): two conditions on a 2-fold, so a finite set of (h0, g0) (expected; never measured).
The first target has a finite container where (i) has a curve. Its real points in the elliptic region could be
treated as M81 treats E_T(R); completeness would again need the count.

**2. Does 5dcb6653 connect to the global statement?** Yes, in two ways, and it does not prove it.
- It is the local half: with it, at stage 11 every jet with s0 = 0 near L lies in L, for every (h0, g0). What is left
  of the first target is global: the 338 non-symmetric stage-9 jets over each (h0, g0), away from L, must not extend.
  5dcb6653 does not see them. This is also why M72's rows are the unit ideal without the inverse row.
- It is the escape lemma for stratum (b) above, in its mod-p form.

**3. The cheapest decisive first test.** The certificate degree of chart N at **stage 11** on M72's line l1, mod
p. For (i), stage 11 halved the degree (X38: 1583 against 3376); on the guard line 8h0 + g0 = 0, X37's chart closed
at stage 11 in 125 s against 662-771 s at stage 10 (CLAIM). M72 could not build the stage-11 core over Q in 3 GB;
mod p it fits (1.88 GB, M52), so the core has to be built mod p on the line: an hour or two with M72's pipeline
(`swarm/M72/prior/`). Reading (heuristic, M72's scaling rules: data and cost grow like the cube of the degree): at
degree about 1000 the three plane certificates are about 100 GB each and about 1.5e4 core-h in all, a cluster job;
at degree 2500 or more, K67 over Q is closed for good.

## 8. Routes for the first target, ranked, and the recommendation

| | Route IIa-1: K67 over Q at stage 11 | Route IIa-2: a proper model (mod-p UNIT plus escape lemmas) | Route IIa-3: exact where the reduction is good; exact lines |
|---|---|---|---|
| Statement; enough for Theorem 1? | the first target at stage 11 for all complex (h0, g0), exact; yes | the same, from the existing mod-p runs; yes | at algebraic points with good reduction at 65521 or 65519, and on chosen lines; no |
| Mechanism | three bivariate certificates, Lemma C, a resultant gcd (K67), as for the second target | the UNIT excludes integral jets; (a), (b), (c) of Sec. 7 exclude the rest | integrality lemma; M80's Lemmas P, V on a line denominator |
| Main obstacle | size: walled at stage 10 (M72); stage 11 not measured; the guard lines need a line formulation first (M72) | the solutions at infinity (seven components, T4) and the strata k = 0, g = 0; never tried here; for (i) the analogous step over one point took M42-M50 | it is partial; bad-reduction points remain |
| Cheapest first test | the stage-11 degree on l1, an hour or two | at the drop points of T5: where do the missing sheets go (another chart of the blow-up of L, where (b) applies, or infinity); then the embedded lengths there (K53; truncated Macaulay dual spaces, seconds): are they 0 or 1? | a referee reads the lemma; one line by K65 |
| Cost | about 1.5e4 core-h if the degree halves (heuristic); cluster, a 1.5 TB node for the verification | a structural lane; then finite checks | hours |
| If it fails | the price of exactness for (ii-a) is known, and it is closed | the stratum that blocks a p-adic proof, which is the same question as "where can jets escape" for (i) | little |

**Recommendation for (ii-a).** Run the stage-11 degree test first. In parallel, one structural lane on Route IIa-2
whose first deliverable is the list of strata with what closes each, the integrality lemma written out for the
first target, and the lengths at the components at infinity at one point. Route IIa-3 is a by-product of that lane,
not a lane. Keep the 65519 run: two primes on the plane is the baseline Theorem 1 rests on until one of these lands.

**Stop doing (for (ii-a)):** K67 at stage 10 on chart AN or N (walled); chart B alone over Q (no change of status);
a third prime for the F4 plane; the function-field RUR (I11; t-degree at least 675).

# Recommendation: the next lanes

1. **Lane 1: prior-art check, then a pipeline lane; Opus (maximum effort).** Question: the certificate degree of the
   (ii-a) first target in chart N at stage 11 on the line l1 (gate); if it is at most about 1200, plan K67 over Q
   at stage 11 with cluster requests. Required reading: `swarm/M72/PRIOR_ART.md`, K65, K67, M57's files. Budget
   150 min; the gate is the first deliverable.
2. **Lane 2: structural lane; Fable (or Astra).** Question: can the mod-p UNIT of the first target be made a proof?
   Deliver the proper model (parameters in the weighted projective plane; the blow-up of L), the list of strata
   where a failing jet can hide from a prime, and for each stratum the fact that closes it or the finite check that
   would: (b) by 5dcb6653 mod p, (a) by the destination of the escaping sheets of T5 and the lengths at the
   components at infinity, (c) at k = 0 and g = 0. Stop
   criterion: a proof skeleton with only finite checks left, or the stratum that blocks it. The same lane writes the
   integrality lemma for a referee. Budget 150 min with a checkpoint.
3. **For (i): no new lane.** Let M81 finish and be refereed; record Route A as the form in which Theorem 1 is
   stated; decide on Route C (about 200 core-h and an edge lane for "Z is finite") only after M81's arcs show which
   edge matters and after lane 2 shows whether the escape strata are tractable, since Route C needs the same lemmas.

## 9. Tests run for this assessment

Cores 4-7, under 3 GB, Singular and python-flint; about 15 min of compute in all. Scripts and logs:
`rounds/R10/strategy/` (scratch outside the repository). All are CLAIM level: points mod p, one engine, unrefereed.

- **T1** (`tops_i.py`, `tops_scan.py`; logs `tops_i.txt`, `tops_scan.txt`). CORE10 at (1, 6, 3/5) mod 65521: the 19
  rows are the unit ideal (control). The common zero set of the weighted top forms has dimension 2 for M42's weights
  (2, 4, 1, 3, 2), for the five stage-9 rows, for these with core[5, 6, 8, 9], and for all 19 rows alike; over the 991
  primitive weight vectors in {1..4}^5 the dimension is 2 (6 vectors), 3 (63) or 4 (922), never 0.
- **T2** (`tops_iia.py`; log `tops_iia.txt`). (ii-a), M52's chart N in ratio form on M72's line l1 at t0 = 288545019
  mod 2^31 - 1 (built by `swarm/M72/prior/chart72.py`): the 23 rows are the unit ideal (control, as M72 found). Top
  forms: dimension 2 for M72's weights (2, 4, 1, 1, 2), at least 3 for the other 990 vectors.
- **T3** (`rel_iia.py`; log `rel_iia.txt`). M52's stage-10 core (`swarm/M52/work/core_iia_L10_nr2_top_allow.json`,
  27 rows, 8 unknowns) at (h0, g0) = (1, 6), (-7, 3), (2, 1) mod 65521, (5/7, 13/3) mod 65519, (3, 5) mod 2^31 - 1:
  the reduced Groebner basis is {s1v, nr2, nr3} at each (0.7 s). Control: at stage 9 at (1, 6) the ideal lies in
  (s1v, nr2, nr3), does not contain it, and has dimension 4 with 406 basis elements.
- **T4** (`rel_tops.py`, `rel_sat.py`; logs `rel_tops.txt`, `rel_sat.txt`). The same core at (1, 6) mod 65521, six
  weightings: the top forms always vanish on L; for (2, 4, 6, 8, 10, 2, 1, 3) on (a2v..a6v, s1v, nr2, nr3) their zero
  set has dimension 5, and its part outside L (saturation by (s1v, nr2, nr3)) has dimension 2, degree 66 and seven
  minimal primes, six of dimension 2 and one of dimension 1; the other five weightings give dimension 6 or 7.
- **T5** (`s9len_iia.py`, `s9_noinv.py`; logs `s9len_iia.txt`, `s9_noinv.txt`). (ii-a), stage 9, chart N in ratio
  form with the inverse row, at every point of a line: (h0, g0) = (3 + 5t, 7 + 11t) mod 101: length 338 at 87 of 98
  points, 337 at 7, and 336, 334, 332, 331 at one each; (2 + 7t, 5 + 3t) mod 103: 338 at 87 of 100 points, 337 at 9,
  and 336, 335, 332, 330 at one each; g0 = 6 mod 101: 338 at 89 of 99 points, drops at h0 = 1, 2, 3, 6, 15, 25, 53,
  63, 65, 77, of which h0 = 3 is g0 = 2h0 and h0 = 53 is 5g0 = 12h0 (3 min per line). At eight points of the first
  line (two good, six with a drop) the rows without the inverse row have the same length and no zero on nr2 = 0.
  Not resolved: M52's remark that the length "stays 338" at all points of g0 = 6 mod 101 (`swarm/M52/result.md`
  Sec. 2, made while testing a row) does not agree with this count if read as a statement about the length.
- Not finished: the Hilbert-function comparison of the homogenised rows with L (stopped after 3 min in Singular;
  T4 answers the question it was meant for).
