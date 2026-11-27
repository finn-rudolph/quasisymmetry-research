Last updated 2026-11-26 23:38 by the prior-art check of X46 (Claude Opus 5.5)

# X46 brief: the re-centring structure of (AX_p) with pressure (narrowed from R11 I102)

**Recommendation of the prior-art check: do not launch.** I102 asked whether M96's stratified Cramer rule carries
over to (AX_p) and localises its common zeros to a pressure container smaller than the parameter space, so that
Theorem A_p takes Theorem 1's container shape. A count shows that this is walled (`PRIOR_ART.md`, answer and Sec. 3):
- pressure adds only even unknowns (the profile tails);
- at the rule's stage (9) the container is dominant over all five parameters;
- at the deciding stage (11) it is expected empty, the same set as (i) itself.

The brief below is the only variant with a deliverable. Launch it only if the orchestrator wants the wall on proved
footing, the implication "(TR)^p_10 => (AX_p)(i) at stage 11", or a pressure odd engine. Odds that it changes the
price of A_p: below 5%.

Kind: structural, explanatory; Astra lane (Codex), launched with `swarm/ORCH/codex_lane.sh`. Cores 12-15.
Workstation only; no cluster job is foreseen.

## Question

For the pressure system at an axis-type crossing with stellarator symmetry (M35 `theorem.md` Sec. 0, 5; parameters
h0, g0, s0, p0, l0, with hh = h0 + c0/2 and c0 = p0 + l0):
1. **The odd sector.** Is the sigma-odd part of the pressure jet system vacuum's?
   - Same odd kernel coordinates per level and same odd conditions per stage, with the profiles entering only through
     even data (c0 in the 2-jet, the tails p_m, l_m).
   - Write the proof sketched in `PRIOR_ART.md` Sec. 3.1, or find where it fails.
2. **Lemma 1_p.** What is the velocity v^p = (P', s1') of the odd second-jet coordinates along the axis at an invariant
   jet with pressure (M40 Lemma 1 with the current curl B = -P u - l B)?
   - Does v_P + v_u = g s0 survive, perhaps with h -> hh?
   - If not, where does v^p vanish with s0 != 0?
3. **Theorem 2_p.** Does M40's Theorem 2 hold with pressure (stage L + 1 => v^p in Pi^p_L, by M37 Prop. T)? Hence
   state M40's Theorem 3 one stage up: "(R_A)^p_10 => (AX_p)(i) at stage 11", and "(TR)^p_10 => (R_A)^p_10".
4. **Optional: measure the odd ranks.** Only if 1-3 leave a count open:
   - Build a minimal odd-sector count (M100 `result.md` Sec. 5; dual numbers at random points of the coordinate space,
     as `swarm/M100/prior/counts.py` does for M40's model).
   - Measure rank C^p and rank M^p at stages 9-11 at generic pressure parameters, in vacuum (control: M100
     `PRIOR_ART.md` Sec. 2 table) and on hh = 0.
   - Check whether M96's Lemma 2 holds along the pressure free family, including the even idle direction that p3, l3
     add at stage 10. If it fails, that direction carries the profile correction terms of the identity.

Not wanted: a five-parameter Groebner campaign; the identity S v = L F at points as an end in itself (it localises
nothing, `PRIOR_ART.md` Sec. 3.3); any (AX)(i) or (AX0) work.

## What is known (pointers)

- **The vacuum mechanism.** 6cde18ab, 75e0c575, 2755f7f2; on s = 0 634ee970; on g = 0 53994033; one stage up 049269e1
  (M74: no identity, odd block 44 x 39, rank C10 = 33). Re-centring: ae63ff29, d23b8cb5, eaaacfba.
- **The pressure line system and its counts.**
  - 992e4afc, 5120c321, 190c9e49.
  - 028c727c (M100): (i) dominant up to stage 10, margin 6 at stage 11; (ii-a) margin 8; (ii-b) margin 1 after
    s1 = 0.
  - M47 Observation P: the pivots depend on (hh, g0) only.
- **This check's measurements** (`PRIOR_ART.md` Sec. 3.2; `prior/lk10.py`, `prior/*_65519.txt`; CLAIM). The stage-10
  obstruction space of (i) is:
  - 5 in vacuum;
  - 4 with pressure at fixed lower tails (p3, l3 absorb one);
  - 0 with the tails free (p1, l1, p2, l2 absorb the rest).

  The stage-11 obstruction space is 11 with pressure and 12 in vacuum.
- **The counting reason.** The vacuum rule's 2 x 2 shape needs a finite even cover and a square odd system at the
  same stage. In vacuum that is stage 9 only (M100 `PRIOR_ART.md` Sec. 3 item 2). With pressure the even cover is
  finite at stage 10, where the odd cokernel is between 7 and 11.

## What we learn

- **If it works** (1-3 proved):
  - the pressure jet structure at the crossing is pinned down;
  - "no container" becomes a proved count instead of a heuristic;
  - A_p gains a re-centring form at stage 11, (TR)^p_10 or (R_A)^p_10 => (i). It is not a cheaper computation, but it
    is the form any later structural attack on (i) with pressure would start from.
- **If it fails:**
  - If 1 fails (pressure adds odd unknowns), `PRIOR_ART.md` Sec. 3.3 must be redone. A smaller odd cokernel at stage
    10 (2 to 4) would reopen a container of positive dimension, and with it I102's payoff. Say so at once on the
    bulletin.
  - If 2 shows v^p = 0 at s0 != 0 on a codimension-2 locus, re-centring is silent there, and that locus is a new
    stratum for any A_p campaign.

## Required reading

`PRIOR_ART.md` (all; Sec. 6 lists the rest). In full:
- the facts 6cde18ab, 75e0c575, 049269e1, d23b8cb5, ae63ff29, 028c727c, 5120c321, 190c9e49, 992e4afc;
- `swarm/M96/theorem.md`;
- `swarm/M40/theorem.md` Sec. 0-3;
- `swarm/M35/theorem.md` Sec. 0-1, 4-5;
- `swarm/M100/PRIOR_ART.md` Sec. 2-3 and `swarm/M100/result.md` Sec. 2, 5;
- K71, K92 (`knowledge/`).

## Standards

`rules/COMMON.md` and `rules/LANE.md`:
- A proof is written in full in `swarm/X46/`. Every identity it rests on is checked by a script, exact over Q
  (sympy or python-flint), with a second, independent check of the key identity if the lane relies on it (K57).
- Counts at random points are CLAIM; their reading is heuristic.
- The vacuum limit P = l = 0 must reproduce M40's numbers: Lemma 1, and the ranks 26/28 and 33/35.

**Structure first.** This lane is explanatory. Before any computation larger than a few minutes, look for the identity,
the symbol argument or the count that decides the point by hand. Cluster requests follow `rules/LANE.md`, "Cluster
requests". None is expected here. If one is needed after you have looked for structure, write it; do not fit it into
the workstation's limits.

## Limits and end

Cores 12-15 (`swarm/sw run X46 ...`), at most one heavy process at a time. The workstation is shared (15 GB).

Deliverables:
- `theorem.md`, holding the proofs of items 1-3 (or the point where one fails);
- `result.md`, holding the count table of `PRIOR_ART.md` Sec. 3.3 re-derived from them, and item 4's ranks if run;
- a short section "What this says about A_p".

Stop when items 1-3 are answered, or when item 1 fails (report at once). Item 4 only if 1-3 leave a count open.
Expected 1-2 lane-days. No time limit otherwise (`rules/LANE.md`).
