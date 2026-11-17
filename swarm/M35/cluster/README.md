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
