Last updated 2026-11-26 17:17 by the prior-art check X43 (Claude Opus 5.5)

# X43 prior-art check: the (ii-a) first target (f55883cb) under the new cost model

Question (orchestrator and user, 26 Nov): with M104's weighted guard and M101's localisation at s = 0, what is the most
promising complete plan to decide the (ii-a) first target (mod p on the whole plane at two primes, then towards
characteristic 0 by the one-prime route on the plane, R11 I65, or through E_A); its honest price; whether it is
worth an Astra lane and with what deliverable. Evidence words as in `rules/COMMON.md`. Every `[1]` and every
certificate below is a CLAIM mod p (one engine unless said), and none of it has been refereed.

## 0. Answer in brief

1. **Mod p the question is already answered.** Every piece of f55883cb is decided mod 65521 and mod 65519 (CLAIM):
   chart B and chart AN on the region R = {h0 g0 (8h0 + g0) != 0} (M52, M61, M84; ae723db4, b9112a7a), h0 = 0 (three
   primes, with CEN3's stage-9 eliminant; dc3541db), 8h0 + g0 = 0 (two engines; c4655d1a). M104's x2 g4 plane (21 min,
   12 GB, 65521) is a cheaper third formulation of a piece that was already decided. What is left mod p is not the
   statement but the **ingredients of the step to characteristic 0**.
2. **Towards Q, one complete plan is in sight: the one-prime integral-model route on the plane (I65, K84).** The E_A
   route moves the wall instead of removing it (Sec. 2.2). The K67 certificate route stays priced out (M72, M82).
3. **What the first test measured** (about 25 min of runs on cores 8-11, Sec. 4):
   - **Stratum (n) on the plane falls:** M83's (n1) (the 23 chart-N rows on nr2 = 0, (h0, g0) unknowns, guards
     inverted) is `[1]` at 65521 (11-60 s) and 65519 (13 s). M83's run had stopped unfinished at 4.2 GB after 19 min.
     The gain comes from the **unknown weights** (2, 4, 1, 2), not from the guard weight: the unweighted input runs
     out of memory at 3 GB within 2 min in both variable orders.
   - **The first plane probe of M85's referee runs locally in 2 min:** a3vwt's family J_2 with (h0, g0) both ring
     variables. Its basis took 134 s and 1.7 GB; tau lies in J_2. So a3vwt's (T1f) holds on all of R mod 65521,
     with D = 1. M86 expected minutes to hours and tens of GB on the cluster (`swarm/M86/result.md` Next steps 3).
   - **The guard weight on the route's unit families:** it is neutral or slightly harmful where plain DRL is easy
     (a3vwt on the line and the plane, Bn, (n1); 0.8-1.5x). It is decisive on two of the three heavy corners tried:
     - X2: unweighted, out of memory at 3 GB; at g4, 68 s / 2.2 GB.
     - utP, the u-corner with theta = T U (M85/CERTP's object, out of memory at 128-380 GB on the cluster):
       unweighted, out of memory at 3 GB; at g4, 39 s / 0.8 GB, and **D(t) = 1 at 65521**. So (T1f) of the
       u-corner with theta = T U holds at its corner points over every residue class (off the guard).
     - vtP: unfinished at 3 GB at g1, g2, g4 and g8 alike.
     - nr2wt at order 4, the one thick unit tried: unfinished at 3 GB with and without the weight.
   - **Bs over F_p(h0, g0):** 28 s; 16 elements, vdim 20, the same shape as over Q(t) on the line.
4. **Price and odds.** The plane's mod-p steps for order-1 units are cheap (minutes, workstation), so M86's expectation
   (with M85's referee's factor 10-100) that two-parameter mod-p family bases would set the plane's cost does not
   hold for them. What dominates now is structural,
   and none of it has been started: the exceptional curves of the units (each a line-type problem, like the line
   g0 = 6, which after three lanes has one special class closed), the thick units, (c1) parameter infinity,
   (c2)-(c3) the guard residues, and the two guard lines over Q (h0 = 0 carries a degree-1316 stage-9 eliminant).
   - Odds: about 15-20 % that the route proves the region R (the referees' estimate, slightly firmer now); about
     10 % (5-20 %) for all of f55883cb.
   - Cost: weeks of lane time plus cluster jobs.
   - Phase 1 below (2-4 days) turns this into a priced list.
5. **Recommendation: launch, as a gated target lane, phase 1 only:** the plane's cover and cost model at 65521,
   with the cheap closures. Astra, cores 8-11. Deliverable and stop: `MISSION.md`. The user chooses the kind; an
   exploration lane with the same phase-1 list would also fit. The first target is on Theorem 1's critical path
   whatever happens to (i): the restricted container (4fdfb117) needs it over pi(E_A(R)), which cannot be listed.

## 1. Closest earlier attempts

| lane | what it did | what came out | files |
|---|---|---|---|
| M27, M31, M41, M52, X37 | the first target mod p: symbolic runs, census, M52's split core (charts B, AN), X37's diagonal chart | every piece decided at two primes except chart AN on the plane (M52 Open ends 1) | `knowledge/attempts.md` "(AX)(ii-a) first target"; `swarm/M52/REVIEW.md` v14 |
| M61, M84 | chart AN on the plane in Kummer weights (4, 8, 2, 2, 4) | `[1]` at 65521 and 65519 (0.11.0 23-37 h / 111 GB; master 6-7 h / 185 GB) | b9112a7a; `swarm/M84/REVIEW.md` Addenda |
| M104 (running) | guard weight and scale for plane runs | (ii-a)'s chart-AN plane at x2 g4: 21 min / 12 GB (20x CPU, 15x memory); ET0 hurt; rule = calibrate on lines | `swarm/M104/result.md` Sec. 0-2 |
| M72, M82 (checks) | exact certificates over Q (K67) for chart AN at stages 10, 11 | priced out: deg D 2650-2800 (stage 10), about 1500 (stage 11); 1e4-1e6 core-h | `swarm/M72/PRIOR_ART.md`, `swarm/M82/PRIOR_ART.md` |
| M83 | the one-prime route on g0 = 6 at 65521: skeleton (u), (n), (a), (c1)-(c3); Lemmas N, T, G', V, V', C, S | cover of stratum (a) by ten units and two empty corners (ACCEPTED); (n1) on three lines; **(n1) on the plane unfinished (4.2 GB, 19 min)**; JKPLANE out of memory at 3 GB | `swarm/M83/theorem.md` Sec. 6-9, `runs/n1_plane.txt`, `runs/jk_plane_k3.txt` |
| M85 | family form (t a ring variable) | (T2) classes gone; a3vwt, crt, Bs closed at t = 3; CERTP (theta = T U) out of memory at 128-380 GB; plane at 15-20 % | 2e47fe33; `swarm/M85/REVIEW.md` Open ends 3-4 |
| M86 | the class t = 3 mod v | closed (CLAIM, one prime) by Propositions K, V; other classes of the line open (I81) | 0a191581, 0ccb5a02; `swarm/M86/REVIEW.md` Open ends 3-5 |
| M98 | the wt-boundary of chart N on the plane | top forms jointly quasi-homogeneous in (h0, g0) (exact); dimension jump of the boundary only on g0 = 2h0 off the guards (census) | 71ee0c04 |
| M92, M101 (checks) | E_A | E_A(R) meets D_ell,0 (certified); E_A about 5e4 points (heuristic); on s = 0 the first target over E_A is three functions (outline); E_A not listable (K88) | 5b284e96, 634ee970; `swarm/M92/PRIOR_ART.md`, `swarm/M101/REVIEW.md` v9 |

## 2. What is new

### 2.1 Against the plane programme as M85's and M86's referees left it

- (n) on the plane: done at both primes (CLAIM). It was one of the plane's open strata (`swarm/M85/REVIEW.md` Open
  ends 3: "(n) the plane run (N1PLANE)").
- The first of the three plane probes of `swarm/M85/REVIEW.md` Open ends 3 has an answer: a3vwt's (T1f) holds on
  all of R at 65521 with D = 1, at workstation cost. The third probe (Bs over Q(h0, g0) with a global mod-p
  etale test) has a first mod-p datum only: Bs's boundary family over F_p(h0, g0) in 28 s, of the line's shape; the
  basis over Q(h0, g0) and the etale test are not done.
- The guard weight changes which corner certificates are reachable: utP's D(t) = 1 (CERTP never answered).
- By M83's referee's joint grading (`swarm/M83/REVIEW.md` v16, I60), (T2f) of every order-1 wt-unit on the plane
  follows from the line's (T2f) by a flat base change t = 6 h0 / g0, where g0 is a v-unit. Hence the line's (T2)
  classes are exactly the plane's special slopes (t = 3 is g0 = 2h0, M98's zero-torsion line). **Finishing the line
  at every class (I81) is part of the plane programme, not a detour.** This is an argument; the lemma is unwritten.

