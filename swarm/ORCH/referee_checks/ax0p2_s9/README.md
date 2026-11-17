# (AX0)(ii) at stage 9 with h symbolic is NOT the unit ideal (orchestrator check, 17 Nov 2026)

Input: `swarm/M34/runs/AX0P2_p32003_L9_ay.ms` (from `ax0_par.py --stage 9 --h sym --s 0 --elim 1 --tests ...,ay --prime 32003`,
cluster job 29430036; 14 variables T, T2, T5 (Rabinowitsch for ay, the g_1 guard, h), ten kernel coordinates, h).
msolve -g 2 (32 cores, 5.5 h) returned a reduced grevlex basis of 2622 elements, not `[1]`.

- `stair.py <answer>`: every variable has a pure-power leading monomial, so the ideal is zero-dimensional; 1554 standard
  monomials (vdim, confirmed by Singular).
- `mkfglm.py` + Singular `fglm` (40 s, 0.3 GB): the univariate eliminant in h has degree 1554 = vdim (h separates the
  solutions); `eliminant_h.txt`. Mod 32003 it is squarefree and even in h; factor degrees 1, 1, 2, 6, 8, 50, 134, 134, 303,
  303, 306, 306; the linear factors are h = +-934.
- Slices of the original input (msolve -g 2, 4 cores, < 0.5 GB): h = 934 gives exactly one solution (ay != 0); h = 1234
  gives `[1]`. So random h-slices (M34's 20 slices x 2 primes) cannot see these points.
- Stage 10 (`ax0_par.py --stage 10 ...`, 16 variables, 55 equations) on the slice h = 934: `[1]` (the point does not extend).

Meaning (mod p, CLAIM): (AX0)(ii) at stage 9 fails at finitely many (complex) h, the roots of a degree-1554 polynomial;
whether any is real is not known. Stage 10 with h symbolic (cluster AX0P2s10, AX0P1s10) is the test that matters.
