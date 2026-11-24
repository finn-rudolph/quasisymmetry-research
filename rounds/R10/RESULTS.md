Last updated 2026-11-24 17:23 by the orchestrator (Claude Opus 5.5), with the record referee's corrections

# Round 10: what we understand now

Grades in the words of `rules/COMMON.md`, quoted from the REVIEW verdicts named ("v6" = verdict 6 of that lane's
`swarm/<ID>/REVIEW.md`; "C2" = item C2 of a REVIEW addendum; "CT v1" = verdict 1 of `rounds/R10/container_theorem.md`;
"CR v7" = verdict 7 of `rounds/R10/CHECKS_REVIEW.md`). "mod p" names its primes; a result on a plane, line or sample
is not a result for all parameters. Facts by 8-hex id (`swarm/sw facts show <id>`); I.., U.. are entries of
`rounds/R10/IDEAS.md` (one carried over keeps its number in round 11's file); K.. are lessons (`knowledge/INDEX.md`).
Sources read at commit c666417 (24 Nov 16:43); pointers updated after the cleanups 2d3f12f and 9091f1b. All twelve
lanes of the round are refereed; M61 (round 9) is paused and unrefereed; its plane run and M84's are unchecked cluster
outcomes (`JOBS.md`), and nothing below rests on them.

**In one paragraph.** Round 10 decided no finite statement for all parameters; it changed the form of Theorem 1 and
the picture of where a proof has to work. (1) Theorem 1 stands on an ACCEPTED footing with nothing left in outline,
and has a container form (stated, proved by pointers and graded by one referee; no second reading yet): a field whose
data at one crossing have s0 != 0 and avoid the real set pi(E_T(R)) (Q-definable, with a membership test; no equation
known) is excluded with no open input; for s0 = 0 the one open input is the (ii-a) first target. (2) E_T is far larger
than assumed (more than 10^4 points over h = 1): a pointwise filter, not an object to enumerate; at each of its 1464
certified real points over h = 1 stage 10 excludes the jet, all five rows non-zero (exact relative to M40's engine and
the identification with CORE10), with no sign mechanism (all 32 sign patterns occur): a sample. (3) At the edge s0 =
0, near finite points of the symmetric family, stage 11 excludes non-symmetric jets at first order, except over the
finite, unlocated non-constructed part of Gamma11; escape to infinite backgrounds is not decided; local, it decides no
point of D_ell. (4) For the (ii-a) first target a route from a mod-p UNIT to characteristic 0 was built (two proved
lemma facts, cec55bc5 and 2e47fe33) and closed most units of one stratum on the line g0 = 6 at 65521 (CLAIM at one
prime, incomplete); in family form it closes units even at a genuine special value; the class t = 3 is undecided. (5)
Physics names the coordinates, not the obstruction.

## 1. Theorem 1 and (AX), and what a nonexistence proof for an elliptic axis still needs

**Implication and scope.** Theorem 1 [c288533e] is ACCEPTED as an implication from (AX) at finite stages [71997388]
"with no 'in outline' left in its footing" (M71 v12): M25's line system where Theorem 1 uses it [0daabb1d] and qexp's
Fact E [8da8c3b8] are ACCEPTED (v11, v14); in round 9 it was proved in outline overall. A0, A0^(2), A0^(M) are
ACCEPTED as implications on that footing, A0^(2) with every hypothesis proved [da8faea6] (v13). The scope [6394de0d]
is ACCEPTED with it (v12): (i) only on D_ell = {g s != 0, g (g - 4h + 4s) > 0}, (ii-a) and (ii-b) only on
g (g - 4h) > 0, each part at some finite stage per real point. For a Boozer-quasisymmetric vacuum field with a regular
axis the condition g0 v0 > 0 means iota(0) != N [5cedd853] (accepted in outline, S1 v5).

**Container form** [30948700] (CT v1: ACCEPTED (proved) as an implication from the first target, by the referee who
also wrote the statement and the proof by pointers, so the graph gives it grade none until a second referee reads it;
M40 Sec. 5 restated, not new mathematics, CT Sec. 4). (a) If s0 != 0 at a crossing, the data lie in pi(E_T(R)) ∩
D_ell, with no (AX) input; (b) if s0 = 0, the first target fails there. With generic validity [fc3ae9bc] the data of a
field with s0 != 0 lie in pi(E_T(R)) ∩ Z(R) ∩ D_ell, of dimension <= 2 (CT v2: exact, computer-assisted, through
fc3ae9bc; the same referee's own remark). A form for s0 = 0 off pi(E_A(R)) needs q = 2 nr2, checked by engines only
(CT v3, in outline); E_A was never computed.

**The parts of (AX).**
- (ii-b) [cefabb8d] and the (ii-a) second target [dc3f3ff7]: proved, exact for all complex (h0, g0), g0 != 0.
- (i) [73f54d5f, f785685f]: partial (generic validity [fc3ae9bc]); no new piece this round, round 9's plane and lines
  stay CLAIM. On h0 = 0 [344bb284] the route by Theorem 2 alone (ET0, I39) gave no answer at 65521 or 65519
  (`rounds/R10/JOBS.md` 11-23 12:10, 17:11). By 30948700 (i) is needed only on pi(E_T(R)) ∩ Z(R) ∩ D_ell.
- The (ii-a) first target [f55883cb], open, the round's late focus:
  - Mod p. Round 9 left chart L != 0 off h0 = 1 [b9112a7a]. Its plane chart AN has unchecked cluster outcomes only
    (`JOBS.md` 11-22 13:49, 11-23 02:54, 11-24 06:58): UNIT at 65521 with msolve 0.11.0 (M61/IIA10W, 22 h 59; again
    with no pair cap, M84/PCAPCK) and with msolve master (M84/MPLANE), and at 65519 with master only (6 h 09), where
    0.11.0 had hit its 84000 s cap; the 0.11.0 rerun at 65519 (M61/IIA10W) is running. None has had a cluster-result
    check (`rules/REFEREE.md`), M61 is unrefereed, and a master `[1]` changes a fact only after a 0.11.0 run agrees
    (`rules/CLUSTER.md`). If they hold, every piece of the first target is a CLAIM at 65521 and 65519. Not in the
    graph (b9112a7a names the requests as missing).
  - Over Q nothing beyond M31's slices; K67 certificates have degree 2648-2795 on a line at stage 10 and about 1500 at
    stage 11 (prior-art checks M72, M82; sizes mod 2^31 - 1, unrefereed): no lane launched.
  - From mod p to characteristic 0 (M83, M85). The UNIT excludes every failing jet integral at a place above p; a
    non-integral one reduces by weighted blow-ups (Lemmas V, V') to a boundary point of a chart, where the
    thick-boundary Nakayama step excludes it once (T1) holds mod p (a certificate D(t)) and (T2), p a nonzerodivisor
    on the boundary scheme, holds in characteristic 0 [cec55bc5] (M83 v1-4, ACCEPTED). In the family form, t a ring
    variable, (T2) is asked of the total space, where a genuine jump of the boundary over Q is (t - a)-torsion and
    costs nothing [2e47fe33] (M85 v1, v4, v7, ACCEPTED). Mod-p data alone never give (T2).
  - On g0 = 6 (t = h0) at 65521 (all CLAIM, [3bf648c8], a part of 80ed3538): the non-integral jets are covered by ten
    units and two empty corners (M83 v6, ACCEPTED); arc form closed six units off residue classes t mod v, each
    holding infinitely many t (a3vwt, crt ACCEPTED, M83 v8; nr2wt, nr3wt, a2vwt, cvt accepted in outline, v9; the
    stratum CLAIM, incomplete, v11; Errors 1); in family form a3vwt holds at every class and crt off the roots of its
    D, t ≡ 3 included (M85 v3, ACCEPTED), Bs is closed and Bn void at t ≡ 3 (v5-6, ACCEPTED). The class t = 3 is
    undecided: nine pending cluster answers decide it; no obstruction found (v10, Open ends 2). Non-integral t and
    guard residues are not started (3bf648c8, `missing`), and on the plane every stratum is open (80ed3538). The
    referee's estimate for the plane: about 15-20 % if t = 3 closes (M85 Open ends 3, judgment; at most about 10 %
    before, M83 Open ends 3).

**Still open for the elliptic case**, in this scope:
- the first target as a proof on g0 (g0 - 4h0) > 0, at some finite stage per point;
- (i) on pi(E_T(R)) ∩ Z(R) ∩ D_ell: no real E_T jet there may be the truncation of a real invariant stage-10 jet
  (dd5bb762, M70 v4). No completeness argument exists for a real atlas of E_T(R) (`rounds/R10/STRATEGY_i.md` Route B;
  M81 C4), E_T is too large to enumerate (Sec. 2.2), and dim pi(E_T(R)) is >= 1 exactly on M56's Q-model, <= 1 a CLAIM
  (CT v4);
- the certified E_T points and their exclusions, not the container theorem, rest on M40's engine through M56's Q-model
  [388e24d8, open] and, for the stage-10 rows, on the identification with CORE10 (CT Sec. 3, v3; M81 v1).

Even complete, this covers only vacuum, stellarator-symmetric fields with an elliptic axis. Theorems G, G*, A0, A_p
gained no finite input (313adedb, af717400, a9af98f1, 58ff8e19 enter round-9 results of M66 into the graph).

## 2. What the round learned about the structure

1. **E_T, the container (M70).** An invariant stage-10 jet with g s != 0 truncates to an invariant stage-9 jet with v
   in Pi, so (i) holds where E_T has no jet [dd5bb762] (v4, ACCEPTED (proved)). Exact cores of M40's model [bcdabf6c,
   e5f61417, 176699ef] (v1-3, ACCEPTED, exact on M56's Q-model): E_T is two rank conditions on a five-dimensional
   core; on h = 0 rank C <= 25 and N0 involves a sixth free coordinate [841e645a] (v5). The stage-9 cover has
   monodromy S_536, so no intermediate cover or rational sheet [13abce5a] (M68 v1, in outline). At both known E_T
   points mod 43, 53 all of F1..F5 are non-zero (M73 v2, ACCEPTED (exact mod 43 and mod 53, relative to M40's engine);
   I41); the odd stage-10 block has no jet-independent row in (dP, du11) [049269e1] (CR v1-3, CLAIM mod 67108859, 43,
   53; I42 fails). F1..F4 have no common zero at any F_p-point of the cover with h g s != 0 at 21 primes 29-113
   [09dced9c] (CLAIM, census; U5).
2. **E_T is large (M70, M79).** Components through those points have degree >= 126 mod 43, 53 [29d8475f] (M70 v6,
   ACCEPTED (exact mod 43 and mod 53, relative to M40's engine); over C a CLAIM); over h = 1 E_T has more than 10^4
   points [902f1626] (M79 v2, ACCEPTED (exact)), at least 183889 [edc3b52d] (v1: ACCEPTED (numerical) as a lower bound
   over h = 1; on the component through M65's jet accepted in outline (numerical), v3), a few 1e5 (v5, heuristic).
   Enumerating a plane section is priced out (v4, ACCEPTED); E_T stays a pointwise filter (K63, K79).
3. **E_T(R) and stage 10 (M79, M81).** E_T(R) meets h = 1 in at least 1464 certified points, 572 in D_ell [9afce359]
   (M81 v3, C1: ACCEPTED (exact, computer-assisted, on M56's Q-model)); stage 10 excludes all of them, all five
   informative rows certified non-zero [b439afee] (M81 v1, C2: ACCEPTED (exact, computer-assisted), relative to M40's
   engine through M56's Q-model, CORE10 and the identification (nr2, ni2) = (q/2, -r/2)), and 23 arc points the same
   way (v5, ACCEPTED; C3, exact at the points). No row is sign-definite; all 32 sign patterns occur in D_ell (v4): no
   sign mechanism of K66's kind. Along 2004 half-arcs no common near-zero away from g s = 0, h = 0 (C4, numerical);
   rows are small near g = 0 (about |g|^2 on the sample, numerical), but on the stage-9 cover the five rows do not
   vanish together at g = 0, so that reading is not supported (v7; U28). Evidence for (i) at points of D_ell, not on
   D_ell (a sample, no completeness argument).
4. **The edge s0 = 0 at first order (X41, M75, M76, M80).** Along the symmetric family L, stages 9 and 10 have
   resonant backgrounds over every (h0, g0), at stage 10 generically nine reduced points on a genus-one curve
   [90646929] (X41 v9, accepted in outline (exact); genus one ACCEPTED (proved), S9 in outline, v10). At stage 11 the
   normalized resonances Gamma11 are finite, empty on h0 = 0 and on g0/h0 = -16, -8, 2, 8 [a43ac028] (v3, in outline);
   the constructed part is one Galois orbit of 1612 pairs, 38 of its 68 real ones with g0 (g0 - 4h0) > 0 [3806c377]
   (the orbit ACCEPTED (exact) since v4's addendum; "exactly 1612" accepted in outline, v5; the real count ACCEPTED
   (exact), v7), and at each the stage-11 germ is symmetric [812095de] (v8 with the addendum, ACCEPTED): first-order
   resonance without a nonlinear branch. The v_s0 = 0 half of J11 is injective for every (h0, g0), g0 != 0 [5dcb6653]
   (M80 v7, ACCEPTED (exact)), from M76's lines [eae5508f] and chart off a finite set F [b10530d6] and M80's Theorem C
   [2b24f666], which certifies F without locating it (K80). At stage 11 the half is a row-space statement, at stage 10
   a nonlinear elimination in the backgrounds (`swarm/M75/result.md` Sec. 4, heuristic); every exceptional factor met
   was an artefact of pivoting (`swarm/M76/result.md`, `swarm/M80/result.md` Sec. 5, heuristic; U25, U27). The half
   fails at stage 9 on g0 = 6h0 [a2ecf21b] (CLAIM, 65521, 65519) and holds at stage 10 on X41's chart mod 65521, 65519
   [b1f6d4ba] (CLAIM): U2 once more. At stage 10 the second-order class has no zero at any F_p-rational resonance over
   the guarded (h0, g0) in F_p^2, p = 101-127 [bb4140b9] (census, CLAIM, CR v4). Escape along L: off Z_D (2964 curves
   and finitely many unlisted points) generator-level leading systems are the face systems [edcba67e] (CR v7-9,
   ACCEPTED), so they only exclude (K78); bounded backgrounds end over Gamma11 (M75 v8, ACCEPTED (argument)). All of
   it is local and decides no point of D_ell (X41 v1); for (ii-a) it is the input for jets that reduce into L
   (`rounds/R10/STRATEGY_i.md` Sec. 7, unrefereed).
5. **The physical dictionary (S1).** k0 is the curvature, g0/2 - h0 the torsion, s0 the shear of u's transverse flow,
   Q = Hess psi = diag(-v/2, -g/2), sigma'(x0) = 2 A s0 [2126543d] (S1 v1-4, v7, v10, ACCEPTED): on D_ell (i) reads
   sigma'(x0) = 0, a renaming with no new handle (v4; M32 had it for fields with a first-order expansion). K55's sign
   symmetry is the reflection through the osculating plane (v10). The special ratios, conics, resonances, Galois and
   monodromy data found no physical reading (v15, heuristic).
6. **Thick boundaries at infinity (M83, M85).** In the direction w = (2, 3, 1, 1, 1) the first target's boundary at
   infinity has a thick component over every parameter, so the reduced-boundary Lemma E (M46, K53) cannot apply and
   escape of the stage-9 cover is not the unit of account (M83's gate, `swarm/M83/result_cp1.md` Sec. 1, 6; v13, in
   outline); in adapted charts the order is 1 except at one point Pb and on the nr3 axis (v15, CLAIM). The wt-top
   forms are jointly homogeneous with (h0, g0) (v16, exact; the referee's own observation), so for those units (T2) on
   the plane follows from the line (I60). The residue classes were an artefact of the arc form (M85 v1-2); the roots
   of D remain, and theta = the product of the boundary variables removes them at the r-corner (M85 addendum, ACCEPTED
   (exact mod 65521, two engines)). The e-divisor's bases are out of reach in Q[x, t] and take seconds over Q(t) (M85
   v9, accepted in outline (heuristic)); M85's Lemmas E, R (2e47fe33) replace them. K84.
7. **Special values on g0 = 6, and D_ell.** t = 3, 6, 27/5, 2/3 (g0/h0 = 2, 1, 10/9, 9) are genuine jumps over Q (M85
   v8, exact); 9/4, 21/8, 15/4, 3/4, 27/4, 1 are artefacts (CLAIM, two primes). Only t = 2/3 lies in D_ell, yet
   restricting to D_ell does not help a one-prime method: a real point of D_ell can lie in the p-adic class of t = 3,
   and varying the prime is circular (I69; M85 Open ends 4). g0 = 2h0 is also a guard of X41's chart and a failure
   line of M78's domination (U31).
8. **Solver infrastructure (M84, `rounds/R10/algorithms/`).** The (ii-a) plane runs were implementation-bound (serial
   symbolic preprocessing 56-76 % of the time; `rounds/R10/algorithms/README.md` Sec. 0); msolve master 0ae16f24 gives
   the same answers 4.2-6.1x faster on two known-`[1]` lines (M84 v1, ACCEPTED (numerical); K81); DMTCP checkpoints
   restore msolve exactly on the same CPU type (v2, ACCEPTED (numerical) for its scope; K82); Groebner.jl traces give
   no gain (v3, ACCEPTED (numerical) on the h0 = 1 line; U30); no fork (v4, accepted in outline). The E_T runs are
   bound by linear algebra (lines) and by the size of the answer (the plane), a formulation problem
   (`algorithms/README.md` Sec. 0). A requeued job runs the code its checkout holds at the restart (M81 C0), hence
   pinned worktrees (`rules/CLUSTER.md`).

## 3. Surprises, and what did not work

Surprises:
- E_T's size: one panelist worked with 126-500 points per plane (126 is M70's lower bound), another predicted 1e5-1e6
  by a Porteous count (heuristic) (`rounds/R10/panel/SHORTLIST.md`, first paragraph); the count was right in order
  (Sec. 2.2).
- In family form a genuine characteristic-0 jump costs nothing (M85 v1, v8): the special classes, the deciding risk
  for M83's referee, are no longer the wall; the unstarted strata are (M85 Open ends 3, judgment). M83's failed
  reconstructions were a matter of form (block-order elements), not of size over Q(t) (M85 v9, accepted in outline
  (heuristic)).
- The (ii-a) plane chart AN took 23 h at 65521 with 0.11.0 and a pair cap of 300, and timed out at 65519; master took
  6-7 h at both primes, and 0.11.0 without the cap 6 h 26 at 65521 (one run each, different nodes: numerical;
  `JOBS.md` 11-24 06:58; the answers are unchecked, Sec. 1). Master's `-V` prints 0.11.0 (K81).
- First-order resonances at 38 real pairs with g0 (g0 - 4h0) > 0, all with a symmetric germ; a finite exceptional set
  certified without being located (Sec. 2.4). g0 = 2h0 in four roles (U31). X38's conic was an artefact of two
  certificate orders (M69 v6; U13).

What did not work (scope in brackets):
- Enumerating E_T: ET_LINES, ET_PLANES, ET_H0 gave no answer (timeouts at F4 degree 10-13, one OOM at 398 GB, one run
  cancelled; `JOBS.md` 11-22 21:05 to 11-23 17:11); route 1 (I44) is priced out (M79 v4); HomotopyContinuation.jl died
  on memory (M79 v8) [E_T over C, on lines, planes and h0 = 0].
- I42, the odd stage-10 block as an identity (CR v1-3); I52, escape by generator-level leading systems (CR v9); I69,
  D_ell in a one-prime method (M85 Open ends 4); the panel's "small orbits on drop planes" (CR v10-11) [each as
  posed].
- K67 over Q for the first target: certificates too large [stages 10-12, chart N on a line; M72, M82]; Lemma G'
  reconstructions of the e-graded units and of rtP [M83 v10; M85 v9, addendum].
- X41's all-parameter cluster runs (`T_actual_plane`, `sigma11_ratio_Q`, the h0 = 0 unit-certificate lifts): memory or
  time limits, not results (`JOBS.md` 11-23 01:06-01:17, 11-24 06:59, 14:49). Groebner.jl traces (M84 v3); a physical
  explanation of the obstruction (S1 v15; I53 set aside by the user).

## 4. Open ends

Ideas are named by their numbers in `rounds/R11/IDEAS.md`; the other round-10 entries are closed there or in
`rounds/R10/IDEAS.md`, each with its verdict.
- (ii-a) first target: [f55883cb, 80ed3538, b9112a7a, 3bf648c8]; the plane chart AN needs the 0.11.0 run at
  65519, the cluster-result check of its outcomes and M61's referee (`JOBS.md`); on g0 = 6 the pieces of
  3bf648c8's `missing` (M85 Open ends 1-3); I65 (the family form on the plane), I66, I68, I70 (the container E_A,
  never computed), I71 (a) (q = 2 nr2 by hand); U31.
- (i): [73f54d5f, f785685f, 344bb284, 09dced9c, 049269e1]; the container's open ends (CT, Open ends); I56 (E_T(R)
  in D_ell), I39 (ET0), I27, I67, I71 (b); U5, U28.
- The edge s0 = 0: [a2ecf21b, b1f6d4ba, bb4140b9]; no idea carried to round 11.
- Structure of the obstruction: U2.
- Trust base: [388e24d8 (M40's engine, with its identification with CORE10), e3024e53 (in outline)].
- Theorem G [1da07e86], (AX0) [ea4faafd], (AX_p) [5120c321], Q3-Q9: unchanged, outside the goals set at the close.
- Governance: G1 (`rounds/R10/IDEAS.md`, for the process check).
- Cluster jobs still pending, among them the 0.11.0 run of the (ii-a) plane at 65519 and the nine answers that
  decide the class t = 3: `rounds/R10/JOBS.md`.

## Review

Refereed 24 Nov 2026 (`rounds/R10/RESULTS_REVIEW.md`); its corrections are applied.
