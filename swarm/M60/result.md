Last updated 2026-11-19 20:49 by M60 (Claude Opus 5.5)

# M60 result: (AX)(i) at all parameters. A weighted order decides every line in seconds; no plane fits in 3 GB

Brief: `MISSION.md` (after `PRIOR_ART.md`). Log: `NOTES.md`. Every msolve run: `runs/results.jsonl` (one JSON line per
run) and its F4 log in `runs/logs/<tag>.txt`. Prior-art scripts and logs: `prior/`. Everything mod p is a CLAIM.
Setup: msolve 0.11 `-g 2 -l 44 -m 300`, 4 threads, cores 0-3, `ulimit -v` 3 GB, 65521 (65519 as second prime).

## 1. Summary

- **None of (R1), (R2), (R3) is reached. There is no cluster request**, because the brief allows one only after a
  plane is decided locally.
  - No parameter plane is decided at stage 11 in 3 GB, in eight formulations (Sec. 3). Every run ends at the 3 GB cap
    with ~14,000-42,000 pairs pending.
  - Stage 12 cannot be exported for a plane in 3 GB, over Q or mod p.
  - No reduction to two parameters and no lighter criterion was found.
- **New formulation: a weighted degree order** (Sec. 2). It changes the cost of lines, not of planes.
  - msolve has only DRL. It is run on the Kummer substitution x_j -> y_j^(w_j). Every polynomial then lies in the
    subring K[y^w] = K[x], and so does every S-polynomial and reduction. So this IS F4 in the weighted order
    (degree sum_j w_j e_j) on the original system. It is sound for unit tests: y -> y^w is onto over the algebraic
    closure, and the guard is substituted too.
  - The weights are chosen so that every unknown occurs in some weighted top form (`wsearch60.py`).
    - Plain DRL is degenerate at the top degree. On the plane h0 = 3 the top-degree forms involve only nr2 and the
      parameters. In the 3-parameter core they involve no unknown at all.
- **What the weighted order decides (CLAIM: 65521 and 65519, one writer; identical F4 profiles at both primes).**
  - Stage 11, every point of the line with h0 g0 s0 != 0 (3-parameter core specialised):
    - g-line (3, t, 2): 3.7 s;
    - s-line (3, -7, t): 1.7 s;
    - h-line (t, -7, 2): 6.9 s. PRIOR_ART: 257 s unweighted; my unweighted rerun 134 s.
    - **generic line (3+5t, -7+2t, 2+11t): 19 s, 212 MB**. PRIOR_ART: no answer, 3 GB cap at 437 s.
  - **Stage 10, unsplit core** (genuine stage-10 core, Sec. 4):
    - h-line (t, -7, 2): 12.9 s, 158 MB. Unweighted it died at 3 GB after 817 s (PRIOR_ART). M51's unsplit CORE10
      also failed on this line (K63).
    - generic line: 66 s, 206 MB.
    - M51's line (1, -2, t): 6.4 s (65521). It agrees with M51's `[1]`; M51 took 102 s.
  - So K63's "the unsplit core fails on a coordinate line" is a property of the DRL formulation, not of the system.
- **Structural findings** (Sec. 4): duplicates in the plane core; on the plane, every polynomial of degree <= 14 is
  linear in ni3; why stage 11 helps and stage 12 does not; the chart s0 = 1; the sign symmetry K55 in that chart.

## 2. Results

