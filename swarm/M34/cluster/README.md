# M34 cluster jobs: (AX0) with symbolic parameters

(AX0) = the pointwise statement at a crossing of the axis with the symmetry line where W has a simple zero along the line
(`swarm/M34/theorem.md`, Sec. 3). Locally it is decided on slices (h fixed, g_1 free) in about 1 s each; with h symbolic
msolve needs more than the lane's 2 GB. All jobs: from a clean checkout of branch `swarm`, repository root, project Python
(python-flint), msolve 0.11 (coefficients in the generated files are already reduced mod p).

## AX0P2: part (ii) (s = 0), h symbolic, g_1 free       [priority 1]

    python3 swarm/M34/ax0_par.py --stage 9 --h sym --s 0 --elim 1 --tests base,ay,az,s1,uy3,uz3 --prime 65521 --tag AX0P2
    for f in ay az s1 uy3 uz3; do msolve -g 2 -t 16 -f swarm/M34/runs/AX0P2_p65521_L9_$f.ms -o AX0P2_$f.out; done

Generator: 10 s, < 1 GB; prints the GUARD lines (expected: only `h`). Each file: 14 variables (T, T2, T5, ten kernel
coordinates, h), 31 equations, 0.4 MB. Locally: 2 GB after 9 minutes without answer.
Expected answer for every target file: `[1]`. Meaning: for all h != 0 and all g_1 != 0 (algebraic closure of F_p) every
stage-9 jet with s = 0 at an axis-type point with g = 0 has alpha_y = alpha_z = 0, s' = 0, u_0''' = 0, i.e. (AX0)(ii) mod p.
The guard locus h = 0 is decided locally (`[1]` for all five targets, `swarm/M34/runs/ax0_h0.txt`).
If a target file is NOT `[1]`: rerun with `-e 13` (eliminate everything but h; the variable order of the file has h last)
and report the univariate generator(s) in h: the exceptional h. Expected then: no real root (e.g. a power of 4h^2 + 1).
Same at 32003: `--prime 32003`.
Alternative formulation if this one is slow (h a unit with inverse iv_h, X29's Laurent reduction; 15 variables):

    python3 swarm/M34/ax0_par.py --stage 9 --h sym --s 0 --loc 1 --tests ay,az,s1,uy3,uz3 --prime 65521 --tag AX0P2L

Third formulation (independent exporter: M35's engine in adapted variables; 13-14 variables, 11 equations of degree <= 19,
unknowns nr2, ni2, nr3, ni3, ni4, ni5 with a2..a5 free; locally 2 GB after 5 minutes):

    python3 swarm/M34/ax0_adapted.py --L 9 --h0 sym --s0 0 --tests base,nr2,ni2,s1,nr3,ni3 --p 65521 --tag AX0A2
    for f in nr2 ni2 s1 nr3 ni3; do msolve -g 2 -t 16 -f swarm/M34/runs/AX0A2_p65521_L9_$f.ms -o AX0A2_$f.out; done

(generator 2 minutes; expected `[1]` for every target; base = the linear ideal (nr2, ni2, nr3, ni3, ni4, ni5) + guards.)

## AX0P1: part (i) (s != 0), (h, s) symbolic, g_1 free   [priority 2]

    python3 swarm/M34/ax0_par.py --stage 9 --h sym --s sym --sguard 1 --hguard 1 --elim 1 --tests base --prime 65521 --tag AX0P1
    msolve -g 2 -t 16 -f swarm/M34/runs/AX0P1_p65521_L9_base.ms -o AX0P1_base.out

Generator: 30 s; GUARD lines expected: `s`, `h`. File: 13 variables (T2, T3, T4, T5, seven kernel coordinates of u, h, s), 22
equations, 0.4 MB. Expected: `[1]`: no stage-9 jet with s != 0, h != 0, g_1 != 0 at such a point, i.e. (AX0)(i) mod p off
h = 0. If not `[1]`: `-e 11` and report the elimination ideal in (h, s).
Guard locus h = 0 (one parameter s): `--h 0 --s sym --sguard 1 --elim 1 --tests base --tag AX0P1h0` (16 variables; locally no
answer in 100 s), expected `[1]`.

## What the outcomes mean

Both `[1]` at two primes: (AX0) holds mod p for all parameters; with Lemma F0 (proved) and Theorem A0 the case "W has a
simple zero on the symmetry line at the crossing" of the degenerate-axis theorem is closed mod p, with no other finite
statement. A characteristic-0 certificate would then be the next job (the systems are small: X34's methods).

## AX0M2: the double zero (order M = 2), stage 10      [priority 3]

    python3 swarm/M34/ax0_par.py --stage 10 --M 2 --h sym --s 0 --elim 1 --tests ay,az,s1,s2,s3,uy3,uy4,uy5,uz3,uz4,uz5 --prime 65521 --tag AX0M2
    python3 swarm/M34/ax0_par.py --stage 10 --M 2 --h sym --s sym --sguard 1 --hguard 1 --elim 1 --tests base --prime 65521 --tag AX0M2i

Expected `[1]` for every file: (AX0_2) mod p off h = 0 (theorem.md Sec. 5: with Lemma F0^(2) this closes the double zero).
On slices (h fixed) every file is `[1]` in 1-2 s.
