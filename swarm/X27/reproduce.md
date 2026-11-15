# X27 reproduction

Run from the repository root. No installation or network is needed.
All Python goes through `swarm/sw run X27`; run commands sequentially.
Every output below remains in X27. Sources imported from earlier lanes
are read-only, and the wrapper prevents Python bytecode writes there.

## Main exact and interval checks

```sh
SW_TIMEOUT=120 SW_MEM_GB=4 swarm/sw run X27 swarm/X27/inv_all_a_rational_check.py > swarm/X27/runs/inv_all_a_rational_audit.txt 2>&1
SW_TIMEOUT=120 SW_MEM_GB=4 swarm/sw run X27 swarm/X27/pressure_transfer_check.py > swarm/X27/runs/pressure_transfer_check.txt 2>&1
SW_TIMEOUT=120 SW_MEM_GB=4 swarm/sw run X27 swarm/X27/pressure_beta0_jet.py 6 > swarm/X27/runs/pressure_beta0_jet.txt 2>&1
SW_TIMEOUT=180 SW_MEM_GB=4 swarm/sw run X27 swarm/X27/lowjet_certificate.py --radii 1e-40,1e-12,1e-10 > swarm/X27/runs/lowjet_certificate.txt 2>&1
```

The last command must certify radii 1e-40 and 1e-12. The 1e-10 ball
is inconclusive with this determinant; it is not an existence result.
The interval calculation uses M18's already certified center and a
structural high-block rank upper bound proved in `theorem.md`.

Independent source assembly / modular chart checks:

```sh
SW_TIMEOUT=120 SW_MEM_GB=4 swarm/sw run X27 swarm/X27/inv_model_check.py > swarm/X27/runs/inv_model_audit.txt 2>&1
SW_TIMEOUT=120 SW_MEM_GB=4 swarm/sw run X27 swarm/X27/inv_all_a_check.py > swarm/X27/runs/inv_all_a_audit.txt 2>&1
```

## Restricted finite-field exclusions

For each p=32003,32009, run the following with that prime and matching
filename. The second-jet parameters are fixed to a=h=k=r=t=1. All
higher invariant coefficients are free and W is localized nonzero.

```sh
SW_TIMEOUT=240 SW_MEM_GB=4 swarm/sw run X27 swarm/X27/inv_model.py --stage 11 --prime 32003 --pars 1,1,1,1,1 --localize-rank --span --stop-terms 1000000 --tag inv_loc_p32003 > swarm/X27/runs/inv_loc_p32003.txt 2>&1
SW_TIMEOUT=180 SW_MEM_GB=4 swarm/sw run X27 swarm/X27/solve_slice.py swarm/X27/runs/inv_loc_p32003_L11.json --prime 32003 --seconds 150 --tool msolve > swarm/X27/runs/inv_loc_solve.txt 2>&1
```

The recorded runs return the leading ideal `[1]` at both primes, using
msolve's default exact sparse linear algebra. These exclude the selected
slice over the algebraic closures of those finite fields. They do not
prove characteristic-zero emptiness. In particular msolve's `-g` output
is explicitly a first-prime basis even for rational input; do not call
such an output a rational certificate.

## Unresolved general-parameter computations

```sh
SW_TIMEOUT=300 SW_MEM_GB=4 swarm/sw run X27 swarm/X27/inv_all_a.py --stage 8 --prime 32003 --generic --span --stop-terms 500000 --tag inv_all_p32003 > swarm/X27/runs/inv_all_p32003.txt 2>&1
SW_TIMEOUT=300 SW_MEM_GB=4 swarm/sw run X27 swarm/X27/inv_all_a.py --stage 9 --prime 32003 --umbilic --span --stop-terms 500000 --tag inv_umb_all_p32003 > swarm/X27/runs/inv_umb_all_p32003.txt 2>&1
```

The generic run stopped after stage seven at the explicit expansion cap
(726871 reconstruction terms). The umbilic h=0 run completed a stage-nine
compatibility model with 22 residual equations, 19 active variables,
degree at most18, and three additional inverse relations. Neither is a
decision at stage eleven. Export metadata lists all localizations and
explains that placeholder `pars` are not fixed low data in all-a models.

The characteristic-zero fixed-slice export and bounded Singular follow-up
are recorded separately in `runs/inv_loc_Q*`. See `result.md` for their
final status. All individual model chunks are below2MB.
