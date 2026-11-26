Last updated 2026-11-26 17:18 by the prior-art check of X42 (Claude Opus 5.5)

# X42 prior art: is there a route to (AX)(i) in characteristic 0 through the container curve E_T?

The question is the orchestrator's of 26 Nov (the user's call for ambitious tasks):
1. compute E_T's ideal mod p (lines, planes or the whole family) with calibrated weights;
2. cut it with two of the residual functions to a finite set;
3. show the third is non-zero there;
4. lift that finite statement to Q.

Evidence words follow `rules/COMMON.md`. Nothing here is refereed. The first test is a set of measurements mod 65521
with one engine (the workstation's msolve master build), so it is CLAIM level. Commands, hashes and logs are in
`prior/` (`README.txt`).

## 0. The answer in brief

**Do not launch.** As posed, the route is walled at step 1, mis-posed at step 2, and the premise of step 4 does not
hold for E_T.

1. **Step 1 is walled by degree, and weights do not touch degree.**
   - A plane meets E_T in more than 10^4 points (exact), about 2e5 (numerical). Its ideal mod p is zero-dimensional of
     that degree. M70's plane P43 ran out of memory at 398 GB.
   - A weighting changes the path of F4 to a `[1]`. It does not change the degree of a zero-dimensional ideal, and in
     solve mode a Kummer substitution multiplies the degree by the product of the weights (K70: "solve mode not
     helped").
   - A generic line misses E_T, so on a line E_T's ideal is a unit. Computing it is a unit test of E_T, not of (i).
     (i)'s own lines close in 2-70 s at 0.2 GB (M60).
   - First test (Sec. 5): E_T's line in M70's form did not close under seven weightings (scale, guard weight, jet
     weights) at 2.6 GB, nor three of them at 4.5 GB with a pair cap. The pair list was still growing.
2. **Step 2 is mis-posed.** E_T is a curve (dimension >= 1 exact, <= 1 CLAIM). On a curve, one function cuts out a
   finite set, and two functions generically have no common zero: that is what "margin 2" means.
   - So E_T ∩ {G1 = G2 = 0} is not a finite set on which to test G3. Its emptiness is itself a statement over a
     one-parameter family (margin 1), with the same lifting problem.
   - The finite set is E_T ∩ {G1 = 0}. It is a section of E_T by a hypersurface, heuristically larger than a plane
     section.
3. **Step 4's premise fails for E_T.** "A curve has finitely many points at infinity" is true; "few" is false.
   - A finite set lifts to Q only if no characteristic-0 point escapes to E_T's ends at the prime, or if its
     characteristic-0 count is known. Etale reduction gives lower bounds (Hensel), not the missing upper bound. No
     upper bound on E_T's fibre count is known (edc3b52d).
   - E_T's ends over g = 0 or s = 0 are a plane section of its closure: heuristically 1e4-1e5 points. K88 gives about
     5e4 for s = 0 on one component. Listing them is the plane-section wall again; over Q it is worse (heights).
   - Treated as families instead of lists, the ends lie over the edges g, s, h -> 0, jet escape and parameter
     infinity. Those are M93's boundary pieces, so the route becomes M93's lift.
4. **The Cramer reduction needs only membership in E_T** (Sec. 1). E_T's conditions vanish on the zero set of the (i)
   system on h g s != 0 (2755f7f2), so they lie in the radical of its ideal there. An (i) computation therefore never
   needs E_T as input. E_T's value is in meaning (where a failure can sit) and in strata (its ends).
5. **Against M93 and I92** (Sec. 3):
   - M93's lift needs the boundary of the whole three-parameter system. W ⊂ E_T (char 0) restricts it to E_T's ends,
     but those are reached only through the same edges. At best this refines M93's units; it is not a cheaper route.
   - I92 is the one place where E_T's structure (the Cramer rule on the wall g = 0) does yield a plausibly small
     zero-dimensional statement. It covers one stratum of one edge.
   - The one constructive by-product is an idea for M93's g0-edge (Sec. 7): the p-adic reading of 319e2825, with Z_0
     mod p as its (T1).

Odds for the route as posed: below 1 % (heuristic). No price can be given: the plane sections do not fit one node
mod p, and their characteristic-0 versions are out of reach.

## 1. What E_T is

- **Definition** (dd5bb762, M40 Theorem 2). E_T is the set of invariant stage-9 jets y over (h, g, s) with g s != 0
  and v(y) in Pi(y). In M40's model v = (q + 4hs, -q + (g - 4h)s) = (-2 e3_3, 2 e3_3 + g s) (176699ef).
- **Ambient.** The stage-9 cover of (i): 536 sheets over (h, g, s), monodromy S_536 (13abce5a). Times the
  five-dimensional free families of levels 7-8, on which v and Pi are constant (176699ef). So E_T is a union of free
  families.
- **Equations on h g s != 0** (176699ef, e5f61417):
  - EC9: 5 equations in (e3_1, e3_2, e3_3, e4_2, e4_4) over (h, g, s);
  - two rank conditions, rank [C' | v_P N_P + v_u N_u] = rank C';
  - M70's kernel form: EC9 and N [w; v] = 0, 11 equations in 12 unknowns (5 jets, w0..w3, h, g, s), plus a guard.
    That is a complete-intersection count of dimension 1 where rank C' = 4;
  - M65's 56 x 56 system is the same set in the raw model.
- **Dimension.** At least 1: a smooth curve transversal to h = const at every certified point (902f1626, 29d8475f;
  exact). At most 1 is a CLAIM (plane censuses); a two-dimensional component is not excluded
  (`rounds/R10/container_theorem.md` Sec. 3).
- **Degree.**
  - Over h = 1: more than 10^4 points (exact, 902f1626); at least 183889 on M65's component (numerical, edc3b52d),
    a few 1e5 (heuristic).
  - No upper bound is known. Other components have no known start point.
  - Mod 43 and 53, the image of the component through each known point has degree >= 126 (29d8475f; a lower bound,
    K73).
- **Real points.** At least 1464 over h = 1, 572 in D_ell (9afce359). Stage 10 excludes each of them (b439afee).
- **Ends**, where any lift has to look:
  - g -> 0: three classes on M81's real half-arcs (b5b9aa4b, numerical). Class 1 ends at an (AX0) stage-9 jet
    (Z_0's family, 319e2825). Class 2: the jet escapes like 1/g^2 and F5 has a pole. Class 3. Then the kappa_6 -> 0
    ends and the other open strata of 319e2825 and I82.
  - s -> 0: E_A, E_T's trace on s = 0 (K88; about 5e4 complex points on M65's component, heuristic); the Gamma ends
    (U39).
  - h -> 0: M40's model changes chart there (841e645a). ET0 is expected empty (M88's plane runs).
  - Jet escape over the cover's escape locus (M68 REVIEW verdicts 2-5) and parameter infinity: not analysed for E_T.
- **What the Cramer reduction needs from E_T: membership, nothing computed.**
  - 2755f7f2: on h g s != 0, F1 = .. = F4 = 0 at y forces v(y) in Pi(y). The proof is an identity on the cover, with
    no rank assumption (6cde18ab).
  - Corollary 4 (M96): where rank L = 2 on E_T, (i) at stage 10 is equivalent to "the two coordinates of (F1..F4) in
    ker L(y), and F5, have no common zero on E_T". rank L = 2 is observed at three exact jets. Where it drops, more
    combinations survive, which only helps.
  - The faces have their own forms: s = 0 with h g G0 != 0 (634ee970), g = 0 with h s != 0 (53994033). h = 0 is not
    covered: M40's model has h-pivots there.
  - G1, G2 depend on a basis of ker L(y). As global functions use F1..F4, which satisfy L F = 0 on E_T.

## 2. Closest earlier attempts

| Who | What | Outcome | Files |
|---|---|---|---|
| M70 (R10) | E_T's kernel form (exact cores) on lines and planes, DRL | lines L31 (generic), L43 (control): no answer in 22 h at 75-92 GB (F4 degree 13); plane P43 (-e 10): out of memory at 398 GB (degree 36, matrix 4.2 M x 21 M); P31 (solve, h = 1) cancelled after M79; components of degree >= 126 mod 43, 53 | `swarm/M70/cluster/README.md`; `rounds/R10/JOBS.md` 11-22 21:05, 11-23 12:09, 13:04, 13:35; 29d8475f; K63, K73 |
| M73 (R10 check) | F1..F5 on E_T's two Newton branches | every F_i non-zero at both F_p-points; "E_T ∩ {F1 = 0} as an elimination over all parameters" left behind K63 | `swarm/M73/PRIOR_ART.md` |
| M79 (R10) | E_T's fibre over h = 1 by numerical monodromy | >= 183889 points (numerical), > 10^4 exact; route 1 (lift one section along h): 2e4-9e4 core-h per component, priced out | edc3b52d, 902f1626; K79 |
| R10 strategy | what settles (i) | "Stop doing: anything that needs a complete plane section of E_T mod p" | `rounds/R10/STRATEGY_i.md` Sec. 4-5 |
| M81, M94, M99 | real points, arcs, the ends at g -> 0 | 1464 certified points, all excluded; ends classified; F5's residue (numerical) | 9afce359, b439afee, b5b9aa4b, d6cc5cff; K91 |
| M92 | E_A, E_T's trace on s = 0 | about 5e4 complex points on one component; listing pi(E_A(R)) is the plane-section wall | K88 |
| M96, M101, M103 | the Cramer rules | common zeros of F1..F4 lie in E_T; the faces s = 0 and g = 0; Z_0 ⊂ V ∪ P | 6cde18ab, 2755f7f2, 634ee970, 53994033; K71 |
| M93 (check) | lift W11ALL by thick boundaries (K84) | boundary never empty (57781 weightings); eight boundary pieces; full lift about 5 %, 20-40 units; M93/GATE submitted 17:01 (first unit, chart nr2 k = 3: closed in 79 s at 5.2 GB, OUT 17:12) | `swarm/M93/PRIOR_ART.md`; `rounds/R11/JOBS.md` |
| M88 | W11ALL; ET0 | `[1]` at 65521 and 65519 (CLAIM, OUT 17:00); ET0's plane running | `rounds/R11/JOBS.md` 11-26 17:00 |
| M104 | guard weights | plane unit runs 1.8-21x cheaper; on ET0 (E_T at h = 0) the guard weight hurts | `swarm/M104/NOTES.md`; K70 |
| I92 (M103) | Z_0 over Q through V and P | open; first test deg V, one cluster hour | `rounds/R11/IDEAS.md` I92; `swarm/M103/PRIOR_ART.md` Sec. 6 |

## 3. What is new, and the comparison

**New:**
- Step 4, lifting through a finite set on E_T, is a new proposal. Its premise fails (Sec. 0, item 3).
- The guard weighting is new since M70. It was tested here on E_T's line, with no change within local limits.
- One observation is new, and sound: W ⊂ E_T over Q restricts a thick-boundary lift to the closure of E_T.
  - Adding E_T's conditions to a boundary unit does not change the zero set over Q on the torus: they lie in the
    radical there.
  - It may drop boundary pieces that are not on E_T's closure.
  - Not measured. Its form costs more than (i) on a line (Sec. 5).

**Comparison:**

| | M93 (lift W11ALL) | E_T route as posed | I92 (Z_0 over Q) |
|---|---|---|---|
| statement lifted | (i) at stage 11 on all of h0 g0 s0 != 0 | (i) at stage 10 on h g s != 0 | Z_0, one stratum of the edge g -> 0; also (AX0)(i) at stage 10 in M40's model |
| mod-p input | W11ALL `[1]`, two primes (CLAIM) | none: no three-parameter stage-10 run in M40's model; W11ALL is stage 11 in M60's core | Z_0 `[1]`, two primes |
| char-0 part | 20-40 boundary units with three parameters | E_T's ends: lists of 1e4-1e5 points, or M93's edges as families | V (finite; F_p-points only mod 103, 109 up to 131) and P (no model at g = 0) |
| first step | M93/GATE (running) | walled at step 1 | deg V, one cluster hour |
| odds | about 5 % (M93) | below 1 % | not priced; risk K23 |

## 4. Expected failure mode

- **Step 1, planes:** a degree of 1e4-1e5. P43 already died at 398 GB in DRL, and no weighting changes the degree.
- **Lift:** E_T's ends, sets of the size of a plane section. Treated as families, they are M93's edges.

Neither is a resource limit that the new cost model moves. The cost model helps unit runs, which (i) does not need
E_T for.

## 5. Cheapest decisive first test (run 16:53-17:15, cores 0-3)

**Setup.**
- E_T in M70's kernel form (`swarm/M70/et_line2.py`, exact cores), on M70's generic s-line (3, 7, t), at 65521
  instead of 2^31 - 1; expected empty.
- The cores were read from M79's cached build. They reproduce M70's L31 input byte for byte (sha256 61732ae3).
- Variants from M104's `cal104.py` (Kummer substitutions, sound for a `[1]`); msolve master, 4 threads, `-g 1 -l 44`.

| Variant | Cap | Answer | Wall / CPU s | Peak GB | F4 degree reached |
|---|---|---|---|---|---|
| k = 1, g = 1 (M70's DRL form) | 2.6 GB | unfinished | 27 / 85 | 2.64 | 12 |
| k = 2 (= lambda*), g = 1 | 2.6 GB | unfinished | 50 / 72 | 2.60 | 19 (weighted) |
| k = 2, g = 2 | 2.6 GB | unfinished | 22 / 64 | 2.71 | 19 |
| k = 2, g = 4 | 2.6 GB | unfinished | 43 / 83 | 2.60 | 20 |
| k = 2, g = 8 | 2.6 GB | unfinished | 60 / 197 | 2.63 | 21 |
| k = 2, g = 1, `-m 300` | 4.5 GB | unfinished | 234 / 783 | 4.55 | 20 |
| k = 2, g = 2, `-m 300` | 4.5 GB | unfinished | 309 / 1015 | 4.51 | 20 |
| k = 2, g = 4, `-m 300` | 4.5 GB | unfinished | 260 / 859 | 4.55 | 20 |
| jets (1, 2, 1, 4, 3), g = 1 | 2.6 GB | unfinished | 27 / 86 | 2.62 | 15 |
| jets (1, 2, 1, 4, 3), g = 4 | 2.6 GB | unfinished | 37 / 115 | 2.64 | 17 |

Files: `prior/runs/cal_ls_65521*.txt`, `prior/runs/results_*.jsonl.txt`.

**What it measured.**
- No weighting closes E_T's line within workstation limits. M104's best guard weights elsewhere (4-8) do not help.
- In the 4.5 GB profile the pair list was still growing at weighted degree 20 (21k pairs, matrices about 1e5 x 2e5).
  M70's DRL run on the cluster stood at degree 13 after 22 h.
- No jet weighting in 1..4 puts every unknown into the top forms (`--wsearch 4`): w0..w3 enter linearly. So the
  covering rule of M60 has nothing to offer here.
- The contrast: (i)'s own lines close in 1.7 s (stage 11, s-line (3, -7, t)) and 66 s (stage 10, generic line), at
  most 212 MB (`swarm/M60/result.md` Sec. 1). On comparable lines E_T, the intermediate object, costs more than the
  statement it is meant to serve, by more than an order of magnitude in memory.

**What it does not show.**
- Whether a weighted E_T line closes on a node. It might; a `[1]` there decides nothing about (i).
- E_T's plane in elimination mode with weights: the degree argument (Sec. 0) covers it, so it was not run.

**Cluster jobs needed:** none. The one job that might change the reading is I92's deg V, specified in
`swarm/M103/PRIOR_ART.md` Sec. 6, and it belongs to I92, not to this route.

## 6. Required reading (for the short referee)

- K63, K70, K71, K73, K79, K84, K88, K91 (`knowledge/INDEX.md`, topic files on demand).
- Facts dd5bb762, 2755f7f2, 6cde18ab, 902f1626, edc3b52d, 29d8475f, b5b9aa4b, 53994033, 319e2825, 98b7cf3a.
- `rounds/R10/container_theorem.md` Sec. 3; `rounds/R10/STRATEGY_i.md` Sec. 4-5.
- `swarm/M70/cluster/README.md` and M70's JOBS rows (Sec. 2).
- `swarm/M93/PRIOR_ART.md` Sec. 1, 7.
- `swarm/M104/NOTES.md` (ETL); `rounds/R11/IDEAS.md` I82, I83, I92.

## 7. Recommendation

**Do not launch X42.** No kind, no cores. Its findings go to a short referee (`MISSION.md` says what to check).

**What changed against the question.**
- Answered rather than briefed.
- Step 2 is re-posed: one function gives the finite set; two give emptiness on a curve.
- Step 4's premise is corrected: E_T's ends are as many as a plane section's points.
- The weights do not touch step 1's wall: it is a degree wall, measured on a line and argued for planes.
- The Cramer reduction uses E_T only as a membership condition.
- The useful remainder is passed to M93 and I92 (below).

**Ideas for the orchestrator** (not tasks; the user's choice):
1. **The p-adic reading of 319e2825 at M93's g0-edge** (heuristic). Suppose a characteristic-0 counterexample of (i)
   reduces at p onto the wall g = 0, with bounded low jet and h s kappa_6 P5 a p-unit.
   - The shear-chain argument of 319e2825 is algebraic: orders of poles in g, explicit constants (2240, 3600).
   - Read p-adically, either F5 has negative valuation, so it is non-zero, or the reduction is an (AX0) jet mod p
     with F1 = .. = F4 = 0. Z_0 mod p (98b7cf3a, `[1]` at both primes) excludes the second.
   - So on that stratum the lift's (T1) would be Z_0 mod p, already in hand. The (T2) content would be the
     regularity of I83's chain chart over Z_(p), which is structural and needs no three-parameter basis.
   - It inherits 319e2825's open strata (kappa_6 -> 0, P5 = 0, unbounded levels 3-5, the corners, (N)).
   - It needs the stage-11 core (M60, qexp) matched to M40's model over Z_(p).
   - When it matters: if M93/GATE's g0-edge unit (job 30631648) does not answer on a node, this is the structural
     alternative for that edge. It would be an Astra-type lane, and the first test is I83's (a re-elimination at one
     (h, s) mod 65521 with g symbolic, hours).
2. **If M93's pricing lane runs:** one boundary unit with E_T's conditions added, against the same unit without. This
   is sound by 2755f7f2. It needs E_T in M60's coordinates (the dictionary nr2 = -e3_3 - 2hs, ni2 = -e3_1 is a CLAIM
   at 14 slices, 176699ef) or a stage-10 three-parameter mod-p unit in M40's model, which nobody has run. Low prior,
   by Sec. 5.
3. **If the user wants a characteristic-0 step in this neighbourhood now:** I92's first test (deg V, one cluster
   hour), as specified in `swarm/M103/PRIOR_ART.md` Sec. 6.

**Usage.** 16:47-17:18 wall. Computation through `swarm/sw run X42` on cores 0-3, one msolve at a time, at most 4.55 GB
peak: about 25 minutes of wall time in runs (ten msolve variants, the generators, a jet-weight search). No cluster
jobs.
