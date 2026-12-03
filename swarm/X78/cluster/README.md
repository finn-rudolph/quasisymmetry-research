# X78 continuation

## SL21 and SL37. Five-free-coordinate tests of the first-derivative equations

Run separately from the root of the swarm checkout with the cluster Python environment and msolve on PATH:

~~~sh
python swarm/X78/cluster/line_job.py 65521
python swarm/X78/cluster/line_job.py 65537
~~~

Per job request 32 cores, 128 GB, 45 min. The solver is bounded to 35 min and 112 GB; the rest allows generation. The second job can use the first's checksum-verified level-six export if they share scratch. The script otherwise regenerates it and checks the entire digest. Both jobs use the same seeded seven lower constants, fixed nonzero delta, random fixed t and a random affine line in the c,d-plane. Four velocities and one independent position are free. The test uses the four G rows, the middle quartic consistency Psi and the two outer first derivatives of its recovered tensor. The seventh and eighth upper jets are never assigned random values. Every chart and reconstruction denominator is inverted. A single Rabinowitsch guard has weight four.

The expected answer is [1]; the program calls msolve -g 1 -l 44. A unit gives dimension -1 on the indicated slice, also for the full first-derivative and invariant loci. Since dimension >=2 invariant closures project generically finitely to their position images in characteristic zero, this is evidence against such closures at generic profiles, subject to the sampling caveat. Nonunit requires the same command with --exact (msolve -g 1 -l 2) to read dimension. A cutoff gives no result. Workstation trial of a five-dimensional control in a fixed-(t,cd) fibre reached its local cutoff; the four-velocity controls gave length 1226 before Psi and unit after it at both primes.
