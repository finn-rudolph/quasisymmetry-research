Last updated 2026-11-26 08:22 by the orchestrator (Claude Opus 5.5): the near-axis reading in question 1; written 08:20 by the prior-art checker of M94

# M94 brief: the edge g -> 0 of E_T(R), and why the stage-10 rows vanish there (exploration lane)

You are an exploration lane (`rules/LANE.md`, item 7). There is no required result. The deliverable is an
explanation, and each claim carries its evidence level (`rules/COMMON.md`). The user wants conceptual understanding
of (AX)(i), the open core of Theorem 1 (c288533e, 73f54d5f). Arguments that are versatile and beautiful are worth more
than one more decided statement. A lane that explains the phenomenon well, honestly graded, is a success even if it
decides nothing. The prior-art check and its first test are in `swarm/M94/PRIOR_ART.md` and `swarm/M94/prior/`:
read them first.

## The question

By the container theorem (30948700, dd5bb762), (i) in D_ell is a statement on the real curve E_T(R). On M81's arcs
the five informative stage-10 rows (CORE10's core[8], core[5], core[9], core[6], core[17], normalised by their term
scale) are smallest near g = 0. The prior-art check found the following at that edge (numerical, float64, 70
re-tracked half-arcs; `PRIOR_ART.md`, first test (a)-(c)):
- E_T's kernel-form point (M70) stays bounded and converges to a finite point over (h*, 0, s*) (70 arcs). So does
  CORE10's stage-9 point (4 arcs checked, `prior/gedge_core.txt`).
- The full stage-9 jet (chi, u) escapes. It has a pole of order 1 or 2 in g, led by the level-7/8 coordinates e7_1
  and e8_3. So the limit is not an (AX0) jet.
- Along every branch, F1..F4 (core[8], [5], [9], [6]) vanish to first order in g.
- core[17] tends to a non-zero limit on the 31 half-arcs with a pole of order 2. It vanishes to first order on the 16
  with a pole of order 1.

**Main question: explain this edge.** Concretely:
1. **The limit objects.**
   - What are the points at g = 0 that E_T(R) runs into: points of the line model in the gauge u = N/W (M64 Sec.
     1.1; W = 2 g0 at the crossing) at which u has a pole?
   - Why are the pole orders 1 and 2, and what are the leading coefficients?
   - How do they relate to (AX0)'s normal form (M34 Sec. 2: (AX)'s normal form at g = 0), and to M34's remark on what
     the line model forgets at a zero of g?
   - Why do bounded (AX0) jets not occur? M48's stage-9 exceptional curve (6aa2ca0d) is the heuristic reason.
   - **The near-axis reading (added by the orchestrator, heuristic; check it).** In M32's dictionary (`swarm/M32/theorem.md`
     Sec. 2, line 96; 5cedd853): nu etabar^2 = -g/2 and nu/etabar^2 = -v/2 with v = g - 4h + 4s. At this edge (h, s)
     converge with v finite and non-zero, so etabar^2 -> 0 and nu ~ etabar^2 -> 0 together (g ~ etabar^4): the
     first-order flux-surface ellipses (X1 ~ etabar cos, Y1 ~ (1/etabar)(sin + sigma cos)) become infinitely elongated
     while iota(0) approaches the resonance N/M. Is the jet's pole the near-axis expansion's dependence on 1/etabar
     (orders 1 and 2 in g = 2 and 4 in 1/etabar^2)? Does the dichotomy have a near-axis meaning? The reading of a bare
     jet's mu as a transform is an interpretation (5cedd853, Notes); say where it holds.
