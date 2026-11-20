Last updated 2026-11-19 19:39 by M60 (Claude Opus 5.5)

# M60 notes

Status: lead 1 running (stage 11/12 formulations; ni3-linear block found).

## Setup (read first when resuming)

- Brief `MISSION.md`, prior art `PRIOR_ART.md`; prior-art scripts and logs copied to `prior/` (scratch paths stripped).
- Runner: `swarm/M60/run.sh script.py args` (cores 0-3, `ulimit -v` 3 GB, 4 threads, timeout `M60_TIMEOUT`, default
  900 s). Do NOT use `swarm/sw run M60`: there is no `swarm/.state/M60.cores`, so sw would pick cores 8,9 (M59's).
- Scratch for big files: `$M60_SCR` = `.../scratchpad/m60/` (set by run.sh). Raw exports there, not in git.
- `exp60.py L h0 g0 s0 out.json`: raw conditions (M31 qexp, exact over Q).
- `core60.py RAW p h0expr g0expr s0expr OUT.pkl [--order lin|m43] [--stages ...]`: substitute a line/plane mod p,
  linear elimination with parameter pivots (guards recorded).
- `ms60.py CORE.pkl TAG [--chart B|AN:i:v] [--rescale v=mono,...] [--plant N] [--pairs M] ...`: msolve run, F4 log
  parsed; one JSON line per run in `runs/results.jsonl`.

## Done

- Exports: stage 11 all-symbolic over Q in 102 s (53 MB, scratch `raw_L11_sss.json`); mod-p exporter `qexp_p.py`
  (generated copy of M31's qexp; `exp60.py ... p`) agrees with the exact export on all 87 stage-11 conditions mod
  65521 (`cmp_exp.py`), but saves little memory (1.37 GB peak).
- Stage 12 export: all-symbolic and plane h0 = 3 (over Q and mod p) DIE at 3 GB in stage 12 (flint allocation;
  plane mod p: 2.5 GB RSS at 307 s). h-line (t, -7, 2) mod p: 119 conditions, 15 s, 0.84 GB.
- h-line (t, -7, 2), 65521, unsplit + guard t: stage 11 lin-order core (48 polys, = PRIOR_ART's) `[1]` 134 s,
  1.3 GB, F4 degree 16, top matrix 86314 x 91120; CORE10-order core (49 polys in s1v s2v nr2 nr3 ni2) `[1]` 340 s,
  1.6 GB, top 111873 x 116683; stage 12 (76 polys) `[1]` 122 s with the IDENTICAL F4 profile (stage-12 polys have
  degree >= 15 and never enter): stage 12 gives no gain on the h-line.
- Plane h0 = 3 stage-11 lin core (50 polys in s1v nr2 nr3 ni2 ni3 + t=g0, u=s0) = PRIOR_ART's, built in 44 s.
  Structure (`prof.py`, `lin_struct.py`): exact duplicates F3 = F8 = c F0, F5 = c F1, F39 = c F18; EVERY polynomial
  of total degree <= 14 is linear in ni3 (distinct: F0 F1 F4 F12 F13 F17 F18 F29 F38, plus F43 of degree 15);
  ni3-coefficients are t*u*Q_k with different irreducible Q_k (gcd t*u; smallest Q4: 14 terms, cubic). So below the
  degree-14 wall F4 works only on this ni3-linear block.
- h-line subsets (stage 11, unweighted): ni3-linear block alone: no answer (2.4 GB, degree 17); stage <= 10 + the two
  new low-degree stage-11 polys {35, 42}: no answer (degree 16); chart-AN minors M_k = c_k0 r_k - c_k r_k0 alone
  (`minors60.py`; 7 polys in 5 vars, guard Q cubic): no answer (degree 19). The ni3-quadratic polys are essential.
- MILP rescaling (`rescale60.py`) of the plane core: max deg 27 -> 26, sum 909 -> 853; plane run: wall moves from
  degree 14 to 15 (no answer, 251 s, 14852 pairs left).
- KEY: DRL leading monomials of the plane core are nr2^k t^a u^b; the top-degree forms involve only (nr2, t, u), so
  the system is degenerate at infinity. Weighted Kummer substitution x -> y^w (ms60 `--wsub`; sound for unit tests:
  y -> y^w is onto over the closure; guards substituted too) with weights chosen so that EVERY unknown occurs in
  some weighted top form (`wsearch60.py`): w = (s1v 2, nr2 1, nr3 3, ni2 2, ni3 5) keeps max degree 27 / sum 909.
  h-line stage 11: `[1]` in 10.0 s, 165 MB, top matrix 8612 x 12672 (unweighted: 134 s, 1.3 GB). Physical weights
  (2,2,3,2,3) (top forms still nr2-only): h-line `[1]` 68 s / 393 MB, plane no answer (644 s, degree 21, 20102
  pairs left). (2,1,3,2,4) on the h-line: `[1]` 13.6 s / 166 MB.
- Plane h0 = 3, stage 11, weights (2,1,3,2,5): planted point found (vdim 60 = Kummer degree); the run: NO ANSWER,
  655 s, 2.38 GB, F4 degree 17-19 with ~30000 pairs left (unweighted: degree 14, ~14000 pairs, 807 s). Not decided.
- Top-form cone at infinity (`topcheck60.py`): positive-dimensional (dim 5 of 6 on the h-line) for every weighting
  tried, so "regular at infinity" is not what separates fast from slow; the effective criterion is empirical:
  every unknown in some weighted top form.
- Full 3-parameter stage-11 core (lin order) builds locally: 52 polys in 5 unknowns + (t,u,v) = (h0,g0,s0),
  tdeg <= 34, <= 118k terms, guards h0, g0, s0 only (monomial pivots), 115 s, 1.9 GB (scratch `c11_sss_lin.pkl`).
  Its STANDARD top forms contain no unknown at all (pure parameter polynomials); weights (3,2,4,3,5) cover all
  unknowns at the same max degree 34 / sum 1163.

## Dead ends (with reason and scope)

(none yet)

## Next

1. Lead 1: plane h0 = 3 at stage 11 (baseline from PRIOR_ART: degree-14 wall, 13940 pairs left), then chart split,
   rescaling, -m 100, m43 order, stage 12; h-line controls.
2. Lead 2: which stage-11 equations the h-line unit uses.
