Last updated 2026-11-27 06:20 by X43

## PLANEBOUND

One independently schedulable job for each row and guard weight below. Phase 1, priority 1 at 65521. Each job computes the whole bivariate T1f contraction, including nonprincipal answers. Use msolve master, exact sparse -g 2 -l 2, followed by Singular. No checkpoint is needed. Each job gets 48 hours. The first 33 hours are for F4, up to 12 more for the contraction. Return stdout including every GEN, FAC, MEM and COUNT and the process exit status. Keep large bases in cluster scratch.

From the repository root with the project Python and OMP_WAIT_POLICY=PASSIVE, run the command below after replacing UNIT and W with the literal entries in the table and JOBSCR with a separate allocated directory for each job.

    python swarm/X43/cluster/job.py UNIT W JOBSCR --threads 16 --memory 340

| UNIT | W (separate jobs) | scope | request per job |
|---|---|---|---|
| nr2wt | 1, 4 | tau^4, whole chart | 16 cores, 380 GB |
| nr3wt | 1, 4 | tau^5, whole chart | 16 cores, 380 GB |
| a2vwt | retired | tau^4 at yn2=0 follows from local D=1 at order 1 (plane.txt) | cancel pending work |
| vtP | 1, 4 | T W at T=W=0 | 16 cores, 380 GB |
| Z2 | 1, 4 | T at U=Y=0 | 16 cores, 380 GB |
| Z2P | 1, 4 | T U Y at T=U=Y=0 | 16 cores, 380 GB |
| Bs | 1, 4 | n, whole chart | 16 cores, 380 GB |
| Bn | 1 | n, whole chart | 16 cores, 380 GB |
| utP, rtP | 4 each | T U or T Z at the double corner | 16 cores, 380 GB |
| utT, vtT | 1, 4 each | T at U=0 or W=0 | 16 cores, 380 GB |

The companion weights can be cancelled after one complete answer for the identical contraction. Budgeting uses the line measurements in prior/results43.txt and M83/M85's cluster records. The bounds are allocations, not measured memory. Line vtP and nr2wt already exceed the workstation limit in multiple weightings. Hashes of the regenerated base and all inputs are in hashes.txt. The driver fails on a hash mismatch or an unfinished answer. A unit generator closes the listed modular T1f everywhere on its chart locus in R. Other generators give the exact exceptional ideal in the two base parameters (the common zero set). A zero ideal means no certificate of this order exists generically. None of these answers by itself tests characteristic-zero torsion. Local validation uses the rtT line control in work/contract.py and the small control detailed in NOTES.md.

## ECRIT

Compute the actual closed images of the ramification locus of the boundary over F_65521, using the relative Jacobian. A single separating coordinate has a degree-2128 discriminant on a generic test line, with repeated factors; this alone cannot distinguish simple branches, coincident projections of distinct points, or vertical components. Four normalized tangent-vector patches cover all geometric ramification points (including positive-dimensional fibres). Each j sets earlier components to zero, v_j=1, and keeps the later ones as unknowns. For Bn only the new locus mp=0 is needed; its tangent is taken in the full Bn family before imposing mp=0. At mp nonzero use Bs by the reciprocal chart change. The output ideals describe the closures of the projections. Exceptional closed points on their closures may still require fibre checks.

From the repository root, once per job (JOBSCR the allocated private directory):

    python swarm/M72/prior/chart72.py --spec plane --chart N --ratio 1 --stage 10 --p 65521 --outdir JOBSCR --out plane
    python swarm/X43/cluster/critical.py UNIT J JOBSCR --src JOBSCR/plane.ms --threads 16 --time 165600

Create JOBSCR before the generator. Eight independent jobs, UNIT=Bs,Bn and J=0,1,2,3. Priority 2, after resources become free from PLANEBOUND. Stagger by unit or patch to respect fair share. 16 cores, 48 h. Bs j=0,1: 380 GB, other jobs 128 GB first. Exact -g 2 -l 2 in elimination order (read non-unit answers); no checkpoints. Input hashes for all variants in criticalhashes.txt. Return the summarized generators and factors, their hashes and wall/peak, retain full projection polynomials in scratch (copy results under 2 MB upon request).

A projection 1 means that tangent patch is empty, one or more polynomials give its exceptional closed image, and a verified zero elimination ideal means a dense image. Time or memory limits leave the patch unfinished. The F4 pipeline was tested on the regular sample (13,11), Bs patch 0, p=65521. The bound from the one-coordinate projection and the rank-20 field test will be reported separately.

## EDISC

Priority 2. One job, 8 cores, 64 GB, 48 h, after resources are available. A complement to ECRIT: obtain the irreducible factors and multiplicities of the actual characteristic-polynomial discriminant of the scalar e-projection. This measures the projection exceptional curves and provides a polynomial comparison with the tangent images. The full local run reached F but did not finish the discriminant in its 900 s allocation. A generic line has degree 2128 and the line g=6 degree 1928; the latter control passes full factor multiplication.

