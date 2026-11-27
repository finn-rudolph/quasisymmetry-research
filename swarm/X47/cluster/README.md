Last updated 2026-11-26 23:59 by X47

# BPLANE

High priority. Settle piece B of ea4faafd in characteristic zero. Two one-variable polynomial identities suffice if their gcd has the same six linear factors as in the probe. Four nonguard exceptional fibres have already been excluded over Q (plane_special.txt, bexception.txt). The two remaining values are incompatible with s g1 nonzero.

From the repository root in the project environment, use a fresh output directory for this version. The shell_job driver supplies PYTHONPATH. One job, 8 cores, 24 GiB, 4 hours. No msolve or symbolic parameter weighting is involved. The two linear systems share a generator and the final exact gcd check.


    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
    python swarm/X47/cluster/bplane.py ../out/X47/BPLANE --prepare --workers 8

Structural reduction and price. The first native equation solves for g1 with unit s. Monomial pivots in s with linear factors in z=k3v3 eliminate all higher unknowns except at z=1/32,1/24. The sign involution yields t=s², u=s k3v0, v=s k3v1; t is the target. The two K65 systems have rank 270 (407 columns); nominal z-fibre has a length-four boundary at t=0. The common denominator degrees at the probe prime are 473 and 460, with common nonguard roots -1/312 and 5/3. The independent projection weights and all-column Padé tail check are in the driver. Each exact identity is verified by M55 over Q before taking the gcd. PP work resumes from atomically written per-prime files with the same generator. The code stops after the first successful batch and exits 3 if reconstruction is unfinished at 600 primes. The local smoke test ran both actual modular images (bsmoke.txt).

Return the VERIFIED lines, both certificate SHA256s and content hashes, number of primes, exact gcd factorisation and residual degree. A constant residual closes the generic chart over Q. A nonconstant residual identifies an exact finite list still to check. An unfinished reconstruction measures the required height or a computational limit. Preserve both certificate JSONs outside git for checking. The script, commands and small local checks suffice to regenerate the inputs.