### 2.2 The E_A route: it moves the wall

- M101 (634ee970; REVIEW v9, outline) makes the first target over E_A three functions on a finite set. Equivalently,
  the stage-10 solution set lies over the finite set pi(E_A), about 5e4 points (heuristic, K88).
- To use this one needs E_A itself: its points (K88, E_T's plane-section wall; M92 priced M79's Route 1 at 2e4-9e4
  core-h, with no completeness argument), or its eliminant over Q (degree about 5e4: no).
- Finiteness alone does not help a one-prime proof. Where E_A's points reduce mod v is unknown. A "finite set +
  height bound + many primes" argument is useless at this size (M85 REVIEW Open ends 4; my rough count from an
  arithmetic Bezout bound is 1e5-1e6 primes, heuristic).
- With (h0, g0) as unknowns the first target is already one system in eight variables (the plane UNIT, guard
  variable included). Its step to characteristic 0 is the same boundary analysis, so E_A adds no shortcut there.
- What E_A can still give is evidence: stage 10 at certified real E_A jets (I70's "not done", about an hour). That is
  not a decision.
- Relation to X42 (not worked on): X42 asks the analogous question for (i) on the curve E_T. The difference is that
  E_A is zero-dimensional, so "a statement on a curve with finitely many points at infinity" has no analogue here
  beyond listing.

## 3. Expected failure mode

The route most likely stops in its recursion, not in its mod-p computations:
- On the plane, every unit's exceptional set is a curve of F_p^2 (the roots of D(h0, g0), the vertical-prime
  polynomial of I80, a corner's Lemma B bad set). Each curve needs a line-type analysis over its function field, then
  its own special points. The one line done so far (g0 = 6) has one class closed after three lanes.
- (c1) parameter infinity and (c2)/(c3), the residues on h0 = 0, g0 = 0, 8h0 + g0 = 0, have no formulation yet. Near
  h0 = 0 stage 9 fails at finitely many g0 (b99154b5), so the integral structure there is not that of the region.
- The thick units (orders 4-5) may not fit mod p on the plane even on the cluster: the line's took 3-12 GB on 16
  threads, and nr2wt at order 4 runs out of memory at 3 GB here with or without the guard weight.
- The one-prime method cannot use D_ell (M85 REVIEW Open ends 4). Every class at 65521 must be closed, including the
  special lines outside D_ell.

## 4. Cheapest decisive first test: what was run

All runs `swarm/sw run X43`, cores 8-11, 2 msolve threads, 3 GB each, msolve master build (the workstation's;
`0.11.0+dev`), 26 Nov 16:52-17:15. Scripts: `prior/gen43.py` (inputs from M83's plane rows
`swarm/M83/scratch/plane_N10.ms`, sha256 ea0af13d..., regenerated byte-identical with `swarm/M72/prior/chart72.py
--spec plane --chart N --ratio 1 --stage 10`), `prior/run43.py`, `prior/logstat43.py`, `prior/cert43.py`,
`prior/memb43.py`, `prior/ffstd43.py`, the driver scripts `prior/units43.sh`, `prior/n1plane43.sh`,
`prior/queue*_43.sh`. Weighted variants by `swarm/M104/prof104.py --rekummer` (read-only use). Logs and the JSON
lines: `prior/results43.txt` (copied from `scratch/`). "OOM 3 GB" = killed by the 3 GB cgroup (journal), unfinished.
"gk" = the guard variable zg -> zg^k; "k2" = the unknowns' weights x 2.

Soundness of the weighted forms: a Kummer substitution keeps `[1]` (7ec0b7a5). It also keeps ideal membership of any
polynomial in the original variables: J' ∩ K[x] = J, since K[x, zg'] is free over K[x, zg]. So a certificate
D theta^k in J' is one in J. Checked: a3vwt's D = 1 is reproduced from the g4 basis.

