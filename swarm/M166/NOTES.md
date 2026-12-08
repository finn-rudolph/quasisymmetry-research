STATUS 13:55 | now: hand-back | since last: theta-fixed rank <= 3 (RANK3=1 fixoddr4.py): rank 3, 15 cuts unit at both primes; result.md final | next: - (w1, w2, w3 pending on the cluster)

# M166 notes (the (T0) probe)

## Tools (swarm/M166/work/)
- `m166lib.py`: the six generators with all constants symbolic (M163's fl.py), specialization mod p, the affine
  system N(P, hi) = B hi + n in the six high constants, the 15 coordinate-pair cuts (msolve -l 44, one guard z*tcd-1).
- `polar.py MODE SEED [p] [1]`: plants a point of the polar locus in Z(kappa) mod p (MODE a: Da = 0; b2: Da = Db = 0),
  then runs the 15 cuts.
- `topforms*.py`, `topdim.py`: top weighted forms in (a,u,v,eta), weights (1,1,1,2).

## Results so far
- B_2 = {Da = Db = 0}: at random points rank A = 2 (rows DR1, DR2 of B vanish: their m-coefficients are
  D of functions of (t,a) only, i.e. multiples of Da, Dt). So on B_2 the m-fibres are planes, and P in Z needs
  r_DR1(P) = r_DR2(P) = 0 (two conditions, free of the high constants).
- Top (a:1,u:1,v:1,e:2)-forms of the six generators: of the form s^k F_i(a,u,v,e; G), s = tcd, G = (omF-4)/s
  (only omF enters; free fall g = omF - 4 = 0 is G = 0). R0's top part at a = 0 is -(e - u(u+v))(e + v(u+v)).
  Their common zero set (Singular minAssGTZ, exact): two 3-dim components {a = 0, e = u(u+v)}, {a = 0, e = -v(u+v)}
  (for every G) and two 2-dim ones. So the asymptotic test with these weights does NOT exclude 2-dim components with
  t, c, d constant: the "ends" e ~ u(u+v), e ~ -v(u+v) (a = o(u)) need a next-order analysis.

- Pair tests, all 15 cuts UNIT mod 65521 (runs/): polar B_3^a seed 1 (polar_a_s1), polar B_2 seed 1 (rank A = 2,
  m-plane; polar_b2_s1), theta-fixed rank-4 point (J_+ of rank 2; fixrank4_s1: 40 solutions of the planting system,
  2 F_p-rational).
- theta-fixed points with rank J = 5 and q == 0 (fixq0.py, 16 unknowns): 1373 solutions mod 65521 at seed 1, 3 F_p-rational.
- Local tool (m166lib.ls_test): Lyapunov-Schmidt at a rank-5 point P: Z(kappa) near P = {v in ker J : g(v) = 0},
  g(v) = l.N(P + v + w(v)); computed along a random kernel direction by power series mod p. A nonzero coefficient
  of g gives dim_P Z = 1. At theta-fixed points g is even (parity: ker J odd, l even), so the cubic vanishes
  identically there (checked: local_test cubic (0,0,0,0) at the q==0 point); the quartic is nonzero at the q==0
  points of seeds 1 and 2 (fixq0_s1, test_w1). Rank-4 points (corank2_test): the two quadrics on the 3-dim kernel
  have no common factor at the theta-fixed rank-4 point and at the Killing rank-4 point -> dim_P Z = 1.
- Killing rank-4 points (KILLING=1 fixrank4.py): symmetric stationary points with rank J_+ = 2 (5 solutions, 1 rational
  at seed 1): all 15 cuts unit. M163's resonant data are the sub-locus where the kernel vector e+ is also an
  eigenvector of Lam^2 (resonant_exact.py's 7 equations = J_+ e+ = 0 and Lam^2 e+ = mu e+).
- (hFFF,hFFFF)-plane elimination (planeh.py, msolve -e 6) at the radial plane: memory cap 2.8 GB hit in 24 s at
  the first cut: not feasible on the workstation.
- Resonant symmetric Killing data mod p (resonant_modp.py; M163 Thm G equations: J_+ e+ = 0, Lam^2 e+ = mu e+,
  D(p) = 0, u = -sigma, hF = a^2 + 2 dl t c): 119 solutions per random (t,c); attempt 1 has 2 F_p-rational ones.
  At the first: rank J = 4, the two quadrics coprime (local dim 1), all 15 cuts unit (runs/resonant_s1_p65521*.txt).
- The rank-4 locus on Fix has two components: rank J_+ <= 2 (fixrank4.py) and rank J_- <= 1 (fixoddr4.py: three
  odd kernel vectors O_i + x_i O4). On the second, ker J is all odd, the left kernel is one even and one odd vector;
  the odd one has no quadric (parity), so the two quadrics are PROPORTIONAL (corank2_test says "common factor").
  corank2_higher recombines and computes the cubic of the odd one (with the w2 correction): q_even and the cubic are
  coprime at seed 1 -> dim_P Z = 1 (runs/fixoddr4_s1_p65521.txt).
- Positive control of ls_test (work/lscontrol.py, runs/lscontrol.txt): replacing DR2 by DR1 (so Z contains the
  surface V(R0..R3,DR1)) gives g's Taylor coefficients 0 to order 6 at a planted point, both directions. The test
  does see a 2-dim component when there is one.
- genq0.py (off-theta: rank 5 and q == 0, non-symmetric constants, 20 unknowns after eliminating the high constants
  linearly): memory cap 2.8 GB after 383 s on the workstation -> cluster request w2.
- fixoddr4 at 65521 and 65519: all 15 cuts unit; local: even quadric + odd cubic coprime (dim_P Z = 1).
- polar planted points (B_3^a, B_2 seed 1): rank J = 6 at P (smooth curve there).
- Jet strata: E_0 in pi(Sigma_k u Sigma'_k) for all k; expected dims in the 15-dim incidence: rank<=5 13, q==0 10,
  cubic 6, quartic 1 (one scaling orbit), quintic empty; theta-fixed (9-dim incidence): q==0 6, quartic 1, sextic empty.
- Positive control of the global test (work/paircontrol.py): with DR2 replaced by DR1 the cuts (t,c), (t,a) are NOT
  UNIT (vdim 2300, 2896); the real system is UNIT on the same cuts.
- Polar B_3^b (Db = 0; polar.py b): rank A = 3, left kernel of B on rows R1, R2, DR1; planted point rank J = 6; 15 cuts unit.
- genrank4.py (off-theta rank <= 4; 14 unknowns): 2.8 GB in 22 s -> cluster w3 (jobs 32250328/32250332).
- extls.py: the LS test (ls_ext) and the rank-4 test (c2_ext: lowest forms restricted to a random kernel line,
  resultant) over F_p[theta]/phi, at one point of EVERY Galois orbit of a planting fibre (ALLORBITS=1 in fixq0.py,
  fixoddr4.py, fixrank4.py, resonant_modp.py). So the local test covers all points of the random fibre, i.e. every
  component of the stratum that dominates the random parameters, not only the components with F_p-rational points.
- fixq0 seed 1 all orbits: degrees 1,1,1,2,3,13,16,24,54: rank 5, LS order 4 at each (runs/fixq0_allorbits_s1_p65521.txt).
- ALL-ORBIT local tests at p = 65521 seed 1 (runs/*_allorbits_s1_p65521.txt): fixq0 all 1373 points (orbits up to
  degree 1258): rank 5, LS order 4; fixoddr4 all 33, fixrank4 all 40, Killing all 5, resonant all 119: lowest forms
  coprime (c2_ext) -> local dim 1 everywhere on the fibres. Negative control of the resultant test: raw proportional
  quadrics give resultant 0 (runs/c2control.txt). 65519 running.
- 65519 all-orbit runs: same outcome for all five strata (runs/*_allorbits_s1_p65519.txt).
- Killing q==0 (killq0.py, DLNUM=1: dl random, 18 unknowns): 366 solutions [1,19,63,73,210]; every point rank 5, LS order 4; rational point D(P)=0, 15 cuts unit. dl-unknown version (19 unknowns) hit 2.8 GB.
- Killing q==0 at 65519: 366 solutions, all rank 5 / LS order 4; 15 cuts unit.
- Killing rank J_- <= 1 (KILLING=1 fixoddr4.py): 9 solutions ([1,1,1,6] / [1,1,7]); all points local dim 1 (recombined quadric+cubic); D(P) = 0 and 15 cuts unit at a rational point at 65521 and 65519.
- theta-fixed rank <= 3 (RANK3=1 fixoddr4.py): 1455 solutions at both primes; rational point rank J = 3; 15 cuts unit at 65521 and 65519.
