X81 referee, part S (spherical k^2 = 1/11 family, k^2 = 1 / P2 endpoint, X26 polynomial screen). 5 Dec.
All runs: SW_CORES=13 SW_MEM_GB=1 swarm/sw run X81 <script> [args], from the repository root.

Own (independent) checks
  pitch_symbolic.py            own Lie-derivative V(B) equations in (r,t,phi): pitch family solves them, ODEs forced
                               inside the ansatz; regularised family at k=1 gives X17's P2 mode; G'(1)=10, G'(k0)=-5/3. 2 s
  pitch_vjet.py --nmax 13 ...  X79 referee engine (Cartesian, mod p): germ dim 7 on pitch members (k0=1/2, 1/5, 2;
                               three centres; 40009, 40031), 6 on perturbed-ODE / constant / linear k controls. ~3 min
  logsph_equations.py          lane's log-spherical ED rows (sphere_exact.table) = own Lie-derivative rows up to nonzero
                               factors, both seeds (weight 2, 1/11; weight -3, P2), all ell, nonlinear in f. 3 s
  p2_brief_engine.py           brief's cylindrical ED engine at k^2=1 with X17's P2 mode: tangent 14 (8 without profiles),
                               i.e. 6 profile directions, K=12,14,16, both primes (kernel-selected mode: 7/7). ~2 min
  hyperboloid_vjet.py          X20 hyperboloid: germ dim 7 (cited spectrum). 10 s
  x26_vjet.py 12               X26 shaped family, two members per chart (d*Delta!=0, d=0, Delta=0), both primes:
                               germ dim 6 (Killing only). ~1 min
  x26_star.py                  own derivation of cylinder_screen.md (*) and its X26 evaluation: basis
                               [120E+7b^2, Eb, E^2, 2E+4a+b, E+2j], unit with j invertible (= lane). 28 s
  x26_lambda_i.py              lambda=i at R=0: a1=b1=0, c1=-A', det (h0+i)^2 on (a2,b2), c1'=0 => A''=0. <5 s

Reruns of lane scripts (outputs identical to the lane's logs except timings)
  sphere_exact.py 13 (5 s), 13 --jordan (6 s), sphere_weights.py (3 s), sphere_obstruction.py 40031 14 (10 s),
  sphere_exact.py 14 --seed p2 --jordan (18 s), cylinder_obstruction.py (2 s),
  poly_batch.py --prime 40009|40031 --timeout 90 (13 s each, 8 PASS),
  poly_batch.py --prime 0 --chart u --angular zero --timeout 30 (2 s, 2 PASS),
  poly_batch.py --prime 0 --chart w --timeout 30 (74 s, 3 PASS, delta0/w/zero timed out at 30 s, exit 3, as the lane).
