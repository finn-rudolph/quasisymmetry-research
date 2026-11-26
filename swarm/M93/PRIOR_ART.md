Last updated 2026-11-26 08:28 by the prior-art checker of M93 (Claude Opus 5.5)

# M93 prior art: can (AX)(i)'s mod-p UNIT at stage 11 (M88/W11ALL) be lifted to characteristic 0, and at what cost?

The question is the one agreed on 26 Nov (`rounds/R11/LANES.md`, M93). Evidence words follow `rules/COMMON.md`.
Nothing here is refereed. The first test is a set of measurements mod 65521 with one engine pair (msolve master, the
workstation's suite-passed build; Singular 4.4.1), so it is CLAIM level. Scripts, commands and logs are in
`swarm/M93/prior/` (`README.txt`). Its inputs are M88's T3 generator outputs, the three-parameter core
`core3_65521.pkl` and the calibration-line core `core3l_65521.pkl`. They come from the same run as W11ALL's input
(sha256 2e0d72b8...).

## 0. The answer in brief

1. **The framing is right, with four precisions.** They are in Sec. 1.
   - The statement to lift lives over the parameter torus, with h0 g0 s0 inverted.
   - Bad reduction includes parameters of negative valuation.
   - Everything must close at the one prime of the UNIT.
   - The char-0 half needs the core over Q, which does not exist yet.
2. **The route is K84 (M83-M86), and the three-parameter UNIT changes its shape.**
   - The UNIT holds on the whole parameter torus mod p. So the mod-p half (T1) holds at every boundary point with one
     order k per chart.
   - On the calibration line this was measured: at the uniform order, D = 1 in every chart. No residue classes arise,
     unlike (ii-a)'s line.
   - The whole content is (T2): p-torsion-freeness of the thick boundaries. This is an arithmetic property that holds
     for all but finitely many primes. Lifting it needs Groebner bases over Q (or lengths at associated primes) of
     each boundary unit, with the parameters as ring variables.
3. **Not walled in principle, very likely walled by size.**
   - The boundary is never empty. No positive weighting empties it (57781 weightings checked). So R10's "rank transfer
     blocked at infinity" still holds at stage 11.
   - The first test finds eight boundary pieces before corners and blow-ups: five charts at x-infinity (orders 1, 3,
     3, 3, 8) and the parameter edges g0, h0, s0 -> 0 at finite core coordinates (orders 3, 4, 8).
   - On the calibration line each of the five chart units costs 8-38 s mod p; on the plane h0 = 3 the one order-3
     unit tested costs 5.5 s. With all three parameters symbolic, the order-1 unit costs 12 s, and every unit of
     order >= 3 tested exceeds 3.5 GB within 1-4 min.
   - (ii-a)'s two-parameter plane by this route was put at 15-20 % (M85's referee). That referee also wrote that
     "Bases in Q[x, h0, g0] are not credible for k > 1 units".
   - My estimate for the full three-parameter lift is about 5 %, at many lanes and an unknown cluster price.
4. **M87's walled edges bear on the cost, not on soundness.**
   - Every Route C edge (B1-B5) reappears as a p-adic stratum, now over the whole parameter space.
   - Here (T1) is automatic and (T2) is arithmetic. So the edges are size problems, not unknown geometry (Sec. 5).
5. **Recommendation: do not launch the lift itself.**
   - First a cluster gate (Sec. 7): three or four unit runs that show whether order >= 3 units fit on a node mod p.
   - If it passes, launch a pricing lane (MISSION.md). It builds the inventory of boundary units of the three-parameter
     lift, measures each unit mod p with all parameters symbolic (cluster where > 3 GB), and does one (T2f) over Q with
     three parameters, for the order-1 unit.
   - It answers "what would it cost" with numbers, and gives a go or no-go.
   - The smaller exact alternative is the lift of one (i) line: about the size of M83-M86, it decides no region of
     D_ell.

## 1. The framing, checked

**Which ring the `[1]` lives in.**
- W11ALL's input `w11all_65521.ms` (sha256 2e0d72b8, `swarm/M88/cluster/gen3.sh`) has the variables zg0, s1v, nr2,
  nr3, ni2, ni3, t, u, v, where (t, u, v) = (h0, g0, s0).
- It consists of the 52 polynomials of M60's stage-11 core, with s1v, nr2, nr3, ni2, ni3 replaced by their powers 3,
  2, 4, 3, 5 (Kummer, 7ec0b7a5), and the single guard zg0 t^2 u^2 v^2 - 1 (checked in the file).
