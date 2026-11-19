Last updated 2026-11-19 08:56 by M51 (Claude Opus 5.5)

# M51 result: (AX)(i) at stage 10 for all (h0, g0, s0) mod p from CORE10 — gate failed

Brief: `MISSION.md` (with `PRIOR_ART.md`). Log: `NOTES.md`. All runs: `runs/results.jsonl` (one JSON line per run),
`runs/queue1.txt`. Evidence words as in `rules/COMMON.md`. Everything mod p is a CLAIM.

## 1. Summary

- **The brief's gate failed.** No plane is decided locally in 3 GB, in any formulation tried. So there is **no cluster
  request** (brief: stop at a failed gate; PRIOR_ART: request the full system only after a plane is decided).
  - Chart B (core + Q) on the plane h0 = 3, (g0, s0) symbolic: msolve crashes at the 3 GB address-space limit at F4
    degree 14 (matrix 108550 x 175113 after 194 s; with `-m 300` the same wall after 507 s).
  - The unsplit core crashes at 3 GB already on a coordinate line (h-line (t, -7, 2), F4 degree 16, 276 s), where
    chart B takes 7 s.
  - The guard locus h0 = 0, (g0, s0) symbolic (41 equations in 12 unknowns): 3 GB wall at F4 degree 12, with and
    without `-m 300` (160 s, 717 s).
- **(AX)(i) at stage 10 for all parameters stays open**, also on h0 = 0. Nothing here contradicts it. What was decided
  is one line: (h0, g0) = (1, -2), all s0 != 0, mod 65521 and 65519, with CORE10 and with M50's core (CLAIM).
- **Controls.** A planted point is found (NON-UNIT, vdim 1). The heavier controls of the brief (stage-9 core plus one
  or two stage-10 polynomials; the stage-9 curve on h0 = 0) were not run: they only calibrate a plane or h0 = 0 run,
  and none of those fit.
- **Cost profile** (65521, 4 threads, `-l 44`): chart B decides the coordinate lines tested in 3-9 s (F4 degree 12-16) but
  a generic line needs F4 degree 21 (139.5 s, 1.5 GB, matrix 394596 x 396332). The total parameter degree, not the
  number of parameters, drives the cost. For comparison, M47's chart-B plane of (AX_p)(ii-a) on the cluster: no
  answer in 10000 s at 71 GB, F4 degree 16 (ORCH, bulletin 08:29).
