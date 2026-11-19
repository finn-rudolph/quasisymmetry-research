Last updated 2026-11-19 14:17 by M57 (Claude Opus 5.5)

# M57 NOTES: (AX)(ii-a) second target (chart B) exact over Q for all (h0, g0), g0 != 0, stage 10

**Status (14:17):** started. Read rules, MISSION, PRIOR_ART, M53 (cert_line, verify2_sing, result, REVIEW, theorem),
X37 (result, REVIEW, second_chart_proof), STATUS row (AX)(ii-a), K23 K40 K56 K57 K64 K65, bulletin tail.

## Layout
- `prior/`: the prior-art checker's scripts (copied from its scratchpad, unchanged; biv.py, bivN.py, crt.py, res2.py,
  inf.py, local.py, ana.py, vmod.py, ...).
- `runs/`: the line system gen.json ((3,-7) + t(2,5)), its support (one Singular lift mod 2147483629, 295 unknowns)
  and the pivot structures gen.<order>.struct.json (copied from the prior-art scratchpad).
- `work/` (git-ignored): per-prime files, large certificates, mod-p D's of the prior-art check.

## System
M53 `runs/planeB_Q.json` (sha256 9630d264...): 21 integer rows in (h0, g0, a6v, s1v, s2v, s5v, nr3) (X37 chart B of
(ii-a), stage 10) + guard G = h0 g0 (16 h0 + g0) s1v, row G tt - 1.

## Plan
1. Engine (per prime): series on vertical lines, Pade, one horizontal line for the scale, interpolation in h0; spare
   lines; canonical normalisation (D's coefficient at a fixed monomial = 1); store nonzero coefficients only.
2. CRT + rational reconstruction (common denominator), check prime.
3. Exact checks: flint (row by row in Q[h0, g0]) and an independent Singular checker; faults.
4. Orders degasc, nat, degasc_rev. Factor D_degasc.
5. Closure: no common zero of the three D' with g0 != 0 over Q-bar (local intersection numbers at the shared points
   mod p vs exact lower bounds over Q; or exact resultants on the cluster).
6. Controls: K64 (stage-9 chart-B plane: D divisible by the stage-9 eliminant), K57 (second engine on one slice).

## Log
- 14:17 setup: dirs, copies, NOTES.