### 4.1 Stratum (n) on the plane (M83's (n1)): `[1]`

| input | 65521 | wall / CPU s | peak GB |
|---|---|---|---|
| M83's own input (no unknown weights, zg first), `-g 1 -l 44 -m 300` | OOM 3 GB at 107 s | unf. | 3 |
| the same rows in X43's order (sha256 d4fbb8e0), same flags | OOM 3 GB at 128 s | unf. | 3 |
| wt (2, 4, 1, 2) on (a2v, a3v, s1v, nr3), k1 g1 (35a4b9d9) | `[1]` | 29 / 52 | 0.78 |
| the same, `-g 2`, exact linear algebra (M83's mode) | `[1]` | 57 / 110 | 0.82 |
| k1 g4 | `[1]` | 32 / 56 | 0.56 |
| **k2 g4** (d3c7500b) | `[1]` | **11.5 / 20** | 0.38 |
| k2 g8 | `[1]` | 15 / 26 | 0.30 |
| 65519, k2 g4 (c5d89c0a; plane rows cc00c3b8 regenerated by chart72.py) | `[1]` | 13 | 0.37 |

On two random lines every variant is `[1]` in 0.2 s, so line calibration cannot rank this system.

Reading: stratum (n) of M83's skeleton is void on R at 65521 and 65519 (CLAIM, one engine, `-l 44`; `-g 2` exact at
65521).

