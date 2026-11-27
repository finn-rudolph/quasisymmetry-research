Last updated 2026-11-27 12:06 by the prior-art check of X49 (Claude Opus 5.5)

# X49: the remaining strata of (AX0)(i)'s one-prime lift at 65521 (R11 I107), gated

You are lane X49 (Codex). Rules: `rules/COMMON.md`, `rules/LANE.md`.

- Model: Astra (Codex), effort xhigh (proposed; the user chooses).
- Kind: **structural lane with a gate.** Stage A decides whether the full lift is worth pursuing.
- Cores 4-7 (`swarm/.state/X49.cores`), 3 GB per process. `SW_MEM_GB` up to 6 for one run at a time, when
  `free -g` allows. At most two heavy processes at once: the workstation is shared.
- No time limit. The stop rule is below.

Read `PRIOR_ART.md` first. Its first tests changed the question:
- C_13 is not a stratum of the lift.
- The g1-edge has T1 at order 3 everywhere.
- The corners are re-posed in raw coordinates.

Build on its scripts in `prior/` (`prior/README.txt`); do not redo them.

## Working style

- Think as long as the problem needs. **Structure first:** an identity, a valuation argument or a better chart that
  decides a point beats a larger computation (`rules/LANE.md`, "Cluster requests").
- Create `NOTES.md` at once, with a status line at its top. Write results (file, evidence word) and dead ends into it
  as they come. A successor must be able to continue from `MISSION.md` and `NOTES.md` alone.
- After each notable result: `swarm/sw sync X49 <TAG> "<one line>"`.
- Every computation goes through `swarm/sw run X49 ...`:
  - msolve through `qslib.msolve.run_msolve`, Singular through `qslib.singular.run`;
  - large inputs, logs and answers go to `scratch/`;
  - commit generators, commands, sha256 and small result files (`.txt`).
- Import from other lanes by path; never write into their directories. Useful code:
  - X47: the exact core `swarm/X47/scratch/coreq.pkl` and the mod-p core `corep.pkl` (rebuild with
    `swarm/M107/prior/core107.py` and `coreq107.py` if absent); `gcone.py`, `gsecond.py`, `gthird.py` (the sheet,
    V, the second-order equations); `goff.py`, `greduce.py` (the z-unit chart); `h24graph.py` (the graph argument);
    `faces.py`, `triple.py`, `mixed.py`, `hscorner.py`, `hszfan.py` (the fans);
  - M48's `j48.py` (`build_raw`: the raw model before the parameter pivots);
  - M107's `unit107.py`, `recon107.py`, `verify107.py`;
  - X45's `audit.py`, `rank.py` (the affine-chain method);
  - this check's `prior/rawcorner49.py`, `prior/rawjac49.py`, `prior/struct49.py`.
- Do not edit X47's, X48's or X43's files. X48 is running on the same sheet in another model (below): read its files
  and the bulletin, never write them.
- Cluster: as `rules/LANE.md`, "Cluster requests" says. Use it to choose a direction or to settle what must be
  computed, after looking for structure. For an msolve run with two or more symbolic quantities, give the weights
  of `rules/CLUSTER.md`, "Weights" (guard weight g = 4 by default; line check before a request of 128G or more; for a
  run that decides a statement, try g = 16 on the line too). Use exact `-l 2` where you read a non-unit answer
  (bases, dimensions), and `-l 44` where a `[1]` is expected.

## The question

**The task.** Close the open strata of X47's one-prime lift of (AX0)(i)'s piece A at p = 65521 (d4dedf66). Piece A is
M48's 17-row core of model J, h s g1 != 0, unknowns x = k3v1, z = k3v3, w = k4v4. With the integral torus (UNIT,
CLAIM) and piece B (23824c47), this proves (AX0)(i) over Q, hence Theorem A0 (881d8f5d). The open strata:
- the bounded g1-edge (h, s units), at normal rank drop and with z a unit;
- the corners (h, s), (h, g1), (s, g1) and (h, s, g1);
- parameter poles;
- jet infinity with a nonunit parameter.

Price the whole; close what closes.

## What is known (details in `PRIOR_ART.md`)