2. **Why F1..F4 = O(g).** Find the mechanism, by hand if possible, with checks. Leads, none tested:
   - M63's rank-7 minor (2240 h s)(6720 h)(336 . 13440 g s);
   - the factor W^2 in M64's (1);
   - M63 Sec. 5's reading of F_i as axis derivatives of z-free conditions.
   Is it true on the whole stage-9 cover's bounded limits at g = 0 (the referee's three cover branches say yes for
   F1..F4, `swarm/M81/review/ref81_gscan.txt`), i.e. F1..F4 in (I : g^inf) + (g) at the ideal level? The check's
   Singular saturation at (h0, s0) = (7, 3) mod 65521 did not finish in 1600 s (`prior/g0_limit.py`, unfinished).
3. **The dichotomy.** Why does F5 survive exactly on the pole-2 branches?
   - A candidate: on E_T ⊂ H one combination of F1..F5 vanishes identically (M65 Sec. 4.4). If its F5-coefficient
     stays non-zero at the limit, F5 must vanish with F1..F4.
   - Then why does that fail on pole-2 branches?
   - Is the pole order a property of the limit point, and is there a parameter-level description of the two classes?
     The check found none: v -> 0 occurs in both.
4. **The rescaled system.** What are the limits of the rescaled rows:
   - on pole-1 branches: F/g;
   - on pole-2 branches: (F1/g, ..., F4/g, F5)?
   Is there a structural reason they cannot vanish together at a limit point? Then near-failures of (i) could not
   concentrate at the edge. Or is the edge a place where (i), suitably rescaled, degenerates the way Fable's field
   does at h = k = 0 (`rounds/R10/panel/answer_fable.md` Sec. 5; also W = 0)?