| # | Statement | Evidence | Files |
|---|---|---|---|
| 1 | Stage 11, weighted, unsplit core + guard h0 g0 s0. `[1]` on the lines (3,t,2), (3,-7,t), (t,-7,2) and (3+5t,-7+2t,2+11t): 3.7 / 1.7 / 6.9 / 19.0 s at both primes; peak 137-212 MB; F4 degree 12 / 14 / 17 / 22; top matrix <= 10495 x 15046. Weights: (s1v,nr2,nr3,ni2,ni3) = (1,1,3,1,4) / (2,1,3,2,4) / (2,1,3,2,4) / (3,2,4,3,5). Domain: all points of each line with h0 g0 s0 != 0. On (t,-7,2) and the generic line, the single point with h0 = 0 lies in the guard locus. | CLAIM (two primes, one writer) | `runs/logs/l11_*_w*.txt` |
| 2 | Stage 10, weighted, genuine stage-10 core (24 polys). `[1]` on (t,-7,2): 12.9 s and 13.0 s. On the generic line: 66.2 s and 68.6 s. On (1,-2,t): 6.4 s (65521; the M51 line). | CLAIM (two primes; (1,-2,t) one prime, agrees with M51) | `runs/logs/l10_*.txt` |
| 3 | Stage 11, h-line (t,-7,2), unweighted lin core: `[1]` 134 s, 1.3 GB, F4 degree 16, top matrix 86314 x 91120 (= PRIOR_ART). CORE10-order core: 340 s, 1.6 GB. Weighted (2,1,3,2,5): 10.0 s, 165 MB, top matrix 8612 x 12672. Physical weights (2,2,3,2,3): 68 s, 393 MB. | CLAIM (65521) | `runs/logs/hl11_*.txt` |
| 4 | Stage 12, h-line, lin core (76 polys): `[1]` in 122 s with the same F4 profile as stage 11. The stage-12 polynomials (degree >= 15) never enter. | measured | `runs/logs/hl12_lin.txt` |
| 5 | Planted-point controls. Every weighted formulation finds its planted point, with vdim = prod w_j (the Kummer degree) or 2 prod w_j: 60, 72, 48, 12, 12, 360, 360. | measured | `runs/logs/*_plant*.txt` |
| 6 | Mod-p exporter `qexp_p.py` (a generated copy of M31's qexp) equals the exact export on all 87 stage-11 conditions mod 65521 | exact (mod p comparison) | `cmp_exp.py` |

The K64 control (stage 9 + one stage-10 polynomial, same options) could not be completed in the weighted order.
- On the generic line: no answer at 600 s (2.2 GB, weighted degree 38, matrix 205110 x 243790).
- On the s-line: crash at 338 s (matrix 688500 x 718229).
- It never returned `[1]`.
- A non-empty finite system with thousands of points needs a high weighted degree.
- The line results therefore rest on four things: the soundness of the substitution (Sec. 1), the planted points,
  two primes, and agreement with the unweighted `[1]` on (t,-7,2) and with M51 on (1,-2,t).

## 3. What failed (DEAD, with scope)

**Planes, stage 11, 65521, 3 GB, msolve 0.11: NO ANSWER in every formulation.**

| Plane and formulation | Time | F4 degree | Pairs left at the end |
|---|---|---|---|
| h0 = 3, lin core, DRL (PRIOR_ART) | 807 s | 14 | ~14600 |
| same, MILP monomial rescaling (`rescale60.py`; max degree 27 -> 26) | 251 s | 15 | 14852 |
| same, physical weights (2,2,3,2,3) | 644 s | 21 (weighted) | 20102 |
| same, weights (2,1,3,2,5) | 655 s | 17-19 | 30950 |
| s0 = 2 (h0, g0 free), weights (2,1,3,2,4) | 683 s | 17-19 | 30432 |
| h0 = 3, CORE10 order (s2v kept), weights (s1v 2, s2v 5, nr2 1, nr3 3, ni2 2) | 717 s | 17-19 | 30373 |
| chart s0 = 1, plane h0' = 3 (= h0 = 3 s0), weights (nr3 2, ni3 3) | 261 s, stopped by hand (1.35 GB) | 14 | 25630 |
| same + K55 parity reduction K = k0^2, weights (nr3 3, ni3 4) | 449 s | 14-15 | 42146 |

**Other measured dead ends:**
- **Stage 12.**
  - The export dies at 3 GB in the stage-12 step for all three parameters symbolic and for the plane h0 = 3, over Q
    and mod p (plane mod p: 2.5 GB RSS at 307 s).
  - On the h-line (15 s export) it adds nothing (row 4).
  - Expected not to help planes either: its polynomials enter above the planes' wall degree.
- **Subsets on the h-line, unweighted.**
  - The ni3-linear block alone: no answer (degree 17).
  - Stage <= 10 + the two new low-degree stage-11 polynomials: no answer (degree 16).
  - The chart-AN minors M_k = c_k0 r_k - c_k r_k0 alone (`minors60.py`; 7 polys in 5 variables, cubic guard): no
    answer (degree 19).
  - The stage-11 gain needs the whole set of low-degree stage-11 polynomials, and the ni3-quadratic ones are essential.
- **Monomial rescaling with the same weighted top terms as the Kummer weights:** h-line 322 s, 1.65 GB. It is not
  equivalent to the weighted order.
- **Singular `std` in wp(2,1,3,2,5):** h-line timeout at 600 s. Not competitive.
- **Lead 3 (Astra idea 4) not attempted** (optional). It re-expresses the same stage-10 functions modulo I_9 (K63).
  Even 27 genuine extra stage-11 equations leave every plane at the wall (this table).
- **Lead 4 ((R_A)) not attempted.** Its precondition, a formulation of "v in Pi" lighter than stage 10, was not
  found.

Scope of the negative: stage 11 (and 10) cores of M31's exporter. Linear elimination with parameter-monomial pivots.
msolve 0.11 F4 in DRL or in the weighted orders above. Two coordinate planes, the plane h0 = 3 s0 (chart s0 = 1) and its
parity quotient. 3 GB, 4 threads, one prime. The planes are "not decided in these coordinates within 3 GB", not
"undecidable". The cluster was not tried.

## 4. Structure (exact where stated; measurements otherwise)

- **Duplicates in the plane core** (h0 = 3, stage 11, lin order, 50 polys). F3 = F8 = c F0, F5 = c F1 and F39 = c F18
  exactly (flint). Other pairs differ by polynomial multiples (`lin_struct.py`).
- **The ni3-linear block.** Every polynomial of total degree <= 14 on the plane is linear in ni3:
  - distinct: F0, F1, F4, F12, F13, F17, F18, F29, F38, plus F43 of degree 15;
  - their ni3-coefficients are t u Q_k with pairwise different irreducible Q_k (gcd t u; the smallest Q4 is a
    14-term cubic);
  - so below the plane's wall degree, F4 sees only this block, and the block alone is hard (Sec. 3).
- **Degenerate top degree in DRL.** Every core polynomial has total degree = parameter degree.
  - Its top-degree form involves only nr2 and the parameters (plane, lines).
  - In the 3-parameter core it is a pure parameter polynomial (`lead60.py`, `wsearch60.py`).
  - The weighted top-form cones are still positive-dimensional (dim 5 of 6 on the h-line, `topcheck60.py`). So the
    effective criterion "every unknown in some top form" is empirical, not regularity at infinity.
- **The 3-parameter stage-11 core builds locally.**
  - 52 polys in s1v, nr2, nr3, ni2, ni3 over (h0, g0, s0), total degree <= 34, <= 118k terms, 115 s, 1.9 GB.
  - All 22 pivots are parameter monomials, so the guards are h0, g0 and s0 only. Lines and planes can therefore be
    obtained by substitution (`spec60.py`).
  - ni7 is eliminated with a stage-11 row, so a genuine stage-10 core must be built from the stage <= 10 rows alone
    (24 polys, `core60.py --stages`).
- **Chart s0 = 1** (`chart60.py`).
  - h0' = h0/s0, g0' = g0/s0, k0 = 1/s0, x' = x/s0^w with the physical weights (s_j: j+1, nr_n and ni_n: n). This is a
    bijection {s0 != 0} <-> {k0 != 0}, so (i) is equivalent in this chart.
  - Degrees of the 3-parameter core: max 34 / sum 1163 -> 27 / 895.
- **K55 in that chart.** The involution is k0 -> -k0 with s1v', nr3', ni2' odd and nr2', ni3', h0', g0' fixed.
  - Every polynomial has a definite parity (checked).
  - The substitution x_odd = k0 y, K = k0^2 (`parity60.py`) is 2:1 onto k0 != 0. It lowers the plane h0' = 3 from
    max 27 / sum 868 to 23 / 785, but the plane still hits the wall.

## 5. Open ends and recommendations

- **Lines are now cheap mod p (seconds) at stages 10 and 11.**
  - K65's one-parameter certificates could make any chosen line exact over Q.
  - Line statements cannot exclude an exceptional curve or points elsewhere (a fixed line misses a curve).
  - So they do not serve Theorem 1 by themselves.
- **For the orchestrator (not registered; the gate failed).**
  - The smallest calibration would be the plane h0 = 3 at stage 11 in the weighted order (2,1,3,2,5).
  - Input: `core60.py RAW 65521 3 t u OUT --order lin`, then `ms60.py OUT TAG --wsub s1v=2,nr3=3,ni2=2,ni3=5
    --write-only 1`.
  - Locally it ends at degree 17-19 with ~31k pairs at 3 GB. A cluster node with 64-128 GB would show whether the
    pair growth stops. That is a measurement, not a decision (K18).
- **Suggested KNOWLEDGE entry** (for the referee): "Weighted F4 by Kummer substitution: choose integer weights on the
  unknowns so that every unknown occurs in some weighted top form; then msolve's DRL on x -> y^w is exactly weighted
  F4. It took (AX)(i) lines at stages 10-11 from 2-3 GB failures to seconds and ~0.2 GB, but not planes (wall at
  weighted degree 17-19, ~30k pairs). Planted points come back with vdim multiplied by prod w_j. K64 controls with
  thousands of points become expensive."
- **For a Fable or Astra lane after 22 Nov.**
  - The plane wall is a pair explosion at degree 14-19 in every coordinate system tried.
  - A structural reduction would have to remove a parameter (none found), or the cluster must carry one plane in the
    weighted order.
  - The ni3-linear block (Sec. 4) is the visible structure of the low-degree part. Its minors alone are not enough.

## 6. Tools (all in this directory; run with `swarm/M60/run.sh`)

`exp60.py` (raw export, Q or mod p via `qexp_p.py`), `cmp_exp.py`, `core60.py` (lin or CORE10 order, stage
filter, stage labels), `spec60.py` (lines and planes from the 3-parameter core), `chart60.py` (chart s0 = 1),
`parity60.py` (K55 quotient), `rescale60.py` (MILP monomial rescaling), `wsearch60.py` (weight search),
`autow60.sh` (search + run), `ms60.py` (msolve runner: `--wsub`, `--chart`, `--rescale`, `--plant`, `--keep`;
writes `runs/results.jsonl`), `minors60.py`, `lin_struct.py`, `prof.py`, `lead60.py`, `wdeg60.py`,
`topcheck60.py`, `sing60.py` (Singular wp leg). Large inputs live in the scratch directory and are regenerated by
these scripts. The raw all-symbolic stage-11 export takes 102 s; the 3-parameter core 115 s.
