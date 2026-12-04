# M138 result: the dense Macaulay route to an exact (AX)(i) at stage 11

FINAL 22:20, 3 Dec (lane ended by the user's decision). HPROBESEQ (31528139) still runs on the cluster and goes
to a late referee; it cannot change the verdict below.

## Verdict

**NO-GO for the dense jet route to (AX)(i) at stage 11.**

**(P) measured: the generic plane's pure degree is D_P = 41** (mod 65521, M60's three-parameter core, Kummer
weights 3,2,4,3,5). On the plane (h0, g0, s0) = (3t+u, 5t+2u, 7t+4u), K_D = 0 for every D <= 40 and dim K_41 =
145 of 462 target monomials (kappa-even block). Lines through the origin give 36 and a generic affine line of the
plane 37 (a second engine, msolve), so the line-to-plane gap is 5 (M120's open question 2, answered for this
system). The universal pure degree is therefore >= 41. The route needed exactly 36. The universal kappa-even block
is already 1,479,354 columns x 1,563,357 rows at D = 40 (8.2 TB dense at 32 bits). At 41 it is about 1.74 M columns
(extrapolated at the measured 1.175x per degree). This is five to six times a 1.5 TB node.

No other unknown weighting rescues it (WSCAN, R9). Of the seven weightings that answered, the Kummer weighting has
the smallest universal block at its own line degree, and that block is already 1.58 TB at gap 0.

**(H) partly measured; it no longer bears on the verdict.** On the h0 = 0 core (which the three-parameter core
cannot reach), the line degree is 30:
- on the line (g0, s0) = x (5, 7), by the dense probe and by msolve elimination;
- on the line x (2, -3), by msolve.

The generic affine line gave no answer at 184 GB. D_H, the core's own pure degree, is being measured by HPROBESEQ.

The probe as built reaches D_H <= 33 (even block 385,882 x 700,367). An exact certificate there (CERTH) is
prepared and toy-tested (`maccert_core.py` on the exact h0 core, R6), but it will not be built. That is the user's
decision on the R16 strategy's advice: an exact (i) on h0 = 0 would leave (AX)(i) open.

## Results (all mod 65521, one prime; CLAIM grade; internally checked)

| # | result | engine | evidence |
|---|---|---|---|
| R1 | K_36 = 0 and K_37 = 0 on the generic plane, both kappa-blocks: **D_P >= 38** | M120's dense probe (dixon_abcd.c probe mode, 32-bit) through `probe.py` | PLANE36 (31490094), PLANE37 (31490098); `rounds/R15/cluster_out/M138_PLANE36/`, `M138_PLANE37/` |
| R1b | K_38 = K_39 = K_40 = 0; **K_41 has dimension 145 of 462: D_P = 41**. Every form in K_41 is divisible by h0^5 g0^4 s0^8, the gcd of degree 17. Its factors mod p are t + 43681u = h0/3, t + 39313u = g0/5, t + 28081u = s0/7. There are 996 products h0^a g0^b s0^c kappa^m in K_41, e.g. h0^5 g0^4 s0^12 kappa^20. The plane's probe dense blocks: 309,143 x 188,232 at 40, 384,280 x 214,659 at 41; dim I_41 = 137,272 of 252,866 columns | dense probe, even block (kappa-evenness, R4) | PLANESEQ (31528138, 2 h 57 on 380 GB); `rounds/R16/cluster_out/M138_PLANESEQ/` |
| R2 | generic affine line W of the plane: elimination ideal generated in degrees 37 (21 elements), 38, 40: **D_W = 37 <= D_P** | msolve master -e 5 -l 2 --elim-drl 0 | AFFW (31490097), `rounds/R15/cluster_out/M138_AFFW/` |
| R3 | the line g0 = 0 of the plane (direction (1, 0, -6)) has elimination ideal 0; with the brief writer's h0 = 0 and s0 = 0 lines: every pure form on the plane is divisible by h0 g0 s0 | msolve (strict transform, below) | `runs/` (NOTES finding 6) |
| R4 | **every kappa-homogenised generator of every core is even in kappa**; the odd block at D is kappa times the even block at D - 1 (PLANE36's even block = PLANE37's odd block: 135,374 x 122,414, dim 45,368) | `kparity.py`, the probes | NOTES finding 1 |
| R5 | h0 = 0 core, line (g0, s0) = x (5, 7): K_D = 0 for D <= 29, **K_30 = t^14 k^6 (t^2, k^2)^5** (six monomials): line degree 30 | dense probe | HLPROBE (31491651); `runs/h0line57_probe_D18_26.txt` |
| R5b | the same line by elimination, and the line x (2, -3): on both, the elimination ideal has 7 elements, the six of R5 in degree 30 and t^13 k^18 in degree 31: **line degree 30 on both lines, by two engines on the first** | msolve -e 14 | HLINE57 (31490095), HLINE23 (31490096, 1 h 30, 98 GB); `rounds/R15/cluster_out/M138_HLINE57/`, `M138_HLINE23/` |
| R5c | the h0 = 0 core on a generic affine line: **no answer**; msolve -e 14 was killed at its 184 GB cap after 2 h 09 | msolve | HAFFW (31490099); `rounds/R15/cluster_out/M138_HAFFW/` |
| R6 | **the exact h0 = 0 core exists with core60's twelve pivots**: 70 integer polynomials, coefficients <= 69 bits, equal to the mod-p core mod 65521 up to scalars | `core60q.py` (core60 in fmpq_mpoly) | `runs/core_h0_exact.txt` |
| R7 | exact sizes of the kappa-even blocks (universal, plane, h0 core) | counting | `runs/sizes_even.txt` |
| R9 | line degree on the line (3,5,7) and the universal kappa-even block at that degree, per unknown weighting (s1v,nr2,nr3,ni2,ni3). (3,2,4,3,5) Kummer: 36, 0.76 M x 0.56 M, 1.58 TB. (5,3,7,5,9): 53, 1.38 M x 1.06 M, 5.4 TB. (4,3,5,4,6): 49, 1.88 M x 1.09 M, 7.6 TB. (2,2,2,2,2): 34, 3.29 M x 1.43 M, 17.5 TB. (6,4,8,6,10): 66, 2.83 M x 1.82 M, 19.1 TB. (3,3,3,3,3): 46, 4.75 M x 1.68 M, 29.6 TB. (1,1,1,1,1): 29, 21.6 M x 3.16 M, 254 PB. No answer at the 56 GB cap: (2,1,3,2,5), (2,1,3,2,4), (1,1,2,1,2). **No measured weighting fits even at gap 0** | msolve -e 5 on the line; `sizes_even.py` | WSCAN (31492396); `rounds/R15/cluster_out/M138_WSCAN/` |
| R8 | M112's presentation of (i) (raw_i_m6.json, 24 variables) priced: universal per parity 1.12 M columns x 0.65 M rows at its line degree 20, 1.76 M x 1.13 M at 21; growth 1.6x per degree (M60's core 1.18x) | counting, luprobe --sizes at 18 | `runs/price_m112.txt` |