### 4.2 Units of M83's cover as families on the line g0 = 6 (t a ring variable), `-g 2` (M83's t1cert form)

The inputs are M83's and M85's own `t1cert_*` inputs, rekummered (utP, vtP from `gen43.py`; its a3vwt reproduces
M83's input's F4 run exactly: 187 rounds, 6218 new, 21144 zero reductions, 157 elements).

| unit (theta, order) | g1: wall s / GB | g4 (g8) | reading |
|---|---|---|---|
| a3vwt (tau, 1) | 5.9 / 0.27 | 5.5 / 0.26 (g8 5.3 / 0.13) | neutral in time; memory 2x at g8 |
| Bn (n, 1) | 13.4 / 0.59 | 19.6 / 0.52 | g4 1.5x slower |
| rtP (T Z, 1), M85's CERTP rtP input | 22.4 / 1.47 | 18.0 / 0.88 | 1.2x CPU, 1.7x memory |
| X2 (T, 1) | OOM 3 GB at 82 s | **67.8 / 2.16** | decisive (M83: no answer at 300 s locally) |
| utP (T U, 1), localised at T = U = 0 | OOM 3 GB at 101 s | **38.7 / 0.82; D(t) = 1** | decisive; CERTP utP had run out of memory at 128-380 GB on the cluster |
| vtP (T W, 1), localised at T = W = 0 | OOM 3 GB at 99 s | OOM 3 GB at 86 s (g2 84 s, g8 96 s) | not within 3 GB at any weight: cluster |
| nr2wt (tau, 4) | OOM 3 GB at 112 s | OOM 3 GB at 177 s | unfinished both: cluster |

The utP certificate is `prior/cert43.py` on the g4 basis: Singular normal forms of t^i T U, the first relation, and
reduce(D T U, G) == 0. D = 1 at 65521: (T1f) for the u-corner with theta = T U at its corner points T = U = 0 over
every residue class (one engine, one prime). M86 closed cut at t = 3 by Proposition K, whose mod-p condition (K1) this
certificate now gives at every class. At 27/5 and the two quadratic factors (I81) what remains is (T2) of I + T U, and
at 27/5 Proposition K's (B1) fails (a double bad point, M86).

### 4.3 The plane: a3vwt's family with (h0, g0) both ring variables; Bs over F_p(h0, g0)

| object | g1 | g4 | reading |
|---|---|---|---|
| a3vwt J_2 = I + tau^2 + (zg h0 g0 (8h0 + g0) - 1), basis (a90f4ea3) | 134 s / 258 CPU s / 1.67 GB, 407 elements | 171 s / 314 CPU s / 1.59 GB | guard weight 1.2x slower; plane cost about 25x the line's in CPU, still minutes |
| tau in J_2 (Singular reduce on the g1 basis) | **yes** | | (T1f) of a3vwt on all of R at 65521 with D = 1 |
| Bs: J_1 = I + n over F_p(h0, g0), Singular std (guard dropped) | 28 s, 0.04 GB: 16 elements, vdim 20, dim 0; 15 leading coefficients non-constant (up to 10^4 characters) | | the line's shape (15 elements, vdim 20 over Q(t)); the ramification curve is the next question (I68) |

### 4.4 What the test says

- **The question "does the weighting gain carry to the objects the one-prime route needs?"** Partly. For `[1]` tests
  and easy unit families it is neutral (0.8-1.5x either way). For the heavy corner families it decides feasibility
  in two cases of three: X2 and utP go from out of memory at 3 GB to about a minute and under 2.2 GB, while vtP
  stays out of memory at every weight 1-8. For the thick unit tried it does not suffice locally. For the families
  with (h0, g0) as ring variables (a3vwt) it is slightly harmful. M104's rule "calibrate per object" carries;
  "always weight the guard" does not. Here the cheap test is the line object at g1 and g4 for a minute each.
