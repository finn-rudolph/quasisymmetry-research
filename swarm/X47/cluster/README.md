Last updated 2026-11-27 02:15 by X47

# BPLANE

High priority. Settle piece B of ea4faafd in characteristic zero. Two one-variable polynomial identities suffice if their gcd has the same six linear factors as in the probe. Four nonguard exceptional fibres have already been excluded over Q (plane_special.txt, bexception.txt). The two remaining values are incompatible with s g1 nonzero.

From the repository root in the project environment, use a fresh output directory for this version. The shell_job driver supplies PYTHONPATH. One job, 8 cores, 24 GiB, 4 hours. No msolve or symbolic parameter weighting is involved. The two linear systems share a generator and the final exact gcd check.


    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
    python swarm/X47/cluster/bplane.py ../out/X47/BPLANE --prepare --workers 8

Structural reduction and price. The first native equation solves for g1 with unit s. Monomial pivots in s with linear factors in z=k3v3 eliminate all higher unknowns except at z=1/32,1/24. The sign involution yields t=s², u=s k3v0, v=s k3v1; t is the target. The two K65 systems have rank 270 (407 columns); nominal z-fibre has a length-four boundary at t=0. The common denominator degrees at the probe prime are 473 and 460, with common nonguard roots -1/312 and 5/3. The independent projection weights and all-column Padé tail check are in the driver. Each exact identity is verified by M55 over Q before taking the gcd. PP work resumes from atomically written per-prime files with the same generator. The code stops after the first successful batch and exits 3 if reconstruction is unfinished at 600 primes. The local smoke test ran both actual modular images (bsmoke.txt).

Return the VERIFIED lines, both certificate SHA256s and content hashes, number of primes, exact gcd factorisation and residual degree. A constant residual closes the generic chart over Q. A nonconstant residual identifies an exact finite list still to check. An unfinished reconstruction measures the required height or a computational limit. Preserve both certificate JSONs outside git for checking. The script, commands and small local checks suffice to regenerate the inputs.

# HSTRICT3

High priority. Decide whether h³ vanishes in the entire strict finite h chart modulo h⁴ at 65521. The pole chart for a=(sg+16z²-2z)/h is already excluded by an exact invertible 2-by-2 block. On the finite chart row 7 gives a factored residue and solves for w away from two z values. Even at those two exact z values all four tested (s,z) fibres have h-nilpotence order 3 (hthick.txt), down from 6 in the original coordinates. One uniform NF determines whether to reconstruct this order-3 basis or resolve its jump locus.

From repository root in the project environment, 8 cores, 32 GiB, 65 minutes. Preserve the .ms and .ms.out. The driver regenerates the rational core, changes variables exactly, discards multiples of the explicit generator h⁴, writes a linted input and reads its exact modular F4 basis with Singular. No guard at z=1/24 or 1/32. The units s, z and 8z-1 suffice at this boundary.

    python swarm/X47/cluster/hfamily.py ../out/X47/HSTRICT3 --gw 16 --threads 8 --seconds 3300 --gb 27

Unknown substitutions x³,w⁴,a² at scale 1, parameter variables s,z and h unweighted. The guard has weight 16. Use g2, -l 2 and -m 300. Baseline g=1 input 504ee897f931e3e55143a16bc0d932d9bddd6d97de4963cc01776a16249346db. Selected g=16 input 776ebba164ca5b7711d4cfa415716e1eb609295ee354c1ae703d14d5abbd8812. Line calibration in hcal_exact.txt (--par s,z --guards 1,4,16 in the same mode). For g=1,4,16 respectively, CPU seconds 3.8,7.3,3.3 and largest reported matrix 232301x254285,191247x212966,35809x45639. The 16-weight line has the smallest matrix by more than an order of magnitude in area. The plane is the requested directional probe itself.

Return D1, remainder_terms, dim, size, exact input and basis hashes and resource usage. A zero normal form supplies (T1f) for the strict chart, after which the basis size decides the T2 strategy. A nonzero form rules out uniform membership at order 3 even after the blow-up, and the stored basis is input for a colon. Such a residue can be missed by fixed fibres. An unfinished run measures this formulation only.

# HANN3

High priority. Locate where h³ remains nonzero in the HSTRICT3 thick ideal at 65521. This is postprocessing of the stored exact basis, with no rerun of msolve. HSTRICT3's D1=0 and size=1 say the normal form of h³ is exactly one nonzero term. Four fixed parameter fibres had order 3, and the generic strict row solves for w away from z=1/24 and 1/32. The family failure could be an embedded locus and is not settled by a higher-order sample. The support of the h³ class decides whether to reconstruct order 3 on its complement and where an order jump actually needs work.

Use the saved HSTRICT3 artifact. From repository root, 1 core, 8 GiB, 25 minutes. Singular postprocessing only, so neither msolve weight calibration nor basis regeneration applies.

    python -B swarm/X47/edgecolon.py ../out/X47/HSTRICT3/h3_g16.ms.out h 3 --probe '24*z-1' --probe '32*z-1' --probe '(24*z-1)*(32*z-1)' --pure ../out/X47/HSTRICT3/h3_pure.sing --seconds 150 --gb 6
    python -B swarm/X47/edgecolon.py ../out/X47/HSTRICT3/h3_g16.ms.out h 3 --colon ../out/X47/HSTRICT3/h3_ann.sing --seconds 1200 --gb 6

Return the literal remainder and probe answers. A pure multiple quotient furnishes a lower ideal in Ann(h³), hence an upper bound on its support. The exact quotient supplies the full support and its dimension. Retain both result files. If their sizes are modest, return their contents or place them in the cluster output directory. A timeout on the second command still leaves the first answer actionable.
