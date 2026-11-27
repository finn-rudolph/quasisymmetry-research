Last updated 2026-11-27 10:50 by the prior-art check of M108 (Claude Opus 5.5)

M108 prior-art check: scripts and logs of the first test (PRIOR_ART.md Sec. 3). Mod 65521 unless said (Singular
4.4.1 allows primes below 2^29 only); every computation through `swarm/sw run M108` on cores 4-7. Unrefereed.
Regenerable data (supports, systems, denominators) live in swarm/M108/scratch/ (git-ignored). The exact core is
swarm/X47/scratch/coreq.pkl (sha256 a8059a6b..., rebuilt by swarm/M107/prior/coreq107.py; a copy is in
swarm/M107/scratch/coreQ.pkl).

Scripts
  jump108.py     E_k = (I : g1^k) cap F_p[s] on a line h = c (Singular quotient + eliminate), E_inf by Rabinowitsch,
                 --zedge: (I + (g1) + (1 - k3v3 u)) cap F_p[s]; factor degrees and E_2 in full
  circ108.py     supp (Singular lift of g1^k at a point, variable order --perm), union, line (K65 system over Q[t]
                 and struct; --gen a,b,c,d for the line h = a + b t, s = c + d t), den (cert_line.series at one
                 prime, Pade of two random projections, lcm, factor profile), gcd
  share108.py    common part of several denominators, split into the part dividing E_2 and the rest
  summary108.py  the table of all circuits and their pairwise gcds (runs/circuits.txt)
  det108.py      det M(t) degree bounds, timing, interpolation at n points (--part i/m, --combine m)
  detpt108.py    det M and rank at given points of the line

Commands (S = swarm/M108/scratch, C = swarm/X47/scratch/coreq.pkl, R = "swarm/sw run M108 swarm/M108/prior/circ108.py")
  swarm/sw run M108 swarm/M108/prior/jump108.py $C --h 3 --k 1,2,3 --inf 1          -> runs/jump_h3.txt (454 s)
  swarm/sw run M108 swarm/M108/prior/jump108.py $C --h 5 --k 2,3 --inf 0            -> runs/jump_h5.txt (82 s)
  swarm/sw run M108 swarm/M108/prior/jump108.py $C --h 3 --k 2 --inf 0              -> runs/jump_h3_e2.txt
  swarm/sw run M108 swarm/M108/prior/jump108.py $C --h 3 --k 2 --inf 0 --zedge 1    -> runs/jump_h3_zedge.txt
  c1 (X47's circuit): cp swarm/X47/scratch/aprice/*.json $S/c1/
  c2: $R supp $C $S/sup_g2_p3210.json --power 2 --at 1234567 --perm 3210; $R line $C $S/sup_g2_p3210.json $S/c2 --power 2
  c3: $R supp $C $S/sup_g2_p1302.json --power 2 --at 98765 --perm 1302;   $R line $C $S/sup_g2_p1302.json $S/c3 --power 2
  c4: $R supp $C $S/sup_g3.json --power 3 --at 177; $R supp $C $S/sup_g3_cv3.json --power 3 --at 222153459
      (222153459 = -576/29 mod 2147483629, the point of C_V on h = 3); $R supp $C $S/sup_g3_c13a.json --power 3
      --at 53393 --hline 5 --p 65521; $R union $S/sup_g3_u.json $S/sup_g3.json $S/sup_g3_cv3.json $S/sup_g3_c13a.json;
      $R line $C $S/sup_g3_u.json $S/c4 --power 3   (c4_nat, c4_degdesc: --order nat / degdesc; c4_h5: --hline 5;
      c4_gen: --gen 3,7,11,5; c5: the support sup_g3_cv3.json alone; c6: union with the lift at s = -3)
  c7: $R supp $C $S/sup_g3_p3210_cv.json --power 3 --at 222153459 --perm 3210; $R line ... $S/c7 --power 3
      (c7_h5: --hline 5)
  each circuit: $R den $S/<c> --N 3000..10000 --P 65521 (25-145 s); c1, c2, c3 also at 2^31 - 1 (--N 12000, 92-119 s)
  swarm/sw run M108 swarm/M108/prior/summary108.py $S swarm/M108/prior/runs/jump_h3_e2.txt -> runs/circuits.txt
  det: swarm/sw run M108 swarm/M108/prior/det108.py $S/c1 --npts 1400 (895 s) -> runs/det.txt; the 2600-point run
      in two slices (--part 0/2, 1/2, about 14 min each) and --combine 2
  swarm/sw run M108 swarm/M108/prior/detpt108.py $S/<c> 65521 <points> -> runs/detpoints.txt

Logs (runs/)
  jump_h3.txt, jump_h5.txt, jump_h3_e2.txt, jump_h3_zedge.txt   T1
  circuits.txt                                                    T2, T3 (denominators, gcds)
  det.txt, detpoints.txt                                          T3 (det M)