- **What made the plane's mod-p probes cheap** is mainly the unknown weights (n1) and the fact that order-1 boundary
  families are small (a3vwt on the plane: 407 elements), not the guard weight.

## 5. Price of the complete plan (the one-prime route at 65521)

| part | state | price |
|---|---|---|
| (u) plane UNIT, charts B and AN | done mod p, two primes (CLAIM) | 0 |
| (n) (n1) on the plane | done here, two primes (CLAIM, one engine) | minutes (second engine) |
| (a) the cover on the plane | the line's cover ACCEPTED; plane: the fan constant off special slopes (M98, census) | a day (re-derive; special slopes) |
| (a) (T1f) per unit on the plane | a3vwt D = 1 (here) | order 1: minutes each (workstation); corners: guard-weighted, minutes to hours; thick units: cluster, unknown (line: 3-12 GB at 16 threads) |
| (a) (T2f), wt-units | line bases over Q for a3vwt, a2vwt, Z2, utT, vtT (M85); joint grading I60 (lemma unwritten) | a day for the lemma; the line's remaining (T2) classes (I81, M86 Next steps 2): a day |
| (a) (T2f), e-units Bs, Bn | mod-p shape on the plane in 28 s (here) | basis over Q(h0, g0) (line: 6 s over Q(t)) or a global Lemma E: hours to days |
| (a) exceptional curves (roots of D, I80's d, Lemma B bad sets) | none known on the plane yet | **the dominant unknown**: each a line-type problem; days each |
| (c1) parameter infinity | not analysed | a formulation first (the joint homogeneity may reduce it to (a)); days |
| (c2), (c3) guard residues | not analysed | a formulation first; near h0 = 0 the stage-9 structure changes (b99154b5); days to weeks |
| the lines h0 = 0, 8h0 + g0 = 0 over Q | UNIT mod p only | each a line route (g0 = 6 took three lanes); h0 = 0 with a degree-1316 eliminant: weeks |

Total: weeks of lane time, cluster jobs for the thick units and the bases over Q. Odds as in Sec. 0, item 4.

## 6. Required reading (for the lane)

- Facts (`swarm/sw facts show <id>`): f55883cb and its parts 80ed3538, ae723db4, b9112a7a, 3bf648c8, 621bd608,
  dc3541db, c4655d1a; the tools cec55bc5, 2e47fe33, 0ccb5a02, 0a191581; 71ee0c04 (M98), 7ec0b7a5 (Kummer); 634ee970
  and 4fdfb117 (why E_A does not replace this).
- Knowledge: K84 (`knowledge/methods.md`, the whole entry), K86, K70 and M104's proposed rewrite
  (`swarm/M104/result.md` Sec. 2), K88, K7, K59; `knowledge/attempts.md` "(AX)(ii-a) first target".
- Files: `swarm/M83/theorem.md` Sec. 0-2, 6, 8-9 (skeleton, strata, the cover); `swarm/M83/REVIEW.md` v16 (joint
  grading); `swarm/M85/theorem.md` Sec. 1-4 and `REVIEW.md` Open ends 3-4; `swarm/M86/theorem.md` Sec. 1-4,
  `result.md` Sec. 7 and Next steps, `REVIEW.md` Open ends 3-5; `swarm/M83/work/units.sh` (the unit specs),
  `t1cert.py`, `chartlib.py`; this file and `prior/`.
- R11 `IDEAS.md`: I65, I68, I80, I81, U31, U34.

## 7. Recommendation

**Launch, phase 1 only, as a gated target lane** (the user may prefer "exploration" with the same list). Astra
(structural and formulation work is the larger part: the plane's cover, (c1)-(c3), the joint-grading lemma, the
recursion over exceptional curves). Cores 8-11. The brief is `MISSION.md`.

What the brief gave up or changed against the question:
- "Mod p on the whole plane at two primes, all strata and charts" is not a work item. The statement is decided at
  two primes. The mod-p work left is the route's ingredients at one prime (65521), plus 65519 as a consistency check
  where cheap.
- "Then towards characteristic 0 ... or through E_A": the E_A branch is dropped (Sec. 2.2: it moves the wall).
- "Decide the first target" is not the lane's deliverable. Phase 1 delivers the plane's stratum (a) unit by unit at
  65521, the cheap closures, formulations of (c1)-(c3), and a priced list of what remains. A phase 2 (the
  exceptional curves, (c1)-(c3), the guard lines) needs the user's go on that list.
- Not this lane's work: the lines h0 = 0 and 8h0 + g0 = 0 over Q (named in the price list only); X42, M93 and M104's
  open runs.