Run from the repository root in the project environment; define JOBSCR as a private job directory and create it first:

    python swarm/M83/work/chart72Q.py --spec plane --chart N --ratio 1 --stage 10 --outdir JOBSCR --out planeQ
    python swarm/X43/work/inputs.py JOBSCR/planeQ.ms JOBSCR Bs --boundary --weights 1
    python swarm/X43/work/eproject.py JOBSCR/Bs_bd_g1.ms JOBSCR
    python swarm/X43/cluster/edisc.py JOBSCR/e20.txt --threads 8

Use a fail-fast shell. Input SHA256: planeQ.ms 20b38cd52c4192e9f18bea89915ab2ca2d19f976166b947d66c8d1eb56b11b1f; Bs_bd_g1.ms 734e161cccfecbe0d4e7b3885d1a00fe031a4753a2e9a836551d835472114cad; e20.txt c6b2e02f2cc89b4d7ee1475140d7991ec0e8ac3c94945169b501e0bf1f1000bf (asserted before factoring). Exact FLINT, no msolve. Return stdout with the factor degrees, multiplicities, and all saved-stage hashes; keep large files in scratch. Each degree-j group is multiplied back before success. If factorization stops, POLY lines identify the completed stages. Discriminant components can include coincident projections and boundary contributions. ECRIT tests the intrinsic affine relative tangent at every point in the two charts.

## A2FLAT

Priority 2. One 16-core, 96 GB, 48 h job. Prove (T2f) on the line g=6 for a2vwt at k=1 by the established M85 FRECON pipeline. This asks for the order-one family rather than the previous k=4 over Q. Scaling on transfer.md turns this line answer into a whole-plane characteristic-zero input; plane T1f is already D=1 on the needed locus yn2=0. The large a2vwt k=4 PLANEBOUND computation can remain cancelled as previously requested.

From the repository root, set JOBSCR to a private empty scratch directory (create first). The reference JSON is generated by the M83 line driver from the usual M52 core. Check the two SHA256s before the long step. Use the same M85/Q Singular environment as the reviewed FRECON2 run.

    export M83_SCRATCH="$JOBSCR" M85_SCRATCH="$JOBSCR"
    bash swarm/M83/cluster/job.sh gen 65521
    python swarm/X43/cluster/a2hash.py "$JOBSCR/g6_N10_65521.json" "$JOBSCR"
    M85_PAR=4 bash swarm/M85/cluster/job.sh frecon a2vwt 1 block 28 4 40000

Expected SYS hash 1ac4ce6cdf43872d7b401e29f7f050e012c9ce31b853a29be0e25374ab34f677 and 65521 native k=1 msolve input hash 766d06de4262627105ea475e862a8d1f4852f46fc5bc148cf3a1ef8057b9d750. M85_PAR=4 with 4 msolve threads per family, 28 CRT primes plus independent validation primes. The runtime estimate is hours by the k=4 line reference; 48 h allows Singular verification. Return the FRECON validation summary, (G'1), (G'2), holdout results for 65521 and 65519, and time/RSS. HOLDS closes a2vwt on all of R with the localized order-one certificate. A low CRT bound, timeout or disagreement only leaves this test unfinished. No extra jobs contingent on this outcome.

## Z2TFLAT

One 8-core, 32 GB, 2 h job, priority 2. Test multiplication by t−5 in the thin Z2 family over the normalized line at 65521. This is the remaining modular input for the generic conic argument in late_boundary.md. The prior work's char-0 thin p-regularity already holds. This asks for a different nonzerodivisor, t−5 in the modular family. The large product calculation is no longer needed for the generic test.

From repository root, set JOBSCR to a fresh writable directory (create before the first command). Run in the admitted exact msolve environment.

    python swarm/M72/prior/chart72.py --spec plane --chart N --ratio 1 --stage 10 --p 65521 --outdir "$JOBSCR" --out plane
    python swarm/X43/work/inputs.py "$JOBSCR/plane.ms" "$JOBSCR" Z2 --weights 1
    python swarm/X43/work/z2_thinflat.py "$JOBSCR/Z2_cert_g1.ms" "$JOBSCR/z2_thin_t5.ms" 5 --prepare
    python swarm/X43/work/z2_thinflat.py "$JOBSCR/Z2_cert_g1.ms" "$JOBSCR/z2_thin_t5.ms" 5 --threads 8 --time 4400 --post-time 2200 --memory 28

Expected source/input SHA256s: plane.ms ea0af13d576a0cef7b3d45c76e592291fc5cec2cf07b23466c08ef03d0d45fbf, Z2_cert_g1.ms 1ba1ec8fc3d102277fb835888dd71e24f9b21cbadffe11cbf9e0e5db53b17d65, z2_thin_t5.ms 964dd80979d97bd8fe59c7ca29fca751aac125bfbf66921a2095e9a3983bcfc5. The latter is independently checked to have the native g=6 thin rows after permutation and scaling by constants. There is one symbolic parameter t. Unknown weights are one. The guard is omitted because t(8t+6) is a unit at t=5, so there is no guard inverse to weight. The g1/4/16 checks for the rejected plane product are in evidence_late.txt.

Use g2 exact linalg 2 and Singular's quotient by t−5. LOCAL_REGULAR 1 gives the required result at the triple point even if REGULAR 0 away from it. LOCAL_REGULAR 0 leaves the current deformation argument unfinished. The script falls back to the local annihilator check if global regularity fails. No companion requested.