- **Closed** (d4dedf66, ACCEPTED, exact at 65521): jet infinity over the torus; the bounded finite s-edge and h-edge;
  the rank-two part of the g1-edge sheet z = W = g1 = 0 (W = w - h^3 s), for every (h, s).
  - Their methods (K84): Proposition F with T2 by Lemma G'' or by graded pieces with complete-intersection top
    pieces; integral ratios at walls; the graph argument (unit Jacobian, Hensel); the second-order equations
    n = tV + t^2 E at a rank-two sheet.
- **The g1-edge.**
  - T1 holds at order 3 over the whole (h, s)-torus: g1^3 in Ibar + g1^4, D = 1 (`prior/runs/g1edge_k3.txt`).
  - A T2 basis (G'') is walled by size: 646 elements and 26 MB mod p.
  - Open:
    - Gamma_V = {V = 0}, the rank drop. It lies over C_V: 3 s (16 h^2 + 1) + 32 h^3 (h^2 + 1) = 0, a rational
      curve.
    - The finite set where all cross-product multipliers vanish.
    - The z-unit part. Its base has dimension at most 1, and h = 1, 2, 3 are empty (X47 `greduce.txt`,
      `goffprobe.txt`).
  - C_13 (M108) is covered by E_g where the rank is two.
  - **C_V is X48's D = 0** on the same sheet (e3_3 = 0, e4_4 = h^3 s) at (AX)(i)'s g0-edge in M40's model. There
    the stratum R = D = 0 is open (`swarm/X48/strata.md`). X48's drifting-base tests (common linear row, binary
    quadratic pencil, R2D0) are the template.
- **The corners.**
  - All 18 core pivots vanish at h = s = 0, so every core row lies in (h, s) and the core is fat there. That is why
    X47's first divisors survive every fan.
  - In the raw model (j48.build_raw, 20 unknowns, 76 rows with h, s symbolic):
    - At h = s = 0 with g1 a unit, the residues form an affine-linear sheet L (16 linear equations; x = z = w = 0).
    - At h = g1 = 0 with s a unit, likewise (z = w = 0).
    - At four random points of L the raw Jacobian has rank 17 of 18 normal coordinates, with kernel ds = 0 and
      dh != 0. To first order this is the smooth s = 0 family with h tangent.
  - The raw rows are affine in their top-level unknowns at levels 4-8.
  - Measured mod 65521 only, at random points (CLAIM): `prior/runs/rawcorner.txt`, `rawjac.txt`.
- **Poles and mixed.** X47's fans (CLAIM, unrerun) leave 44 occupied pole cones and 18 mixed fans with divisors.
  The two- and three-parameter mixed fans are not enumerated.

## What is wanted

**Stage A: the gate, the (h, s) corner in raw coordinates** (about 6 h of work at most; `theorem.md`).
- (A1) **Raw-integral part.** Valued zeros with every raw unknown integral, v(h), v(s) > 0, g1 a unit:
  - Prove L is the whole residue set over the g1-torus, exactly. Either the guarded raw face h = s = 0 with g1
    symbolic, or by an argument.
  - Find where on L the raw Jacobian drops rank: the 17-minors in the free coordinates, symbolically.
  - Show that the s = 0 raw family through L is an exact graph over Z_(p) with h as a coordinate. Either solve the
    17 normal coordinates as power series in h over Z_(p)[L], or use exact identities.
  - Then K84's graph argument gives s = 0, a contradiction.
  - Close or name the rank-drop loci on L.
- (A2) **Raw poles.** Use X45's chain:
  - order the levels;
  - show that the non-s-pivot unknowns of each level are integral when the lower levels are (unit minors at h = s = 0;
    check them exactly over Z_(p));
  - bound the first pole (v >= -v(s) for k_l v0) and list the charts by first pole level and order;
  - test each chart's residue system mod p.
- **Gate.**
  - **Pass**: A1 closes (with named exceptional loci closed or finite), and A2 reduces the raw poles to finitely many
    charts, each empty mod p, closed by a graph or Hensel argument, or a finite named test.
  - **Fail**: A1's family is not smooth on a positive-dimensional part of L, or A2's charts keep positive-dimensional
    residues after one further chain step.
  - Either way, record which mixed strata at this corner the raw analysis covers.

