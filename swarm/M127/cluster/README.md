# M127 cluster request (written, NOT submitted; the user decides)

Context: `swarm/M127/result.md`, Step 2. The parabolic weights (P) on M112's stage-17 export were probed locally up to
the workstation's 4 GB; the next degrees need more. My recommendation: **submit PLINE only if someone wants the P
route closed for good; do not submit PUNIV unless PLINE finds forms at degree <= 30.** Nothing here should delay or
replace CERT21D.

Both jobs need a checkout that contains `swarm/M127/pprobe.py` (uncommitted at the time of writing: the orchestrator
commits it first) and M120's `swarm/M120/lane/{maccert.py,dixon_abcd.c,raw_m7.json}` (unchanged since M120). Python 3
(standard library) and a C compiler with OpenMP; no FLINT, no Singular. Run from the repository root.
`M127_MAXGB` lifts the script's local cap on the dense block; the script sets `ABCD_S32=1` (32-bit block) itself.

## PLINE: where the real stage-17 lines first carry r2-forms in the P weights

```bash
mkdir -p ../out/M127/PLINE && for L in 1:1 0:1; do for N in 29 30 31 32; do M127_MAXGB=200 python3 swarm/M127/pprobe.py $L $N --grading P --parity $((N%2)) --threads 16 --work ../out/M127/PLINE/w_${L/:/_}_$N 2>&1 | tee ../out/M127/PLINE/P_line${L/:/}_N$N.log; done; done
```

Resources: 16 cores, 96 GB, 6 h. Dense blocks (32 bits): N = 29: 4.75 GB, N = 30: 9.13 GB; N = 31, 32 are not
measured (about 18 and 35 GB by the growth of about 1.9 per degree). Each probe should take minutes to an hour.

Reading: per (line, N) the line `RESULT parity ..: monomials mu with mu * r2 in the ideal: ..`.
- `none` at every N (expected; the models predict the first forms at P-degree 33-34 on these lines, `result.md`
  Section 3): the P route needs a larger universal matrix than D = 21 (P = 33 is 817 GB, P = 34 is 1.5 TB, against
  578 GB for D = 21); close it.
- Forms at N <= 30 on both lines: the universal P-degree may then be N + 3 or N + 4 (the models' gap), i.e. 32-34;
  only then is PUNIV worth considering, and only if CERT21D has failed.
- `RESULT ..: dense block larger than M127_MAXGB` or a kill: unfinished, no conclusion.

## PUNIV (conditional on PLINE): the universal (ii-a)(b) problem in the P weights

```bash
N=32   # the first PLINE degree plus 3 (see below)
mkdir -p ../out/M127/PUNIV && M127_MAXGB=900 python3 swarm/M127/pprobe.py univ $N --grading P --parity $((N%2)) --threads 32 --work ../out/M127/PUNIV/w_$N 2>&1 | tee ../out/M127/PUNIV/P_univ_N$N.log
```

with N the first PLINE degree plus 3. Dense block (32 bits, measured by `--sizes`, `logs/calib_summary.txt`): N = 31:
221 GB, N = 32: 428 GB, N = 33: 817 GB; the job needs about 1.2 times that, 32 cores, 24-48 h. Reading: `K_N: dimension
d` with d > 0 and a monomial `k^A*b^I*g^C` in the list: mod p (2^31-1, CLAIM) a universal identity eps^A b^I g^C r2
in the P-graded ideal; its exact certificate would need M120's `lucert_auto.py`/`maccert.py` adapted to the P weights
(not written). `K_N: dimension 0`: none at this degree.
