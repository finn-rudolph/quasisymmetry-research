# Round magnetic axis with unrestricted Cauchy data and profiles

## RSH1 and RSH2

Run separately from the repository root in the cluster environment with its admitted msolve binary. Use 32 cores, 380 GB and 8 hours per job. The wrapper caps msolve at 344 GB and six hours. It runs `msolve -g 1 -l 44 -t 32` and uses qslib's input writer and result checks.

    python swarm/X81/round_shear.py --n 15 --prime 40009 --weight 4 --run --threads 32 --memory 344 --timeout 21600
    python swarm/X81/round_shear.py --n 15 --prime 40031 --weight 4 --run --threads 32 --memory 344 --timeout 21600

RSH1 uses 40009 and RSH2 uses 40031. The problem is the full round-Hessian strict invariant-shear branch. All six lower Cauchy and profile coefficients and the nonzero strength g are variables. Replace s2 by g c, divide the 16 necessary residuals through flux degree 15 by their verified factor g, and guard g v0 with weight four. round_cal.txt compares weight one and four on a line of three parameters in exactly this formulation and mode. Both closed; weight four was faster and had a smaller largest matrix. round_build.txt records the first full input's SHA.

We expect [1]. A completed unit at each prime is a two-prime CLAIM for absence of round invariant shear, with every harmonic and both profiles free. If the probabilistic pass returns a nonunit, the wrapper exits 3, as its contents require `-l 2`. Request an exact replay with `--exact` on that prime before reading the dimension or possible components. A resource limit gives no mathematical answer. Compare the earlier all-Hessian 348 GB failure, which used neither the round restriction nor division after s2=g c and stopped at flux degree 13.

## HSH1 and HSH2, all elliptic Hessians

Run separately from the repository root with 32 cores, 380 GB and 8 hours per prime. The wrapper uses the admitted msolve via qslib with `-g 1 -l 44 -t 32`, a 344 GB solver cap and a 6-hour solver limit.

    python swarm/X81/toric_shear.py 15 --prime 40009 --powers=0,0,0,0,0,0,0 --ell-power 4 --weight 4 --run --threads 32 --memory 344 --timeout 21600
    python swarm/X81/toric_shear.py 15 --prime 40031 --powers=0,0,0,0,0,0,0 --ell-power 4 --weight 4 --run --threads 32 --memory 344 --timeout 21600

This tests the **entire strict invariant sector of class T**. Every normalized definite axis Hessian compatible with invariant shear is diagonal by X26's forced reflection, and all ratios ell and strengths g remain free. The new physical-flux hodograph recurrence is derived in hodograph.md. It has sixteen residuals through flux degree 15 on six unrestricted lower magnetic or mode coefficients and the two Hessian parameters. Each residual is divided by g after C2=g c on the physical guard. The exact graph equation E=ell^4 compresses the high ellipticity powers. The resulting sixteen equations have total degrees only 11–20 (toric15_build.txt), with the additional graph equation and the guarded inverse for ell*g*V0. hodo_verify.txt checks the entire first two obstruction rows against the independent physical-space generator over Q at three rational Hessian ratios, all remaining variables symbolic. The new formulation and cutoff differ from the 348 GB X79 jobs.

HSH1 uses 40009, HSH2 uses 40031. The grade is a two-prime CLAIM if both yield [1]. A nonunit requires a replay with `--exact` (`-l 2`) before interpreting its components. A resource cap gives no decision. hodo_cal4.txt compares guard weights 1 and 4 on the same line in four parameters. Both returned [1]; weight 4 reduced CPU and largest matrix. A harder three-parameter line hit its short 20 s cap at both weights (hodo_cal.txt).

## ESN1 and ESN2, every non-Killing exponent with mixed axis strain on a reflected tokamak

Run one job per prime, 32 cores, 160 GB allocated, 4 hours requested, using the admitted msolve executable. The wrapper caps the solver at 144 GB and 3 hours. Commands from the repository root:

    python swarm/X81/box_solve.py --n 9 --prime 40009 --map=0,0,1,0,0,0/0,0,0,-1,0,1/0,0,0,0,1,0/0,0,0,0,0,-1 --weight 4 --run --threads 32 --memory 144 --timeout 10800
    python swarm/X81/box_solve.py --n 9 --prime 40031 --map=0,0,1,0,0,0/0,0,0,-1,0,1/0,0,0,0,1,0/0,0,0,0,0,-1 --weight 4 --run --threads 32 --memory 144 --timeout 10800

This asks for the full nonzero, non-Killing angular spectrum (lambda≠0,±i) when both axis strain components are nonzero, for **every** up-down symmetric class-T equilibrium. Both profiles, all allowed Cauchy coefficients, the exponent, both Hessian coordinates and the strain ratio are free. See symmetric_modes.md for the derivation. Six variables, sixteen necessary equations of total degrees 6–24 after an invertible torus transformation, and one weighted guard. The first full input hash is in even_exp_n9.txt. The n=8 workstation attempt stopped at signal 11 with 1.23 GB in use. The n=9 line comparison even_exp_cal.txt returned [1] at weights 1 and 4; weight 4 reduced the largest matrix from 876 by 915 to 480 by 519.

Each command uses -g 1 -l 44. Two units give a two-prime CLAIM on the mixed sector. The pure shear already gives [1] twice locally. The pure diagonal sector and lambda=0,±i are addressed by distinct equations. A nonunit is incomplete until rerun using --exact (-l 2) and then interpreted. A resource cap has no mathematical implication.

## HXL1, full strict invariant shear at the larger memory limit

Run this from the repository root on one of the up-to-1.5-TB nodes authorized on 4 December. Request 32 cores, 1400 GB and 24 hours; the solver uses a 1280 GB resident cap and an 18-hour solver timeout.

    python swarm/X81/toric_shear.py 15 --prime 40009 --powers=0,0,0,0,0,0,0 --ell-power 4 --weight 4 --run --threads 32 --memory 1280 --timeout 64800

This repeats the full HSH1 chart with its calibrated guard (weight four) and exact same input, SHA256 9a13797e0e68542f8e9f3ded1bdfb0109f2920476db7854f400e3d6d049981c9. HSH1 stopped after 7078 seconds at 344 GB. We expect [1] using -g 1 -l 44. A unit with another independent prime would screen the full class-T strict invariant sector and complete the reflected class-T screen across all angular exponents and sources. A nonunit must be replayed with --exact (-l 2) before interpretation. Another cap supplies no mathematical answer. HSH2 is still running at 40031.
