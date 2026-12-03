# X78 continuation

## SL21 and SL37. Five-free-coordinate tests of the first-derivative equations

Run separately from the root of the swarm checkout with the cluster Python environment and msolve on PATH:

~~~sh
python swarm/X78/cluster/line_job.py 65521
python swarm/X78/cluster/line_job.py 65537
~~~

Per job request 32 cores, 128 GB, 45 min. The solver is bounded to 35 min and 112 GB; the rest allows generation. The second job can use the first's checksum-verified level-six export if they share scratch. The script otherwise regenerates it and checks the entire digest. Both jobs use the same seeded seven lower constants, fixed nonzero delta, random fixed t and a random affine line in the c,d-plane. Four velocities and one independent position are free. The test uses the four G rows, the middle quartic consistency Psi and the two outer first derivatives of its recovered tensor. The seventh and eighth upper jets are never assigned random values. Every chart and reconstruction denominator is inverted. A single Rabinowitsch guard has weight four.

The expected answer is [1]; the program calls msolve -g 1 -l 44. A unit gives dimension -1 on the indicated slice, also for the full first-derivative and invariant loci. Since dimension >=2 invariant closures project generically finitely to their position images in characteristic zero, this is evidence against such closures at generic profiles, subject to the sampling caveat. Nonunit requires the same command with --exact (msolve -g 1 -l 2) to read dimension. A cutoff gives no result. Workstation trial of a five-dimensional control in a fixed-(t,cd) fibre reached its local cutoff; the four-velocity controls gave length 1226 before Psi and unit after it at both primes.

## TP21 and TP37. Complete first derivatives on the fixed-product section

This is a smaller replacement for the original pencil. The two commands from the repository root are

~~~sh
python swarm/X78/cluster/torus_job.py 65521
python swarm/X78/cluster/torus_job.py 65537
~~~

Use 16 cores, 32 GB and 22 minutes per job. The initial solver cap is 650 seconds and 26 GB, with \(\texttt{-g 1 -l 44}\) for the expected unit. A completed nonunit or a solver segmentation fault automatically receives an exact \(\texttt{-g 1 -l 2}\) replay with a 340-second cap before its dimension is read. The remaining time covers regeneration of the checksum-verified level-six export and the section. These requests use the fixed SL21/SL37 lower profiles and \(\delta=1\), \(t=7633,\ cd=44486\cdot52806\), and leave all four velocities free.

The input contains \(cd-S\), the recovery guard, and all eight first-derivative equations \(G,\Psi,N_u,N_v,Dh_5\). There are no higher \(D^k\Xi\) in this test. It uses the physical inverse \(z=1/(g_ag_b)\) with weight one. Multiplication by powers of this very inverse reduces the maximum of the eight generator degrees to 14; each emitted row is multiplied back in the localized ring for verification. The unguarded full product input of maximum degree 17 encountered a solver signal at 65537; the guarded input is a different, lower-degree presentation using the physical domain. No large-memory calibration is applicable to a 32 GB request.

A verified unit measures dimension \(-1\) for the whole first-derivative locus on this specified affine section. A nonunit with completed exact leading ideal gives the actual section dimension. A cutoff gives no dimension for this stronger first-derivative-only question. The invariant part on this and the fixed-\((t,c)\) section was independently shown empty at both primes with required Lie derivatives of \(\Xi\).