- The `[1]` therefore says that the core generates (1) in F_p[h0^+-1, g0^+-1, s0^+-1][s1v, nr2, nr3, ni2, ni3]. The
  Kummer map is a free extension.
- The core arises from qexp's raw stage-11 rows (27 unknowns, exact over Q, `raw_L11_sss.json`). `core60.py` reduces
  them mod p (it would stop on a p in a denominator) and eliminates 22 unknowns, a2v..a8v, s2v..s7v, nr4..nr8,
  ni4..ni7. Every pivot is c h0^a g0^b s0^c with c in F_p^* (`core3_65521.pkl`, pivot list).
- So the core lies in the raw ideal once h0 g0 s0 is inverted, and the `[1]` says the same of the raw rows: no
  F̄_p-point with h0 g0 s0 != 0.

**Validity of the derivation.**
- Over Q: qexp's rows are the stage-11 conditions for g0 != 0 (Fact E, 8da8c3b8).
- The core over Q needs the same elimination redone over Q with the same pivots. M60's three-parameter stage-11 core
  has never been built over Q; CORE10, its stage-10 analogue, has (M50, M62).
- Over Z_(p): at every point of the special fibre over the torus, a pivot whose reduction is c times a monomial is a
  unit. So the mod-p core is the reduction of the Z_(p)-local core.
- The `[1]` mod p needs neither. Any lift needs the Q-core (or the raw rows), because (T2) is computed with the exact
  generators (Lemma G'', 2e47fe33).

**The gap.** The orchestrator's reading is right: (px - 1) is (1) mod p and has the zero 1/p over Q. Four precisions:
- (a) **Where the counterexample hides.** A complex counterexample exists iff an algebraic one does. At every place v
  above p of its field, either a raw unknown has v < 0, or one of h0, g0, s0 has v != 0. Both signs count:
  - v > 0 is reduction onto a guard plane (h0, g0, s0 -> 0);
  - v < 0 is parameter infinity.
  A point integral with unit parameters at one place is already excluded. A counterexample must be bad at every place
  above p.
- (b) **One prime.** Every stratum must close at the prime of the UNIT, 65521. 65519's UNIT does not cover what 65521
  leaves open (M83 PRIOR_ART Sec. 4, remark (i)).
  - More primes do not prove it either. A non-unit ideal over Q is non-unit mod p for all but finitely many p, but
    without a height bound the exceptional primes are not bounded.
  - An arithmetic-Nullstellensatz bound at degree 34 in 9 variables is far beyond any prime count.
