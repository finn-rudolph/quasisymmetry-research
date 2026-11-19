Last updated 2026-11-18 23:15 by M41 (Claude Opus 5.5)

# M41 result: the exceptional set of (AX)(i) and (ii-a) by census over F_p (DRAFT, in progress)

Brief: `MISSION.md`; log: `NOTES.md`; cluster requests: `cluster/README.md`. Evidence words as in `rules/COMMON.md`.
Every statement below is modulo a prime (CLAIM); a census without hit is a CLAIM, never a proof.

## 1. Tool

`census.py` decides (AX)(ii-a) (targets nr2, ni2, Rabinowitsch), (i) (unit ideal) and the control (ii-b) (target s1) at
every point of a parameter set over F_p, from M31's exports of the raw conditions over Q (`mkexport.py` regenerates
them byte-identically). New against the prototype of the prior-art check: a symbolic pre-elimination MOD p with
parameter pivots (2-20 s per prime; guards: (ii-a) h0, g0, 16h0+g0 and prime-dependent extra lines; (i) only s0, h0,
g0), so a point costs (ii-a) 0.7-1.9 s, (i) 0.2-0.5 s; points on a guard locus go through the raw conditions or a
sub-core (`--sub h0=0`). Hits are re-run by the raw route automatically; `confirm.py` adds qslib.engines.axis and
Singular. `line_elim.py`: eliminant on a line (msolve -e, or -P 1), with lower-stage eliminants appended.

## 2. Positive controls

- (ii-b), stage 9, line g0 = -16 h0 (K7: a degree-248 eliminant), census at ALL 143 primes 101-997: F_p-points at 56
  primes (39 %), mean 0.98 per prime (one Galois orbit), always in pairs +-h0; agrees with the eliminant roots where
  known (101, 107 (recomputed here: degree 248, factors 4, 4, 54, 58, 64, 64, no root), 109, 32009, 65521).
- (ii-b), stage 9, ALL of F_113^2 (12656 points): exactly the two F_p-points of that finite set, (27, 20), (86, 93),
  confirmed by three legs (census, qslib.engines.axis, Singular); no other hit, guard lines included.
- In-system: (ii-a) at stage 9 on h0 = 0 (where the stage-9 non-symmetric cover is empty at generic g0), all of F_101:
  exactly 4 hits, g0 = +-25, +-30 (one jet each); all four are unit at stage 10.

## 3. (ii-a), stage 10

Local: all of F_37^2 (1332 points) and F_41^2 (1640): no hit. (43-61 running.) Cluster: CEN1 (19 primes 67-157), CEN2
(four special lines at 32 primes 211-397), CEN3 (h0 = 0 over F_p-bar), CEN4 (stage-9 census on h0 = 0): pending.

## 4. (i), stage 10

Local: F_31^3 running. Cluster: CEN1 (37-61): pending.

## 5. Open ends

(to be written)
