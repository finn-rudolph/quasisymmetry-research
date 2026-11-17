# M38 cluster job: large multistart search for real stage-10 jets with strain at generic points of U

Why: on the workstation (two physical cores) the search did about 10^3 starts. It finds the known stage-10 zero FAMILIES
at high rates (G0 = 0, M18 type: 10 % of starts; W0 = 0: 5 %; stage 9 in U: 90 %), but an ISOLATED planted zero was not
found in 86 starts. An isolated regular zero in U would need 10^4..10^6 starts. The job is embarrassingly parallel.

Needs: Python 3.12 with numpy and scipy only (conda env `qs` of K1 is enough). Code: `swarm/M38/{gen,solve,vp,search,ana,
ana2,rho,ana_zero}.py` and `swarm/M36/jetsys.py` (imported by path). No Singular / msolve. Memory: 150 MB per worker.
Each start: 5..40 s on one core. One BLAS thread per worker (set inside `search.py`).

## Jobs (independent; any subset is useful)

    # MS10a: main search, walls as on the workstation (W0, G0, a <= 4, relative strain >= 0.1); 64 cores, 11 h
    python swarm/M38/search.py --n 1000000 --tmax 39000 --seed 101 --proc 64 --pre 1 --beta 0.75 --gamma 0.25 \
        --sig 0.1 --amax 4 --hs 0 --amp 0 --maxit 2000 --chunk 500 --out $SCRATCH/m38/MS10a.npz > MS10a.txt
    # MS10b: the same with direct starts (no stage-9 phase), other seed
    python swarm/M38/search.py --n 1000000 --tmax 39000 --seed 102 --proc 64 --beta 0.75 --gamma 0.25 \
        --sig 0.1 --amax 4 --hs 0 --amp 0 --maxit 2000 --chunk 500 --out $SCRATCH/m38/MS10b.npz > MS10b.txt
    # MS10u: restricted to UMBILIC second jets (the only real degeneracy locus inside U, M21)
    python swarm/M38/search.py --n 1000000 --tmax 39000 --seed 103 --proc 64 --umb 100 --beta 0.75 --gamma 0.25 \
        --sig 0.1 --amax 4 --hs 0 --amp 0 --maxit 2000 --chunk 500 --out $SCRATCH/m38/MS10u.npz > MS10u.txt
    # MS10w: weaker walls / larger region
    python swarm/M38/search.py --n 1000000 --tmax 39000 --seed 104 --proc 64 --pre 1 --beta 0.4 --gamma 0.15 \
        --sig 0.05 --amax 10 --alog 1.0 --hs 0 --amp 0 --maxit 2000 --chunk 500 --out $SCRATCH/m38/MS10w.npz > MS10w.txt

Run from the repository root (`search.py` finds `gen.py` in its own directory). `--verbose 1` prints one line per start.

## What to report

1. `grep -c ' zero ' MS10*.txt` and the lines themselves (status `zero` = normalised residual < 1e-11 AND the
   unnormalised check max |q_n| / max |X_(n-1)| < 1e-8). A `zero` with W0, G0 != 0 printed in the line is a CANDIDATE for a
   real stage-10 jet with strain at a point of U: keep its chunk file; verify with
   `python swarm/M38/ana_zero.py chunk.npz` (all 1045 equations of M36's JetSys, parity, local dimension, rho_11) and
   `python swarm/M38/refine10.py chunk.npz INDEX --dps 40 --rtol 1e-12` (all equations to 1e-33).
2. `python swarm/M38/ana2.py $SCRATCH/m38/MS10a_w*_*.npz` (status counts, quantiles of the minima, number of distinct
   minima, repeated minima) and `python swarm/M38/rho.py $SCRATCH/m38/MS10a_w*_*.npz --top 20`.
3. The 20 chunk rows with the smallest f (they are < 2 MB together): copy `ana.py --top 20` output.

Expected: no `zero` (then: the bound "no zero set with detection rate above ~3/N per start"). Any `zero` is a finding.
