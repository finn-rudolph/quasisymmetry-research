Last updated 2026-11-26 08:28 by the prior-art checker of M93 (Claude Opus 5.5)

# M93: the price of lifting (AX)(i)'s three-parameter mod-p UNIT (M88/W11ALL) to characteristic 0

**Kind: awaits the user's choice.**
- Recommended: a target lane (pricing), with the deliverables and the stop below.
- An exploration lane on the same questions works too.
- The smaller exact alternative is the line lift. Its brief is a variant at the end.

**When:** after the cluster gate of `PRIOR_ART.md` Sec. 7 passes, i.e. at least one order >= 3 unit with three
parameters answers on a node mod p. If none does, the lift is walled by size and this lane is not launched.

**Model:** Fable, effort xhigh (Opus as the fallback). **Cores:** the orchestrator's block. **No time limit.**

Rules: `rules/COMMON.md`, `rules/LANE.md`. Read `swarm/M93/PRIOR_ART.md` first, then `swarm/M93/prior/README.txt`.

## The question

M88's W11ALL gives `[1]` mod 65521 for M60's stage-11 core with h0, g0, s0 symbolic and h0 g0 s0 inverted (CLAIM, one
prime; 65519 due 26 Nov about 13:30; no cluster-result check yet).

**What would it cost to lift that UNIT to characteristic 0, and is it worth starting?** The lifted statement is: the
core, equivalently qexp's raw stage-11 rows, generates (1) in Q[h0^+-1, g0^+-1, s0^+-1][x].

The route is K84's thick-boundary transfer at the one prime 65521 (facts cec55bc5, 2e47fe33, 0ccb5a02, 0a191581):
- every characteristic-0 zero over the torus reduces, at every place above p, to a boundary point of some chart;
- (T1) holds there automatically, because the UNIT holds on the whole torus mod p;
- the content is (T2), the p-torsion-freeness of each thick boundary I + theta^k, which needs data over Q with the
  parameters as ring variables.

This lane does not prove the lift. It makes the list of what the lift needs, prices each piece, and does the one
characteristic-0 piece that decides whether the rest is credible.

## What is known (pointers; do not redo)

- **The first test** (`PRIOR_ART.md` Sec. 4; logs `swarm/M93/prior/runs/`; mod 65521, CLAIM):
  - **The boundary at infinity is never empty.** No positive weighting empties the boundary of a fibre (57781
    vectors). In P(1; 2,1,3,2,2) it is a curve with 5-6 components per fibre.
  - **(T1) orders at infinity:** 1 in chart nr3, 3 in charts s1v, nr2, ni2, 8 in chart ni3 (the vertex where all
    components meet). They are uniform along the calibration line (D = 1).
  - **Parameter edges at finite core coordinates:**
    - s0 -> 0: a quadric hypersurface plus a 3-fold, k = 8;
    - h0 -> 0: two hypersurfaces plus a 3-fold, k = 4;
    - g0 -> 0: a 2-plane, k = 3;
    - each parameter -> infinity alone: empty.
  - **Units with all three parameters symbolic:**
    - chart nr3 (k = 1): a 24-element basis in 12 s, and (T1f) with D = 1 on the whole torus;
    - every unit of order >= 3 tested (charts s1v, nr2, ni2; the g0- and s0-edges): over 3.5 GB within 1-4 min;
    - the order-3 unit nr2 on the plane h0 = 3: 61 elements in 5.5 s.
- **The tools:** Lemma V/V', Corollary T, Lemma C/C' (certificates D), Lemma G'' (bases over Q with the parameters as
  variables), Lemma E/E', Lemma R with lengths (Theorem L), Propositions K and V.
  - `swarm/M83/theorem.md` Sec. 2-4, 8-9; `swarm/M85/theorem.md` Sec. 1-4; `swarm/M86/theorem.md` Sec. 1-4.
  - Reconstruction and verification scripts: `swarm/M83/work/trecon.py`, `rows_full.py`, `t1cert.py`; M85/M86
    `work/`.
  - Measured costs on (ii-a)'s line: K84 "Scope".
