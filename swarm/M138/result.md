# M138 result: the dense Macaulay route to an exact (AX)(i) at stage 11

DRAFT 14:45 (to be completed when HPROBESEQ, HLINE57/23, HAFFW, WSCAN and PLANESEQ end).

## Verdict

**(P) is a no-go by measurement.** On the generic plane (h0, g0, s0) = (3t+u, 5t+2u, 7t+4u) of M60's
three-parameter stage-11 core, there is no pure form at weighted degree <= 37 (D_P >= 38), against 36 on lines
through the origin. The universal pure degree is therefore >= 38, where the universal kappa-even block has 1,068,424
columns and 949,005 rows (3.8 TB at 32 bits for M120's probe as built; 2.5 TB already at 37). A second engine
(msolve elimination on a generic affine line of the plane) gives D_W = 37, hence D_P >= 37 independently of the
probe: the dense route's threshold (universal degree 36) is missed by both engines.

**(H)** (the plane h0 = 0, which the three-parameter core cannot reach): line degree 30 on the line (g0, s0) =
x (5, 7) (dense probe); the core's own pure degree D_H is being measured (HPROBESEQ). [to be completed]

## Results (all mod 65521, one prime; CLAIM grade; internally checked)

| # | result | engine | evidence |
|---|---|---|---|
| R1 | K_36 = 0 and K_37 = 0 on the generic plane, both kappa-blocks: **D_P >= 38** | M120's dense probe (dixon_abcd.c probe mode, 32-bit) through `probe.py` | PLANE36 (31490094), PLANE37 (31490098); `rounds/R15/cluster_out/M138_PLANE36/`, `M138_PLANE37/` |
| R2 | generic affine line W of the plane: elimination ideal generated in degrees 37 (21 elements), 38, 40: **D_W = 37 <= D_P** | msolve master -e 5 -l 2 --elim-drl 0 | AFFW (31490097), `rounds/R15/cluster_out/M138_AFFW/` |
| R3 | the line g0 = 0 of the plane (direction (1, 0, -6)) has elimination ideal 0; with the brief writer's h0 = 0 and s0 = 0 lines: every pure form on the plane is divisible by h0 g0 s0 | msolve (strict transform, below) | `runs/` (NOTES finding 6) |
| R4 | **every kappa-homogenised generator of every core is even in kappa**; the odd block at D is kappa times the even block at D - 1 (PLANE36's even block = PLANE37's odd block: 135,374 x 122,414, dim 45,368) | `kparity.py`, the probes | NOTES finding 1 |
| R5 | h0 = 0 core, line (g0, s0) = x (5, 7): K_D = 0 for D <= 29, **K_30 = t^14 k^6 (t^2, k^2)^5** (six monomials): line degree 30 | dense probe | HLPROBE (31491651); `runs/h0line57_probe_D18_26.txt` |
| R6 | **the exact h0 = 0 core exists with core60's twelve pivots**: 70 integer polynomials, coefficients <= 69 bits, equal to the mod-p core mod 65521 up to scalars | `core60q.py` (core60 in fmpq_mpoly) | `runs/core_h0_exact.txt` |
| R7 | exact sizes of the kappa-even blocks (universal, plane, h0 core) | counting | `runs/sizes_even.txt` |
| R8 | M112's presentation of (i) (raw_i_m6.json, 24 variables) priced: universal per parity 1.12 M columns x 0.65 M rows at its line degree 20, 1.76 M x 1.13 M at 21; growth 1.6x per degree (M60's core 1.18x) | counting, luprobe --sizes at 18 | `runs/price_m112.txt` |

## Structure (graded)

- (exact mod p) The line ideal J_line = x^18 (x^2, k^2)^9 is the degree >= 36 part of its saturation (x^18): image
  multiplicity 18 at the parameter origin, reached at degree 36. The 18 comes from the three-parameter core's shape:
  every generator lies in (h0, g0, s0)^e with e = 1..7 and its top and bottom weighted-degree terms are pure
  parameter terms, so the whole unknown space lies over the parameter origin. Dividing by t^e on a line (strict
  transform, valid off the origin) lowers the line degree to 31 and makes msolve 25x cheaper; it has no universal
  analogue (no generator has a monomial factor).
- (exact mod p) The gap from line to plane is >= 2 here (36 -> >= 38) and the generic affine line already needs 37.
  This is M120's open question 2 in a second system; PLANESEQ measures the gap itself.
- (heuristic) The rank is far below the matrix size at these degrees (plane D 37 even block: dim I_D = 40 % of the
  columns, 33 % of the rows). A certificate's LU scales with the rank, a rank-aware probe with rank x columns. If
  the universal problem has the plane's ratio, a certificate at 38 would be about 0.6-1.3 TB, a rank-aware probe
  about 1.2 TB: marginal at 38, out of reach from 40 on (1.48 M columns).
- (counting) M112's presentation is not cheaper for the dense method: at equal gap it is larger, and its sizes grow
  faster per degree.

## What failed, and its scope
- The dense route (dixon_abcd.c probe + maccert Dixon certificate, dense blocks) for the three-parameter core: shown
  to need D >= 38 (mod 65521, M60's core, Kummer weights 3,2,4,3,5). Other weightings: WSCAN [to be completed].
  Still possible: a rank-aware probe at 38 if the universal degree is exactly 38 (untested; unknown), other
  presentations with a smaller gap, sparse certificates.
- Workstation (2 GB): affine elimination on an affine line of the plane, `--elim-drl 2`, every non-Kummer weighting
  on the line: over 2 GB.

## Unfinished runs and pending requests
[to be completed]

## Ideas not pursued
[to be completed]
