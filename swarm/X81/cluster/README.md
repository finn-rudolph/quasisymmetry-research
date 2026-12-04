# Round magnetic axis with unrestricted Cauchy data and profiles

## RSH1 and RSH2

Run separately from the repository root in the cluster environment with its admitted msolve binary. Use 32 cores, 380 GB and 8 hours per job. The wrapper caps msolve at 344 GB and six hours. It runs `msolve -g 1 -l 44 -t 32` and uses qslib's input writer and result checks.

    python swarm/X81/round_shear.py --n 15 --prime 40009 --weight 4 --run --threads 32 --memory 344 --timeout 21600
    python swarm/X81/round_shear.py --n 15 --prime 40031 --weight 4 --run --threads 32 --memory 344 --timeout 21600

RSH1 uses 40009 and RSH2 uses 40031. The problem is the full round-Hessian strict invariant-shear branch. All six lower Cauchy and profile coefficients and the nonzero strength g are variables. Replace s2 by g c, divide the 16 necessary residuals through flux degree 15 by their verified factor g, and guard g v0 with weight four. round_cal.txt compares weight one and four on a line of three parameters in exactly this formulation and mode. Both closed; weight four was faster and had a smaller largest matrix. round_build.txt records the first full input's SHA.

We expect [1]. A completed unit at each prime is a two-prime CLAIM for absence of round invariant shear, with every harmonic and both profiles free. If the probabilistic pass returns a nonunit, the wrapper exits 3, as its contents require `-l 2`. Request an exact replay with `--exact` on that prime before reading the dimension or possible components. A resource limit gives no mathematical answer. Compare the earlier all-Hessian 348 GB failure, which used neither the round restriction nor division after s2=g c and stopped at flux degree 13.
