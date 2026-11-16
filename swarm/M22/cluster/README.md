# M22 cluster jobs: the parametric versions of B(9) and R(9)

Purpose. Locally (2 GB cap, msolve crashes with rc -11 or times out) the statements
  B(9): zero strain along the symmetry line  =>  quadratic part of u = 0   (base case; M22/theorem.md Sec. 5),
  R(9): W = 0 along the line and strain != 0  =>  second jet on a h^2 = k (r - h)   (route 4),
are established only on fixed second jets (54 resp. 44 slices, two primes). A field needs them for ALL real second
jets (a, h, k = 1, r[, t]). The jobs below are the same computations with second-jet parameters as variables.
All are msolve Groebner-basis runs over F_p; the EXPECTED answer of every job is the unit ideal `[1]`.
A unit ideal means: no solution over the algebraic closure of F_p with alpha != 0 (resp. s != 0 and Phi != 0) and
all listed guards non-zero. A non-unit answer is a finding: please keep the output (leading ideal) and run the same
input with `-g 2`.

Inputs are produced from a clean checkout (branch swarm) by the commands below (each prints `EXPORTED <file>`);
the files are plain msolve inputs (variables / prime / expanded polynomials, coefficients reduced mod p).
The largest ones exceed 2 MB and are therefore not committed.

## Generating the inputs (a few minutes each, < 2 GB)

    mkdir -p swarm/M22/cluster/in
    # B(9), one parameter h (a = 1, r = 1):                 12 variables, ~52k terms
    SW_TIMEOUT=1500 SW_MEM_GB=2 swarm/sw run M22 swarm/M22/core_param.py --stage 9 --pars 1,1,1,1,-1 --free h \
        --prime 32003 --tag B_h --tests ux_110,ux_101 --export swarm/M22/cluster/in
    # B(9), one parameter a (h = r = 1; chart a != 0):       13 variables, ~87k terms
    SW_TIMEOUT=1500 SW_MEM_GB=2 swarm/sw run M22 swarm/M22/core_param.py --stage 9 --pars 1,1,1,1,-1 --free a \
        --prime 32003 --tag B_a --tests ux_110,ux_101 --export swarm/M22/cluster/in
    # B(9), two parameters h, omega = r (a = 1):             13 variables, ~132k terms
    SW_TIMEOUT=1500 SW_MEM_GB=2 swarm/sw run M22 swarm/M22/core_param.py --stage 9 --pars 1,1,1,1,-1 --free h,omega \
        --prime 32003 --tag B_hw --tests ux_110,ux_101 --export swarm/M22/cluster/in
    # B(9), three parameters a, h, omega (the full statement on a != 0; build may need more than 2 GB / 1 h)
    SW_TIMEOUT=10800 SW_MEM_GB=6 swarm/sw run M22 swarm/M22/core_param.py --stage 9 --pars 1,1,1,1,-1 --free a,h,omega \
        --prime 32003 --tag B_ahw --tests ux_110,ux_101 --export swarm/M22/cluster/in
    # R(9), two parameters h, r (a = 1, t = 1):              10 variables, ~15k terms (timed out locally at 400 s)
    SW_TIMEOUT=1500 SW_MEM_GB=2 swarm/sw run M22 swarm/M22/wline_param.py --stage 9 --pars 1,1,1,1,1 --free h,r \
        --prime 32003 --tag R_hr --export swarm/M22/cluster/in
    # R(9), three parameters h, s, omega (a = 1):  r = s + omega, t = s - omega
    SW_TIMEOUT=3000 SW_MEM_GB=2 swarm/sw run M22 swarm/M22/wline_param.py --stage 9 --pars 1,1,1,1,1 --free h,s,omega \
        --prime 32003 --tag R_hsw --export swarm/M22/cluster/in

Repeat with `--prime 65521` for a second prime.

