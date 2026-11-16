# M24 cluster jobs: the parametric versions of (R*), and the missing loci of (B)

Context: `swarm/M24/theorem.md`. Theorems 1, 2 there need three finite statements for ALL real second jets
(a,h,k,r,t): (P) (X29), (B) (M22's B(9), needed only for a != 0), and (R*) (stage 9; replaces "R(L) for all L").
Everything below is an msolve Groebner run over F_p (CLAIM level). EXPECTED ANSWER OF EVERY JOB: `[1]`.
A non-unit answer is a finding: keep the leading ideal and, if feasible, the elimination ideal in the parameters
(`-e <number of non-parameter variables> -g 2`); a generator without real zeros (4h^2+1, a^2+1, ...) is harmless.

Inputs are generated from a clean checkout of branch `swarm` (python-flint, sympy, numpy); each command prints
`EXPORTED <file> ...`. Variable order in every input: Rabinowitsch variables, kernel coordinates, parameters last.

## A. (R*): stage-9 jets with W = 0 along the line and s != 0 have the helicoid values of B0''

Generator: `swarm/M24/cluster/gen_rstar.py` (docstring there). Tests:
- `--test phi`: guards s != 0, Phi != 0 (+ `--cguard`: 4h^2 + k^2 != 0). `[1]` <=> no such jet off the helical
  hypersurface Phi = a h^2 - k(r - h) = 0. (Given g = 0 and a != 0, chi_xxz = 2(h^2+k^2) <=> Phi = 0.)
- `--test xxy --onphi`: adds Phi = 0 and T*(k chi_xxy - 2h(h^2+k^2)) - 1. `[1]` <=> on the hypersurface every such jet has
  the helicoid value of chi_xxy.
Both together = (R*) on the parameter range of the job, off the listed guards.

    mkdir -p swarm/M24/cluster/in
    G="swarm/sw run M24 swarm/M24/cluster/gen_rstar.py --out swarm/M24/cluster/in"
    # A1: all four parameters (a, h, s, omega), chart a != 0; pivots = monomials in a, h, s only
    SW_TIMEOUT=10800 SW_MEM_GB=6 $G --free a,h,s,omega --pars 1,1,1,1,1 --prime 32003 --test phi --cguard --pseudo monomial --tag Rs_ahsw
    SW_TIMEOUT=10800 SW_MEM_GB=6 $G --free a,h,s,omega --pars 1,1,1,1,1 --prime 32003 --test xxy --onphi --cguard --pseudo monomial --tag Rs_ahsw
    # A2: the umbilic stratum h = 0 (cannot be avoided along a line: theorem.md Sec. 4, remark 3); chart a != 0
    SW_TIMEOUT=10800 SW_MEM_GB=6 $G --free a,s,omega --pars 1,0,1,1,1 --prime 32003 --test phi --pseudo monomial --tag Rs_h0_asw
    SW_TIMEOUT=10800 SW_MEM_GB=6 $G --free a,s,omega --pars 1,0,1,1,1 --prime 32003 --test xxy --onphi --pseudo monomial --tag Rs_h0_asw
    # A3: fixed a (small; 9 s to generate, 1.1 MB): (h, s, omega) free.  Repeat with a = 2, 1/2, -3 in --pars.
    #     NOTE: a negative first entry must be written with '=':  --pars=-3,1,1,1,1  (argparse reads '-3,...' as an option).
    SW_TIMEOUT=1500 $G --free h,s,omega --pars 1,1,1,1,1 --prime 32003 --test phi --cguard --pseudo all --tag Rs_hsw_a1
    SW_TIMEOUT=1500 $G --free h,s,omega --pars 1,1,1,1,1 --prime 32003 --test xxy --onphi --pseudo all --tag Rs_hsw_a1
    # A4: second prime: the same with --prime 65521 (-1 is a square there: complex loci acquire rational points)

Sizes (tested here at 32003): A1 xxy generates in 6 minutes under 3 GB: 21 variables, 40 equations, 693126 terms, pivot
guards h and s. A3 xxy: 11 variables, 48178 terms, [1] in 106 s / 0.7 GB with 4 threads (run here for a = 1, 2, 1/2, 5/3).
msolve must not be run under `ulimit -v` (it exits silently with an empty answer).

Guards. Every input lists its pivot guards in the EXPORTED line (`pivot_guards [...]`): the job says nothing on the
zero set of a guard. For `--pseudo monomial` the guards are among a, h, s (a != 0 is the chart, s != 0 is in (R*),
h = 0 is job A2). For `--pseudo all` (A3) one extra factor appears (at a = 1: 2h^2 - hs - h + s + omega); its zero set
is a surface in parameter space and needs the same job restricted to it, or use `--pseudo monomial`.
If A1 is too large: A3 for several a, plus M22's `R_hsw_c`, `R_ahr_c` (swarm/M22/cluster/README.md), give evidence
on slices; the full statement needs A1 + A2 (and the same on any further guard locus).

Local evidence (this lane): (R*) holds on 83 fixed second jets at 32003 and 65521 (30 off the hypersurface: no jet;
53 on it, incl. 16 with a = 0 and 12 with h = 0); at a = 1 on the whole hypersurface (pivot loci included); see
`swarm/M24/result.md`, Section 2.

## B. (B): what is still missing after M22's jobs (generators of swarm/M22/cluster/README.md)

Known from the cluster so far (JOBS.md, orchestrator's messages): on the axis plane a = 0 with (h, omega) free, B(9)
fails exactly at omega = h, 4h^2 + 1 = 0 (complex only), at both primes; the two pivot lines of that job (h = 0 and
omega = 5h) are unit at 32003 (this lane, `swarm/M24/bline_probe.py`, 1-2 s each). The theorem does not need a = 0.

Needed for "all real zero-strain second jets with a != 0":
    # B1: the umbilic stratum h = 0, (a, omega) free (chart a != 0): pivot locus of B_h, B_hw, B_ahw
    SW_TIMEOUT=10800 SW_MEM_GB=6 swarm/sw run M22 swarm/M22/core_param.py --stage 9 --pars 1,0,1,1,-1 --free a,omega \
        --prime 32003 --tag B_h0_aw --tests ux_110,ux_101 --export swarm/M22/cluster/in
    # B2: the same without pseudo-elimination (no pivot locus excluded)
    SW_TIMEOUT=10800 SW_MEM_GB=6 swarm/sw run M22 swarm/M22/line_param.py --stage 9 --pars 1,0,1,1,-1 --free a,omega \
        --prime 32003 --tag Bnp_h0_aw --tests ux_110,ux_101 --export swarm/M22/cluster/in
    # B3: B_ahw at the second prime (65521), and Bnp_ahw (line_param.py --free a,h,omega --export ...) if feasible
    # B4: RESOLVED (orchestrator, 16 Nov 00:20): the B_ahw generator prints pivot_factors ["h"] only (a is the chart
    #     a != 0). So B_ahw + B1 (h = 0) cover all zero-strain second jets with a != 0; no further pivot locus.

Complex loci: if B_ahw is non-unit, eliminate the kernel variables; the expected generator of the elimination ideal
has no real zeros (the known one is 4h^2 + k^2 together with omega = h at a = 0).

## C. (P)

No new job from this lane. X29's two parameter models (generic-s line, a = 0 plane) are on the cluster. The full
statement has four parameters at stage 11 and is far beyond the sizes that finished so far (the one-parameter line
already has 229159 terms); see `swarm/M24/result.md`, "What a proof of (P) needs".