- **The core:** M60's tools (`exp60.py`, `core60.py`, `spec60.py`, `ms60.py`) and M88's generator
  `swarm/M88/cluster/gen3.sh`.
  - `core60.py` works mod p only. M60's three-parameter stage-11 core has never been built over Q; CORE10 (stage 10)
    has (M50, M62).
  - The raw rows over Q are qexp's export, `raw_L11_sss.json` (72-100 s).
- **The edges in raw coordinates:**
  - s0 -> 0 is the symmetric family L: 5dcb6653 (exact), Gamma11 finite (a43ac028), escape with a2..a5 lowest open
    (K78).
  - Parameter infinity carries Fable's field at h = k = 0 (M87, B3; unrefereed), reached in M60's dilation chart
    s0 = 1 (`swarm/M60/result.md` Sec. 4).
  - h0 = 0 is ET0's plane (M88 T2, running).

## What is wanted

1. **The inventory of units.** One compactification of (core unknowns) x (parameter torus) over Z_(p), and a list of
   its boundary pieces, each with its theta and order k:
   - x-infinity: the charts of P(1; 2,1,3,2,2), with the ni3-vertex resolved by a weighted blow-up (Lemma V', the
     transversal Newton data, as in M83 Sec. 8-9);
   - the parameter edges h0, g0, s0 -> 0. Decide whether core or raw coordinates give the smaller boundary there; the
     core degenerates on the s0- and h0-edges;
   - parameter infinity, in the dilation chart, where B3 lives;
   - the corners: edge x x-infinity, edge x edge, parameter infinity x x-infinity.

   Per unit:
   - (T1f) mod 65521 with all parameters symbolic: D = 1, or the certificate D and its zero set;
   - the dimension of the boundary piece over the base;
   - the covering argument in outline (which valuation patterns land where, as M83's Lemma V chain). A full proof of
     the covering is not required.
2. **The mod-p size of every unit with three parameters.**
   - The DRL basis of Jbar + theta^(k+1): time, memory, number of elements, degrees in the parameters.
   - Locally where it fits, the rest on the cluster.
   - Reuse `swarm/M93/prior/unit3.py` and `unitedge.py`, extended to the blow-up charts and corners.
3. **One (T2f) over Q with three parameters, for the order-1 unit nr3.** Either way, report bits, primes, times and
   memory.
   - First the Q-core, or a Z_(p)-model whose reduction is the mod-p core. Either: core60's elimination over Q with
     the same pivots; or the core at enough primes plus CRT and rational reconstruction, checked against the raw rows
     over Q.
   - Then Lemma G'': reconstruct the reduced basis of I + tau (+ the guard) with h0, g0, s0 as ring variables from
     msolve bases at many primes (M83's `trecon.py`), verify it in Singular over Q ((G'1)-(G'3),
     `qslib.singular.check_basis`), and match its leading ideal at 65521.
   - If Lemma G'' is out of reach, Lemma R / Theorem L instead: the basis over Q(h0, g0, s0) for the dominating
     associated primes, plus the vertical primes mod p.
4. **For one unit of order >= 3** (the cheapest of charts s1v, nr2, ni2 or the g0-edge): its mod-p basis with three
   parameters on the cluster, and an assessment of which (T2) route is credible for it, with a measurement where
   possible:
   - Lemma G'' at k;
   - a blow-up to order 1;
   - Lemma R at its associated primes;
   - Proposition V.
5. **The price and the decision, in `result.md`:**
   - the number of units;
   - the cost per unit, mod p and over Q;
   - the prerequisites (the Q-core; W11ALL's check; ET0 and its own lift for h0 = 0);
   - a go or no-go for a target lane that lifts W11ALL;
   - the smallest piece of (i) over Q the route reaches at an acceptable price: a line, a plane, a region of the
     torus, or all of it.

## Stop criterion

Stop when items 1-5 are written. Stop earlier if a unit is shown out of reach by every (T2) route above (with its size
and the reason): that unit, priced, is then the answer.

A local limit (memory, time) is an unfinished run, never a result: send it to the cluster.

## What we learn

**If it works:**
- the lift is priced unit by unit, with one characteristic-0 unit done over three parameters;
- the user decides on numbers whether (i) over Q by one prime is a programme worth running;
- the inventory doubles as Route C's edge list in mixed characteristic.

**If it fails:**
- (i) stays CLAIM mod p by this route, and the reason is recorded: size at the third parameter, units named;
- the (ii-a) plane programme learns the same lesson one parameter earlier.

## Cluster requests

Write them in `swarm/M93/cluster/README.md` and ask through `swarm/sw ask` (`rules/LANE.md`). The brief does not ration
them. Expected:
- mod-p bases of the order >= 3 units with three parameters: 16-32 cores, up to 380 GB, msolve master with
  OMP_WAIT_POLICY=PASSIVE, the checkpointing driver for long runs (K81, K82, K89);
- one reconstruction array for the order-1 unit: 30-100 primes, minutes each;
- one Singular verification over Q: hours.

Generate inputs on the cluster with a hash-checked generator, as M88's `gen3.sh` does.

## Standards

- `rules/COMMON.md` (evidence words; decisive claims cross-checked; `swarm/sw run` for every computation; at most 3 GB
  by default).
- Inputs written by `qslib.msolve.write_input` and linted; answers read by `qslib.msolve`.
- Singular through `qslib.singular.run`.
- A lemma is proved only with a written proof. Every mod-p statement is a CLAIM at its prime and point or family.
- Record every unit's input sha256.
- One prime: everything closes at 65521; 65519 does not cover what 65521 leaves open.
- Report failures as plainly as successes.

## Required reading

- `swarm/M93/PRIOR_ART.md` (Sec. 1, 4, 7) and `swarm/M93/prior/`.
- K84, K86, K53, K70, K63, K57; the pitfalls in `knowledge/INDEX.md`.
- Facts cec55bc5, 2e47fe33, 0ccb5a02, 0a191581, 8da8c3b8, 7ec0b7a5, 5dcb6653, a43ac028, 30948700, 4fdfb117.
- `swarm/M83/theorem.md` Sec. 2-4, 8-9; `swarm/M83/result.md` Sec. 1-2.
- `swarm/M85/theorem.md` Sec. 1-4; `swarm/M85/REVIEW.md` Open ends 3-4.
- `swarm/M86/theorem.md` Sec. 1-4; `swarm/M86/result.md` Sec. 0-2.
- `swarm/M87/PRIOR_ART.md`, `REVIEW.md`.
- `swarm/M88/cluster/README.md` (T3) and `gen3.sh`; `swarm/M60/result.md` Sec. 4.
- `rounds/R10/STRATEGY_i.md` Sec. 4, 9 T1.

## Variant: the line lift (if the user prefers an exact result to a price)

Lift the calibration line (h0, g0, s0) = (3, 2t - 7, 2 + 11t) at stage 11 to Q by M83-M86's route: (i) exact on that
line off g0 s0 = 0. The units are:
- the five x-infinity charts (orders 1, 3, 3, 3, 8; D = 1 along the line), with the ni3-vertex resolved;
- the s0-point t = -2/11 (k = 8, dim 4 in core coordinates; use raw coordinates if smaller);
- the g0-point t = 7/2 (k = 3);
- t = infinity (empty at finite coordinates);
- the corners.

Every unit is seconds mod p. (T2f) is a basis over Q with t a variable per unit. Stop when every unit is closed (CLAIM
at 65521 for the mod-p halves), or at the unit that resists.

Same model, standards and reading. Expected: one or two lanes, about 50 %. The payoff is the first exact (i)
statement beyond p0. It decides no region of D_ell.