## Running

    for f in swarm/M22/cluster/in/*.ms; do msolve -f $f -o ${f%.ms}.answer -t 16 -g 1; done

Expected in every `.answer`: `[1]:` after the header lines.

## Meaning of the variables / guards
- `T` (B jobs): Rabinowitsch variable, T*alpha_y - 1 or T*alpha_z - 1 (alpha_y = -2 k3v1, alpha_z = 2 k3v3 are the
  two numbers that determine the quadratic part of u at the line point; alpha = 0 <=> Killing 2-jet).
- `G0, G1, ...`: Rabinowitsch variables for the irreducible factors of the parameter-only pivots used in the
  pseudo-elimination (printed as `pivot_factors` by the generator; for the B jobs with h free the only factor is h).
  The loci where a pivot factor vanishes are separate, lower-dimensional jobs (same generator with that relation
  imposed; h = 0 is the umbilic line, covered on fixed slices only).
- `T1` (R jobs): 2s = r + t != 0; `T2`: Phi = a h^2 - k (r - h) != 0 (the helical hypersurface, where solutions
  exist: Proposition 4 of theorem.md).
- `ia`: inverse of a (chart a != 0; a = 0 is the axis point, covered on fixed slices).
- k3v0, k4v0, ...: X29's kernel coordinates (level 3, 4, ...), see swarm/X29/parametric_notes.md.

## What a positive outcome would prove (still mod p; CLAIM level)
B_ahw unit at two primes: B(9) for all second jets with a h != 0 over the algebraic closures; with M22's Lemma 1
this is "zero strain along a symmetry line => u Killing" up to the loci a = 0, h = 0 (met at isolated points of
the line unless identically) and the usual mod-p caveat. A Q certificate would be a separate job.

## Caveat found after writing this file (complex-only exceptional loci)
A small-field scan (F_101, where -1 is a square) found that the R(9) system has solutions with s != 0 off the
helical hypersurface at COMPLEX second jets (first seen at a = 1, h^2 = -1/4; see NOTES.md Round 5). So the R jobs
(and possibly the B jobs) need not return [1] over the algebraic closure although the real statement holds. If a
job is non-unit: rerun with `-g 2` (or eliminate the kernel variables) and report the elimination ideal in the
parameters; a generator without real zeros (a sum of squares such as 4h^2 + 1) is the expected outcome, and the
real statement then follows on the complement. A purely complex-algebraic certificate is not enough; cf. M18's
quadric.

## Further jobs (added 15 Nov ~22:00, after the first batch B_h, B_a, B_hw, R_hr was submitted by the orchestrator)

EXPECTATIONS, corrected. The unguarded R_hr job is expected to be NON-unit over the algebraic closure of F_32003:
the complex-only locus 4 h^2 + k^2 = 0 (k = 1: h = +-i/2, two values of r on each line; established by
`scan_wlines.py` at p = 101, 65521 and absent at p = 103, 107, where -1 is a non-square) lies in its zero set. Its
leading ideal is still useful (please keep it, and if feasible the `-g 2` basis). The statement to test is the one
WITH the extra guard T3*(4h^2 + k^2) - 1 (`--cguard`): expected answer [1]. For the B jobs no complex locus is
known (the F_1009 scan of the line (1,h,1,1,-1), every h, found none, and -1 is a square mod 1009), so [1] is
expected; if a B job is non-unit, the elimination ideal in the parameters is the finding.

    mkdir -p swarm/M22/cluster/in
    # R(9), (h, r) free, complex guard: 11 variables                     expected [1]
    SW_TIMEOUT=1500 SW_MEM_GB=2 swarm/sw run M22 swarm/M22/wline_param.py --stage 9 --pars 1,1,1,1,1 --free h,r \
        --prime 32003 --tag R_hr_c --cguard --export swarm/M22/cluster/in
    # R(9), (h, s, omega) free (r = s + omega, t = s - omega), complex guard                 expected [1]
    SW_TIMEOUT=3000 SW_MEM_GB=4 swarm/sw run M22 swarm/M22/wline_param.py --stage 9 --pars 1,1,1,1,1 --free h,s,omega \
        --prime 32003 --tag R_hsw_c --cguard --export swarm/M22/cluster/in
    # R(9), (a, h, r) free at t = 1 (chart a != 0; symbol over Q(a), slower build), complex guard    expected [1]
    SW_TIMEOUT=10800 SW_MEM_GB=6 swarm/sw run M22 swarm/M22/wline_param.py --stage 9 --pars 1,1,1,1,1 --free a,h,r \
        --prime 32003 --tag R_ahr_c --cguard --export swarm/M22/cluster/in
    # B(9), (a, h, omega) free: the full base-case statement on a != 0 (as in the first list)   expected [1]
    SW_TIMEOUT=10800 SW_MEM_GB=6 swarm/sw run M22 swarm/M22/core_param.py --stage 9 --pars 1,1,1,1,-1 --free a,h,omega \
        --prime 32003 --tag B_ahw --tests ux_110,ux_101 --export swarm/M22/cluster/in

Pivot-factor loci. The pseudo-elimination excludes the zero sets of its pivots (guards G0, G1, ...; for B_h, B_hw
the only factor is h; for R_hr: h and one conic-like curve). Instead of treating each locus separately, run the
variants WITHOUT pseudo-elimination (parameters protected, constant pivots only: no locus is excluded; more
variables, lower degree):

    # B(9), (h, omega) free, no pivot guards: 18 variables, 53 equations, degree <= 11      expected [1]
    SW_TIMEOUT=1500 SW_MEM_GB=2 swarm/sw run M22 swarm/M22/line_param.py --stage 9 --pars 1,1,1,1,-1 --free h,omega \
        --prime 32003 --tag Bnp_hw --tests ux_110,ux_101 --export swarm/M22/cluster/in
    # B(9), h free, no pivot guards (covers the umbilic point h = 0 of the line)             expected [1]
    SW_TIMEOUT=1500 SW_MEM_GB=2 swarm/sw run M22 swarm/M22/line_param.py --stage 9 --pars 1,1,1,1,-1 --free h \
        --prime 32003 --tag Bnp_h --tests ux_110,ux_101 --export swarm/M22/cluster/in
    # R(9), (h, r) free, no pivot guards, complex guard: 19 variables, 55 equations          expected [1]
    SW_TIMEOUT=1500 SW_MEM_GB=2 swarm/sw run M22 swarm/M22/wline_param.py --stage 9 --pars 1,1,1,1,1 --free h,r \
        --prime 32003 --tag Rnp_hr_c --cguard --nopseudo --export swarm/M22/cluster/in

Second prime: the same commands with `--prime 65521` (note: -1 is a square mod 65521 and a non-square mod 32003;
this matters only for where complex loci have rational points, not for the answers over the algebraic closure).
Other base points: replace the fixed entries of `--pars` (a,h,k,r,t), e.g. `--pars 2,1,1,1,-1` with `--free h,omega`
(B needs t = -r in the fixed entries; with omega free the zero strain is built in).

What the answers mean: B_ahw = [1] and Bnp_hw = [1] (two primes) would establish B(9) for all second jets with
a != 0 over the algebraic closures (CLAIM level; with M22's Lemma 1: zero strain along a symmetry line => u
Killing). R_ahr_c / R_hsw_c = [1] would establish R(9) off the helical hypersurface and off 4h^2 + k^2 = 0.

## One more job (22:20): the axis plane a = 0

At the crossing of the symmetry line with the magnetic axis a = 0 (u parallel to B). The fixed-slice results there
are exact over Q on 5 second jets (theorem.md Proposition 5). The whole plane a = 0, (h, omega = r) free, all kernel
coordinates free, exceeds the local cap (core: 45 equations, 9 variables + T + 2 guards, 22390 terms; msolve rc -11
after 370 s / timeout at 400 s):

    # B(9) on the axis plane a = 0: (h, omega) free                                     expected [1]
    SW_TIMEOUT=1500 SW_MEM_GB=2 swarm/sw run M22 swarm/M22/core_param.py --stage 9 --pars 0,1,1,1,-1 --free h,omega \
        --prime 32003 --tag B_a0_hw --tests ux_110,ux_101 --export swarm/M22/cluster/in
    # the same without pseudo-elimination (no pivot locus excluded)
    SW_TIMEOUT=1500 SW_MEM_GB=2 swarm/sw run M22 swarm/M22/line_param.py --stage 9 --pars 0,1,1,1,-1 --free h,omega \
        --prime 32003 --tag Bnp_a0_hw --tests ux_110,ux_101 --export swarm/M22/cluster/in

(At a = 0 the model uses the constant symbol, so the build takes seconds. alpha_y is a polynomial in k3v3 there;
both tests are still the right ones.)
