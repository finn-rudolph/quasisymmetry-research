STATUS 11:31 | now: theta-fixed q==0 stratum (found F_p points), third-order local test, pair cuts | since last: polar B_3^a, B_2 and theta-fixed rank-4 points: all 15 cuts unit (65521) | next: (hFFF,hFFFF)-plane exhaustive test, second prime, write-up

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
