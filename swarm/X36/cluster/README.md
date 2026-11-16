# X36 pressure-line jobs (orchestrator handoff; not submitted by X36)

All generators run from a clean checkout of branch swarm with python-flint,
numpy and sympy; msolve is the only external solver. No new packages are
needed. Every generated file is under swarm/X36; inputs and outputs are
chunked below 2 MB. The generator prints EXPORTED manifest paths. Local
Python must use `swarm/sw run X36`; local resources are <=4 GB/cores0-5.
Cluster allocations and submission belong to the orchestrator.

## Priority 1: the actual pressure base case on a complete second-jet slice

The exact-Q example shows B_p fails through stage8. A fixed non-Killing
third jet ends at stage9, but all third jets over that second jet are open.
The basic slice is (c,alpha,delta,d,c1,r,q)=(1,0,1,0,0,0,0), P_x=2.
Two complete stage10 target tests at p32003 are ALREADY prepared:

    swarm/X36/runs/Bbasic10_p32003_L10_vyxx.input.json
    swarm/X36/runs/Bbasic10_p32003_L10_vzxx.input.json

Each has 28 compatibility equations,28 active original coordinates plus
one saturation variable; inputs about1.1MB. The 90s local solves timed out.
All higher pressure/field/profile coefficients remain free; line strain
through x^7, final stage10 MHS cokernel complete. No W guard is imposed.
Use <=3h per solve, suggested16cores/64GB:

    swarm/sw run X36 swarm/X36/cluster/solve.py \
      swarm/X36/runs/Bbasic10_p32003_L10_vyxx.input.json --seconds 9000 --threads 16

Repeat for vzxx. On the cluster, invoking the environment Python directly
instead of sw is the orchestrator's allocation decision (sw pins local
lane cores and memory); the scripts are standalone.

Generate the second prime, or stage9/stage11 if strategically useful:

    swarm/sw run X36 swarm/X36/cluster/generate.py --case basic --stage 10 --prime 65521

Final manifests are `runs/cluster_basic_p65521_L10_{vyxx,vzxx}.input.json`.
Generator defaults do not run solvers. The cluster-generated version adds
the harmless explicit guard P_x!=0 (here the fixed number2). Both targets
must be unit to force v0''=0. A nonunit result should be rerun with
`solve.py ... --basis 2` and real/complex components analyzed. A modular
unit is a CLAIM over that algebraic closure, never a Q/R proof.

## Priority 2: another full second-jet slice; parameter family

The second generic zero-strain slice is (1,2,1,1,2,7,3), P_x=2.
The alpha line has c=1,delta=1,d=c1=r=0, alpha free,q=-2alpha.
The full chart keeps c=1 fixed and alpha,delta,d,c1,r free, with

    q=r-delta-(c1-d)/c-c*(2alpha-c-d)

so normalized t=0 identically. Every parameter remains protected from
elimination. Only constant pivots are used; no hidden parameter chart.
The explicit P_x=delta+1 guard excludes the total-pressure-constant
case not covered by the propagation theorem. This is not all C0 values.

    swarm/sw run X36 swarm/X36/cluster/generate.py --case generic --stage 10 --prime 32003
    swarm/sw run X36 swarm/X36/cluster/generate.py --case alpha --stage 10 --prime 32003
    swarm/sw run X36 swarm/X36/cluster/generate.py --case full --stage 10 --prime 32003

Repeat at65521 only after an informative outcome. Full generation may
need substantial memory; suggested64-128GB, <=3h, with progress log retained.
Do not launch all variants blindly: basic/alpha are the first useful jobs.
If full stage10 generation exceeds3h, stage9 is the smaller target.

## R_p alternative and interpretation

The generator also supports `--case Rgeneric`: second jet
(1,2,1,1,2,1,3), normalized t=3, P_x=2, F_x=2, cylinder cone=10.
It imposes BOTH components of gradG along the line (through x^(L-4)
in compatibility-final mode). Off this cylinder cone an ideal unit
would exclude the entire fixed second jet; nonunit does not establish
an analytic field. The complete stage12 ideal is nonunit mod32003,
so that tested stage does NOT give the cone exclusion over that field.
Exact-Q/real analysis is recorded in the lane result; consult it before
requesting a larger R run.

    swarm/sw run X36 swarm/X36/cluster/generate.py --case Rgeneric --stage 14 --prime 32003

