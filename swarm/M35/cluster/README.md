# M35 cluster jobs: (AX_p) parts (ii-a), (i) on slices, and (ii-b) with symbolic parameters

All commands from a clean checkout of branch `swarm`, repository root. Generation needs only python-flint
(`PYTHONPATH=swarm/M35 python3 swarm/M35/ax1.py ...`, a few minutes, < 2 GB at stage 10); it writes msolve inputs
`swarm/M35/runs/<tag>_<label>.ms` (coefficients reduced mod p, no parentheses). Then `msolve -g 2 -f <file> -o <file>.out`
on each file. Statement and notation: `swarm/M35/theorem.md` Sec. 5 (the finite statement (AX_p)); engine `pcross.py`.
Use the `--x=value` form for negative numbers. Everything decided mod p is a CLAIM.

| Job | Generation | Files | Expected | Meaning |
|---|---|---|---|---|
| AXP_iia | `ax1.py --L 11 --mode iia --h0=1 --g0=6 --p0=1/2 --l0=-1/3 --p 65521 --tag AXPiia_p65521` (and `--p 32009`) | `_base.ms`, `_nr2.ms`, `_ni2.ms` | base: non-unit (the Killing jets); `_nr2`, `_ni2`: `[1]` | (ii-a) holds at stage 11 on this slice: s_v(x0) = 0 forces m_v''(x0) = 0. If a target is non-unit: rerun with `--L 12`. Locally at stage 10: 13 conditions in 12 unknowns (degree <= 12), hardly overdetermined, and the base system exceeds 900 s / 2 GB; stage 11 adds 16 raw conditions (generation: see NOTE). |
| AXP_i | `ax1.py --L 11 --mode i --h0=1 --g0=6 --s0=3/2 --p0=1/2 --l0=-1/3 --p 65521 --tag AXPi_p65521` (and 32009) | `_base.ms` | `[1]` | (i): no jet with s_v(x0) = 3/2 on this slice at stage 11. At stage 10 the system is SQUARE (9 conditions in 9 unknowns after linear elimination: the profile tails p_1, l_1, p_2, l_2 are four more unknowns than in vacuum), so stage 10 cannot decide (i) with pressure. Non-unit at stage 11: rerun with `--L 12`; a non-unit answer with real points that persists at higher stages would be a first-order finding (a non-symmetric jet at an axis point with pressure): post it at once. |
| AXP_iib_sym | `ax1.py --L 9 --mode iib --h0 sym --g0 sym --p0 sym --l0 sym --p 65521 --guards "g0,16*h0+8*p0+8*l0+g0" --tag AXPiibS_p65521` (and 32009) | `_s1.ms`, `_nr3.ms`, `_ni3.ms` | `[1]` each | (ii-b) for ALL (h0, g0, p0, l0) off the guards g0 = 0 and 16 hh + g0 = 0 (four symbolic parameters; vacuum analogue: M27's (ii-b), decided there mod two primes). The line 16 hh + g0 = 0 needs stage 10 (`--L 10`, parameters h0, p0, l0 symbolic and `--g0` eliminated by hand: not prepared). |

Further slices for AXP_iia / AXP_i: (h0, g0, p0, l0) = (-1,-6,2/3,1/5), (2,10,-1,3/2), (-1/2,4,1/2,1/2) (hh = 0),
(3/4,-16,1/3,1/6) (16 hh + g0 = 0); s0 = 3/2, -2, 1/3.

NOTE (generation at stage 11, 12). The pointwise engine must go to level 10 (stage 11) or 12 (stage 12); locally stage 10
takes 3-4 minutes and < 1 GB; stage 11 was started locally (see `swarm/M35/result.md` Sec. 4 for its outcome). Give the
generator 32 GB and 2 h to be safe; it is single-threaded. With symbolic parameters (AXP_iib_sym) the generator needs
more than 2 GB already at stage 9 (locally > 1.3 GB after 7 min): give it 64 GB.

CAVEAT (17 Nov, 09:35): msolve 0.11.0 silently IGNORES a numeric factor that is not the first factor of a monomial
(`zg1*16*h0` is read as `zg1*h0`; test: `1-zg1*16*x-zg1*8*y, x-3, y-5` returns zg1 = 1/8 instead of 1/88). The first
version of the `--guards` writer of `ax1.py` produced such monomials; it is fixed (coefficients first:
`1-16*zg1*h0-8*zg1*p0-8*zg1*l0-zg1*g0`). **AXP_iib_sym inputs must be generated with the fixed `ax1.py`** (the commit
of the bulletin line "M35 PAUSED" or later); inputs generated earlier have the wrong second guard (h0 + p0 + l0 + g0)
and would give a meaningless non-unit answer. The numeric-slice jobs AXP_i, AXP_iia use no guards and are not affected
(all their monomials come from python-flint's printer, coefficient first; Rabinowitsch lines are `1-tau*<var>`).

## Second batch (18 Nov): after the stage-11 results

Results so far (JOBS.md 18 Nov 07:20): AXPi `[1]` at stage 11 on two slices; AXPiia: nr2, ni2 `[1]` at both primes, base
basis {ni2, nr3, nr2}. Driver as before: `swarm/ORCH/cluster/m35_axp_job.sh <prime> <name> "<ax1.py args>" "<targets>" <out>`.
New generator options (commit of the bulletin line "M35 second batch"): `--pelim 1` (elimination with pivots that are
polynomials in the symbolic parameters; the pivots are printed as "guards" in gen.log and saturated in every .ms file),
`--g0 line` (g0 := -16 h0 - 8 p0 - 8 l0, the exceptional line 16 hh + g0 = 0), `--plast 1`, `--symcheck 1`.
**AXPiibS (29430057-58, stage 9, four symbolic parameters, no `--pelim`) should be cancelled: it cannot return `[1]`**
(at stage 9 part (ii-b) fails at isolated parameter values on every line tested; result.md 4.2).

### S1: more numeric slices at stage 11 (small: generator 20 min on 1 core, < 3 GB; msolve as stated)

| Job | ax1.py args | Targets | Resources | Expected |
|---|---|---|---|---|
| AXPi2b | `--L 11 --mode i --h0=-1 --g0=-6 --s0=-2 --p0=2/3 --l0=1/5` at 32009 | base | 4 cores, 16G, 1 h (msolve ~1 min) | `[1]` (second prime of 29430056) |
| AXPi3, AXPi4, AXPi5 | `--L 11 --mode i` with (h0,g0,s0,p0,l0) = (2,10,1/3,-1,3/2); (-1/2,4,3/2,1/2,1/2) [hh = 0]; (3/4,-16,-2,1/3,1/6) [16 hh + g0 = 0]; each at 65521 and 32009 | base | as above | `[1]` each. Non-unit on a special slice: rerun that slice with `--L 12`; post it. |
| AXPi6 | `--L 11 --mode i --h0=1 --g0=6 --s0=-35/12 --p0=1/2 --l0=-1/3` at 65521 and 32009 (s0 on 16 hh + g0 + 8 s0 = 0, the pressure analogue of a vacuum chart guard of M31; locally the generator ran 42 min and msolve was stopped at 2 GB after 9 min: 20 conditions in 9 unknowns) | base | 8 cores, 32G, 1 h | `[1]` |
| AXPiia2b, AXPiia3, AXPiia4 | `--L 11 --mode iia` with (h0,g0,p0,l0) = (-1,-6,2/3,1/5) at 32009; (-1/2,4,1/2,1/2) and (3/4,-16,1/3,1/6) at 65521 and 32009 | nr2 ni2 base | 32 cores, 128G, 4 h, `MS_EXTRA="-m 2000"` (first batch: 33 min - 1 h 22 min per target) | nr2 `[1]`, ni2 `[1]`; base basis {nr2, ni2, nr3} (please print the base answer) |

### S2: part (ii-b) at stage 10 with symbolic parameters (replaces AXPiibS). All with `--pelim 1`; targets `s1 nr3 ni3`

Local calibration (mod 65521 and 32009): ONE parameter symbolic (p0-line through (1,6,1/2,-1/3)): generator 4 min,
< 1 GB, 15 conditions in 13 unknowns, msolve 2 s / 70-106 s / 114-121 s, <= 1.1 GB, all three `[1]`; guards
16 hh + g0, hh, 32 hh + g0 (printed in gen.log; saturated in the .ms files).

| Job | ax1.py args | Resources (estimate) | Expected |
|---|---|---|---|
| AXPiib10_pl | `--L 10 --mode iib --pelim 1 --h0=1 --g0=6 --p0 sym --l0 sym` at 65521, 32009 (the plane of the two profile values; locally: generator 21 min, < 3 GB, 15 conditions in 14 unknowns, <= 20438 terms, degree 23; s1 `[1]` in 2 s; nr3, ni3 exceed 3.4 GB within 2 min) | generator 1 core, 32G, 3 h; msolve 32 cores, 128G, 6 h, `MS_EXTRA="-m 2000"` | `[1]` x 3: (ii-b) at stage 10 for all (p0, l0) over (h0, g0) = (1, 6) off the guards |
| AXPiib10_hg | `--L 10 --mode iib --pelim 1 --h0 sym --g0 sym --p0=1/2 --l0=-1/3` at 65521, 32009 | same | `[1]` x 3 |
| AXPiib10_line | `--L 10 --mode iib --pelim 1 --h0 sym --g0 line --p0=1/2 --l0=-1/3` at 65521, 32009 (ON the exceptional line 16 hh + g0 = 0) | same | `[1]` x 3 (on the two numeric slices of this line stage 10 decided, stage 9 did not) |
| AXPiib10S | `--L 10 --mode iib --pelim 1 --h0 sym --g0 sym --p0 sym --l0 sym` at 65521, 32009 (all four parameters) | generator 1 core, 128G, 24 h; msolve 32 cores, 380G, 24 h, `-m 2000`. Run only after AXPiib10_pl / _hg show the sizes | `[1]` x 3 = (ii-b) mod p for ALL parameters off the guards; then the guard loci (hh = 0, 32 hh + g0 = 0 at stage 10; `--g0 line` for 16 hh + g0 = 0) |

A non-unit answer at stage 10 with symbolic parameters means "exceptional parameter values at stage 10" (as at stage 9):
get them with `--plast 1` and `msolve -e <number of variables - number of parameters>`, and rerun at `--L 11`.

### S3: part (i) at stage 11 with s0 symbolic (one line of the strain parameter)

| Job | ax1.py args | Resources (estimate) | Expected |
|---|---|---|---|
| AXPiS | `--L 11 --mode i --pelim 1 --s0 sym --h0=1 --g0=6 --p0=1/2 --l0=-1/3` at 65521, 32009; target `base` | generator 1 core, 64G, 6 h (numeric s0: 20 min); msolve 32 cores, 128G, 12 h, `-m 2000` | `[1]`: no jet with s_v(x0) != 0 on this line of parameters off the guards printed in gen.log (s0 itself must be among them). Non-unit: exceptional s0 at stage 11: extract them (`--plast 1`, `msolve -e`), rerun at `--L 12` |
