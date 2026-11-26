Last updated 2026-11-26 12:03 by M97 (Claude Opus 5.5)

# M97 notes (target lane: Z_0 mod 65521, 65519)

Status: cluster runs Z0P (deliverable), Z0W, Z0C submitted 11:38 (`swarm/sw jobs M97`); local items h = 0 and U35
done; kappa_6 at the small-sigma ends running (kap6_ends.py).

## Done
- core_struct.py: the 6-equation core (e3_1, e3_2, e3_3, e4_2, e4_4, hh, ss) has no weighted grading: h = 1 cannot
  be fixed; two parameters are genuine.
- Cluster requests (cluster/README.md): Z0GEN (inputs, sha256-checked; done 11:42, all hashes OK), Z0P (Z0, F1F2
  planes, both primes, -l 44, ckpt), Z0W (weighted x2 forms), Z0C (L exact; F1, V solve + eval_s1.py). Generator
  gen_z0.py (reproduces the check's inputs byte-for-byte), eval_s1.py (F_i on a parametrised finite set; tested on
  the h = 3 line), pipeline test runs/calib_line_h3.txt. Line calibration h = 3: [1] in 14 s / 1 GB (DRL), 8 s
  (weighted).
- Z0C L at 65521 (cluster, 807 s, 74 GB): finite, vdim 3605 = points of the curve on a generic line (2311 on an
  h-line): control passed.
- h = 0 (runs/h0.txt, z0_h0.py): NO (AX0) stage-9 jet of M40's model at g = 0 with h = 0, s kappa_6 != 0, at 65521
  and 65519 (e3_3 promoted: main chart [1], guard loci e3_3 = 1/24, 1/32 [1]; 0 and 1/8 are kappa_6 = 0; controls
  without guards positive-dimensional; census of all 100 fibres mod 101 [1]). So Z_0 on h = 0 is vacuous. CLAIM.
  On h = 0, e7_4, e7_5 become free and F4 = a + b e7_5 (would matter only if jets existed).
- U35 (u35.py, u35b.py; runs/u35_*.txt, runs/u35b_*.txt; exact mod 65521 and 65519, identical integer coefficients):
  M40's raw stage-10 rows are affine in levels 6-8 and free of level 9. With kappa_6 k(g) = kappa_6 k0 - 30 g k1 +
  3 h g kappa_6 e8_3 (68342c39): kappa_6 d_k(g) Row = O(g^2) identically for x z^5, x y z^4, x y^2 z^3, x^3 y z^2,
  x y^3 z^2, x y^4 z; = 400 g P3 + O(g^2) for x^3 z^3 with P3 = -(1/4) E_5(0,1,0)|g=0 (a stage-5 condition; P3 o esub
  = O(g)); = 3600 g P5 + O(g^2) for x^3 y^2 z (P5 != 0 at all 2311 points of the curve over h = 3);
  = (7/5) kappa_6^2 + O(g) for x^5 z (SB's row). Hence kappa_6 dF_i.k(g) = c_i g P3 + O(g^2), c = (0, 0, 1200,
  -4800 (h + 2s)): O(g^2) on the stage-9 variety. And M99's rho = 3600 P5 / kappa_6 at g = 0 (15.039 at 52560-'s
  certified jet vs M99's 15.019 at the last arc point: the K91 drift).

## Next
- kappa_6 at the nine small-sigma ends (36387- from M99's table: kappa_6 ~ 37.6, NOT -> 0).
- Wait for Z0P/Z0W/Z0C (F1 route). Then result.md.