## Structure (graded)

- (exact mod p) The line ideal J_line = x^18 (x^2, k^2)^9 is the degree >= 36 part of its saturation (x^18): image
  multiplicity 18 at the parameter origin, reached at degree 36. The 18 comes from the three-parameter core's shape:
  every generator lies in (h0, g0, s0)^e with e = 1..7 and its top and bottom weighted-degree terms are pure
  parameter terms, so the whole unknown space lies over the parameter origin. Dividing by t^e on a line (strict
  transform, valid off the origin) lowers the line degree to 31 and makes msolve 25x cheaper; it has no universal
  analogue (no generator has a monomial factor).
- (exact mod p) The gap from line to plane is 5 (36 -> 41), and the generic affine line needs 37. This answers
  M120's open question 2 for this system. Restricted to the plane, the coordinate hyperplanes carry most of the
  degree: every form in K_41 is divisible by h0^5 g0^4 s0^8 (degree 17), leaving a cofactor of degree 24 in t, u
  and kappa.
- (heuristic) The rank is far below the matrix size at these degrees (plane D 37 even block: dim I_D = 40 % of the
  columns, 33 % of the rows; D 41: 54 % of the columns). A certificate's LU scales with the rank, and a rank-aware
  probe with rank x columns. Since D_P = 41, the universal problem starts at >= 1.74 M columns. At the plane's ratio
  that is at least about 6 TB for a rank-aware probe: out of reach.
- (counting) M112's presentation is not cheaper for the dense method: at equal gap it is larger, and its sizes grow
  faster per degree.

## What failed, and its scope
- The dense route (dixon_abcd.c probe + maccert Dixon certificate, dense blocks) for the three-parameter core is
  measured out: it needs D >= 41 (mod 65521, M60's core, Kummer weights 3,2,4,3,5). The rank-aware variant does not
  rescue it (above). Seven other weightings are worse at gap 0 already (R9); the three capped ones are unmeasured.
  Not ruled out by this lane: other presentations with a smaller gap, and certificates that are not dense Macaulay
  matrices (below).
- Workstation (2 GB): affine elimination on an affine line of the plane, `--elim-drl 2`, every non-Kummer weighting
  on the line: over 2 GB.

## Unfinished runs and pending requests
- HPROBESEQ (31528139; the whole h0 = 0 core, even block, D = 30..36 with pivot columns, resumable) is still running
  on the cluster and goes to a late referee. It gives D_H if D_H <= ~33. It decides nothing about (AX)(i), because
  CERTH will not be built. If it finds D_H, the pivot columns it writes (`HS_cols_D<D>_p0.txt` in its output directory) are what a CERTH job
  would need: `maccert_core.py CORE_EXACT.pkl D TARGET OUT --solver abcd --cols FILE`.
- HAFFW: no answer at 184 GB (R5c). Not resubmitted.
- PLANEELIM and HELIM were cancelled at 13:55 and 14:30 (superseded by the probes).
- No open requests. The lane asks for no new jobs.

## Ideas not pursued (untested; for whoever reopens stage 11)
- **Localising at h0 g0 s0.** The plane's forms carry h0^5 g0^4 s0^8. The ideal saturated by h0 g0 s0 may have a
  much lower pure degree (the cofactor has degree 24), and the strict transform on lines already drops 36 -> 31. A
  certificate there proves (i) only off the coordinate hyperplanes, so the hyperplanes need their own cores, as h0 = 0
  has. That is the kind of gap the R16 strategy is weighing.
- **Blow-up charts against the fat parameter origin** (every generator lies in m^e, e = 1..7; image multiplicity
  18). For example g0 = h0 g', s0 = h0 s' with the exceptional divisor divided out. This is the universal analogue
  of the strict transform; it may lower the degree in each chart.
- **Certificates that are not dense:** sparse or structured Macaulay elimination, or an F4 trace replayed over Q.
  The rank (40-54 % of the columns) is not the obstacle; density is.
- **A char-0 lift** (M93-style multimodular reconstruction) of a pure form, with the exact three-parameter core.
  `core60q.py` builds the exact h0 core; extending it to the three-parameter core is untried.
- **A second prime** for every number here. All are mod 65521 only.
- **An independent checker** for certificates built on a core (`maccert_core.py` relies on maccert's own verifier).