- (c) **The statement to prove.** "Unit ideal over Q" has to read: in Q[h0^+-1, g0^+-1, s0^+-1][x].
  - Over Q[h0, g0, s0][x] it is false: on s0 = 0 the symmetric jets L are zeros.
  - The guard plane h0 = 0 is a separate system (ET0, M88's T2, still running).
- (d) **Mod-p data alone cannot do it.** (T2) needs characteristic-0 data (cec55bc5, `swarm/M83/theorem.md` Sec. 2
  Remark 2).

## 2. Closest earlier attempts

| Who | What | Outcome | Files |
|---|---|---|---|
| R10 strategy assessment | Sec. 4: "Exactness from mod p: no all-parameter mod-p input to transfer; rank transfer blocked at infinity [checked]". The check is T1 of Sec. 9: CORE10 at (1, 6, 3/5) mod 65521; over the 991 primitive weightings in {1..4}^5 the top forms' zero set has dimension 2 (6 vectors), 3 (63) or 4 (922) as Singular's dim of the cone (projective 1, 2, 3), never 0 | the cheap transfer (proper closure, empty boundary, rank over Q >= rank mod p) is impossible in every weighting | `rounds/R10/STRATEGY_i.md` Sec. 1, 4, 9 T1 |
| M83, M85, M86 ((ii-a), K84) | from the (ii-a) plane UNIT to char 0 on the line g0 = 6: Lemma V/V' charts, ten units of orders 1-5 plus two empty corners for stratum (a); (T1) by D(t)-certificates; (T2) by bases over Q with t a variable (Lemma G''), Lemma E, Lemma R with lengths, Propositions K and V | stratum (a) of one line closed at the class t = 3 (CLAIM, one prime); strata (b), (c1)-(c3), the plane not started; plane route 15-20 % | facts cec55bc5, 2e47fe33, 0ccb5a02, 0a191581; `swarm/M83/theorem.md` Sec. 2-4, 9; `swarm/M85/REVIEW.md` Open ends 3; `swarm/M86/result.md` |
| M46, M49 (K53, K56) | infinity over one point p0 over C: embedded lengths L0 at boundary points (Lemma E, k = 1) and a generic lower bound by a rational dual basis | all of infinity over p0 cleared; generic validity (fc3ae9bc) | `swarm/M46/theorem.md` Sec. 2, `swarm/M49/REVIEW.md` |
| Panel R5 (round 10) | integrality lemma at rational points (complete intersection) | never refereed; not a CI for chart systems (M83 PRIOR_ART Sec. 3.4) | `rounds/R10/panel/answer_fable.md` Sec. 1 |
| M87 (Route C) | edges B1 s0 -> 0, B2 g0 -> 0, B3 parameter infinity (Fable's line), B4 jet escape, B5 h0 -> 0 of the plane h0 = 3 | "walled at the edges", its reason corrected by the referee: plane-level leading orders are uninformative (K86); the content is (T2) with h0 symbolic | `swarm/M87/PRIOR_ART.md`, `REVIEW.md` |
| X41, M75, M76, M78, M80 | the edge s0 -> 0 along the symmetric jets L over C: the v_s0 = 0 half of J11 injective (5dcb6653, exact), Gamma11 finite (a43ac028), escape with a2..a5 lowest open (K78) | the raw-coordinate content of the s0-edge; first order exact over Q | facts above; K78 |
| M88 | W11ALL: `[1]` at 65521 in 14 h 08 at 161 GiB (CLAIM, one prime; 65519 due about 13:30 on 26 Nov; no cluster-result check yet); T2 (ET0 on h0 = 0) running | the input of this question | `rounds/R11/JOBS.md` 11-26 03:34, `swarm/M88/cluster/README.md` |

## 3. What is new

1. **An all-parameter mod-p input exists (CLAIM).** The first half of R10's verdict ("no input") is gone.
2. **With a UNIT on the whole torus, (T1) is automatic everywhere.**
   - In each chart, theta^N lies in Ibar for one N, by Noetherianity: V(Ibar) lies in the boundary.
   - Measured on the calibration line, the least such order is uniform along the whole line in every chart at
     infinity (D = 1). So the lift has no exceptional residue classes, unlike (ii-a)'s line, whose certificates had
     roots (M83, M86).
   - The price moves entirely to (T2) at the uniform order. That order is higher than the generic one where k jumps,
     so this trades residue classes for size.
   - The same automatism holds in Route C's equal characteristic (K86).
3. **The lift's edges are not Route C's walls.**
   - In Route C, (T2) at an edge of the plane h0 = 3 is (h0 - 3)-torsion. Its failure is geometric: a family of failing
     jets meets the edge.
   - In the lift, (T2) is p-torsion of a thick boundary scheme. That holds for all but finitely many p by generic
     flatness, and it can fail at 65521 only through a genuine counterexample reducing there, or an accident of that
     prime.
   - So active boundaries (L at s0 = 0; Fable's field at parameter infinity) are expected, and are no obstruction in
     themselves. The obstruction is the size of the certificates.
4. **The first boundary measurements for (i) at stage 11 in mixed characteristic** (Sec. 4).

## 4. Cheapest decisive first test (run; about 45 min of compute on cores 0-3)

I67's test (M83's gate on one (i) line with a UNIT) was run on M88's calibration line (3, 2t - 7, 2 + 11t). On that
line, M60's core from W11ALL's generator gives `[1]` in 2 s on the cluster. The line turned out cheap, so the test
went on to the decisive unknown: the same units with all three parameters symbolic. Logs are in `prior/runs/`. Every
number is mod 65521.

| Measured | Result |
|---|---|
| Boundary at infinity of one fibre, all positive weightings | never empty. Over the 57781 primitive vectors in {1..9}^5 at a point of the line, the projective dimension is 1 (20 vectors), 2 (1765) or 3 (55996). At a random three-parameter point, over {1..6}^5: 1 (9), 2 (356), 3 (7136). {1..4}^5 gives 6/63/922, R10 T1's distribution for CORE10 at stage 10 (`wscan.txt`). The best vectors are (2,1,3,2,*) |
| W11ALL's own weights (3,2,4,3,5) | a bad compactification: every top form is nr2^d times a linear form in (s1v, ni2), the boundary is 3-dimensional, k up to 10 (`binf_points.txt`) |
| Boundary in P(1; 2,1,3,2,2), one fibre | a curve with 5-6 components (4 cut out by weighted-linear equations, 2 twisted; ni3 free on all of them). At two random three-parameter points, and at (3, 5, 7) with 5 components (`binf_points.txt`, `topprimes.txt`) |
| (T1) order per chart (least k with tau^k in J) | nr3: 1; s1v, nr2, ni2: 3; ni3: 8. The ni3-vertex is where all components meet: one weighted blow-up (Lemma V') is expected to lower it, as M83 did |
| Family form over the whole line (t a ring variable, guard) | the same orders 1, 3, 3, 3, 8 hold uniformly on the line (D = 1). The boundary is 2-dimensional over the line, its fibre over t = 0 is 1-dimensional. DRL bases have 23-571 elements, 8-38 s each (`chartk_line.txt`) |
| Parameter edges, finite core coordinates (three-parameter core, random point; `pedge.txt`, `edgeprimes.txt`) | s0 -> 0: a quadric hypersurface plus a 3-fold, k = 8. h0 -> 0: two hypersurfaces plus a 3-fold, k = 4. g0 -> 0: a 2-plane, k = 3. h0, g0 or s0 -> infinity alone: empty (line ideal (1)). The core's pivots are s0- and h0-monomials, so the core degenerates on those edges; in raw coordinates the s0-edge is L (X41) |
| The line's own edges (`pedge.txt`) | s0 = 0 (t = -2/11): dim 4, k = 8. g0 = 0 (t = 7/2): dim 2, k = 3. t = infinity (g0, s0 -> infinity jointly): empty at finite core coordinates |
| One unit with all three parameters symbolic (`unit3.txt`, `unfinished_3param_units.txt`) | x-infinity chart nr3 (k = 1): 24-element DRL basis in 12 s, and tau in Jbar + tau^2, so (T1f) with D = 1 on the whole parameter torus. Charts s1v, nr2, ni2 (k = 3): NO ANSWER at 3.5 GB in 168-212 s (unfinished). g0-edge (k = 3) over (h0, s0) and s0-edge (k = 8) over (h0, g0): NO ANSWER at 3.5 GB in 105 s and 63 s (unfinished) |
| The same order-3 unit on the plane h0 = 3 | 61 elements in 5.5 s, with D = 1 (`unit3.txt`) |

**Reading.**
- Per fibre, the boundary of (i) at stage 11 has about the size of (ii-a)'s on its line. There are a handful of
  components at infinity, orders up to 8 at one vertex, and three fat parameter edges.
- On a line, or on a plane, every unit tested is a seconds-sized mod-p computation with D = 1. A line lift of (i)
  looks like M83-M86 again, with fewer special classes.
- The third parameter is the wall, as the second was for planes in 3 GB before M88. Every unit of order >= 3 tested
  with three parameters leaves the workstation (the ni3-vertex unit, order 8, was not tried with three).
- Whether such units fit on a cluster node mod p is not known. W11ALL itself needed 161 GiB.
- Whether their (T2f) bases over Q with three parameters exist at a credible size is doubtful: M85's referee judged
  bases in Q[x, h0, g0] not credible for k > 1 with two parameters.
- One measurement is still missing: a (T2f) over Q with three parameters for the order-1 unit. Its mod-p basis is
  small, so it is the cheapest probe of the char-0 half.

## 5. The R10 verdict and the walled edges

- **R10 Sec. 4.** What was checked: T1 of Sec. 9 (the row of Sec. 2). For every weighting tried, CORE10's weighted top
  forms have common zeros at infinity. The "rank transfer" therefore fails: an empty boundary would make the closure
  proper, and rank over Q >= rank mod p would lift the UNIT.
  - Its first half ("no all-parameter mod-p input") no longer holds: W11ALL, CLAIM.
  - Its second half still holds at stage 11, now for 57781 weightings and at a three-parameter point.
  - The parameter edges are non-empty too (s0, h0, g0 -> 0).
  - So the cheap transfer stays blocked. What remains is the thick-boundary transfer (K84), which R10 did not
    consider for (i).
- **M87.** The lift needs Route C's edges as p-adic strata:
  - B1 (s0 -> 0: L, Gamma11 and the a2..a5 escape regimes, as corners with x-infinity);
  - B2 (g0 -> 0);
  - B3 (parameter infinity, where Fable's field at h = k = 0 lies: in core coordinates a corner of parameter infinity
    and x-infinity, which `pedge.py`'s finite-coordinate test does not reach; M60's dilation chart s0 = 1 is the place
    to look);
  - B4 (x-infinity);
  - B5 (h0 -> 0).

  They are needed over the whole parameter space, not one plane. They are not walls in the same sense (Sec. 3 item 3),
  but each is a family over a two- or three-dimensional base, and those are the units that failed to fit locally.

## 6. What Theorem 1 needs, and what a characteristic-0 statement would give

- Theorem 1 (c288533e) needs (i) at some finite stage at each real point of D_ell = {g0 s0 != 0, g0 (g0 - 4h0 + 4s0) >
  0} (6394de0d, f785685f).
- Wanted: a char-0 statement "(i) at stage 11 on h0 g0 s0 != 0" (W11ALL lifted) plus "(i) on h0 = 0" (ET0 or a stage-11
  form, lifted separately in its own model). Together they cover all of D_ell, and every complex (h0, g0, s0) with
  g0 s0 != 0.
- By the container theorem (30948700) and its restricted form (4fdfb117), Theorem 1 would then hold for every field
  except those whose crossing data lie in pi(E_A(R)) x {0}. The one remaining input would be the (ii-a) first target
  (f55883cb: mod p at two primes, open over Q, its own lift M83-M86).
- The result would be exact relative to qexp (one exporter, K57) and to M60's core over Q.
- It would not give the (ii-a) first target (s0 = 0), nor g0 = 0 (outside (AX); not needed on D_ell), nor Theorems
  A0, G, G*.
- A lift of h0 g0 s0 != 0 alone leaves the plane h0 = 0. That plane meets D_ell (M65), and Theorem 1 needs it.

## 7. Expected failure mode, and the price

- **Where it stops.** At the units of order >= 3 with three parameters (x-infinity charts s1v, nr2, ni2, ni3; the
  parameter edges s0 and h0; their corners).
  - Either their mod-p bases do not fit a node, or their (T2f) bases over Q are too large to reconstruct and verify.
  - Measured (ii-a) costs on one line: bases over Q of 122-1116 bits; Singular verification over Q up to 23449 s for
    150 elements (Z2); one family 94 % unreconstructed at 1116 bits. Here every such unit has two more parameters.
  - Fallbacks: blow-ups that lower orders to 1 (more units); Lemma R / Theorem L at associated primes (bases over
    Q(h0, g0, s0) for the dominating primes, plus vertical primes over a stratification of the base mod p).
  - Neither has been measured with three parameters.
- **The full lift (heuristic).**
  - Units: 5 x-infinity charts with the ni3-vertex resolved, the three edges at finite coordinates, the corners (edges
    x charts, edge x edge, parameter infinity x x-infinity including Fable's line). That is 20-40 units.
  - Prerequisites: the Q-core; W11ALL's cluster-result check; ET0 and its own lift for h0 = 0.
  - Lanes: 4-8 (the line alone took three).
  - Cluster: per unit of order >= 3, mod-p bases with three parameters (unknown, likely tens to hundreds of GB each),
    then 30-100 primes per (T2f) reconstruction and one Singular verification over Q (unknown, likely days).
  - Success: about 5 %.
- **A cluster gate before any lane (specified here, not submitted).** It decides the one question the workstation
  could not: do the units of order >= 3 with three parameters fit on a node mod p?
  - Inputs, written on the cluster from M88's T3 core (`../out/M88/T3_65521/core3_65521.pkl`, from W11GEN3) by:
    - `python3 swarm/M93/prior/unit3.py <core3> --w 2,1,3,2,2 --chart 1 --k 3 --write-only 1 --out $OUT` (chart nr2,
      k = 3; sha256 2af763cdaa7d2054...);
    - `python3 swarm/M93/prior/unitedge.py <core3> --edge s0 --k 8 --write-only 1 --out $OUT` (6538d1e2487ee9ca...);
    - `... unitedge.py <core3> --edge g0 --k 3 ...` (cee6635e95c3e5e7...);
    - optionally `... unit3.py <core3> --w 2,1,3,2,2 --chart 4 --k 8 ...` (the ni3-vertex).

    Full hashes are in `prior/runs/cluster_gate_inputs.txt`. Compare them before running.
  - Each runs as msolve master `-g 2 -t 16` with exact linear algebra (no `-l 44`: the basis is needed, not only a
    unit), OMP_WAIT_POLICY=PASSIVE. Use `swarm/M84/cluster/msolve_ckpt.sbatch`, 16 cores, 128 GB first (380 GB if it
    is killed for memory), one 48 h segment.
  - Return: time, peak memory, the number of basis elements, and whether theta^k reduces to 0 modulo the basis
    (Singular `reduce`, as `unit3.py` does; the basis file to the workstation if it is small).
  - Reading:
    - all answer within hours, below 380 GB: the pricing lane is worth its cost;
    - none answers in a segment: the lift is walled by size at the third parameter. Record it in the attempts ledger
      and launch no lane.
- **The pricing lane (MISSION.md).**
  - 1-2 agent-days.
  - Cluster: about 6-10 mod-p unit runs (16-32 cores, up to 380 GB, hours each); one reconstruction array for the
    order-1 unit (its mod-p basis takes 12 s, so 100 primes are minutes); one Singular verification over Q (hours).
  - Its likely failure mode is the answer itself: the units of order >= 3 do not finish on a node, so the lift is
    walled by size.
- **The line lift (alternative).** About 12-15 units on one parameter, every one seconds mod p. One or two lanes, a
  few cluster reconstructions, about 50 %. It gives (i) exact on one line at stage 11 (the first exact (i) statement
  beyond p0) and decides no region of D_ell.

## 8. Required reading (for the lane)

- K84 in full, K86, K53, K70, K63, K18, K57 (`knowledge/methods.md`); the pitfalls in `knowledge/INDEX.md`.
- Facts cec55bc5, 2e47fe33, 0ccb5a02, 0a191581 (`swarm/sw facts show <id>`); 73f54d5f, f785685f, 6394de0d, 30948700,
  4fdfb117, 8da8c3b8, 7ec0b7a5, 5dcb6653, a43ac028.
- `swarm/M83/theorem.md` Sec. 2-4, 8-9 (Lemma V/V', Corollary T, the cover of stratum (a)), `swarm/M83/result.md`
  Sec. 1-2.
- `swarm/M85/theorem.md` Sec. 1-4, `swarm/M85/REVIEW.md` Open ends 3-4.
- `swarm/M86/theorem.md` Sec. 1-4, `swarm/M86/result.md` Sec. 0-2.
- `swarm/M87/PRIOR_ART.md`, `swarm/M87/REVIEW.md`.
- `swarm/M88/cluster/README.md` (T3), `swarm/M88/cluster/gen3.sh`, `swarm/M60/core60.py`, `spec60.py`, `ms60.py`,
  `swarm/M60/result.md` Sec. 4 (the chart s0 = 1).
- `rounds/R10/STRATEGY_i.md` Sec. 4, 9 T1.
- This file and `swarm/M93/prior/`.

## 9. Recommendation

**Do not launch a lane that lifts W11ALL.**
- Its decisive unknown, (T2) for units of order >= 3 with three parameters, is unmeasured.
- Every such unit already fails 3.5 GB mod p.
- Its two-parameter analogue for (ii-a) was judged 15-20 %.

**First, the cluster gate of Sec. 7** (three or four mod-p unit runs, one segment each). If no order >= 3 unit
answers on a node, the lift is walled by size: record it and launch nothing.

**If the gate passes, launch the pricing lane of `MISSION.md`.** It gives the price with numbers and a go or no-go.
- The inventory of the lift's boundary units, with orders and (T1f) mod p.
- Each unit's mod-p size with three parameters (cluster).
- One (T2f) over Q with three parameters for the order-1 unit.

Its details:
- **Kind:** target (pricing), with named deliverables and a stop. The kind is the user's choice; an exploration lane
  on the same questions works too.
- **Model:** Fable. It is structural: charts, weighted blow-ups and the corner and edge coordinates, as in M83-M86.
  Opus is the fallback.

**The smaller exact alternative, if the user prefers a result to a price:** the line lift (Sec. 7), as a Fable target
lane on the calibration line.

**What changed against the question.**
- The first test went beyond I67's line test to the three-parameter units, because the line was cheap and the third
  parameter is where the cost sits.
- The brief prices the lift instead of attempting it.
- The framing gained four precisions (Sec. 1).
- R10's verdict is split: its input half is gone, its infinity half is re-checked and holds.
- M87's wall does not transfer as a wall, only as cost.
- Before any lift spends cluster hours, W11ALL needs its cluster-result check and 65519's answer. The lift uses
  65521 alone, but a wrong input sinks it.