**Side questions (after the main one, as far as they help the explanation):**
5. **The bulk trend.** U28's population fit ("N ~ g^2/|h|") is not an edge order. In the bulk, 0.03 < |g| < 30, the
   median of N falls 1.5-2 decades per decade of |g|, as it does on the cover off E_T (`swarm/M81/gscan.txt`), and
   the |h| exponent is not stable (`PRIOR_ART.md` (d)). Say what this trend is (the size of CORE10's point, its
   normalisation, the dilation (h, k, g, s) of M60's chart) or that it is not a law. Do not spend long on it.
6. **The edge s -> 0 with the same method.** Rows there are bimodal, order 0 or 1 (`prior/gedge_mine_cl.txt`). M92
   found bounded E_A ends and escaping ends there. Do the two classes match? Leave h -> 0 to M95, which owns h0 = 0.
   M95's check (`swarm/M95/PRIOR_ART.md` Sec. 2) is the jet side of this edge: each of the (ii-a) jets on s0 = 0 is
   the s0 -> 0 limit of exactly one of the 536 sheets (338 of them), and all 536 sheets escape as h0 -> 0 (the C0 jets
   are their limits). Its heuristic lead: the h0 -> 0 escape may be where U28's 1/|h| comes from (side question 5).
   Parameter infinity is M87's B3 and I76: only if your method applies directly.

## What is known (pointers)

- **Container and real points:** 30948700, dd5bb762, b439afee, 9afce359; K66, K88.
- **The arcs:**
  - `swarm/M81/result.md` Sec. 3-4, `REVIEW.md` verdicts 6-7, C4.
  - Cluster arcs: `swarm/M81/scratch/cl/arcs_all_sd0.jsonl` (785 MB, git-ignored, on the workstation; stream it, as
    `swarm/M81/review/ref81_arcs_cl.py` and `swarm/M94/prior/gedge_mine.py` do).
  - rho_i is signed: take |rho_i|.
- **The five functionals and the cokernel:** f306189d, c6e4bc52; `swarm/M63/result.md` Sec. 4-5. H and the vanishing
  combination: `swarm/M65/result.md` Sec. 4.4.
- **The gauge:** `swarm/M64/result.md` Sec. 1.1. (AX0) and the zero of g: `swarm/M34/theorem.md` Sec. 0-2, ea4faafd,
  6aa2ca0d, `swarm/M48/REVIEW.md` verdicts 8-10.
- **Tools:**
  - re-tracking: `swarm/M81/arcs.py` (`track(..., collect=)`, `M81_STOPDELL=0` for the cluster arcs);
  - the lift to the full jet: `swarm/M79/review/ref_et56.py` Model56, as in `swarm/M92/prior/ea_jetsize.py` and
    `swarm/M94/prior/gedge_jet.py`;
  - CORE10's rows: `swarm/M81/c10.py`, `c10f.py`;
  - certified points: `swarm/M81/refine.py` chain, arb.
- **Pitfalls:** "Reading jets" and "Numerics" in `knowledge/INDEX.md`. A large root is not an escaping root unless
  followed (K47). Float64 rows below about 1e-14 of f_abs are noise (M81 Sec. 5). Leading-order systems of a decided
  object say nothing at its edges (K86).

## What is wanted

- A written explanation of the edge g -> 0 (questions 1-4) in `result.md` and, where something is proved, in
  `theorem.md`. Each claim carries its level: proved, exact, CLAIM, numerical with its precision, or heuristic.
- The best target is a leading-order statement at the edge that is proved, or exact on the model. For example:
  "along a branch of E_T with bounded line-model point the jet has a pole of order 1 or 2, F1..F4 = g G_i + O(g^2),
  and F5 -> F5^0 with F5^0 = 0 iff ...".
- Back it with checks at certified points in arb (M81's chain), and with one ideal-level check mod p at one (h, s)
  if a formulation fits.
- An honest note on what the edge says about near-failures of (i) in D_ell.
- The section "What this says about the structure", the observations you could not explain, and new ideas, as
  `rules/LANE.md` item 7 asks.

## What we learn

- **If it works:**
  - M81's "near-failures at g -> 0" are understood as a property of the gauge u = N/W at a zero of W, with an explicit
    rescaled system near the edge.
  - Route B's bound away from the edges gets its right normalisation (rows over g near the edge, on the right class).
  - Any boundary analysis at g0 -> 0 (M87's B2) gets its leading orders.
  - The link between (AX) at g -> 0 and (AX0) is made precise.
- **If it fails:** the dichotomy enters the ledger as an observed regularity with 70 arcs behind it, and we know that
  the edge needs ideal-level work.

## Standards

`rules/COMMON.md` and `rules/LANE.md`. Every computation runs through `swarm/sw run M94 ...`. A decisive claim is
cross-checked by a second, independent route (for example the jet model against the line model, or arb against
float64). Numerical orders need at least two decades of g and resolved rows (arb where float64 is at its floor).

## Resources

- Cores 8-11.
- 3 GB per run by default. More with `SW_MEM_GB`, one heavy run at a time, within the shared cap
  (`rules/COMMON.md`, Setup).
- Cluster requests (`rules/LANE.md`, Cluster requests) are welcome for ideal-level runs, such as the saturation of
  CORE10's cover over a g0-line at several (h0, s0).
- No time limit. Do not work on M93's question (lifting mod-p UNITs) or on M95's (closure at singular fibres, h0 = 0).

## Model

Fable (an explanatory lane; `rules/ORCH.md`, "Models"); Opus as the fallback. Effort xhigh.

## Required reading

- `swarm/M94/PRIOR_ART.md` and `swarm/M94/prior/*.txt`.
- `rounds/R11/IDEAS.md` I56, U28.
- `swarm/M81/result.md` Sec. 1-4, 8-9.
- `swarm/M81/REVIEW.md` verdicts 6-7, Errors 3, C4.
- `swarm/M81/review/ref81_gscan.txt`.
- `swarm/M65/result.md` Sec. 4.
- `swarm/M63/result.md` Sec. 4-5.
- `swarm/M64/result.md` Sec. 1.1.
- `swarm/M34/theorem.md` Sec. 0-2.
- `swarm/M92/PRIOR_ART.md`.
- Facts 30948700, dd5bb762, f306189d, c6e4bc52, b439afee, ea4faafd, 6aa2ca0d.
- K45, K46, K47, K66, K71, K86, K88.