**Stage B: the bounded g1-edge** (`theorem.md`).
- (B1) **Gamma_V.**
  - Parametrise C_V by h. Solve V = 0 for x on it (exact over Q).
  - At a residue on Gamma_V, use the drifting-base second-order test: the base drift transverse to Gamma_V plus the
    normal size, as X48's R = D = 0 design.
  - Or use Proposition F with theta = g1, k = 3. T1 is known; T2 then comes from the g1-adic graded pieces
    R/(I + g1), ((I + g1^2) : g1), ((I + g1^3) : g1^2), localised at Gamma_V, by exact identities and residue height
    as X47's h-edge.
  - Prefer the route without T2.
- (B2) **The finite multiplier-zero set**: its points exactly (over a number field), then the same test.
- (B3) **The z-unit part**: locate its base first (it may be empty over the torus: X47 found h = 1, 2, 3 empty and no
  eliminant of degree up to 60). Then T1 at order 2 (gpure) with T2 by graded pieces, or a residue unit.
- (B4) Rerun X47's `faces.py`, `triple.py` and `mixed.py` (minutes) and record the hashes. Verdict 8 needs it before
  any fan closure is used.

**Stage C: only after a pass at A.**
- The (h, g1) corner (raw sheet z = w = 0, the g1-pivot unknowns free).
- Then (s, g1) and (h, s, g1).
- Then parameter poles: parameter charts at infinity; the balance v(s) + v(g1) = 4 v(h) suggests a weighted chart.
- Then the mixed strata not covered at A.
- Price each before you start it.

## What we learn

- **If A passes:** the corners have a uniform method: raw coordinates, a graph argument on the residue sheet, and a
  level chain for poles. The full lift becomes a finite, priced list, and Theorem A0 over Q is in reach. The same
  method applies to M93's lift of (AX)(i): X45's h-corner, s in m, parameter infinity.
- **If A fails:** the lift is open-ended at the corners with known tools. The lane still delivers the bounded
  g1-edge, which completes all bounded single-parameter edges at 65521. Theorem A0 then needs another route
  (I106's gated brief `swarm/M108/MISSION.md`, or a new idea). Say which.
- **B either way:** a closure on C_V gives X48 the method for R = D = 0, or takes it from X48.

## Required reading

`PRIOR_ART.md` Sec. 6 lists it in full. The core:
- X47's `result.md`, the `theorem.md` sections named there, and `REVIEW.md` verdicts 6-8 and 10;
- K84;
- facts d4dedf66, 2e47fe33 (Proposition F, Lemma C', Lemma G''), 0ccb5a02, 0a191581, 00066630;
- X45's `theorem.md`;
- X48's `strata.md` and the I105 sections of its `theorem.md`.

## Standards

- Evidence words of `rules/COMMON.md`. A `[1]` at one prime is a CLAIM. Identities that carry a characteristic-0
  step (the s = 0 graph over Z_(p), unit minors, graded-piece generators) must be exact over Q. Check them with a
  second engine or a written proof before they carry a closure.
- A decisive claim needs a cross-check by an independently written engine on at least one slice before the bulletin
  calls it closed (Singular against msolve; for the raw model, a second build, e.g. `coreq107.py`'s rows against
  the raw rows reduced by the 18 pivots).
- Mind K20: random points of L say nothing about special points. Every "everywhere on L" needs a symbolic minor
  ideal or an argument.
- Report unfinished runs as unfinished.

## Stop criterion

Stop when:
- stage A has a pass or fail verdict written in `theorem.md`, with its measurements; and
- stage B has each of B1-B4 closed, reduced to a named statement with its test run or requested, or out of reach
  with the reason and a price; and
- after a pass, stage C has its first stratum closed or priced, or your context is nearly used up.

Then write `result.md` and stop; new questions go to its Next steps. Do not start stage C after a fail.

## Foreseeable cluster requests (specify them in `cluster/README.md` only after the structural attempt)

- **The s = 0 raw face with h symbolic** (A1: the s = 0 family through L). It exceeded 2.5 GB locally.
  - msolve -g 2 exact (`-l 2`): 16 cores, 64-128G, a few hours.
  - Weights: guard weight 4. Two symbolic quantities (h and g1 with its guard): run the line check of
    `rules/CLUSTER.md` first.
- **Symbolic minor ideals on L or on Gamma_V**, if Singular does not finish locally: 4-8 cores, 32G, hours.
- Nothing else is foreseen. Do not request a G'' basis of the order-3 g1 thick ideal: it is walled by size.