R outputs also include the Riccati and magnetic second-derivative
matching tests of pressure_global.md. The corresponding finite universal
assertion is sufficient for G=0 by the proved same-profile uniqueness
lemma. The finite assertion itself remains open; a cone alone is not
enough, and a surviving finite jet is not a field.

## Reproduction and output checks

`cluster/solve.py` verifies literal nonnegative reduced coefficients,
reads the manifest parts, records SHA256, enforces timeout<=10800s, and
runs msolve using anonymous in-memory input/output files. It works with
Python lacking os.memfd_create by a libc fallback. Solver answer and log
are chunked below2MB; a JSON record includes returncode, duration, hashes,
and whether a COMPLETED answer is literally the unit basis. Timeout,
SIGSEGV, empty output or a nonunit basis are distinct outcomes.

Characteristic-zero lifts should be requested only after useful modular
results. `low9_certificate.py` is the existing independent exact-Q
Bezout-verification example for the much smaller fixed-third-jet core.

## Updated R result and better target (supersedes the stage12-only note)

A FULL exact-Q stage14 jet on Rgeneric passes all2835 original equations,
all24 dG-line coefficients throughx11, with t=3 and cone=10. Its bulk
G vanishes throughdegree12 and F=f(p) throughdegree13. Hence cylindrical
R*_p is FALSE throughstage14, not merely undecided. Increasing the cone
exclusion stage has low priority. This is still a finite jet, not a germ.

The more useful direct target is cubic normal G. On the whole generic
second-jet slice, with all higher jets free, stage10 forces G003=0 over
both algebraic closures F32003 and F65521 (unit in0.04s). Here G3 is
G003*(y+z)^3 and G003=-32*k3v1/15+120. See r_cubic_g_probe.py and
runs/RcubicG_p{32003,65521}_L10_result.json. A Q certificate is attempted
locally; consult result.md for its actual outcome before duplicating.

A parameter extension is prepared (fixed c=1, alpha free; other low
parameters generic). Guard strain, total pressure and F_x explicitly:

    swarm/sw run X36 swarm/X36/r_cubic_g_probe.py --stage 10 --prime 32003 \
      --free alpha --guards pressure,flux,strain --seconds 0 --cap 1000000000 --tag RcubicG_alpha

Then solve the emitted G003.input.json with solve.py. A unit is only a
finite cubic-G result; it does not establish an analytic G-propagation
lemma. Complex or exceptional real components must be reported if nonunit.
The same generator accepts --free alpha,delta,d,c1,r,q at fixed c=1;
start with the one-parameter job, not the full expensive family.

Local smoke tests of the solver must use --threads 6 (or fewer); the
16-thread commands above are cluster allocation examples only.

## Final local outcomes and ready exact-Q job

- Basic B stage10 at65521 is now prepared too:
  `runs/Bbasic10_p65521_L10_{vyxx,vzxx}.input.json`.
  Both local30s solves timed out. The matching32003 runs timed out90s.
- Generic B t=0 slice at32003 is complete:
  `runs/Bgeneric10_p32003_L10_{vyxx,vzxx}.input.json`;
  25eq/25active before saturation,97221terms,degree11. Inputs exceed the
  direct local1.9MB threshold and are already safely chunked. No local
  solver was launched on these larger inputs.
- The exact-Q cubic-G lift hit60s timeout, no basis/certificate. A longer
  self-contained lift+independent-verifier command is ready:

    swarm/sw run X36 swarm/X36/r_cubic_g_certificate.py --seconds 9000

  Suggested priority alongside basic B jobs:16cores/64GB/<=3h, using the
  environment Python directly under the orchestrator's allocation if
  appropriate. Source input already saved in
  `runs/RcubicG_p0_L10_G003.input.json`. A successful result must pass
  the independent exact rational multiplication, not only report std=1.
  The script chunks output below2MB and records timeout distinctly.

The alpha-stage5 generator, modular-coefficient checks, anonymous-file
solver on the known cubic-G unit input, and final artifact audit passed:
`runs/cluster_generator_smoke.txt`, `cluster_solver_smoke.txt`,
`final_audit.json`. This verifies packaging/transport, not the undecided
higher-stage mathematics. All artifacts are below2MB.

## Orchestrator submission confirmation

At X36's final sync ORCH confirmed jobs29293939-43 for priority basic32003
vyxx/vzxx and generator/solve chains basic65521,generic32003,alpha32003.
`swarm/ORCH/cluster/JOBS.md` records16cores/64GB/3h. Outcomes pending.
No exact-Q cubic-G lift launch was confirmed in this lane's record.