- **Structure of CORE10** (exact or CLAIM as marked in Sec. 2): of the 14 stage-10 polynomials, 7 are generically
  in the stage-9 ideal (3 of them exactly: core[14] = (2h0 - g0) core[2], core[13] = core[0] - 4 m L core[2],
  core[18] = c core[4] + c' h0^2 g0 s0 core[3]); the other 7 have rank 5 modulo I_9, and core[17] (the largest)
  carries the 5th direction. Dropping the redundant ones does not lower the F4 degree.

## 2. Results

| # | Statement | Evidence | Files |
|---|---|---|---|
| 1 | Gate: plane h0 = 3, chart B, 3 GB: NO ANSWER (degree-14 wall, +- `-m 300`); unsplit core on the h-line: NO ANSWER (degree 16); h0 = 0: NO ANSWER (degree 12, +- `-m 300`) | measured | `runs/results.jsonl` (tags pl_h3_B, pl_h3_B_m300, hl_core, h0_L10, h0_L10_m300) |
| 2 | Chart B (Q = 0 part) is `[1]` on the lines (t, -7, 2), (3, t, 2), (3, -7, t), (1, -2, t), (3+5t, -7+2t, 2+11t) mod 65521 | CLAIM (one prime; slices) | `runs/results.jsonl` |
| 3 | **Line (h0, g0) = (1, -2), all s0 != 0: no stage-10 jet** (unsplit core + guard `[1]`, `-m 300`): 65521 102 s, 65519 92 s (674 MB, F4 degree 14); M50's independent core (guard x (8h0 - g0)) `[1]` at 65521 (92 s, top matrix 45405 x 49979 against 45407 x 49979) | CLAIM (two primes, two engines; one line) | `runs/queue1.txt` |
| 3a | Chart B on the lines (3, t, 2) and (t, -7, 2): `[1]` at 65521 and 65519 for CORE10 and for M50's core (4-27 s); Singular `std` (text written from flint, not qslib) on chart B of the line (1, -2, t): `[1]` in 41 s | CLAIM (two primes, two engines, two solvers; slices) | `runs/queue1.txt` |
| 3b | Positive control: a planted random point in chart B of the line (1, -2, t) (exact linear algebra): NON-UNIT, vdim 1 (the planted point) | measured | `runs/queue1.txt` (sl_B_plant1) |
| 4 | Redundancy, polynomial identities over Z: core[14] = (2h0 - g0) core[2]; core[0] - core[13] = 4 m L core[2] (m a monomial, L 4 terms); lc(core[4]) core[18] - lc(core[18]) core[4] = 4106223616000 h0^2 g0 s0 core[3] (the last one found by the prior-art check) | exact (flint) | `NOTES.md` |
| 5 | Modulo I_9 at random parameter points (Singular std/reduce, 65521): core[7, 10, 11, 13, 14, 16, 18] reduce to 0; core[5, 6, 8, 9, 12, 15, 17] have rank 1 each, together rank 5 (as M50), {5, 6, 8, 9, 12, 15} rank 4 | CLAIM (2 random points, one prime) | `rank10.py` |
| 6 | Chart B with only {core 0-4, 5, 6, 8, 9} is `[1]` on the random line (229 s; the same top matrix as the full core) | CLAIM | `runs/results.jsonl` (rl_B_S4) |
| 7 | h0 = 0: nr3..nr6, ni4..ni6 enter linearly with coefficients (nr2 + c) g0^a s0^b, c in {1/24, 1/32, 1/28, 1/36, 3/104} | exact mod 65521 (rational reconstruction) | `h0lin.py` |

## 3. What failed (DEAD, with scope)

All at 65521, `swarm/sw run` (3 GB address space, cores 8-11, 4 threads), msolve 0.11 `-g 2 -l 44`:
- **Direct F4 on CORE10 for a plane or more**: chart B on h0 = 3 (degree-14 wall); `-m 300` only delays the wall.
  Scope: 3 GB locally; the cluster was not tried (failed gate). The unsplit core (or chart AN) is worse: it fails on a
  coordinate line.
- **Subsets** (rank-4 subset {0-4, 5, 6, 8, 9}): same F4 degree (21) and top matrix on the random line, 229 s against
  140 s. The redundant polynomials do not cause the cost.
- **Partial elimination** from the raw export (`pcore.py`, qslib lin_elim mod p): the default order gives another core
  (s2v eliminated with pivot 256 h0 s0, ni3 kept; 24 polys, degrees 12-28): random line 200 s, degree 21. Keeping the
  stage-10 unknowns nr7, a7v, s6v: degrees up to 30, an extra non-monomial guard h0 + 57331 g0 + s0, 297 s. No gain.
- **Chart B with s1v substituted** (Bsub, Q = 0 solved for s1v = A/(4 h0)): random line UNIT in 205 s, 2.2 GB, F4
  degree 23 (chart B: 140 s, degree 21). Worse.
- **Sign-symmetry charts** (divide the odd variables by h0, g0 or s0; u = its square, K55): total degrees RISE
  (CORE10: 27 -> 32-38; h0 = 0 core: 20 -> 23-26). Not run.
- **nr2 charts on h0 = 0** (K43 type: nr2 treated as a parameter, pivots (nr2 + c) g0^a s0^b): chart A becomes 25
  polys in s1v, ni2, ni3 + (nr2, g0, s0) with degrees up to 47 and 488k terms (14 MB), plus a non-linear guard
  g0^2 s0 + 2 g0 s0^2 - 2 g0 nr2 + 96 s0 nr2 + 4 s0. Not run.

## 4. Covered loci

Not decided here. For the record (brief): the 18 pivots of CORE10 are constants times h0^a g0^b s0^c, so a `[1]` of
core + guard h0 g0 s0 would cover s0 = -2h0, 8h0 = g0 and 16h0 + g0 = 0 automatically; only h0 = 0 needs its own
core (g0 = 0 is excluded by the hypothesis W(0) = 2g != 0, s0 = 0 is part (ii)).

## 5. Open ends and recommendations

- **K18 applies.** A plane of this core is out of local reach and, judging from M47's cluster plane (71 GB, no answer
  in 10000 s at degree 16), probably expensive on the cluster too; the full 3-parameter unsplit core would be larger
  again. A cluster job for the full system is not recommended without a reformulation.
- **Leads for a structural lane** (all from this lane's measurements):
  - the stage-10 content is 5 functions on the degree-536 cover X9 -> A^3 (Sec. 2, #5); 7 of the 14 stage-10
    polynomials are stage-9 consequences, 3 of them exactly;
  - core[14] = (2h0 - g0) core[2] and core[0] - core[13] = 4 m L core[2] exactly: the s2v-linear part of the core is
    smaller than it looks (s2v enters linearly in core[0, 2, 3, 7, 8, 13, 14] with coefficients 32 h0 g0 s0 x
    {59, 15, 159, 235, 216, 59, 2 x 15} terms, `runs/struct2.txt`);
  - chart B (Q = 0) is cheap on lines, the part Q != 0 is the bottleneck (as for M48's (AX0)(i): chart AN still
    running on the cluster after 2.5 h);
  - h0 = 0 has special values nr2 = -1/24, -1/32, -1/28, -1/36, -3/104 where linear unknowns lose their pivots.
- **If the orchestrator wants a cluster calibration anyway**: chart B on the plane h0 = 3 (`ms51.py --at h0=3 --chart B
  --write 1` writes the 2.2 MB input; msolve `-g 2 -l 44`), and the h0 = 0 core (`h0core.py --write 1`, 1.5 MB). Not
  requested (brief).

## 6. Tools (all in this directory)

- `ms51.py`: CORE10 (via `m46lib.load_core`, hash-checked) or M50's core (`--src m50`) mod p; charts core / B / AN /
  Bsub / s9; parameter substitution (`--at "h0=3,g0=t"`); subsets (`--keep`, `--drop`); planted-point control
  (`--plant N`); Singular leg (`--singular 1`, text written from flint, not qslib); msolve through `qslib.msolve`.
- `h0core.py`: h0 = 0 core from M31's export (`--src m31`, as M41's census) or M50's symbolic e50 export
  (`--src m50`, written but not run: the M31 route already hit the 3 GB wall), lin_elim with (g0, s0) pivots, msolve
  or Singular.
- `pcore.py` (partial cores), `h0nr2.py` (nr2 charts on h0 = 0), `h0chart.py` (sign charts on h0 = 0), `h0lin.py`,
  `struct1.py`, `struct2.py`, `rank10.py` (rank modulo I_9 by Singular), `queue1.sh`.
