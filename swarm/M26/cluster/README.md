# M26 cluster job: the finite statement (S0) with all three parameters

Context: `swarm/M26/stellarator_vacuum.tex`, Section "The finite statements", and `swarm/M26/NOTES.md` (audit item A1).
(S0), stage 9: an invariant stage-9 jet (X29's exporter, formulation J) with a k != 0, ZERO STRAIN along the line and
W = 0 along the line has alpha_y = alpha_z = 0 (the quadratic part of u is that of a Killing field). It is the part of
M24's (B) that M25's statement (S) does not cover (W = 0 on the line), and Theorem 2 needs it.

Known locally (this lane, exact mod p; `swarm/M26/audit/s0_param_fixed_a.txt`, `s0_param_fixed_a_analysis.txt`): for
a in {1, 2, 1/2, -3, 5/3} and ALL (h, r) (k = 1, t = -r), no guard, at 32003 and 65521: the two Rabinowitsch systems are
NOT unit, and their solution sets are finite and complex:
    alpha_y test:  r^2 + 1/4 = 0, h = r;
    alpha_z test:  (r^2 + 1/4) ((r - a/2)^2 + 1/4)^2 = 0.
So no real exceptional second jet at these values of a. The job below is the same with a free.

## Commands (clean checkout of branch swarm, repository root; python with python-flint, sympy, numpy)

    mkdir -p swarm/M26/cluster/in
    # J1: no pseudo-elimination, no guards except the chart a != 0 (variable ia = 1/a). 19 variables, 56 + 2 equations.
    python3 swarm/M26/audit/s0_param.py --pars 1,1,1,1,-1 --free a,h,omega --prime 32003 --quiet --nopseudo \
        --export swarm/M26/cluster/in
    # prints two lines  EXPORTED <file> ... eliminate to the parameters with: msolve -e <n>
    msolve -e <n> -g 2 -t 16 -f <file> -o <file>.out          # for each of the two files (do NOT use ulimit -v)
    # second prime: the same with --prime 65521

Locally J1 exceeded 1.9 GB after 3 minutes (4 threads) and was stopped; no answer. A variant with pseudo-elimination
(drop `--nopseudo`; 3 kernel variables, 293948 terms, guards a, a^2+1, h) crashed msolve (rc -11) after 150 s.

## Expected answer and what each outcome means

The systems are expected to be NON-unit. With `-e <n>` the output starts with the generators of the elimination ideal in
the parameters (a, h, omega, ia) (omega = r). Expected (extrapolating the fixed-a results): every generator has no real
zero with a != 0; for the alpha_y test the ideal should contain 4 omega^2 + 1, for the alpha_z test
(4 omega^2 + 1) ((2 omega - a)^2 + 1)^2.
- Elimination ideal without real zeros (a != 0): (S0) at stage 9 holds for ALL real zero-strain second jets with a != 0,
  modulo p (CLAIM). Please post the generators.
- Elimination ideal with a real component (a curve or surface of second jets): a finding. It would be a family of
  stage-9 jets with zero strain and W = 0 along the line whose quadratic part of u is not Killing; the job must then be
  repeated at stage 10 or 11 (`--stage 10`), and the component reported.
- `[1]` (unit): not expected (it would contradict the fixed-a runs); check the input.
