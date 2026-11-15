# Reproduction

Run from the repository root. Every Python invocation below is through
`swarm/sw run X13`; external solvers inherit the pinned cores, memory cap,
thread limits and timeout and are additionally bounded by subprocess
timeouts. No packages or network are needed.

## Exact model and independent arithmetic checks

    SW_TIMEOUT=90 swarm/sw run X13 swarm/X13/audit.py > swarm/X13/runs/audit_recheck.txt 2>&1

Expected: ALL CHECKS PASSED. This checks all equations of the reconstructed
stage-6 family over Q and F_32003, an independent M16 evaluation, the
localized family through stage 7, and the two certified archived centers.
The center comparisons are numerical at 100 decimal digits; the earlier
families' polynomial identities are exact.

## Explicit third-jet exclusion over Q

    SW_TIMEOUT=120 SW_MEM_GB=6 swarm/sw run X13 swarm/X13/model.py --stage 10 --keep3 7 --values3 1,0,0,0,0,0,0,0 --tag point3_recheck > swarm/X13/runs/point3_recheck.txt 2>&1
    SW_TIMEOUT=90 SW_MEM_GB=6 swarm/sw run X13 swarm/X13/solve.py swarm/X13/runs/point3_recheck_L9.json --tool Singular --prime 0 --seconds 60 > swarm/X13/runs/point3_Q_recheck.txt 2>&1

Expected: DIM -1, BASIS G[1]=1. Theorem.md Proposition 3 gives the explicit
chi_1,chi_2,chi_3,u_0,u_1,u_2 to which this applies. Stage 8 has a
nonempty complex variety of dimension 3; real solvability is not implied
by that dimension.

The saved explicit certificate needs no Groebner computation to verify:

    SW_TIMEOUT=30 swarm/sw run X13 swarm/X13/bezout.py swarm/X13/runs/point3_span_L9.json --verify-only > swarm/X13/runs/bezout_recheck.txt 2>&1

It independently checks the exact rational polynomial identity
sum h_i*f_i=1 from the ten compressed coefficient files. The source system
is also reproducible with the model command above plus `--span --stage 9`.

## Less restricted fixed-second-jet experiments

    SW_TIMEOUT=600 SW_MEM_GB=6 swarm/sw run X13 swarm/X13/model.py --stage 10 --prime 32003 --span --tag full2_p32003_recheck > swarm/X13/runs/full2_recheck.txt 2>&1

This fixes B0=e_z, u0=(1,0,1), H13=1 and
(H11,H12,H23,s,t,w)=(0,0,0,1,0,0). All higher data are free. This is
still a restriction, since a=|B0 cross u0| is a physical invariant after
normalization and cannot generally be fixed by a Euclidean gauge.

`solve.py` runs either msolve or Singular on exported systems. `--saturate`
adds sat*W-1, where W=B0.(grad F cross grad G). JSON files record the
characteristic and the exact data restrictions. The driver refuses to
reuse modular coefficients at a different prime. Large models are stored
in losslessly compressed JSON chunks below 2 MB; solver input is assembled in a seekable memory file
when needed. A timeout, memory error, or incomplete basis is not a decision.

`NOTES.md` and the final result file state which experiments actually
completed and which claims their outputs support.
